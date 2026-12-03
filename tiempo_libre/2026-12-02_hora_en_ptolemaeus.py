#!/usr/bin/env python3
"""Qué hora era en el lugar donde bajó Mars 3 (2 de diciembre de 1971, 13:52 UTC,
45,04° S, 202,02° E) y dónde estaba el sol.

Hora solar marciana según Allison y McEwen (2000, Planetary and Space Science 48,
215-235), el algoritmo del reloj Mars24 de la NASA GISS, con las constantes de ese
artículo. Precisión del orden del minuto, que para esto sobra. ΔT (TT − UTC) ≈ 42 s
en 1971; no cambia nada a esta escala.

Se controla contra dos aterrizajes de hora conocida: Viking 1 (20/7/1976 11:53:06 UTC,
22,48° N, 47,97° O; Wikipedia: "16:13 local Mars time" y en la ficha "MSD 36455 18:40 AMT") y
Pathfinder (4/7/1997 16:56:55 UTC, 19,13° N, 33,22° O; Wikipedia: "2:56:55 Mars local solar
time" y en la ficha "MSD 43905 04:41 AMT"). La hora del meridiano cero (MTC = AMT) sale igual en
los dos; la local de Pathfinder, a dos minutos; la "16:13" de Viking 1 no se reproduce (salen
15:28 media o 15:45 verdadera) y no sé qué convención usa.

Sin dependencias fuera de la biblioteca estándar.
"""
import math
from datetime import datetime, timezone

D2R = math.pi / 180.0


def juliano(dt):
    """Fecha juliana (UTC) de un datetime con zona."""
    dt = dt.astimezone(timezone.utc)
    y, m = dt.year, dt.month
    d = dt.day + (dt.hour + dt.minute / 60 + dt.second / 3600) / 24
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5


def mars(dt, lon_e, lat, delta_t=42.0):
    """Devuelve un diccionario con Ls, MTC, LMST, LTST, declinación, altura y acimut
    del sol para el instante dt (UTC) en la longitud lon_e (este, grados) y latitud lat."""
    jd_ut = juliano(dt)
    jd_tt = jd_ut + delta_t / 86400.0
    t = jd_tt - 2451545.0  # días desde J2000

    M = (19.3870 + 0.52402075 * t) % 360.0
    alpha_fms = (270.3863 + 0.52403840 * t) % 360.0
    pbs_terms = [
        (0.0071, 2.2353, 49.409),
        (0.0057, 2.7543, 168.173),
        (0.0039, 1.1177, 191.837),
        (0.0037, 15.7866, 21.736),
        (0.0021, 2.1354, 15.704),
        (0.0020, 2.4694, 95.528),
        (0.0018, 32.8493, 49.095),
    ]
    pbs = sum(a * math.cos((0.985626 * t / tau + phi) * D2R) for a, tau, phi in pbs_terms)
    nu_m = ((10.691 + 3.0e-7 * t) * math.sin(M * D2R)
            + 0.623 * math.sin(2 * M * D2R)
            + 0.050 * math.sin(3 * M * D2R)
            + 0.005 * math.sin(4 * M * D2R)
            + 0.0005 * math.sin(5 * M * D2R)
            + pbs)
    ls = (alpha_fms + nu_m) % 360.0
    eot = (2.861 * math.sin(2 * ls * D2R)
           - 0.071 * math.sin(4 * ls * D2R)
           + 0.002 * math.sin(6 * ls * D2R)
           - nu_m)  # grados
    msd = (jd_tt - 2451549.5) / 1.0274912517 + 44796.0 - 0.00096
    mtc = (24.0 * msd) % 24.0
    lon_w = (360.0 - lon_e) % 360.0
    lmst = (mtc - lon_w * 24.0 / 360.0) % 24.0
    ltst = (lmst + eot * 24.0 / 360.0) % 24.0

    dec = math.asin(math.sin(25.19 * D2R) * math.sin(ls * D2R))
    h = (ltst - 12.0) * 15.0 * D2R  # ángulo horario
    phi = lat * D2R
    sin_alt = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(h)
    alt = math.asin(max(-1.0, min(1.0, sin_alt)))
    # acimut desde el norte hacia el este
    az = math.atan2(math.sin(h), math.cos(h) * math.sin(phi) - math.tan(dec) * math.cos(phi))
    az = (math.degrees(az) + 180.0) % 360.0
    return dict(jd=jd_ut, ls=ls, msd=msd, mtc=mtc, lmst=lmst, ltst=ltst, eot_min=eot * 4.0,
                dec=math.degrees(dec), alt=math.degrees(alt), az=az)


