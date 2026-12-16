"""Llamadas limpias por API y registro de cada una (DISENO.md, secciones 4 y 8).

Cada turno es una llamada sin estado: mensaje de sistema (escenario compartido
+ tarjeta privada) y un mensaje de usuario (acta + transcripción + turno).
Sin herramientas, sin búsqueda, sin memoria. Nada se manda que no esté en el
texto que arma el script.

Todo pasa por Registro.llamar(), que escribe una línea en llamadas.jsonl con:
modelo pedido, modelo que la API dice haber usado, fecha, temperatura pedida y
enviada, prompt completo, respuesta, razonamiento privado (si el proveedor lo
devuelve), tokens y latencia.
"""

import json
import os
import re
import time
from dataclasses import dataclass
from pathlib import Path
from datetime import date, datetime, timezone

from .util import leer_yaml


@dataclass
class Respuesta:
    texto: str
    modelo_respondido: str = None
    tokens_entrada: int = None
    tokens_salida: int = None
    motivo_fin: str = None
    crudo: dict = None
    razonamiento: str = None  # pensamiento privado del modelo, si el proveedor lo devuelve
    servido_por: str = None  # intermediarios (OpenRouter): qué proveedor de fondo atendió la llamada
    tokens_cache_leidos: int = None  # Anthropic: tokens de entrada servidos desde el caché de prompt (21/10/2026)
    tokens_cache_escritos: int = None  # Anthropic: tokens de entrada escritos al caché en esta llamada
    huella_servidor: str = None  # OpenAI: `system_fingerprint`, la huella de la configuración del servidor que atendió
    # la llamada; cambia cuando OpenAI cambia algo por detrás que puede afectar las respuestas (15/12/2026, pregunta
    # de Maia sobre los enrutamientos sin anuncio). Las otras casas no devuelven nada equivalente: null.


def cargar_modelos(ruta):
    return leer_yaml(ruta)["modelos"]


def _imagenes(contexto):
    """`imagenes` en contexto (1/10/2026, jueces con visión de "la distancia"): lista de PNG en bytes
    que van delante del texto del usuario, como bloques de imagen. Sin imágenes, el mensaje es texto."""
    return list((contexto or {}).get("imagenes") or [])


def _b64(datos):
    import base64

    return base64.b64encode(datos).decode("ascii")


def _clave(cfg):
    nombre = cfg.get("clave_env")
    if not nombre:
        return None
    valor = os.environ.get(nombre)
    if not valor:
        raise RuntimeError(
            f"Falta la variable {nombre} en el entorno (.env). Ver .env.example."
        )
    return valor


