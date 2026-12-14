#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cuaderno de tiempo libre del 13/12/2026: "En nuestra cuenta era domingo".

Las cuentas del cuaderno, para que se puedan volver a correr:
  1. fechas julianas pasadas a gregorianas, día de la semana y cantidad de días
     de los dos viajes (la Victoria, 1519-1522; el Golden Hind, 1577-1580);
  2. cuánto más largo fue, en promedio, cada día vivido a bordo (el día perdido
     repartido entre los días que contaron);
  3. qué dice la base de datos de husos horarios (tzdata, la que usan las
     computadoras) sobre los cuatro saltos de fecha de Manila 1844, Sitka 1867,
     Apia 1892 y Apia 2011;
  4. el eclipse de luna del 15 de septiembre de 1578 que anota The World
     Encompassed ("eclipsed in Aries, and darkened about three points, for the
     space of two glasses"), con ephem (pip install ephem). Si ephem no está,
     esa parte se saltea.

Uso:  python3 2026-12-13_cuenta.py  > 2026-12-13_salida_cuenta.txt
"""
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import math

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def juliano_a_gregoriano(y, m, d):
    """Fecha del calendario juliano -> date (gregoriano proléptico), vía el día juliano."""
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    jdn = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
    return date.fromordinal(jdn - 1721425)


def dia(f):
    return DIAS[f.weekday()]


print("1. FECHAS (juliano -> gregoriano proléptico, día de la semana)")
fechas = {
    "Victoria zarpa de Sanlúcar, 20 sep 1519 J": (1519, 9, 20),
    "Victoria en Santiago de Cabo Verde, 9 jul 1522 J (cuenta de a bordo)": (1522, 7, 9),
    "Victoria entra a Sanlúcar, 6 sep 1522 J (cuenta de a bordo)": (1522, 9, 6),
    "Drake zarpa de Plymouth la primera vez, 15 nov 1577 J": (1577, 11, 15),
    "Drake zarpa de Plymouth la segunda vez, 13 dic 1577 J": (1577, 12, 13),
    "Eclipse de luna anotado a bordo, 15 sep 1578 J": (1578, 9, 15),
    "Drake vuelve a Plymouth, 26 sep 1580 J (cuenta de tierra)": (1580, 9, 26),
}
g = {}
for k, (y, m, d) in fechas.items():
    g[k] = juliano_a_gregoriano(y, m, d)
    print(f"  {k:72s} -> {g[k]}  {dia(g[k])}")

print()
print("2. LA CUENTA DEL DÍA PERDIDO")
for nombre, a, b in [
    ("Victoria (Sanlúcar -> Sanlúcar)",
     g["Victoria zarpa de Sanlúcar, 20 sep 1519 J"], g["Victoria entra a Sanlúcar, 6 sep 1522 J (cuenta de a bordo)"]),
    ("Golden Hind (Plymouth 13/12/1577 -> Plymouth 26/9/1580)",
     g["Drake zarpa de Plymouth la segunda vez, 13 dic 1577 J"], g["Drake vuelve a Plymouth, 26 sep 1580 J (cuenta de tierra)"]),
    ("Golden Hind desde la primera salida (15/11/1577)",
     g["Drake zarpa de Plymouth la primera vez, 15 nov 1577 J"], g["Drake vuelve a Plymouth, 26 sep 1580 J (cuenta de tierra)"]),
]:
    n = (b - a).days
    # La Victoria llegó a Sanlúcar el 7 de septiembre de tierra (6 de a bordo): el intervalo
    # de tierra es n+1 si las dos fechas vienen de la cuenta de a bordo. Para Drake las dos
    # fechas ya son de tierra.
    if nombre.startswith("Victoria"):
        n_tierra, n_bordo = n + 1, n
    else:
        n_tierra, n_bordo = n, n - 1
    exceso = 86400 / n_bordo
    print(f"  {nombre}")
    print(f"    días de tierra: {n_tierra}   días contados a bordo: {n_bordo}")
    print(f"    cada día de a bordo duró, en promedio, {n_tierra * 86400 / n_bordo / 3600:.4f} horas:")
    print(f"    {exceso:.1f} segundos ({int(exceso // 60)} min {exceso % 60:.0f} s) más que un día de tierra")
    print(f"    (un reloj anterior al péndulo erraba unos 15 minutos por día, según la cifra que se suele citar)")
    print(f"    semanas y días: {n_tierra // 7} semanas y {n_tierra % 7} días -> "
          f"salida {dia(a)}, llegada de tierra {dia(a + timedelta(days=n_tierra))}")

print()
print("3. LO QUE DICE tzdata (la base de datos de husos horarios de las computadoras)")


def transicion(zona, desde, hasta):
    tz = ZoneInfo(zona)
    f = lambda t: t.astimezone(tz).utcoffset()
    lo, hi = desde, hasta
    assert f(lo) != f(hi), zona
    while hi - lo > timedelta(seconds=1):
        mid = lo + (hi - lo) / 2
        if f(mid) == f(lo):
            lo = mid
        else:
            hi = mid
    antes = lo.astimezone(tz)
    despues = hi.astimezone(tz)
    fmt = "%A %d/%m/%Y %H:%M:%S (UTC%z)"
    print(f"  {zona}")
    print(f"    último segundo antes : {antes.strftime(fmt)}")
    print(f"    primer segundo después: {despues.strftime(fmt)}")
    salto = (despues.replace(tzinfo=None) - antes.replace(tzinfo=None)).total_seconds()
    print(f"    el reloj de pared saltó {salto / 3600:+.2f} horas")


U = timezone.utc
transicion("Asia/Manila", datetime(1844, 12, 1, tzinfo=U), datetime(1845, 1, 15, tzinfo=U))
transicion("America/Sitka", datetime(1867, 10, 1, tzinfo=U), datetime(1867, 11, 1, tzinfo=U))
transicion("Pacific/Apia", datetime(1892, 6, 1, tzinfo=U), datetime(1892, 8, 1, tzinfo=U))
transicion("Pacific/Apia", datetime(2011, 12, 25, tzinfo=U), datetime(2012, 1, 5, tzinfo=U))
transicion("Pacific/Fakaofo", datetime(2011, 12, 25, tzinfo=U), datetime(2012, 1, 5, tzinfo=U))

print()
print("4. EL ECLIPSE DE LUNA DEL 15 DE SEPTIEMBRE DE 1578 (juliano), según ephem")
try:
    import ephem
    # ephem usa el calendario juliano para fechas anteriores al 15/10/1582.
    fm = ephem.previous_full_moon(ephem.Date("1578/9/20"))
    mejor = None
    for k in range(-300, 301):
        t = ephem.Date(fm + k / 1440.0)
        m = ephem.Moon(t)
        s = ephem.Sun(t)
        anti = ((s.ra + math.pi) % (2 * math.pi), -s.dec)
        sep = math.degrees(ephem.separation((m.ra, m.dec), anti))
        if mejor is None or sep < mejor[0]:
            mejor = (sep, t, m, s)
    sep, t, m, s = mejor
    dist_km = m.earth_distance * 149597870.7
    paralaje = math.degrees(math.asin(6378.14 / dist_km))
    umbra = 1.02 * (0.99834 * paralaje - math.degrees(s.radius))
    rm = math.degrees(m.radius)
    mag = (umbra + rm - sep) / (2 * rm)
    lon = math.degrees(ephem.Ecliptic(m).lon)
    print(f"  luna llena: {fm} UTC (fecha juliana, como la escribe ephem)")
    print(f"  mínima distancia Luna-antisol: {sep:.3f}° a las {t} UTC")
    print(f"  radio de la umbra ~{umbra:.3f}°, semidiámetro lunar {rm:.3f}° -> magnitud umbral aproximada {mag:.2f}")
    print(f"  (\"three points\" de doce dedos = 0,25 del diámetro; la estimación es gruesa)")
    print(f"  longitud eclíptica de la Luna {lon:.1f}°: signo de Aries (0°-30°), constelación {ephem.constellation(m)[1]}")
    print(f"  a 75° O, las {t} UTC son las {ephem.Date(t - 5/24.0)} de hora solar local: la tarde-noche del 15")
except ImportError:
    print("  (ephem no está instalado: pip install ephem)")
