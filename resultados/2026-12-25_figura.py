#!/usr/bin/env python3
"""Figura del cuaderno del 25/12/2026: dos paneles.

Arriba: el cielo hacia el sur desde Prohlis el 25 de diciembre de 1758 a las 18 UT (unas 19 de la
hora local), con las estrellas de Piscis, Cetus y Pegaso, Saturno, y la posición aproximada del
cometa Halley (elementos de forma de Yeomans 1986 con el perihelio del 13/3/1759; ver cometa.py)
más su recorrido hasta el 21 de enero, el día en que lo encontró Messier.

Abajo: la predicción de Clairaut del 14/11/1758 como ventana (13 de abril ± un mes), el perihelio
real (13 de marzo), las dos cifras posteriores de Clairaut, y las fechas de Halley, Palitzsch,
Messier y Delisle.

Escribe 2026-12-25_al_borde_del_margen.svg y .png (pide cairosvg y ephem).
"""
import math
import datetime as dt
import ephem

PROHLIS = (51.00, 13.78)
NOCHE = ephem.Date('1758/12/25 18:00')

# Estrellas (J2000), de memoria; magnitudes aproximadas. Alcanzan para ubicar.
ESTRELLAS = {
    'Markab (alfa Peg)': ('23:04:46', '15:12:19', 2.5), 'Scheat (beta Peg)': ('23:03:46', '28:04:58', 2.4),
    'Algenib (gamma Peg)': ('0:13:14', '15:11:01', 2.8), 'Alpheratz (alfa And)': ('0:08:23', '29:05:26', 2.1),
    'Enif (épsilon Peg)': ('21:44:11', '9:52:30', 2.4),
    'eta Psc': ('1:31:29', '15:20:45', 3.6), 'Alrescha (alfa Psc)': ('2:02:03', '2:45:49', 3.8),
    'gamma Psc': ('23:17:10', '3:16:56', 3.7), 'omega Psc': ('23:59:19', '6:51:48', 4.0), 'iota Psc': ('23:39:57', '5:37:35', 4.1),
    'theta Psc': ('23:27:58', '6:22:44', 4.3), 'beta Psc': ('23:03:53', '3:49:12', 4.5), 'ómicron Psc': ('1:45:24', '9:09:28', 4.3),
    'delta Psc': ('0:48:41', '7:35:06', 4.4), 'épsilon Psc': ('1:02:57', '7:53:24', 4.3), 'zeta Psc': ('1:13:45', '7:34:32', 5.2),
    'nu Psc': ('1:41:26', '5:29:15', 4.4), 'mu Psc': ('1:30:11', '6:08:38', 4.8), 'xi Psc': ('1:53:33', '3:11:15', 4.6),
    'lambda Psc': ('23:42:03', '1:46:48', 4.5), 'kappa Psc': ('23:26:56', '1:15:20', 4.9),
    'Mira (ómicron Cet)': ('2:19:21', '-2:58:39', 3.5), 'Deneb Kaitos (beta Cet)': ('0:43:35', '-17:59:12', 2.0),
    'eta Cet': ('1:08:35', '-10:10:56', 3.4), 'iota Cet': ('0:19:26', '-8:49:26', 3.6), 'Menkar (alfa Cet)': ('3:02:17', '4:05:23', 2.5),
    'theta Cet': ('1:24:01', '-8:10:60', 3.6), 'τ Cet': ('1:44:04', '-15:56:15', 3.5), 'zeta Cet': ('1:51:28', '-10:20:06', 3.7),
    'Hamal (alfa Ari)': ('2:07:10', '23:27:45', 2.0), 'Sheratan (beta Ari)': ('1:54:38', '20:48:29', 2.6),
    'Fomalhaut (alfa PsA)': ('22:57:39', '-29:37:20', 1.2), 'Sadalmelik (alfa Aqr)': ('22:05:47', '-0:19:11', 3.0),
    'Sadalsuud (beta Aqr)': ('21:31:34', '-5:34:16', 2.9), 'Skat (delta Aqr)': ('22:54:39', '-15:49:15', 3.3),
    'Algol (beta Per)': ('3:08:10', '40:57:20', 2.1), 'Mirach (beta And)': ('1:09:44', '35:37:14', 2.1),
}
ETIQUETAS = ['Markab (alfa Peg)', 'Scheat (beta Peg)', 'Algenib (gamma Peg)', 'Alpheratz (alfa And)', 'Alrescha (alfa Psc)',
             'Mira (ómicron Cet)', 'Deneb Kaitos (beta Cet)', 'Menkar (alfa Cet)', 'Hamal (alfa Ari)', 'Fomalhaut (alfa PsA)',
             'Enif (épsilon Peg)', 'Mirach (beta And)', 'eta Psc', 'gamma Psc']