def hhmm(h):
    m = int(round(h * 60)) % 1440
    return f"{m // 60:02d}:{m % 60:02d}"


def informe(nombre, dt, lon_e, lat):
    r = mars(dt, lon_e, lat)
    print(f"{nombre}")
    print(f"  {dt.strftime('%Y-%m-%d %H:%M:%S')} UTC, {lat:+.2f}° lat, {lon_e:.2f}° E")
    print(f"  Ls = {r['ls']:.1f}°   sol marciano (MSD) = {r['msd']:.3f}")
    print(f"  hora media en el meridiano cero (MTC) = {hhmm(r['mtc'])}")
    print(f"  hora media local (LMST) = {hhmm(r['lmst'])}   ecuación del tiempo = {r['eot_min']:+.1f} min")
    print(f"  hora solar verdadera local (LTST) = {hhmm(r['ltst'])}")
    print(f"  declinación del sol = {r['dec']:+.1f}°   altura = {r['alt']:+.1f}°   acimut = {r['az']:.0f}°")
    print()
    return r


if __name__ == "__main__":
    print("Controles (Wikipedia: Viking 1 18:40 AMT y \"16:13 local\"; Pathfinder 04:41 AMT y 2:56:55 local)\n")
    informe("Viking 1", datetime(1976, 7, 20, 11, 53, 6, tzinfo=timezone.utc), 360 - 47.97, 22.48)
    informe("Mars Pathfinder", datetime(1997, 7, 4, 16, 56, 55, tzinfo=timezone.utc), 360 - 33.22, 19.13)

    print("Mars 3, el lugar y el momento\n")
    r = informe("Mars 3, aterrizaje", datetime(1971, 12, 2, 13, 52, 0, tzinfo=timezone.utc), 202.0193, -45.0445)
    informe("Mars 3, empieza a transmitir (90 s después)", datetime(1971, 12, 2, 13, 53, 30, tzinfo=timezone.utc), 202.0193, -45.0445)

    print("Otros momentos de la tormenta\n")
    informe("Comienzo de la tormenta de polvo (fines de septiembre de 1971)", datetime(1971, 9, 22, 0, 0, 0, tzinfo=timezone.utc), 202.0193, -45.0445)
    informe("Mariner 9 entra en órbita", datetime(1971, 11, 14, 0, 18, 0, tzinfo=timezone.utc), 202.0193, -45.0445)
    informe("Mars 2 se estrella", datetime(1971, 11, 27, 0, 0, 0, tzinfo=timezone.utc), 202.0193, -45.0445)

    # El sol a lo largo de ese sol marciano en el sitio: altura cada 10 minutos
    print("Altura del sol en el sitio a lo largo del día (hora solar verdadera local, cada hora)")
    base = datetime(1971, 12, 2, 13, 52, 0, tzinfo=timezone.utc)
    import datetime as _dt
    for k in range(-14, 11):
        dt = base + _dt.timedelta(hours=k * 1.0274912517)
        q = mars(dt, 202.0193, -45.0445)
        print(f"  {hhmm(q['ltst'])}  altura {q['alt']:+6.1f}°  acimut {q['az']:5.0f}°")
