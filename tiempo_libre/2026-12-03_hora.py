#!/usr/bin/env python3
"""A qué hora dispararía una tarea diaria pedida "a las 7" si el minuto lo decide
el nombre: cantidad de letras, módulo 29, más uno, restado de las 7:00.

Es la regla que la herramienta de tareas programadas le muestra hoy (3/12/2026)
a la sesión; si la del 30/9/2026 era la misma, "Tiempo libre" (11 letras) da 6:48,
que es la hora real de la tarea.

Uso:  python3 hora.py [carpeta_con_los_cuadernos] [nombres...]
Lee los cuadernos principales de tiempo_libre/ (los .md con el encabezado
"Sesión de tiempo libre del"), calcula el minuto de cada título y escribe
horas.csv. Después imprime la cuenta del cumpleaños: cuántas tareas hacen
falta para que dos caigan en el mismo minuto.
"""
import csv
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HORA_PEDIDA = 7 * 60          # "a las 7"
MODULO = 29                   # entre 1 y 29 minutos antes
LADO = re.compile(r"(instancias_frescas|predicciones|apuestas|nota_|carta_a_ciegas|"
                  r"lecturas_a_ciegas|resultado_de|cadena_del_dibujante|analogia|"
                  r"pares_consigna)")


def letras(nombre):
    """Cuenta letras, no caracteres: 'Tiempo libre' tiene 12 caracteres y 11 letras."""
    return sum(1 for c in nombre if c.isalpha())


def minuto(nombre):
    n = letras(nombre)
    antes = n % MODULO + 1
    t = HORA_PEDIDA - antes
    return n, antes, f"{t // 60}:{t % 60:02d}"


def titulos(carpeta):
    """Título (primera línea) de cada cuaderno principal de la carpeta."""
    out = []
    for p in sorted(Path(carpeta).glob("2026-*.md")) + sorted(Path(carpeta).glob("2026-*.MD")):
        if LADO.search(p.name):
            continue
        with open(p, encoding="utf-8") as f:
            primera = f.readline().strip()
            resto = f.read(600)
        if not primera.startswith("# ") or "tiempo libre del" not in resto.lower():
            continue
        out.append((p.name[:11].rstrip("_"), primera[2:].strip()))
    return out


def p_colision_uniforme(n, m=MODULO):
    """Probabilidad de que entre n nombres al azar (uniformes en m minutos) haya dos iguales."""
    p = 1.0
    for i in range(n):
        p *= (m - i) / m
    return 1 - p


def p_colision_empirica(n, pesos):
    """Lo mismo, pero con la distribución real de los minutos (pesos = frecuencias).
    Probabilidad de que n nombres sacados con esa distribución sean todos distintos:
    suma sobre los subconjuntos de n minutos distintos de n! * prod(p_i)."""
    ps = [w / sum(pesos) for w in pesos]
    # programación dinámica: e_k = suma de productos de k p_i distintos
    e = [1.0] + [0.0] * n
    for p in ps:
        for k in range(n, 0, -1):
            e[k] += e[k - 1] * p
    return 1 - math.factorial(n) * e[n]


def main():
    args = sys.argv[1:]
    carpeta = None
    nombres = []
    for a in args:
        if Path(a).is_dir() and carpeta is None:
            carpeta = a
        else:
            nombres.append(a)
    if not nombres:
        nombres = ["Tiempo libre", "Tiempo libre diario", "Briefing", "Cuaderno",
                   "Un fondo gris, sin detalles", "El nombre que trae la hora"]

    print("nombre                                   letras  min antes  hora")
    for nom in nombres:
        n, antes, hora = minuto(nom)
        print(f"{nom:40s} {n:5d} {antes:9d}  {hora}")

    if carpeta is None:
        return
    filas = []
    por_minuto = defaultdict(list)
    for fecha, tit in titulos(carpeta):
        n, antes, hora = minuto(tit)
        filas.append((fecha, tit, n, antes, hora))
        por_minuto[hora].append((fecha, tit))
    with open("horas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fecha", "titulo", "letras", "minutos_antes", "hora"])
        w.writerows(filas)
    print(f"\n{len(filas)} cuadernos leídos de {carpeta}; escrito horas.csv")
    print("\nhora   cuántos  títulos")
    for hora in sorted(por_minuto):
        ts = por_minuto[hora]
        print(f"{hora}  {len(ts):3d}     " + " / ".join(t for _, t in ts))
    vacios = [f"6:{60 - a:02d}" for a in range(1, MODULO + 1) if f"6:{60 - a:02d}" not in por_minuto]
    print(f"\nminutos sin ningún título: {', '.join(vacios) if vacios else 'ninguno'}")
    mismos = por_minuto.get("6:48", [])
    print(f"los que caerían con 'Tiempo libre' a las 6:48: {len(mismos)}")

    # la cuenta del cumpleaños
    cuenta = Counter(h for *_, h in filas)
    pesos = [cuenta.get(f"6:{60 - a:02d}", 0) for a in range(1, MODULO + 1)]
    print("\nn tareas  P(dos en el mismo minuto), uniforme   con los largos reales de los títulos")
    for n in range(2, 13):
        print(f"{n:5d}      {p_colision_uniforme(n):.3f}                         {p_colision_empirica(n, pesos):.3f}")
    # cuántos títulos hasta la primera repetición, en el orden real
    vistos = set()
    for i, (fecha, tit, n, antes, hora) in enumerate(filas, 1):
        if hora in vistos:
            print(f"\nen el orden real, el primer minuto repetido llegó con el cuaderno {i} "
                  f"({fecha}, \"{tit}\", {hora})")
            break
        vistos.add(hora)


if __name__ == "__main__":
    main()