def observador(fecha):
    o = ephem.Observer()
    o.lat, o.lon = str(PROHLIS[0]), str(PROHLIS[1])
    o.elevation = 120; o.pressure = 0; o.date = fecha
    return o

def cometa():
    c = ephem.EllipticalBody()
    c._inc = 162.23932; c._Om = 58.14397; c._om = 111.84657; c._e = 0.9672724
    c._a = 0.5870992 / (1 - c._e); c._epoch = '1950/1/1'
    c._epoch_M = ephem.Date('1759/3/13 01:26'); c._M = 0.0
    return c

def altaz(cuerpo, fecha):
    o = observador(fecha); cuerpo.compute(o)
    return math.degrees(cuerpo.alt), math.degrees(cuerpo.az)

# --- proyección del panel del cielo: azimut 120°→260° (este-sudeste a oeste), altura 0→60°
W, H = 1000, 1150
X0, Y0, PW, PH = 60, 70, 880, 430
AZ0, AZ1, ALT0, ALT1 = 115, 265, 0, 60
def xy(alt, az):
    x = X0 + (az - AZ0) / (AZ1 - AZ0) * PW
    y = Y0 + PH - (alt - ALT0) / (ALT1 - ALT0) * PH
    return x, y

def svg():
    partes = []
    P = partes.append
    P(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">')
    P(f'<rect width="{W}" height="{H}" fill="#fbf8f1"/>')
    P(f'<text x="{W/2}" y="38" text-anchor="middle" font-size="22" fill="#222">Al borde del margen: la noche del 25 de diciembre de 1758</text>')
    # cielo
    P(f'<rect x="{X0}" y="{Y0}" width="{PW}" height="{PH}" fill="#0b1830"/>')
    # líneas de altura
    for alt in (15, 30, 45):
        x1, y = xy(alt, AZ0); x2, _ = xy(alt, AZ1)
        P(f'<line x1="{x1}" y1="{y:.1f}" x2="{x2}" y2="{y:.1f}" stroke="#24375c" stroke-width="0.7" stroke-dasharray="3 5"/>')
        P(f'<text x="{x1+4}" y="{y-3:.1f}" font-size="11" fill="#6f85b3">{alt}°</text>')
    for az, nombre in ((135, 'SE'), (180, 'S'), (225, 'SO')):
        x, y1 = xy(0, az); _, y2 = xy(60, az)
        P(f'<line x1="{x:.1f}" y1="{y1}" x2="{x:.1f}" y2="{y2}" stroke="#24375c" stroke-width="0.7" stroke-dasharray="3 5"/>')
        P(f'<text x="{x:.1f}" y="{Y0+PH+16}" text-anchor="middle" font-size="12" fill="#444">{nombre}</text>')
    # estrellas
    for nombre, (ra, dec, mag) in ESTRELLAS.items():
        s = ephem.FixedBody(); s._ra = ephem.hours(ra); s._dec = ephem.degrees(dec); s._epoch = ephem.J2000
        alt, az = altaz(s, NOCHE)
        if not (ALT0 <= alt <= ALT1 and AZ0 <= az <= AZ1):
            continue
        x, y = xy(alt, az); r = max(1.0, 4.2 - 0.75 * mag)
        P(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#f4efe0"/>')
        if nombre in ETIQUETAS:
            P(f'<text x="{x+6:.1f}" y="{y+4:.1f}" font-size="10.5" fill="#b9c3dc">{nombre}</text>')
    # Saturno
    sat = ephem.Saturn(); alt, az = altaz(sat, NOCHE)
    if AZ0 <= az <= AZ1 and alt > 0:
        x, y = xy(alt, az)
        P(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#f2d58a"/><text x="{x+7:.1f}" y="{y+4:.1f}" font-size="11" fill="#f2d58a">Saturno</text>')
    # recorrido del cometa a las 18 UT, del 25/12 al 21/1
    c = cometa(); pts = []
    d0 = ephem.Date('1758/12/25 18:00')
    for k in range(0, 28):
        alt, az = altaz(c, d0 + k)
        pts.append((k, alt, az))
    poly = ' '.join(f'{xy(a, z)[0]:.1f},{xy(a, z)[1]:.1f}' for _, a, z in pts)
    P(f'<polyline points="{poly}" fill="none" stroke="#e8a33d" stroke-width="1.2" stroke-dasharray="2 4"/>')
    for k, alt, az in pts:
        if k in (0, 7, 14, 21, 27):
            x, y = xy(alt, az)
            fecha = (dt.date(1758, 12, 25) + dt.timedelta(days=k))
            et = fecha.strftime('%-d/%-m') if k else '25/12'
            P(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 if k == 0 else 2.5}" fill="none" stroke="#e8a33d" stroke-width="1.3"/>')
            P(f'<text x="{x:.1f}" y="{y-9:.1f}" text-anchor="middle" font-size="10.5" fill="#e8a33d">{et}</text>')
    alt0, az0 = pts[0][1], pts[0][2]
    x, y = xy(alt0, az0)
    P(f'<text x="{x:.1f}" y="{y+22:.1f}" text-anchor="middle" font-size="11.5" fill="#f3c777">cometa (posición aproximada)</text>')
    # leyenda del panel
    lineas = [
        (12.5, '#333', 'Mirando al sur desde Prohlis (51° N, 13,8° E), 25/12/1758, 18 UT ≈ 19 h local. Fin del crepúsculo astronómico a las 17:06 UT;'),
        (12.5, '#333', 'sin Luna (menguante, salía de madrugada). Los círculos naranjas son el cometa a la misma hora los días siguientes, hasta el'),
        (12.5, '#333', '21/1/1759, cuando lo encontró Messier en París. Se movía hacia el oeste, cerca de un grado por día.'),
        (11.5, '#777', 'Órbita: forma de Yeomans (1986) con T = 13/3/1759; la orientación cambia del orden de un grado por aparición, así que la posición'),
        (11.5, '#777', 'vale a pocos grados. Estrellas con coordenadas J2000 escritas de memoria; Saturno y el cometa, con ephem.'),
    ]
    for i, (fs, col, t) in enumerate(lineas):
        P(f'<text x="{X0}" y="{Y0+PH+40+i*17}" font-size="{fs}" fill="{col}">{t}</text>')

    # --- panel de abajo: la línea de tiempo de la predicción
    TY = Y0 + PH + 170
    T0 = dt.date(1758, 10, 1); T1 = dt.date(1759, 6, 1)
    def tx(fecha):
        return X0 + (fecha - T0).days / (T1 - T0).days * PW
    P(f'<text x="{X0}" y="{TY-18}" font-size="15" fill="#222">La predicción y el margen</text>')
    # eje
    P(f'<line x1="{X0}" y1="{TY+150}" x2="{X0+PW}" y2="{TY+150}" stroke="#555" stroke-width="1"/>')
    m = dt.date(1758, 10, 1)
    meses = []
    while m <= T1:
        meses.append(m)
        m = (m.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
    nombres = {10: 'oct 1758', 11: 'nov', 12: 'dic', 1: 'ene 1759', 2: 'feb', 3: 'mar', 4: 'abr', 5: 'may', 6: 'jun'}
    for m in meses:
        x = tx(m)
        P(f'<line x1="{x:.1f}" y1="{TY+145}" x2="{x:.1f}" y2="{TY+155}" stroke="#555"/>')
        P(f'<text x="{x+3:.1f}" y="{TY+170}" font-size="11.5" fill="#444">{nombres[m.month]}</text>')
    # ventana de Clairaut: 13 de abril ± un mes (13/3 a 13/5); la de Wikipedia-Lepaute: 15/3 a 15/5
    a, b = tx(dt.date(1759, 3, 13)), tx(dt.date(1759, 5, 13))
    P(f'<rect x="{a:.1f}" y="{TY+40}" width="{b-a:.1f}" height="38" fill="#e8a33d" fill-opacity="0.25" stroke="#e8a33d"/>')
    xc = tx(dt.date(1759, 4, 13))
    P(f'<line x1="{xc:.1f}" y1="{TY+40}" x2="{xc:.1f}" y2="{TY+78}" stroke="#b97513" stroke-width="2"/>')
    P(f'<text x="{b:.1f}" y="{TY+12}" text-anchor="end" font-size="12" fill="#8a5508">Clairaut, 14/11/1758: "hacia mediados de abril", ± un mes</text>')
    # perihelio real
    xr = tx(dt.date(1759, 3, 13))
    P(f'<line x1="{xr:.1f}" y1="{TY+20}" x2="{xr:.1f}" y2="{TY+150}" stroke="#b1261e" stroke-width="2.2"/>')
    P(f'<text x="{xr-6:.1f}" y="{TY+100}" text-anchor="end" font-size="12.5" fill="#b1261e">perihelio real: 13 de marzo</text>')
    P(f'<text x="{xr-6:.1f}" y="{TY+116}" text-anchor="end" font-size="11" fill="#b1261e">31 días antes del centro: justo en el borde</text>')
    # cifras posteriores de Clairaut
    for fecha, et, dy in ((dt.date(1759, 4, 4), 'recalculado: 4 de abril', 0), (dt.date(1759, 3, 31), 'premio de San Petersburgo (1762): fin de marzo', 16)):
        x = tx(fecha)
        P(f'<line x1="{x:.1f}" y1="{TY+78}" x2="{x:.1f}" y2="{TY+90+dy}" stroke="#8a5508" stroke-width="1" stroke-dasharray="2 3"/>')
        P(f'<text x="{x+4:.1f}" y="{TY+100+dy}" font-size="11" fill="#8a5508">{et}</text>')
    # hitos
    hitos = [(dt.date(1758, 11, 14), 'Clairaut lee la predicción', 0),
             (dt.date(1758, 12, 25), 'Palitzsch lo ve', 1),
             (dt.date(1759, 1, 21), 'Messier lo encuentra', 0),
             (dt.date(1759, 4, 1), 'Delisle lo anuncia', 1)]
    for fecha, et, nivel in hitos:
        x = tx(fecha)
        P(f'<circle cx="{x:.1f}" cy="{TY+150}" r="4" fill="#1f3b73"/>')
        yy = TY + 195 + nivel * 18
        P(f'<line x1="{x:.1f}" y1="{TY+154}" x2="{x:.1f}" y2="{yy-12}" stroke="#1f3b73" stroke-width="0.8"/>')
        P(f'<text x="{x:.1f}" y="{yy}" text-anchor="middle" font-size="11.5" fill="#1f3b73">{fecha.strftime("%-d/%-m")}: {et}</text>')
    # Halley
    pie = [
        'Halley (1705): "volverá en 1758"; después, por Júpiter: a fines de 1758 o principios de 1759. El margen de Clairaut, "un mes",',
        'convierte un acierto de borde en un acierto; con la ventana del 15/3 al 15/5 que repiten algunas páginas, el 13 de marzo queda afuera.',
        'El cálculo lo hicieron Clairaut, Lalande y Lepaute: "más de seis meses, de la mañana a la noche, a veces hasta en la mesa" (Lalande, 1803).',
        'Clairaut publicó la teoría en 1760 sin el nombre de Lepaute.',
    ]
    for i, t in enumerate(pie):
        P(f'<text x="{X0}" y="{TY+262+i*18}" font-size="12.5" fill="#333">{t}</text>')
    P(f'<text x="{W-X0}" y="{H-16}" text-anchor="end" font-size="10.5" fill="#888">Cuaderno de tiempo libre, 25/12/2026. figura.py; datos de cometa.py y de las fuentes del cuaderno.</text>')
    P('</svg>')
    return '\n'.join(partes)

if __name__ == '__main__':
    s = svg()
    open('2026-12-25_al_borde_del_margen.svg', 'w').write(s)
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=s.encode(), write_to='2026-12-25_al_borde_del_margen.png', output_width=2000)
        print('svg y png escritos')
    except ImportError:
        print('svg escrito; para el png: pip install cairosvg')
