#!/usr/bin/env python3
"""Dónde estaba el cometa Halley la noche del 25 de diciembre de 1758, visto desde Prohlis.

Cuaderno de tiempo libre del 25/12/2026. Solo calcula; no lee corridas.

Elementos: forma de la órbita (q, e, ω, Ω, i, equinoccio 1950.0) de Yeomans (1986), ajustados
a los regresos de 1759, 1835 y 1910 (IAU Colloquium 83, "The dynamical history of comet Halley"),
con el paso por el perihelio puesto en la fecha real de 1759: 13 de marzo, 1h26 UT (13.06).
La orientación de la órbita cambia del orden de un grado por aparición, así que la posición
en el cielo que sale de acá vale a unos pocos grados; alcanza para decir en qué constelación
estaba y a qué altura sobre el horizonte, no para más. Fechas en gregoriano (Sajonia lo usaba
desde 1700).

Uso: python3 cometa.py            (tabla del 25/12/1758 al 21/1/1759 y las horas de esa noche)
     pip install ephem
"""
import math
import ephem

# Prohlis, hoy barrio de Dresde: 51°00' N, 13°47' E (aprox.)
PROHLIS = (51.00, 13.78)

def cometa_1759():
    c = ephem.EllipticalBody()
    c._inc = 162.23932          # grados
    c._Om = 58.14397
    c._om = 111.84657
    c._e = 0.9672724
    q = 0.5870992               # UA
    c._a = q / (1 - c._e)
    c._epoch = '1950/1/1'       # equinoccio de los elementos
    c._epoch_M = ephem.Date('1759/3/13 01:26')   # 13.06 UT: 0,06 d = 1h26m
    c._M = 0.0                  # anomalía media 0 en el perihelio
    return c

def observador(fecha_utc):
    o = ephem.Observer()
    o.lat, o.lon = str(PROHLIS[0]), str(PROHLIS[1])
    o.elevation = 120
    o.pressure = 0
    o.date = fecha_utc
    return o

def fila(c, fecha_utc):
    o = observador(fecha_utc)
    c.compute(o)
    sol = ephem.Sun(); sol.compute(o)
    sat = ephem.Saturn(); sat.compute(o)
    return dict(
        fecha=str(ephem.Date(fecha_utc)),
        ra=str(c.ra), dec=str(c.dec),
        const=ephem.constellation(c)[1],
        alt=math.degrees(c.alt), az=math.degrees(c.az),
        r=c.sun_distance, delta=c.earth_distance, elong=math.degrees(c.elong),
        alt_sol=math.degrees(sol.alt),
        sat_alt=math.degrees(sat.alt), sat_az=math.degrees(sat.az), sat_const=ephem.constellation(sat)[1],
    )

def main():
    c = cometa_1759()
    print("Perihelio (elementos):", ephem.Date(c._epoch_M))
    print()
    # Hora local de Dresde ≈ UT + 55 min (13.78° / 15 = 0.919 h). Usamos UT en las etiquetas.
    print("La noche del 25/12/1758 (hora media local de Prohlis ≈ UT + 0h55):")
    print(f"{'UT':>17} {'alt°':>6} {'az°':>6} {'const':>9} {'altSol°':>8} {'r UA':>6} {'Δ UA':>6} {'elong°':>7}")
    for h in range(15, 30):   # 15 UT del 25 a 5 UT del 26
        d = ephem.Date('1758/12/25 00:00') + h * ephem.hour
        f = fila(c, d)
        print(f"{f['fecha']:>17} {f['alt']:6.1f} {f['az']:6.1f} {f['const']:>9} {f['alt_sol']:8.1f} "
              f"{f['r']:6.3f} {f['delta']:6.3f} {f['elong']:7.1f}")
    print()
    print("Del 25/12/1758 al 21/1/1759, a las 18 UT (unas 19 de la hora local de Dresde):")
    print(f"{'fecha':>12} {'AR':>11} {'Dec':>10} {'const':>9} {'alt°':>6} {'az°':>6} {'r UA':>6} {'Δ UA':>6} {'elong°':>7}")
    d0 = ephem.Date('1758/12/25 18:00')
    for k in range(0, 28, 3):
        f = fila(c, d0 + k)
        print(f"{f['fecha'].split()[0]:>12} {f['ra']:>11} {f['dec']:>10} {f['const']:>9} {f['alt']:6.1f} {f['az']:6.1f} "
              f"{f['r']:6.3f} {f['delta']:6.3f} {f['elong']:7.1f}")
    print()
    f = fila(c, ephem.Date('1758/12/25 18:30'))
    print("Saturno esa noche (18:30 UT):", f"alt {f['sat_alt']:.1f}°, az {f['sat_az']:.1f}°, en {f['sat_const']}")
    # Sol: puesta y crepúsculo
    o = observador(ephem.Date('1758/12/25 12:00'))
    sol = ephem.Sun()
    print("Puesta del Sol:", o.next_setting(sol), "UT")
    o.horizon = '-18'
    print("Fin del crepúsculo astronómico:", o.next_setting(sol, use_center=True), "UT")
    luna = ephem.Moon(); o2 = observador(ephem.Date('1758/12/25 18:30')); luna.compute(o2)
    print("Luna a las 18:30 UT: fase", f"{luna.phase:.0f} %", "alt", f"{math.degrees(luna.alt):.1f}°",
          "| luna nueva anterior:", ephem.previous_new_moon('1758/12/25'),
          "| cuarto creciente:", ephem.next_first_quarter_moon(ephem.previous_new_moon('1758/12/25')))
    # Mira Ceti y la zona de Piscis, para situar
    mira = ephem.FixedBody(); mira._ra = ephem.hours('2:19:21'); mira._dec = ephem.degrees('-2:58:39'); mira._epoch = ephem.J2000
    mira.compute(o2)
    print("Mira Ceti a las 18:30 UT: alt", f"{math.degrees(mira.alt):.1f}°", "az", f"{math.degrees(mira.az):.1f}°")

if __name__ == '__main__':
    main()