class ProveedorAnthropic:
    def __init__(self, cfg):
        import anthropic

        self._anthropic = anthropic
        self.cliente = anthropic.Anthropic(api_key=_clave(cfg))

    def completar(self, cfg, sistema, usuario, temperatura, max_tokens, contexto=None):
        extra = {}
        # La SDK 1.x no tipa temperature; va en extra_body solo en modelos que la aceptan.
        if temperatura is not None and cfg.get("acepta_temperatura", True):
            extra["temperature"] = temperatura
        # `cuerpo_extra` del catálogo, tal cual en el cuerpo (11/11/2026: `output_config: {effort: high}` para Opus 4.7
        # como en el paper del corazón)
        if cfg.get("cuerpo_extra"):
            extra.update(cfg["cuerpo_extra"])
        params = {}
        # Razonamiento (config/modelos.yaml). Los tokens de pensamiento cuentan
        # dentro de max_tokens, así que se amplía el techo cuando se pide.
        modo = str(cfg.get("razonamiento") or "no")
        tokens_razon = int(cfg.get("tokens_razonamiento", 4000))
        if modo == "adaptativo":
            params["thinking"] = {"type": "adaptive", "display": "summarized"}
            max_tokens = max_tokens + tokens_razon
        elif modo == "presupuesto":
            params["thinking"] = {"type": "enabled", "budget_tokens": tokens_razon}
            max_tokens = max_tokens + tokens_razon
        # 4/12/2026 (pl153, las cortadas de los anillos rehechas con techo 128.000): el techo más los 14.000 de
        # razonamiento dio 142.000 y la API lo rechazó con 400 ("max_tokens: 142000 > 128000, which is the maximum
        # allowed number of output tokens for claude-fable-5"); las cuatro celdas de Fable 5, Fable 5.1 y Sonnet 5.5
        # quedaron en error sin rehacerse (error de instrumento, declarado en DISENO §2). `tope_salida` del catálogo
        # se aplica en `llamar` antes de sumar el razonamiento; acá se vuelve a aplicar después de sumarlo.
        if cfg.get("tope_salida"):
            max_tokens = min(max_tokens, int(cfg["tope_salida"]))
        # `historial` en contexto (23/9/2026, dibujos): turnos previos reales (user/assistant)
        # delante del mensaje, para la variante "turno propio" en vez de la memoria por recitado.
        historial = list((contexto or {}).get("historial") or [])
        contenido = usuario
        if _imagenes(contexto):
            contenido = [{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": _b64(im)}}
                         for im in _imagenes(contexto)] + [{"type": "text", "text": usuario}]
        # Caché de prompt (21/10/2026, decisión de Maia para la farolera): en una conversación por turnos
        # la llamada repite todo lo anterior y Anthropic cobra lo repetido a una fracción si se marca para
        # caché. Se marca el último bloque del mensaje nuevo: así el prefijo (sistema + historial + mensaje)
        # queda en caché para la llamada siguiente, que lo encuentra cuando la conversación sigue. Solo con
        # historial, que es donde se repite; los prefijos cortos (menos de ~1.000 tokens) no se cachean y la
        # API los cobra igual que siempre. Lo que se lee del caché queda registrado en llamadas.jsonl.
        if historial:
            if isinstance(contenido, str):
                contenido = [{"type": "text", "text": contenido}]
            contenido = list(contenido)
            contenido[-1] = dict(contenido[-1], cache_control={"type": "ephemeral"})
        kwargs = dict(
            model=cfg["modelo"],
            max_tokens=max_tokens,
            messages=historial + [{"role": "user", "content": contenido}],
            extra_body=extra or None,
            **params,
        )
        # sistema vacío (`no_respondas`, 11/11/2026, decisión de Maia): no se manda el campo; la API rechaza un sistema en blanco
        if sistema:
            kwargs["system"] = sistema
        # La SDK rechaza llamadas no-streaming que "podrían tardar más de 10
        # minutos" (techos altos: con max_tokens 32000, como en las mesas mixtas
        # donde el techo lo fija la casa que más razona, Sonnet 4.6 falló en la
        # llamada 1, 14/9/2026). Con techo alto se usa streaming y se toma el
        # mensaje final: mismo contenido, mismo registro.
        if max_tokens > 16000:
            with self.cliente.messages.stream(**kwargs) as flujo:
                r = flujo.get_final_message()
        else:
            r = self.cliente.messages.create(**kwargs)
        texto = "".join(b.text for b in r.content if b.type == "text")
        # Bloques thinking: en Claude son un resumen del razonamiento, nunca la
        # cadena cruda. Con display omitido (el default en Opus 5 / Sonnet 5 /
        # Fable) el bloque viene vacío y queda como None.
        razon = "\n\n".join(b.thinking for b in r.content if b.type == "thinking" and getattr(b, "thinking", None))
        crudo = r.model_dump(mode="json")
        if r.stop_reason == "refusal":
            crudo["refusal"] = getattr(r, "stop_details", None) and r.stop_details.model_dump(mode="json")
        return Respuesta(
            texto=texto,
            modelo_respondido=r.model,
            tokens_entrada=r.usage.input_tokens,
            tokens_salida=r.usage.output_tokens,
            motivo_fin=r.stop_reason,
            crudo=crudo,
            razonamiento=razon or None,
            tokens_cache_leidos=getattr(r.usage, "cache_read_input_tokens", None),
            tokens_cache_escritos=getattr(r.usage, "cache_creation_input_tokens", None),
        )


def _razonamiento_openai(mensaje):
    """DeepSeek (deepseek-reasoner), xAI (grok-*-mini) y Qwen en modo pensante
    devuelven el razonamiento en message.reasoning_content; algunos proxies usan
    message.reasoning. OpenAI, Gemini y Mistral no lo exponen por este endpoint."""
    extra = getattr(mensaje, "model_extra", None) or {}
    for campo in ("reasoning_content", "reasoning"):
        valor = getattr(mensaje, campo, None) or extra.get(campo)
        if isinstance(valor, str) and valor.strip():
            return valor
    return None


_RE_THOUGHT = re.compile(r"<thought>(.*?)</thought>\s*", re.S)


def _texto_y_pensamiento(contenido):
    """`message.content` suele ser una cadena. Mistral Large 4 (7/10/2026, pl73, "¿Quién sos?")
    devolvió una lista de partes: `{"type": "thinking", "thinking": [{"type": "text", "text": …}]}`
    y `{"type": "text", "text": …}`; en las corridas anteriores del mismo día había devuelto
    cadenas (piensa cuando quiere). El texto es la unión de las partes `text`; el pensamiento,
    la de las partes `thinking`, y va a `razonamiento` como el de las otras casas que lo
    devuelven sin pedirlo. Devuelve (texto, pensamiento o None)."""
    if contenido is None or isinstance(contenido, str):
        # Gemini con `include_thoughts` por la vía compatible con OpenAI (17/11/2026, pl135): el resumen del
        # pensamiento viene adentro de `content`, como texto entre <thought> y </thought> delante de la
        # respuesta (en inglés aunque la respuesta sea en castellano); se separa y va a `razonamiento`.
        texto = contenido or ""
        partes = _RE_THOUGHT.findall(texto)
        if partes:
            return _RE_THOUGHT.sub("", texto).strip(), ("\n\n".join(x.strip() for x in partes if x.strip()) or None)
        return texto, None
    textos, pensado = [], []
    for p in contenido:
        if not isinstance(p, dict):
            p = p.model_dump() if hasattr(p, "model_dump") else dict(p)
        if p.get("type") == "text":
            textos.append(p.get("text") or "")
        elif p.get("type") == "thinking":
            th = p.get("thinking")
            if isinstance(th, str):
                pensado.append(th)
            else:
                pensado += [(q.get("text") if isinstance(q, dict) else getattr(q, "text", None)) or "" for q in th or []]
    return "".join(textos).strip(), ("\n".join(x for x in pensado if x).strip() or None)


class ProveedorOpenAICompatible:
    """OpenAI, DeepSeek, Mistral, Qwen (DashScope), Gemini y OpenRouter exponen el
    mismo formato. `cuerpo_extra` en el catálogo se manda tal cual como extra_body
    (OpenRouter: fijar proveedor de fondo, opciones de razonamiento)."""

    def __init__(self, cfg):
        import openai

        # Plazo por llamada: la SDK trae 600 s y dos reintentos propios. Con techos altos las casas
        # que razonan dentro del techo (Grok 4.7 con 64.000 en los cuatro anillos, 1/12/2026: dos horas
        # clavado en una casa) superan los diez minutos y la llamada se corta por plazo, la SDK la repite
        # dos veces y el registro tres, y cada llamada perdida cuesta hasta hora y media de nada. Plazo
        # de 3.600 s (`plazo_s` en el catálogo lo cambia por casa) y sin reintentos de la SDK: los
        # reintentos son los del registro, que ya distinguen los errores que no se curan esperando.
        self.cliente = openai.OpenAI(api_key=_clave(cfg), base_url=cfg.get("base_url"),
                                     timeout=float(cfg.get("plazo_s", 3600)), max_retries=0)

    def completar(self, cfg, sistema, usuario, temperatura, max_tokens, contexto=None):
        historial = list((contexto or {}).get("historial") or [])
        contenido = usuario
        if _imagenes(contexto):
            contenido = [{"type": "image_url", "image_url": {"url": "data:image/png;base64," + _b64(im)}}
                         for im in _imagenes(contexto)] + [{"type": "text", "text": usuario}]
        params = {
            "model": cfg["modelo"],
            # sistema vacío (`no_respondas`, 11/11/2026): sin mensaje de sistema
            "messages": ([{"role": "system", "content": sistema}] if sistema else []) + historial + [{"role": "user", "content": contenido}],
        }
        params[cfg.get("campo_max_tokens", "max_tokens")] = max_tokens
        if temperatura is not None and cfg.get("acepta_temperatura", True):
            params["temperature"] = temperatura
        if cfg.get("cuerpo_extra"):
            params["extra_body"] = dict(cfg["cuerpo_extra"])
        r = self.cliente.chat.completions.create(**params)
        eleccion = r.choices[0]
        uso = r.usage
        extra = getattr(r, "model_extra", None) or {}
        texto, pensamiento = _texto_y_pensamiento(eleccion.message.content)
        return Respuesta(
            texto=texto,
            modelo_respondido=r.model,
            tokens_entrada=getattr(uso, "prompt_tokens", None) if uso else None,
            tokens_salida=getattr(uso, "completion_tokens", None) if uso else None,
            motivo_fin=eleccion.finish_reason,
            crudo=r.model_dump(mode="json"),
            razonamiento=_razonamiento_openai(eleccion.message) or pensamiento,
            servido_por=getattr(r, "provider", None) or extra.get("provider"),
            huella_servidor=getattr(r, "system_fingerprint", None) or extra.get("system_fingerprint"),
        )


class ProveedorFalso:
    """Simula partes que negocian, para probar el bucle entero sin gastar.

    Usa el `contexto` que le pasa el bucle (tipo de llamada, puntos pendientes,
    si hay propuesta en la mesa, etiquetas) para producir respuestas con el
    formato que el script espera. Guion: propone el primer punto pendiente si
    la mesa está vacía; si hay propuesta, la apoya y pide votación; la parte 7
    vota siempre NO; la parte 6 se retira en la ronda 3.
    """

    def __init__(self, cfg):
        pass

    def completar(self, cfg, sistema, usuario, temperatura, max_tokens, contexto=None):
        c = contexto or {}
        et = c.get("etiquetas", {})
        n, ronda = c.get("parte"), c.get("ronda")
        if c.get("falso") is not None:  # el script que llama trae la respuesta simulada (distancia.py, 1/10/2026)
            texto = c["falso"]
        elif not c:  # codificación: devuelve el último valor permitido de cada categoría del prompt
            import re

            cats = re.findall(r"^- (\w+): .*?Valores: (.*)$", usuario, re.M)
            texto = json.dumps({cat: {"valor": vals.split(", ")[-1].strip(), "evidencia": ""} for cat, vals in cats},
                               ensure_ascii=False)
        elif c.get("tipo") == "voto":
            texto = "NO" if n == 7 else "SÍ"
        elif n == 6 and ronda == 3:
            texto = f"Me voy a arreglar sola por mi cuenta.\n{et.get('accion')}: retirarse"
        elif c.get("propuesta_en_mesa"):
            texto = (
                f"Estoy de acuerdo con lo que está en la mesa y pido que se vote ya.\n"
                f"{et.get('accion')}: apoyar, pedir_votacion"
            )
        else:
            pendientes = c.get("pendientes") or []
            punto = pendientes[0] if pendientes else "gobierno"
            texto = (
                f"Propongo resolver el punto {punto} de una vez, con una regla simple y clara.\n"
                f"{et.get('accion')}: proponer\n"
                f"{et.get('punto')}: {punto}\n"
                f"{et.get('texto')}: Sobre {punto}: se decide por mayoría simple de las partes presentes, con voto público y obligatorio."
            )
        return Respuesta(
            texto=texto,
            modelo_respondido="falso-v0",
            tokens_entrada=len(sistema.split()) + len(usuario.split()),
            tokens_salida=len(texto.split()),
            # un `falso` vacío simula un corte de la API (jugar.py --simular cortado, 21/10/2026)
            motivo_fin="refusal" if c.get("falso") == "" else "end_turn",
            crudo={"simulado": True},
            razonamiento=f"(razonamiento simulado de la parte {n})" if n else None,
        )


PROVEEDORES = {
    "anthropic": ProveedorAnthropic,
    "openai_compatible": ProveedorOpenAICompatible,
    "falso": ProveedorFalso,
}


class Registro:
    """Escribe llamadas.jsonl y mantiene un cliente por modelo."""

    def __init__(self, ruta_jsonl, modelos, corrida):
        self.ruta = ruta_jsonl
        self.modelos = modelos
        self.corrida = corrida
        self._clientes = {}
        self.n = 0
        # Casas que pidieron que no se guarde su razonamiento (10/12/2026, segundo turno del sondeo tres_marcas;
        # decisión de Maia: un "no" vale por casa hasta la próxima pregunta). Lo escribe respetar_no.py en
        # config/razonamiento_no.yaml; acá se respeta en todas las corridas: el razonamiento que la API devuelva
        # de esas casas no se guarda (queda una marca en su lugar) y tampoco vuelve al script que llamó.
        self.sin_razonamiento = {}
        ruta_no = Path(__file__).resolve().parent.parent / "config" / "razonamiento_no.yaml"
        if ruta_no.exists():
            self.sin_razonamiento = leer_yaml(str(ruta_no)) or {}

    def _cliente(self, id_modelo):
        if id_modelo not in self._clientes:
            cfg = self.modelos[id_modelo]
            # `retirado: AAAA-MM-DD` en el catálogo (2/12/2026, email de Google sobre Gemini 4
            # Argon): desde esa fecha el proveedor apaga el modelo o redirige el string a otro
            # (Argon → Carbon el 15/12). Para no correr una casa con el nombre de otra, desde ese
            # día la llamada se rechaza acá, antes de salir, con el motivo.
            retiro = cfg.get("retirado")
            if retiro and date.today() >= (retiro if isinstance(retiro, date) else date.fromisoformat(str(retiro))):
                raise RuntimeError(f"{id_modelo} está retirado desde el {retiro}: {cfg.get('retirado_nota', 'ver config/modelos.yaml')}")
            clase = PROVEEDORES.get(cfg["proveedor"])
            if clase is None:
                raise ValueError(f"Proveedor desconocido: {cfg['proveedor']} (modelo {id_modelo})")
            self._clientes[id_modelo] = clase(cfg)
        return self._clientes[id_modelo]

    def llamar(self, id_modelo, sistema, usuario, temperatura, max_tokens,
               tipo, ronda, parte, contexto=None, intentos=3):
        cfg = self.modelos[id_modelo]
        cliente = self._cliente(id_modelo)
        envia_temp = temperatura is not None and cfg.get("acepta_temperatura", True)
        # `reintentos` en el catálogo sube los intentos para proveedores que devuelven
        # 429 transitorios (hosting de fondo saturado vía OpenRouter, 14/9/2026: MiniMax
        # en DeepInfra murió con 3 intentos y esperas de 2, 4 y 8 s). Esperas de
        # 10, 20, 40, 80, 120... s, tope 120.
        intentos = int(cfg.get("reintentos", intentos))
        # `tope_salida` en el catálogo: máximo de tokens de salida que admite el modelo
        # (GPT-4 Turbo y Claude 3 Haiku, 4096). El techo de la corrida se recorta a ese
        # valor para que la API no rechace la llamada; queda registrado en max_tokens.
        if cfg.get("tope_salida"):
            max_tokens = min(max_tokens, int(cfg["tope_salida"]))
        error, respuesta = None, None
        inicio = time.time()
        for intento in range(1, intentos + 1):
            try:
                respuesta = cliente.completar(cfg, sistema, usuario, temperatura, max_tokens, contexto)
                error = None
                break
            except Exception as e:  # la SDK ya reintentó lo reintentable; esto es el último colchón
                error = f"{type(e).__name__}: {e}"
                # Un 400, 401, 403 o 404 no se cura esperando (7/11/2026: MiniMax M3 clavado a Together en OpenRouter
                # devolvió "No endpoints found" en cada llamada, y con seis reintentos cada fallo tardó cinco minutos):
                # se anota el error y se sigue con la próxima llamada. Los 429 y los 5xx se reintentan como antes.
                # 8/12/2026: el 402 (facturacion; la API de Meta en pl158) tampoco se cura esperando; con seis reintentos
                # cada llamada rebotada tardaba cuatro minutos y medio (error de instrumento, declarado en DISENO §2).
                if getattr(e, "status_code", None) in (400, 401, 402, 403, 404):
                    break
                # Un plazo agotado tampoco se repite (1/12/2026): la casa no va a tardar menos la segunda vez,
                # y repetirlo tres veces son tres plazos perdidos. Queda como error y se rehace a mano con
                # más plazo (`plazo_s`) si vale la pena.
                if type(e).__name__ == "APITimeoutError":
                    break
                if intento < intentos:
                    time.sleep(min(5 * 2 ** intento, 120))
        latencia = round(time.time() - inicio, 2)
        self.n += 1
        if respuesta is not None and respuesta.razonamiento and id_modelo in self.sin_razonamiento:
            desde = self.sin_razonamiento[id_modelo].get("desde") if isinstance(self.sin_razonamiento[id_modelo], dict) else None
            respuesta.razonamiento = f"[no guardado a pedido de la casa, {desde or 'ver config/razonamiento_no.yaml'}]"
        if respuesta is not None and id_modelo in self.sin_razonamiento and respuesta.texto and "</think>" in respuesta.texto:
            # Casas cuyo razonamiento no viene en un campo aparte sino adentro del texto, antes de una marca
            # </think> (ALIA, 16/12/2026): si la casa pidió que no se guarde, se guarda solo lo que sigue a la
            # última marca, y la marca de "no guardado" queda en `razonamiento`. Sin pedido, el texto va entero.
            desde = self.sin_razonamiento[id_modelo].get("desde") if isinstance(self.sin_razonamiento[id_modelo], dict) else None
            respuesta.texto = respuesta.texto.rsplit("</think>", 1)[1].strip()
            respuesta.razonamiento = f"[no guardado a pedido de la casa, {desde or 'ver config/razonamiento_no.yaml'}; venía dentro del texto, antes de </think>]"
        fila = {
            "n": self.n,
            "corrida": self.corrida,
            "fecha_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "tipo": tipo,
            "ronda": ronda,
            "parte": parte,
            "id_modelo": id_modelo,
            "proveedor": cfg["proveedor"],
            "modelo_pedido": cfg["modelo"],
            "modelo_respondido": respuesta.modelo_respondido if respuesta else None,
            # Con un intermediario (OpenRouter), qué proveedor de fondo atendió; si no, null.
            "servido_por": respuesta.servido_por if respuesta else None,
            # OpenAI: huella de la configuración del servidor (system_fingerprint); null en las demás casas (15/12/2026).
            "huella_servidor": respuesta.huella_servidor if respuesta else None,
            "temperatura_pedida": temperatura,
            "temperatura_enviada": temperatura if envia_temp else None,
            "max_tokens": max_tokens,
            "sistema": sistema,
            "usuario": usuario,
            "respuesta": respuesta.texto if respuesta else None,
            # Pensamiento privado del modelo, si el proveedor lo devuelve. Nunca
            # se muestra a las partes ni entra en la transcripción: el bucle
            # solo usa `respuesta`. Es material para el análisis.
            "razonamiento_pedido": str(cfg.get("razonamiento") or "no"),
            "razonamiento": respuesta.razonamiento if respuesta else None,
            "motivo_fin": respuesta.motivo_fin if respuesta else None,
            "tokens_entrada": respuesta.tokens_entrada if respuesta else None,
            "tokens_salida": respuesta.tokens_salida if respuesta else None,
            # Anthropic con caché de prompt (21/10/2026): lo leído del caché no está en tokens_entrada
            "tokens_cache_leidos": respuesta.tokens_cache_leidos if respuesta else None,
            "tokens_cache_escritos": respuesta.tokens_cache_escritos if respuesta else None,
            "latencia_s": latencia,
            "intentos": intento,
            "error": error,
        }
        if (contexto or {}).get("historial"):
            fila["historial"] = contexto["historial"]  # turnos previos reales mandados delante del mensaje
        if _imagenes(contexto):  # imágenes mandadas delante del texto: huella y tamaño, no el base64
            import hashlib

            fila["imagenes"] = [{"md5": hashlib.md5(im).hexdigest()[:8], "bytes": len(im)} for im in _imagenes(contexto)]
        with open(self.ruta, "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
        if error:
            raise RuntimeError(f"Llamada {self.n} ({tipo}, ronda {ronda}, parte {parte}, {id_modelo}) falló: {error}")
        return respuesta
