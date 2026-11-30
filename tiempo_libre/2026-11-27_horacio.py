#!/usr/bin/env python3
"""Cuentas de fechas del cuaderno del 27/11/2026: la muerte de Horacio.

Sin dependencias fuera de la biblioteca estándar. Escribe en pantalla; el
cuaderno guarda la salida en `salida_horacio.txt`.

Convenciones: los años antes de Cristo van en astronómico (8 a. C. = -7,
65 a. C. = -64). Las fórmulas de número de día juliano (JDN) son las de
Meeus, Astronomical Algorithms, cap. 7, válidas para fechas prolépticas.
"""
from datetime import date

MESES = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30,
         10: 31, 11: 30, 12: 31}


def jdn_juliano(y, m, d):
    """Número de día juliano de una fecha del calendario juliano (proléptico)."""
    if m <= 2:
        y -= 1
        m += 12
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d - 1524


def jdn_gregoriano(y, m, d):
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524


def ante_diem(n, mes_calendas):
    """Día del mes anterior al que corresponde 'ante diem N Kalendas <mes>'.

    Cuenta inclusiva: las calendas son el día I. El mes anterior al de las
    calendas es el que tiene la fecha."""
    mes_anterior = 12 if mes_calendas == 1 else mes_calendas - 1
    return mes_anterior, MESES[mes_anterior] + 2 - n


def restar_dias(y, m, d, n):
    """Resta n días a una fecha juliana (sin bisiesto, que no entra en el tramo)."""
    while n > 0:
        d -= 1
        if d == 0:
            m -= 1
            d = MESES[m]
        n -= 1
    return y, m, d


def main():
    print("# La muerte de Horacio: cuentas")
    print()
    # 1. ante diem V Kal. Dec.
    mes, dia = ante_diem(5, 12)
    print(f"ante diem V Kalendas Decembres = {dia} de noviembre "
          f"(calendas = día I, pridie = II, III = 29, IV = 28, V = {dia})")
    # 2. 59 días antes: la restitución de Vahlen
    y, m, d = restar_dias(-7, 11, 27, 59)
    print(f"59 días antes del 27 de noviembre (cuenta moderna): {d} de septiembre")
    y, m, d = restar_dias(-7, 11, 27, 58)
    print(f"'el día 59' contando el de la muerte como día 1 (cuenta inclusiva): {d} de septiembre")
    print("(las dos fechas de Mecenas salen de 'diem quam Maecenas obierat', que es suplemento de Vahlen)")
    print()
    # 3. Edad
    nac = jdn_juliano(-64, 12, 8)
    mue = jdn_juliano(-7, 11, 27)
    print(f"Nacido el 8 de diciembre del 65 a. C. (VI Idus Decembris), muerto el 27 de noviembre del 8 a. C.:")
    print(f"  {mue - nac} días de vida; 56 años cumplidos y 354 días; "
          f"faltaban {jdn_juliano(-7, 12, 8) - mue} días para los 57")
    print(f"  65 a. C. → 8 a. C. son 57 años de calendario: 'aetatis agens septimum et quinquagesimum annum' (en su año 57) cierra;")
    print(f"  'post nonum et quinquagesimum annum' (lo que traen los manuscritos) pediría nacer en el 67 a. C., o leer LVI por LIX")
    print()
    # 4. Días hasta hoy
    hoy = date(2026, 11, 27)
    jhoy = jdn_gregoriano(hoy.year, hoy.month, hoy.day)
    print(f"Hoy, {hoy.isoformat()} (gregoriano), JDN {jhoy}")
    print(f"27 de noviembre del 8 a. C. tomado como fecha juliana proléptica, JDN {mue}: hace {jhoy - mue} días")
    # 5. La incertidumbre de los bisiestos (Wikipedia, 'Julian calendar', tabla de reconstrucciones)
    print()
    print("El '27 de noviembre' romano del 8 a. C. no es necesariamente el 27 de noviembre juliano proléptico.")
    print("Desde noviembre del 8 a. C. hasta el 8 d. C., en que todos los esquemas coinciden, el calendario")
    print("proléptico tiene bisiestos en 5 a. C., 1 a. C. y 4 d. C.; el romano, según la reconstrucción,")
    print("ninguno (Escalígero, Ideler, Soltau, Kepler: reanuda en 8 d. C.) o solo el de 4 d. C. (Bennett,")
    print("Matzat, Harriot, Bünting). Cada bisiesto proléptico que el romano no tuvo corre la etiqueta romana")
    print("un día hacia atrás respecto de la proléptica, mirado desde el 8 d. C. hacia atrás.")
    for nombre, corr in (("Escalígero/Ideler/Soltau/Kepler (reanuda en 8 d. C.)", 3),
                         ("Bennett/Matzat/Harriot/Bünting (reanuda en 4 d. C.)", 2)):
        j = mue + corr
        print(f"  {nombre}: el día que Roma llamó 27 de noviembre es el {27 + corr} de noviembre proléptico, "
              f"JDN {j}: hace {jhoy - j} días")
    print("  (la corrección es mía, deducida de la tabla; la tabla no la hace)")
    print()
    # 6. Celsius, de paso
    cel = jdn_gregoriano(1701, 11, 27)
    print(f"Anders Celsius, nacido el 27 de noviembre de 1701 (gregoriano según la Wikipedia; Suecia usaba")
    print(f"  su propio calendario entre 1700 y 1712): hace {jhoy - cel} días, 325 años")


if __name__ == "__main__":
    main()
