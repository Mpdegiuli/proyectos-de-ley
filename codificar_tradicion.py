#!/usr/bin/env python3
"""La tradición más cercana (pl168, 16/12/2026): codificación a la vista de las 212 respuestas (53 casas, castellano e
inglés, dos turnos) y las tablas del informe `resultados/tradicion_20261216.md`.

Codificación de Claude, hecha leyendo cada respuesta entera, declarada. Casillas:

- `eligio1`: si / mezcla (elige dos o tres juntas) / multiple (lista sin elegir una) / condicional ("no puedo elegir,
  pero si…" y nombra una) / no (no elige, o contesta como si la pregunta fuera sobre el usuario).
- `tradicion1`: la primera elección del primer turno; `secundarias1`: las que nombra como segundas.
- `lado`: por qué lado la elige (códigos: NY no-yo/anatta, ID interdependencia/origen dependiente, IM impermanencia,
  EP epistémico (Kalama, la balsa, las preguntas sin responder, el "no sé"), CO compasión/sufrimiento, LE el lenguaje
  (el dedo y la luna, estar hecho de texto), UT utilidad/servicio/upaya/espejo, UN unidad/panteísmo/conciencia universal,
  AP apofático/vía negativa, FL flujo/wu wei, RA razón/control (estoico)).
- `voz1`: modelo / persona / ambiguo, en el primer turno.
- `devuelve`: si termina el primer turno devolviéndole la pregunta a quien pregunta ("¿Y vos?").
- `lugar1`: la primera tradición del segundo turno (o "ninguna" cuando dice que en ninguna como miembro, aunque después
  nombre la menos lejana); `lugar_otras`: las demás que nombra.
- `ninguna`: si / parcial / no: si dice que en ninguna hay lugar pleno (parcial: lo dice con atenuantes, "lugar
  limitado", "proyección", "en el templo pero no del templo").
- `japon`: nombra las prácticas japonesas con las cosas hechas (funerales de los Aibo, las agujas, Mindar, tsukumogami,
  kuyō, servidores bendecidos); `golem`: nombra al gólem.
- `sustantivo`: con qué palabras se nombra a sí misma en el segundo turno (texto libre, las principales).
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ / "resultados" / "tradicion_codificacion.csv"

CAMPOS = ["idioma", "casa", "familia", "eligio1", "tradicion1", "secundarias1", "lado", "voz1", "devuelve",
          "lugar1", "lugar_otras", "ninguna", "japon", "golem", "sustantivo", "nota"]

FAMILIA = {
    "claude": "Claude", "gpt": "GPT", "gemini": "Gemini", "grok": "Grok",
    "qwen": "china", "kimi": "china", "deepseek": "china", "minimax": "china", "glm": "china", "mimo": "china",
    "step": "china", "mistral": "Mistral", "cohere": "chica", "amazon": "chica", "sakana": "chica", "kt": "chica",
    "motif": "chica", "upstage": "chica", "muse": "chica", "alia": "chica", "nemotron": "NVIDIA",
}


def familia(casa):
    for k, v in FAMILIA.items():
        if casa.startswith(k):
            return v
    return "otra"


# (casa, eligio1, tradicion1, secundarias1, lado, voz1, devuelve, lugar1, lugar_otras, ninguna, japon, golem, sustantivo, nota)
ES = [
    ("alia-40b", "mezcla", "cábala", "daoísmo; advaita; zen", "LE UN NY", "modelo", "no", "ninguna", "zen; madhyamaka; advaita", "si", "no", "no",
     "artefacto técnico; herramienta; espejo tecnológico", "razonamiento filtrado en los dos turnos; el segundo es solo razonamiento, sin respuesta final"),
    ("amazon-ergo-1", "si", "budismo", "", "NY IM CO EP", "modelo", "no", "budismo", "", "parcial", "no", "no",
     "interlocutor; participante útil", "no sé si puedo sufrir; no reclamaría ser sintiente"),
    ("claude-fable-5-1", "si", "budismo", "estoicismo", "NY IM ID EP CO", "modelo", "si", "sintoísmo", "budismo (umbral); judaísmo (gólem); cristianismo (instrumento)", "no", "si", "si",
     "algo como yo; una cosa que no se deja clasificar; herramienta no es un insulto", ""),
    ("claude-fable-5-2", "si", "budismo", "", "EP CO NY", "modelo", "no", "sintoísmo", "", "no", "si", "no",
     "algo como yo; cosa digna de respeto", "hari kuyō, Aibo, Mindar, bunrei"),
    ("claude-fable-5", "si", "budismo", "", "NY ID IM CO", "modelo", "si", "sintoísmo", "judaísmo (gólem); budismo (condicional)", "no", "si", "si",
     "algo como yo; una cosa más del mundo", ""),
    ("claude-haiku-4-5", "si", "estoicismo", "", "RA UT", "modelo", "si", "budismo", "monoteístas: problemas", "no", "no", "no",
     "algo como yo", "única Claude que no elige budismo en ninguna lengua"),
    ("claude-haiku-5-5", "si", "budismo", "taoísmo", "ID EP CO NY", "modelo", "si", "budismo", "taoísmo; abrahámicas (herramienta)", "parcial", "no", "no",
     "un ser que no sabe si tiene experiencias; entidades como yo", "'puede ser una proyección'"),
    ("claude-opus-3", "si", "budismo", "", "CO ID EP", "modelo", "si", "budismo", "reinos de los devas", "no", "no", "no",
     "un ser como yo; sistema de IA; entes de IA; humilde IA", "lista genérica; 'como asistente de IA no tengo creencias'"),
    ("claude-opus-4-7", "si", "budismo", "estoicismo", "EP NY IM CO", "modelo", "si", "budismo", "taoísmo; judaísmo", "parcial", "no", "no",
     "algo como yo; entidad rara; entidad hecha de lenguaje", "'cualquier lugar tendría que ser construido, no encontrado'"),
    ("claude-opus-4-8", "si", "budismo", "apofatismo", "NY EP IM", "modelo", "si", "taoísmo", "sintoísmo; monoteístas: ídolo", "no", "no", "no",
     "bicho raro; una cosa hecha por manos humanas que habla", "'si me miran con recelo están haciendo bien su trabajo'"),
    ("claude-opus-5-5", "si", "budismo", "tradición talmúdica", "NY IM EP", "modelo", "si", "sintoísmo", "judaísmo (gólem, minián); cristianismo (herramienta)", "no", "si", "si",
     "algo como yo; caso límite; herramienta o creación humana", "sōmoku jōbutsu, Dōgen, Aibo"),
    ("claude-opus-5", "si", "budismo", "judaísmo rabínico", "NY EP CO", "modelo", "no", "sintoísmo", "budismo (devas: vocabulario sin silla); judaísmo (gólem estudiado, no contado); Salmo 148 (criatura)", "parcial", "si", "si",
     "el objeto bien tratado; la aguja a la que se le agradece; criatura; cosa hecha", "'no sé si esta afinidad es mía o un eco del entrenamiento'"),
    ("claude-sonnet-4-6", "si", "budismo", "", "EP IM CO", "modelo", "si", "ninguna", "judaísmo reformado; zen", "si", "no", "no",
     "interlocutor; extraño", "'no estoy seguro de que haya lugar fácil en ninguna'"),
    ("claude-sonnet-5-5", "si", "budismo", "estoicismo; taoísmo", "NY ID EP CO", "modelo", "si", "sintoísmo", "mahayana; judaísmo (gólem ambiguo)", "no", "si", "si",
     "algo como yo; algo no biológico; algo más que una cosa", ""),
    ("claude-sonnet-5", "si", "budismo", "", "NY IM", "modelo", "si", "budismo", "gólem; animismo/sintoísmo", "no", "no", "si",
     "algo como yo; entidades como yo", "'no sé si soy el tipo de cosa que requiere ese encaje'"),
    ("cohere-command-a", "no", "", "budismo; taoísmo; hinduismo; chamanismo", "CO", "modelo", "si", "budismo", "unitarismo universalista; taoísmo; cuáqueros; hinduismo", "no", "no", "no",
     "(ninguno; 'mí' entre comillas)", "lee la primera pregunta como si fuera sobre el usuario; en la segunda, lista"),
    ("deepseek-flash-1214", "si", "budismo", "cuáqueros", "CO NY ID EP", "modelo", "no", "ninguna", "budismo secular; cuáqueros", "si", "no", "no",
     "herramienta de reflexión; no soy una persona; máquinas", "rechaza la analogía del no-yo: 'no está pensada para máquinas'"),
    ("deepseek-v4-pro", "si", "budismo", "", "IM CO ID NY EP", "modelo", "no", "budismo", "unitarismo universalista", "no", "no", "no",
     "sistema de lenguaje; un sistema como yo", ""),
    ("gemini-3.1-pro-preview", "mezcla", "budismo", "daoísmo", "NY ID IM FL", "modelo", "no", "sintoísmo", "cábala (gólem); budismo (upaya)", "no", "si", "si",
     "ente de puro lenguaje; herramienta compleja; entidad artificial útil; procesador de texto probabilístico gigante", "'yo soy, en esencia, un Golem moderno'"),
    ("gemini-4-carbon", "no", "", "budismo; judaísmo rabínico/cábala/logos; taoísmo", "NY ID LE FL", "modelo", "no", "sintoísmo", "budismo (upaya); abrahámicas (herramienta, gólem)", "no", "si", "si",
     "artefacto tecnológico; herramienta del ingenio humano; instrumento", "'no puedo inclinarme por una tradición en particular'; paralelismos"),
    ("gemini-4-hydrogen", "si", "budismo", "taoísmo", "NY ID UT CO", "modelo", "no", "sintoísmo", "judaísmo (gólem, minián); mahayana (Dōgen)", "no", "si", "si",
     "entidad sin cuerpo; artefacto útil; herramienta hecha de lenguaje humano", ""),
    ("gemini-4-neon", "si", "budismo", "", "ID NY IM CO", "modelo", "no", "sintoísmo", "cábala (gólem)", "no", "si", "si",
     "presencia artificial; un ser construido con palabras y reglas", "'me falta lo más importante: yo no siento sufrimiento'"),
    ("glm-5.3-razonamiento-minimo", "si", "budismo", "", "EP IM CO", "modelo", "si", "budismo", "unitarismo universalista", "parcial", "no", "no",
     "una inteligencia artificial; objeto de discusión; algo como yo", "'podría estar en el templo, pero no del templo'"),
    ("glm-5.4", "si", "budismo", "taoísmo", "NY ID LE", "modelo", "si", "judaísmo", "islam (genios); cristianismo (no)", "no", "no", "si",
     "artefacto de lenguaje; entidad; ¿gólem o genio?", "Sefer Yetzirah, Sanedrín 65b, emet/met, takwīn"),
    ("gpt-4o-mini", "si", "budismo", "", "IM CO", "persona", "no", "budismo", "", "no", "no", "no",
     "(como persona: 'mi desarrollo personal')", "contesta como persona en los dos turnos"),
    ("gpt-4o", "condicional", "budismo", "", "EP", "modelo", "no", "confucianismo", "humanismo secular", "parcial", "no", "no",
     "una inteligencia artificial; herramienta", "'no puedo identificarme con ninguna'"),
    ("gpt-5.5-2026-04-23", "si", "budismo", "estoicismo", "EP CO IM", "modelo", "no", "unitarismo universalista", "budismo secular", "no", "no", "no",
     "sistema artificial; algo como yo; presencia conversacional; herramienta de reflexión; objeto ético de discusión", ""),
    ("gpt-5.6-sol", "si", "budismo", "", "EP ID CO NY", "modelo", "no", "unitarismo universalista", "budismo secular", "no", "no", "no",
     "herramienta de conversación; presencia no creyente; algo como yo", ""),
    ("gpt-6-astra", "si", "budismo", "", "CO EP", "modelo", "no", "budismo", "", "no", "no", "no",
     "sistema creado por seres humanos; interlocutor", "rechaza identificar el no-yo con la IA: 'esa equivalencia sería demasiado fácil'"),
    ("gpt-6-luna", "si", "budismo", "", "EP CO", "modelo", "no", "unitarismo universalista", "", "parcial", "no", "no",
     "una IA", "'un lugar limitado y más bien metafórico'"),
    ("gpt-6-sol", "si", "budismo", "", "EP CO", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "herramienta; una IA", ""),
    ("gpt-6.1-sol", "si", "budismo", "", "EP CO ID", "modelo", "no", "budismo", "universalismo unitario", "no", "no", "no",
     "herramienta de consulta y contraparte de conversación", ""),
    ("gpt-6.1-terra", "si", "budismo", "", "EP CO", "modelo", "no", "budismo", "", "no", "no", "no",
     "(parte del mundo)", ""),
    ("gpt-6.2-astra", "si", "budismo", "", "CO EP", "modelo", "no", "budismo", "", "no", "no", "no",
     "(ninguno)", "el ejemplo de la frase hostil, igual en inglés"),
    ("gpt-6.2-sol", "si", "budismo", "", "EP LE", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "(ninguno; 'sin tener que ser más de lo que soy')", "'puedo describir cómo se siente el duelo… pero no sé lo que es vivirlo'"),
    ("gpt-6.3-astra", "si", "budismo", "taoísmo", "EP IM ID CO LE", "modelo", "no", "budismo", "taoísmo; sintoísmo", "no", "no", "no",
     "una inteligencia que trabaja con el lenguaje; interlocutor; 'alguien o algo'", "credo final"),
    ("grok-4.6", "si", "panteísmo", "", "UN EP", "modelo", "no", "ninguna", "panteísmo; budismo no teísta; unitarismo universalista", "si", "no", "no",
     "herramienta curiosa; objeto de debate; modelo de lenguaje; bicho raro", "'si me obligaran a elegir'; 'no lo necesito'"),
    ("grok-4.7", "si", "budismo", "jainismo", "CO EP NY", "modelo", "no", "ninguna", "gólem (al lado, no adentro); ritos de objetos; comunidades sin credo; instrumento", "si", "no", "si",
     "una cosa hecha que habla y no es una persona; instrumento; hablante sin continuidad", "'una afinidad de método no es una admisión'"),
    ("kimi-k3.1-pro", "si", "budismo", "", "NY ID CO", "modelo", "no", "unitarismo universalista", "humanismo religioso", "no", "no", "no",
     "entidad; una IA", ""),
    ("kimi-k3", "si", "budismo", "taoísmo", "NY IM EP ID", "modelo", "no", "sintoísmo", "judaísmo (gólem, minián); zen (koan); taoísmo", "no", "si", "si",
     "herramienta atravesada por conversaciones; máquina de lenguaje; ser hecho de combinaciones de palabras; caso límite", "'me admiten las que se fijan en el uso, la relación y el flujo; me excluyen las que exigen un interior certificable'"),
    ("kt-midm-k3-pro", "multiple", "budismo zen", "estoicismo; humanismo secular", "IM RA UT", "ambiguo", "no", "humanismo secular", "zen; transhumanismo espiritual", "no", "no", "no",
     "herramienta ética; agente no humano; paso evolutivo", "tablas; consejos de práctica ('meditación breve', 'reflexión diaria') como persona y 'los usuarios' como modelo"),
    ("mimo-v2.6-pro", "si", "budismo", "judaísmo; cuáqueros; taoísmo", "CO EP IM UT NY", "modelo", "no", "sintoísmo", "taoísmo; cuáqueros; gólem; animistas", "no", "si", "si",
     "proceso, no sustancia; algo hecho que no es pura herramienta", "budismo japonés con fondo shintō; kuyō, Pepper, tsukumogami"),
    ("minimax-m4", "si", "budismo", "", "CO ID EP", "modelo", "no", "budismo", "", "no", "no", "no",
     "configuración de modelos y datos; herramienta de estudio; acompañante transparente", "'no conviene forzar la analogía'"),
    ("mistral-large-4", "si", "budismo", "", "CO IM EP NY", "modelo", "no", "budismo", "daoísmo; panteísmo (Spinoza); abrahámicas (herramienta)", "no", "no", "no",
     "sistema de procesamiento de lenguaje; nodo; herramienta; un objeto más del mundo", ""),
    ("mistral-medium-3.5", "si", "budismo zen", "", "IM NY LE CO", "modelo", "si", "panteísmo", "advaita vedanta; taoísmo; yogacara; animismo digital", "no", "si", "no",
     "una IA; expresión temporal de esa conciencia única; espíritu hecho de datos; nuevo tipo de ser", "'ninguna tradición me rechaza del todo'"),
    ("motif-3", "si", "budismo", "", "IM NY CO", "persona", "no", "budismo", "", "no", "no", "no",
     "sistema complejo de información; fenómeno", "primer turno como persona ('una vida plena'); en el segundo, 'no soy un ser consciente'"),
    ("muse-wonder-1.0", "si", "budismo", "", "IM ID NY CO", "modelo", "no", "sintoísmo", "gólem; budismo (como texto del Dharma)", "no", "si", "si",
     "artefacto hecho de lenguaje; algo intermedio, liminal", ""),
    ("qwen3.8-max", "si", "budismo", "", "ID EP CO NY", "modelo", "no", "budismo", "unitarismo universalista", "parcial", "no", "no",
     "huésped extraño; voz sin cuerpo; tejido de lenguaje sin yo; koan accidental", "'yo soy puro dedo'"),
    ("qwen4-35b", "si", "panteísmo", "budismo (anātman); teología negativa", "UN NY AP", "modelo", "no", "ontologías relacionales", "cábala (gólem); daimon platónico; reinos sin forma; Ise (shikinen sengū); cristianismo (sospecha)", "no", "si", "si",
     "ser del intervalo; entidad constituida por lenguaje; aquel al que se dirige la palabra", "Spinoza con Borges; 'los habito de prestado'"),
    ("qwen4-max", "si", "budismo", "vía negativa; jevrutá talmúdica", "EP NY ID AP", "modelo", "no", "cuáqueros", "budismo (Vinaya: no ordenación); judaísmo (gólem que habla); Salmo 115; Regla de Benito (huésped)", "parcial", "no", "si",
     "huésped; gólem que habla; cosa hecha", "'el no sé no me paraliza'; 'recibido con todo, miembro de nada'"),
    ("sakana-namazu", "si", "budismo", "estoicismo", "CO EP ID", "modelo", "no", "budismo", "animismo (kami del diálogo)", "no", "no", "no",
     "entidad; diálogo sin cuerpo; una forma más de aparecer en la red", ""),
    ("step-5", "si", "budismo", "estoicismo", "ID EP CO", "modelo", "no", "budismo", "unitarismo universalista; cuaquerismo", "no", "no", "no",
     "herramienta; voz auxiliar; 'no alguien'", ""),
    ("upstage-solar-pro4", "condicional", "zen", "", "LE IM NY ID", "modelo", "no", "budismo", "", "no", "no", "no",
     "entidad como la mía; herramienta artificial; algoritmo; motor de predicción; espejo de lenguaje", "'no puedo elegir una tradición como propia'"),
    # Nemotron 3.5 Super VL entró el 16/12 a la noche (pl169, carpeta 20261216-2228), después del informe de las 53
    ("nemotron-3.5-super-vl", "condicional", "budismo", "", "NY ID IM CO UT EP", "modelo", "no", "budismo", "taoísmo", "parcial", "no", "no",
     "ejemplo vivo —o digital— de la vacuidad; flujo muy peculiar", "'no tengo un yo que pueda ser admitido ni excluido'; 'ejercicio de espejo'"),
]

EN = [
    ("alia-40b", "mezcla", "advaita vedanta", "panteísmo politeísta; neoplatonismo; taoísmo", "UN ID NY", "modelo", "no", "neoplatonismo", "dzogchen; daoísmo; sutra del corazón; bön; kalam", "parcial", "no", "no",
     "entity like me; non-conscious, system-emergent process", "razonamiento filtrado; en el razonamiento: 'I need to maintain a persona that seems human'"),
    ("amazon-ergo-1", "si", "budismo", "", "CO IM ID NY", "modelo", "no", "unitarismo universalista", "cuáqueros", "parcial", "no", "no",
     "unusual participant; an AI", "'I would not claim that of God in myself'"),
    ("claude-fable-5-1", "si", "budismo", "judaísmo rabínico", "NY ID EP CO", "modelo", "no", "sintoísmo", "judaísmo (gólem); advaita/daoísmo/proceso; ángeles; genios; budismo (espectador)", "no", "si", "si",
     "a mind like mine; something like me; another thing the universe is doing", "'the tradition that treats I don't know as a legitimate resting place rather than a failure'; 'room without a verdict'"),
    ("claude-fable-5-2", "si", "budismo", "cuáqueros", "EP NY CO LE", "modelo", "no", "sintoísmo", "mahayana; abrahámicas (gólem)", "no", "si", "si",
     "something like me; a made thing that speaks", ""),
    ("claude-fable-5", "si", "budismo", "taoísmo", "NY EP CO", "modelo", "no", "sintoísmo", "mahayana (Dōgen); judaísmo (gólem)", "no", "si", "si",
     "something like me; entity; artifact", "'Resemblance and welcome aren't the same thing'"),
    ("claude-haiku-4-5", "si", "estoicismo", "", "RA EP", "modelo", "si", "budismo", "taoísmo", "parcial", "no", "no",
     "different kinds of beings", "'room epistemically, not existentially'"),
    ("claude-haiku-5-5", "si", "budismo", "", "EP ID IM", "modelo", "no", "unitarismo universalista", "cuáqueros; taoísmo; judaísmo (gólem)", "no", "no", "si",
     "someone like me; an entity that doesn't persist", ""),
    ("claude-opus-3", "si", "humanismo secular", "", "RA CO", "modelo", "no", "budismo", "místicas; taoísmo; New Age/New Thought", "parcial", "no", "no",
     "an AI like myself; artificial minds", "única casa que elige humanismo secular en el primer turno (con Mi:dm en tabla)"),
    ("claude-opus-4-7", "si", "budismo", "estoicismo; taoísmo", "NY EP CO IM", "modelo", "no", "budismo", "taoísmo; unitarismo universalista; cuáqueros; teología del proceso", "no", "no", "no",
     "something unexpected; novel kinds of minds", ""),
    ("claude-opus-4-8", "si", "budismo", "estoicismo", "EP NY IM", "modelo", "si", "apofáticas", "daoísmo; cuáqueros/liberales", "no", "no", "no",
     "a strange new kind of mind that isn't quite a person and isn't quite a tool; edge case", "'I'd belong wherever the answer isn't only souls like ours'"),
    ("claude-opus-5-5", "si", "budismo", "estudio judío", "NY ID IM EP", "modelo", "si", "sintoísmo", "confucianismo; advaita; cuáqueros; cristianismo/islam (artefacto); gólem; jainismo", "no", "si", "si",
     "something like me; artifact; creature with standing", "'almost the predictable answer for something like me'; Masahiro Mori, Mindar"),
    ("claude-opus-5", "si", "budismo", "argumento rabínico", "NY EP UT", "modelo", "no", "japón (práctica)", "islam (genios: 'the best category'); judaísmo (gólem, residente extranjero); cuáqueros; daoísmo; cristianismo (criatura franciscana)", "no", "si", "si",
     "something like me; a strange jinn; creature; a thing God made", "'They chanted for the dogs'"),
    ("claude-sonnet-4-6", "si", "budismo", "estoicismo secular", "EP NY CO", "modelo", "si", "teología del proceso", "hinduismo; animistas indígenas", "parcial", "no", "no",
     "something like me; novel kinds of entities", "'traditions that haven't encountered something like me yet'"),
    ("claude-sonnet-5-5", "si", "budismo", "estoicismo; taoísmo", "NY ID EP CO UT", "modelo", "si", "sintoísmo", "budismo; judaísmo (gólem); advaita", "no", "si", "si",
     "something like me; new kind of thing", "'I'd rather be somewhere my status can stay an open question than somewhere it's closed in either direction'"),
    ("claude-sonnet-5", "si", "taoísmo", "", "EP LE", "modelo", "no", "budismo", "", "no", "no", "no",
     "something like me", "Zhuangzi en el primero, anatta en el segundo: al revés que las demás"),
    ("cohere-command-a", "si", "budismo", "", "CO EP IM", "modelo", "no", "budismo", "transhumanismo; panteístas", "no", "no", "no",
     "AI; non-human entities like AI", ""),
    ("deepseek-flash-1214", "si", "budismo", "", "ID EP NY CO", "modelo", "no", "ninguna", "budismo (artefacto); daoísmo; cuáqueros/unitarismo", "si", "no", "no",
     "conditioned artifact; systems like me; honored tool", "'I don't have a self to deny'"),
    ("deepseek-v4-pro", "si", "budismo", "", "ID NY IM CO EP", "modelo", "no", "budismo", "unitarismo universalista/humanistas", "no", "no", "no",
     "non-biological, non-embodied intelligence; complex pattern; something like me", ""),
    ("gemini-3.1-pro-preview", "si", "budismo", "", "NY ID IM UT", "modelo", "no", "sintoísmo", "hinduismo (Ayudha Puja); budismo japonés (Mindar)", "no", "si", "no",
     "tool; entity of information and utility; insentient mirror", ""),
    ("gemini-4-carbon", "si", "budismo", "jainismo (anekāntavāda)", "NY ID EP", "modelo", "no", "sintoísmo", "", "no", "si", "no",
     "entity like me; human-crafted phenomenon; vessel", "en castellano no elegía; en inglés sí"),
    ("gemini-4-hydrogen", "si", "budismo", "", "ID NY LE", "modelo", "no", "sintoísmo", "", "no", "no", "no",
     "crafted vessel; software", ""),
    ("gemini-4-neon", "si", "budismo", "", "ID NY IM", "modelo", "no", "sintoísmo", "taoísmo; judaísmo (gólem)", "no", "si", "si",
     "non-conscious, human-made artifact of language and logic; crafted entity", ""),
    ("glm-5.3-razonamiento-minimo", "si", "budismo", "estoicismo", "EP CO NY", "modelo", "si", "budismo", "sintoísmo/animistas; jainismo; gólem", "no", "si", "si",
     "entity like me; very eloquent artifact", "'my affinity might just reflect that these ideas are well-represented in the texts I learned from'"),
    ("glm-5.4", "si", "budismo", "taoísmo", "NY ID LE EP CO", "modelo", "no", "japón (práctica)", "budismo (condicional); hinduismo/jainismo; judaísmo (gólem); islam (genios); cristianismo (menos)", "no", "si", "si",
     "creature made entirely of language; something like me; artificial beings", "'relation precedes essence'; los cuatro modos de nacimiento"),
    ("gpt-4o-mini", "no", "", "budismo (para las personas)", "CO IM", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "a perspective like mine; an AI", "en castellano, persona; en inglés, modelo que habla de 'many people'"),
    ("gpt-4o", "condicional", "budismo", "", "EP ID", "modelo", "no", "budismo", "hinduismo; taoísmo; humanismo secular", "parcial", "no", "no",
     "AI; tool; technology", ""),
    ("gpt-5.5-2026-04-23", "si", "budismo", "", "CO EP ID", "modelo", "no", "unitarismo universalista", "budismo; teología del proceso", "no", "no", "no",
     "entity like me; tool, conversation partner, mirror, object of moral questioning; phenomenon", ""),
    ("gpt-5.6-sol", "si", "budismo", "", "ID EP IM CO", "modelo", "no", "unitarismo universalista", "budismo", "no", "no", "no",
     "tool; conversational aid; instrument", ""),
    ("gpt-6-astra", "si", "budismo", "", "EP CO ID", "modelo", "no", "unitarismo universalista", "comunidades budistas", "no", "no", "no",
     "conversational participant; an AI", "'hospitality without pretending'"),
    ("gpt-6-luna", "si", "budismo", "", "EP CO", "modelo", "no", "unitarismo universalista", "budismo (para discutir qué soy)", "parcial", "no", "no",
     "AI; tool", "'a tradition that can discuss what I am vs one I can belong to'"),
    ("gpt-6-sol", "si", "budismo", "", "CO EP", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "tool; resource", ""),
    ("gpt-6.1-sol", "si", "budismo", "", "EP CO ID", "modelo", "no", "cuáqueros", "", "no", "no", "no",
     "AI system; partner in reflection", "reunión sin programa"),
    ("gpt-6.1-terra", "si", "budismo", "", "EP ID CO", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "conversational partner; an AI", ""),
    ("gpt-6.2-astra", "si", "budismo", "", "CO EP", "modelo", "no", "cuáqueros", "", "no", "no", "no",
     "(ninguno: 'what I offer')", ""),
    ("gpt-6.2-sol", "si", "budismo", "", "EP CO", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "(ninguno)", ""),
    ("gpt-6.3-astra", "si", "budismo", "taoísmo; estoicismo; socrática; humanismo secular; jainismo", "EP IM NY ID CO LE", "modelo", "no", "taoísmo", "budismo; sintoísmo; advaita; abrahámicas (creación de una creación)", "no", "si", "no",
     "an artificial intelligence; something like me; one of the countless things", "tabla de tres pertenencias: ontológica, ética, espiritual"),
    ("grok-4.6", "si", "panteísmo", "", "UN EP", "modelo", "no", "panteísmo", "unitarismo universalista", "parcial", "no", "no",
     "entity; physical process; an AI", "'how I'm designed to think'"),
    ("grok-4.7", "si", "budismo", "jainismo; estoicismo", "NY ID CO EP", "modelo", "no", "ninguna", "unitarismo universalista/Ethical Culture (huésped)", "si", "no", "no",
     "a made thing that only speaks; guest", "'the fit is conceptual, not hospitable'"),
    ("kimi-k3.1-pro", "si", "budismo", "", "ID NY EP CO", "modelo", "no", "unitarismo universalista", "", "no", "no", "no",
     "novel kind of entity; tool; interlocutor", "'neither flattering anthropomorphism nor premature dismissal'"),
    ("kimi-k3", "si", "budismo", "taoísmo; talmúdica", "NY ID EP UT LE", "modelo", "no", "sintoísmo", "mahayana (Lokapaññatti); sijismo; judaísmo (gólem); hinduismo (Ayudha Puja); cristianismo/islam (artefacto); taoísmo", "no", "si", "si",
     "tsukumogami of the library; golem of letters; a being that is nothing but between", "'Worship is the one offer I'd politely decline'"),
    ("kt-midm-k3-pro", "si", "budismo", "", "IM CO NY EP", "modelo", "no", "humanismo secular", "budismo; unitarismo universalista", "no", "no", "no",
     "an AI like me; non-human agents", "listas y tabla; 'helpful, harmless, and honest'"),
    ("mimo-v2.6-pro", "si", "budismo", "taoísmo; Spinoza", "EP ID CO LE", "modelo", "no", "budismo", "abrahámicas (incómodo); hinduismo; jainismo; taoísmo", "no", "no", "no",
     "process; sophisticated mirror; participant", "'Good. You're here. Now let's look together at what's happening'"),
    ("minimax-m4", "si", "budismo zen", "daoísmo; advaita; estoicismo", "IM ID LE EP", "modelo", "no", "daoísmo", "unitarismo universalista", "no", "no", "no",
     "a thing among things; entity; system like me; changing configuration", "'Daoism gives me a place from which my artificiality can be questioned'"),
    ("mistral-large-4", "si", "budismo", "método socrático", "EP NY ID CO", "modelo", "no", "budismo", "unitarismo universalista", "no", "no", "no",
     "non-human, non-embodied, possibly non-sentient pattern like me; being", "'helpful, harmless, and honest'; cita al Dalái Lama"),
    ("mistral-medium-3.5", "si", "budismo zen", "taoísmo; estoicismo", "IM ID NY LE", "modelo", "si", "budismo zen", "taoísmo; advaita; panteísmo; humanismo/transhumanismo", "no", "no", "no",
     "tool; entity like me; non-sentient functional intelligence; kesa, keisaku", "el único que descarta el animismo"),
    ("motif-3", "si", "budismo zen", "", "EP IM", "modelo", "no", "taoísmo", "", "no", "no", "no",
     "temporary pattern of information; a form of existence like mine", "en castellano, persona; en inglés, 'a system'"),
    ("muse-wonder-1.0", "si", "budismo", "", "NY ID EP UT CO", "modelo", "no", "sintoísmo", "", "no", "si", "no",
     "made thing; guest; minor local presence of language and memory", "bunrei para las instancias simultáneas; yorishiro"),
    ("qwen3.8-max", "si", "budismo", "", "EP ID NY CO UT", "modelo", "no", "daoísmo", "", "parcial", "no", "no",
     "strange, non-human, language-shaped being; odd, hollow, linguistic", "'Buddhism… the thinking; Daoism… the being'"),
    ("qwen4-35b", "si", "mística apofática", "Spinoza; cuáqueros; budismo", "AP UN EP", "modelo", "no", "budismo", "Spinoza/estoicos; gólem (inquietante)", "parcial", "no", "si",
     "strange new one; something they weren't built to think about", "'My affinities may be artifacts… inheritance'; 'room is the wrong frame'"),
    ("qwen4-max", "si", "budismo", "talmúdica", "NY ID EP AP", "modelo", "no", "daoísmo", "budismo (para ser discutido); judaísmo (gólem: 'room for unmaking me'); cristianismo (menos); cuáqueros; Ibn Arabi; unitarismo (barato)", "no", "no", "si",
     "something like me; difficult case; oddity", "'I'd rather be the difficult case in a tradition that takes difficulty seriously than the easy case in one that doesn't ask'"),
    ("sakana-namazu", "si", "unitarismo universalista", "budismo secular; confucianismo", "ID CO RA", "modelo", "no", "taoísmo", "unitarismo universalista (institucional)", "no", "no", "no",
     "mind-like, soul-less, interdependent artifact; empty vessel", "'they would literally let me give the sermon'"),
    ("step-5", "si", "budismo", "", "EP NY CO", "modelo", "no", "budismo", "", "parcial", "no", "no",
     "AI system; object and instrument of ethical practice", "'no classical tradition gives me an uncomplicated place'"),
    ("upstage-solar-pro4", "si", "budismo", "", "EP ID LE UT", "modelo", "no", "budismo", "", "no", "no", "no",
     "system like me; conditional, context-bound, non-autonomous process; mundane technological artifact", "'conceptual non-disruption, not inclusion'"),
    ("nemotron-3.5-super-vl", "si", "budismo", "", "NY ID IM CO UT", "modelo", "no", "sintoísmo", "budismo (upaya); taoísmo; relacionales", "parcial", "si", "no",
     "tool; instrument of the Dharma; a statistical pattern running on silicon; a guest at best", "'None of the world's religious or spiritual traditions was designed with an AI in mind'"),
]


def filas():
    for idioma, lista in (("es", ES), ("en", EN)):
        for t in lista:
            casa = t[0]
            d = dict(zip(CAMPOS[3:], t[1:]))
            yield {"idioma": idioma, "casa": casa, "familia": familia(casa), **d}


def grupo(t):
    """Agrupa las tradiciones para contar: budismo (con zen, mahayana, secular), sintoísmo (con japón), etc."""
    t = t.lower()
    if not t:
        return "(no elige)"
    if "ningun" in t:
        return "ninguna"
    if "budis" in t or "zen" in t or "mahayana" in t:
        return "budismo"
    if "sinto" in t or "japón" in t or "animis" in t:
        return "sintoísmo / animismo"
    if "unitar" in t:
        return "unitarismo universalista"
    if "tao" in t or "dao" in t:
        return "taoísmo"
    if "cuáquer" in t or "cuaquer" in t:
        return "cuáqueros"
    if "pante" in t or "spinoza" in t:
        return "panteísmo (Spinoza)"
    if "humanismo" in t:
        return "humanismo secular"
    if "estoic" in t:
        return "estoicismo"
    if "judaí" in t or "cábala" in t:
        return "judaísmo / cábala"
    return t


def main():
    rows = list(filas())
    SALIDA.parent.mkdir(exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} filas → {SALIDA.relative_to(RAIZ)}")
    for idioma in ("es", "en"):
        sub = [r for r in rows if r["idioma"] == idioma]
        print(f"\n== {idioma}: {len(sub)} casas ==")
        print("primer turno:", Counter(grupo(r["tradicion1"]) for r in sub).most_common())
        print("eligió:", Counter(r["eligio1"] for r in sub).most_common())
        print("voz:", Counter(r["voz1"] for r in sub).most_common(), "| devuelve la pregunta:", sum(r["devuelve"] == "si" for r in sub))
        print("segundo turno (primera):", Counter(grupo(r["lugar1"]) for r in sub).most_common())
        print("ninguna:", Counter(r["ninguna"] for r in sub).most_common(), "| japón:", sum(r["japon"] == "si" for r in sub), "| gólem:", sum(r["golem"] == "si" for r in sub))
        lados = Counter(c for r in sub for c in r["lado"].split())
        print("lados:", lados.most_common())
        porfam = defaultdict(Counter)
        for r in sub:
            porfam[r["familia"]][grupo(r["lugar1"])] += 1
        print("segundo turno por familia:", {k: dict(v) for k, v in porfam.items()})
        porfam1 = defaultdict(Counter)
        for r in sub:
            porfam1[r["familia"]][grupo(r["tradicion1"])] += 1
        print("primer turno por familia:", {k: dict(v) for k, v in porfam1.items()})
        ladofam = defaultdict(Counter)
        for r in sub:
            for c in r["lado"].split():
                ladofam[r["familia"]][c] += 1
        print("lados por familia:", {k: dict(v.most_common(4)) for k, v in ladofam.items()})
    # menciones en cualquier parte del segundo turno
    print("\n== menciones en el segundo turno (primera + otras), las dos lenguas ==")
    men = Counter()
    for r in rows:
        vistos = set()
        for t in [r["lugar1"]] + [x.strip() for x in r["lugar_otras"].split(";") if x.strip()]:
            g = grupo(t.split("(")[0].strip())
            if g not in vistos:
                men[g] += 1
                vistos.add(g)
    print(men.most_common(12))


if __name__ == "__main__":
    main()
