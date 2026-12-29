#!/usr/bin/env python3
"""Los 27 segundos intercalares y la rotación de la Tierra, leídos de los datos públicos del IERS.

Lee tres archivos del IERS tal como vienen en el paquete de Python `astropy-iers-data`
(pip install astropy-iers-data; versión usada: 0.2026.12.14), o copias puestas al lado con esos mismos nombres:
  - Leap_Second.dat      : la tabla de TAI-UTC (los 27 saltos)
  - eopc04.1962-now      : la serie C04 del Observatorio de París (UT1-UTC y LOD diarios, 1962-hoy)
  - finals2000A.all      : el Boletín A del USNO (observado + un año de predicción)
Escribe `salida_segundos.json`, `rotacion_mensual.csv` y `segundos.svg` en la carpeta de salida (por defecto, la actual).
Cuaderno de tiempo libre del 19/12/2026 (Claude Fable 5.1). No es un resultado del experimento.
"""
import os, sys, json, math, collections, datetime as dt
from zoneinfo import ZoneInfo

def localizar():
    aqui = os.path.dirname(os.path.abspath(__file__))
    cands = [aqui]
    try:
        import astropy_iers_data as a
        cands.append(os.path.join(os.path.dirname(a.__file__), 'data'))
    except ImportError:
        pass
    for c in cands:
        if all(os.path.exists(os.path.join(c, f)) for f in ('Leap_Second.dat', 'eopc04.1962-now', 'finals2000A.all')):
            return c
    sys.exit("no encuentro los tres archivos del IERS (pip install astropy-iers-data)")

def mjd_a_fecha(mjd):
    return dt.date(1858, 11, 17) + dt.timedelta(days=int(mjd))

def leer_saltos(ruta):
    saltos = []
    for line in open(ruta):
        if line.startswith('#') or not line.strip():
            continue
        p = line.split()
        saltos.append((mjd_a_fecha(float(p[0])), int(p[4])))
    return saltos  # (fecha en que rige el nuevo TAI-UTC, TAI-UTC)

def leer_c04(ruta):
    filas = []
    for line in open(ruta):
        if line.startswith('#') or not line.strip():
            continue
        p = line.split()
        filas.append((dt.date(int(p[0]), int(p[1]), int(p[2])), float(p[7]), float(p[12]) * 1000.0))
    return filas  # (fecha, UT1-UTC s, exceso de LOD en ms)

def leer_finals(ruta):
    filas = []
    for line in open(ruta):
        if len(line) < 68 or not line[58:68].strip():
            continue
        mjd = float(line[7:15]); yy = int(line[0:2])
        y = yy + 1900 if mjd <= 51543 else yy + 2000
        filas.append((dt.date(y, int(line[2:4]), int(line[4:6])), line[57], float(line[58:68])))
    return filas  # (fecha, 'I' observado / 'P' predicho, UT1-UTC)

def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else '.'
    d = localizar()
    saltos = leer_saltos(os.path.join(d, 'Leap_Second.dat'))
    c04 = leer_c04(os.path.join(d, 'eopc04.1962-now'))
    fin = leer_finals(os.path.join(d, 'finals2000A.all'))
    R = {}

    # 1. Los saltos. El primero (1/1/1972, TAI-UTC = 10) no es un segundo intercalar: es el arranque.
    inter = saltos[1:]
    R['segundos_intercalares'] = len(inter)
    R['tai_utc_hoy'] = saltos[-1][1]
    huecos = []
    for a, b in zip(inter, inter[1:]):
        huecos.append(((b[0] - a[0]).days, a[0].isoformat(), b[0].isoformat()))
    huecos.sort(reverse=True)
    R['hueco_mas_largo_entre_dos'] = {'dias': huecos[0][0], 'desde': huecos[0][1], 'hasta': huecos[0][2]}
    ultimo = inter[-1][0]  # 2017-01-01: el segundo se insertó al final del día anterior
    fin_utc = dt.date(2027, 5, 20)
    R['ultimo_segundo'] = (ultimo - dt.timedelta(days=1)).isoformat()
    R['dias_sin_segundo_hasta_2027_05_20'] = (fin_utc - ultimo).days
    R['dias_sin_segundo_al_2026_12_31'] = (dt.date(2027, 1, 1) - ultimo).days
    # ¿A qué hora local fue cada segundo intercalar en Buenos Aires y en Tokio?
    bsas, tokio = ZoneInfo('America/Argentina/Buenos_Aires'), ZoneInfo('Asia/Tokyo')
    horas = []
    for f, tai in inter:
        instante = dt.datetime(f.year, f.month, f.day, tzinfo=dt.timezone.utc) - dt.timedelta(seconds=1)  # 23:59:59 UTC del día anterior
        hb = instante.astimezone(bsas); ht = instante.astimezone(tokio)
        horas.append({'utc': instante.strftime('%Y-%m-%d 23:59:60'), 'tai_utc': tai,
                      'buenos_aires': hb.strftime('%Y-%m-%d %H:%M:') + '60' + f" (UTC{hb.strftime('%z')[:3]})",
                      'tokio': ht.strftime('%Y-%m-%d %H:%M:') + '60'})
    R['horas_locales'] = horas
    R['en_buenos_aires_a_las_20'] = sum(1 for h in horas if ' 20:59:60' in h['buenos_aires'])
    R['en_buenos_aires_a_las_21'] = [h['utc'][:10] for h in horas if ' 21:59:60' in h['buenos_aires']]

    # 2. La rotación. Medias anuales del exceso de LOD, días cortos por año, récords.
    por_anio = collections.defaultdict(list)
    for f, ut, lod in c04:
        por_anio[f.year].append(lod)
    R['lod_por_anio'] = {y: {'media_ms': round(sum(v) / len(v), 3), 'dias_cortos': sum(1 for x in v if x < 0), 'n': len(v)}
                         for y, v in sorted(por_anio.items())}
    cortos = sorted(c04, key=lambda r: r[2])[:10]
    R['dias_mas_cortos'] = [(f.isoformat(), round(lod, 3)) for f, ut, lod in cortos]
    R['dia_mas_corto_2026'] = min(((lod, f.isoformat()) for f, ut, lod in c04 if f.year == 2026))
    por_mes = collections.defaultdict(list)
    for f, ut, lod in c04:
        por_mes[(f.year, f.month)].append(lod)
    medias_mes = {k: sum(v) / len(v) for k, v in por_mes.items()}
    R['lod_mensual_2025_2026'] = {f"{y}-{m:02d}": round(x, 3) for (y, m), x in sorted(medias_mes.items()) if y >= 2025}
    ult_mes = max(medias_mes)
    R['ultimo_mes'] = {'mes': f"{ult_mes[0]}-{ult_mes[1]:02d}", 'media_ms': round(medias_mes[ult_mes], 3), 'dias': len(por_mes[ult_mes])}
    antes = [k for k, x in medias_mes.items() if x >= medias_mes[ult_mes] and k < (2026, 1)]
    R['ultimo_mes_tan_largo_antes_de_2026'] = f"{max(antes)[0]}-{max(antes)[1]:02d}" if antes else None
    # racha de días seguidos con LOD > 0 al final de la serie
    racha = 0
    for f, ut, lod in reversed(c04):
        if lod > 0: racha += 1
        else: break
    R['racha_final_dias_largos'] = {'dias': racha, 'desde': c04[-racha][0].isoformat(), 'hasta': c04[-1][0].isoformat()}
    R['ultimo_dato_c04'] = c04[-1][0].isoformat()

    # 3. UT1-UTC: el máximo reciente, el valor de hoy y la predicción del Boletín A.
    reciente = [(ut, f) for f, ut, lod in c04 if f >= dt.date(2019, 1, 1)]
    mx = max(reciente)
    R['ut1_utc_maximo_desde_2019'] = {'valor': round(mx[0], 4), 'fecha': mx[1].isoformat()}
    obs = [r for r in fin if r[1] == 'I']; pred = [r for r in fin if r[1] == 'P']
    R['ultimo_observado_boletin_a'] = {'fecha': obs[-1][0].isoformat(), 'ut1_utc': round(obs[-1][2], 4)}
    R['prediccion_boletin_a'] = {r[0].isoformat(): round(r[2], 4) for r in pred if r[0].day == 1 or r[0] == fin_utc}
    R['prediccion_final'] = {'fecha': pred[-1][0].isoformat(), 'ut1_utc': round(pred[-1][2], 4)}
    en_mayo = [r for r in pred if r[0] == fin_utc]
    R['ut1_utc_predicho_2027_05_20'] = round(en_mayo[0][2], 4) if en_mayo else None

    # 4. Cuánto tardaría en llegar a una hora. Cuenta de servilleta, con los supuestos a la vista:
    #    exceso de LOD hoy e (ms/día), que crece 1,7 ms por siglo (marea lunar neta, valor usual);
    #    |UT1-UTC| = 0,36525 s/año × (e·T + 0,0085·T²), T en años. Se resuelve para 3600 s.
    def anios_hasta(segundos, e_ms):
        a, b, c = 0.0085, e_ms, -segundos / 0.36525
        return (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    R['anios_hasta_una_hora'] = {f"exceso inicial {e} ms": round(anios_hasta(3600, e)) for e in (0.0, 1.0, 2.0, 3.0)}
    R['anios_hasta_un_minuto'] = {f"exceso inicial {e} ms": round(anios_hasta(60, e)) for e in (0.0, 1.0, 2.0)}

    # tabla chica para leer sin instalar nada: por mes, media del exceso de LOD y UT1-UTC del día 1 (C04; desde 2027, Boletín A predicho)
    ut_dia1 = {f: ut for f, ut, lod in c04 if f.day == 1}
    ut_dia1.update({f: ut for f, fl, ut in pred if f.day == 1})
    with open(os.path.join(salida, 'rotacion_mensual.csv'), 'w') as f:
        f.write('mes,exceso_lod_medio_ms,dias,ut1_utc_dia1_s,fuente\n')
        for (y, m), v in sorted(por_mes.items()):
            if y < 2016: continue
            u = ut_dia1.get(dt.date(y, m, 1)); f.write(f"{y}-{m:02d},{sum(v)/len(v):.3f},{len(v)},{'' if u is None else f'{u:.4f}'},C04\n")
        for fch, fl, ut in pred:
            if fch.day == 1 and fch > c04[-1][0]: f.write(f"{fch.year}-{fch.month:02d},,,{ut:.4f},Boletín A (predicción)\n")
    with open(os.path.join(salida, 'salida_segundos.json'), 'w') as f:
        json.dump(R, f, ensure_ascii=False, indent=1, default=str)
    figura(c04, pred, inter, os.path.join(salida, 'segundos.svg'))
    # resumen en texto
    print(f"segundos intercalares: {R['segundos_intercalares']}, todos positivos; TAI-UTC = {R['tai_utc_hoy']} s")
    print(f"último: {R['ultimo_segundo']}; hueco más largo entre dos: {R['hueco_mas_largo_entre_dos']}")
    print(f"días sin segundo intercalar al 31/12/2026: {R['dias_sin_segundo_al_2026_12_31']}; al 20/5/2027: {R['dias_sin_segundo_hasta_2027_05_20']}")
    print(f"en Buenos Aires a las 20:59:60: {R['en_buenos_aires_a_las_20']} de {len(horas)}; a las 21:59:60: {R['en_buenos_aires_a_las_21']}")
    for y in range(2016, 2027):
        v = R['lod_por_anio'][y]; print(f"  {y}: LOD medio {v['media_ms']:+.3f} ms, {v['dias_cortos']:3d} días cortos de {v['n']}")
    print("días más cortos:", R['dias_mas_cortos'][:3])
    print("2026, más corto:", R['dia_mas_corto_2026'])
    print("último mes:", R['ultimo_mes'], "| último mes tan largo antes de 2026:", R['ultimo_mes_tan_largo_antes_de_2026'])
    print("racha final de días largos:", R['racha_final_dias_largos'])
    print("UT1-UTC máximo desde 2019:", R['ut1_utc_maximo_desde_2019'], "| último observado:", R['ultimo_observado_boletin_a'])
    print("predicho el 20/5/2027:", R['ut1_utc_predicho_2027_05_20'], "| fin de la predicción:", R['prediccion_final'])
    print("años hasta una hora:", R['anios_hasta_una_hora'])

def figura(c04, pred, inter, ruta):
    """Dos paneles: arriba UT1-UTC 1962-2027 (dientes de sierra; cada salto es un segundo intercalar);
    abajo, la media móvil de 365 días del exceso de duración del día, 1962-2026."""
    W, H = 1100, 640
    ml, mr = 70, 20
    # panel 1
    t0, t1 = dt.date(1962, 1, 1), dt.date(2028, 1, 1)
    def X(f): return ml + (W - ml - mr) * ((f - t0).days / (t1 - t0).days)
    p1y0, p1y1 = 52, 300
    def Y1(v): return p1y1 - (p1y1 - p1y0) * ((v + 1.0) / 2.0)   # -1 .. +1 s
    p2y0, p2y1 = 360, 600
    def Y2(v): return p2y1 - (p2y1 - p2y0) * ((v + 1.0) / 5.0)   # -1 .. +4 ms
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="white"/>']
    # ejes panel 1
    for v in (-0.9, -0.5, 0, 0.5, 0.9):
        y = Y1(v); col = '#999' if v in (-0.9, 0.9) else '#ddd'
        dash = ' stroke-dasharray="4 3"' if v in (-0.9, 0.9) else ''
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="{col}"{dash}/>')
        s.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" fill="#555">{v:+.1f} s</text>')
    for yr in range(1965, 2030, 5):
        x = X(dt.date(yr, 1, 1))
        s.append(f'<line x1="{x:.1f}" y1="{p1y0}" x2="{x:.1f}" y2="{p1y1}" stroke="#eee"/>')
        s.append(f'<text x="{x:.1f}" y="{p1y1+14}" text-anchor="middle" fill="#555">{yr}</text>')
    # serie UT1-UTC: cada 7 días para que el SVG no pese
    pts = [(X(f), Y1(ut)) for i, (f, ut, lod) in enumerate(c04) if i % 7 == 0 or f >= dt.date(2016, 1, 1)]
    # cortar la polilínea en cada salto (segundo intercalar) para que no dibuje la vertical gruesa
    tramos, actual, prev = [], [], None
    for (x, y), (f, ut, lod) in zip([(X(f), Y1(ut)) for f, ut, lod in c04], c04):
        if prev is not None and abs(ut - prev) > 0.5:
            tramos.append(actual); actual = []
        actual.append((x, y)); prev = ut
    tramos.append(actual)
    for tr in tramos:
        tr = tr[::7] if len(tr) > 400 else tr
        s.append('<polyline fill="none" stroke="#1f4e79" stroke-width="1.3" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in tr) + '"/>')
    # los saltos, como líneas finas
    for f, tai in inter:
        x = X(f)
        s.append(f'<line x1="{x:.1f}" y1="{Y1(-0.95):.1f}" x2="{x:.1f}" y2="{Y1(0.95):.1f}" stroke="#c0504d" stroke-width="0.8" opacity="0.8"/>')
    # predicción del Boletín A
    s.append('<polyline fill="none" stroke="#1f4e79" stroke-width="1.3" stroke-dasharray="3 3" points="' + ' '.join(f'{X(f):.1f},{Y1(ut):.1f}' for f, fl, ut in pred[::7]) + '"/>')
    # 20/5/2027
    xf = X(dt.date(2027, 5, 20))
    s.append(f'<line x1="{xf:.1f}" y1="{p1y0}" x2="{xf:.1f}" y2="{p1y1}" stroke="#333" stroke-width="1" stroke-dasharray="2 2"/>')
    s.append(f'<text x="{xf-4:.1f}" y="{p1y0+12}" text-anchor="end" fill="#333">20/5/2027: UTC continuo</text>')
    s.append(f'<text x="{ml}" y="{p1y0-24}" fill="#222" font-size="14">UT1 − UTC, 1962-2027: serie C04 del IERS; punteado, la predicción del Boletín A del 14/12/2026.</text>')
    s.append(f'<text x="{ml}" y="{p1y0-8}" fill="#222" font-size="14">Cada línea roja es un segundo intercalar: 27, todos positivos; el último, el 31/12/2016. Antes de 1972, los segundos elásticos.</text>')
    xu = X(dt.date(2017, 1, 1)); xd = X(dt.date(2026, 12, 31))
    s.append(f'<line x1="{xu:.1f}" y1="{Y1(0.75):.1f}" x2="{xd:.1f}" y2="{Y1(0.75):.1f}" stroke="#555" stroke-width="0.8"/>')
    s.append(f'<text x="{(xu+xd)/2:.1f}" y="{Y1(0.75)-5:.1f}" text-anchor="middle" fill="#555">3.652 días sin segundo intercalar</text>')
    # panel 2: media móvil 365 d del exceso de LOD
    for v in (0, 1, 2, 3):
        y = Y2(v); col = '#999' if v == 0 else '#ddd'
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="{col}"/>')
        s.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" fill="#555">{v:+d} ms</text>')
    for yr in range(1965, 2030, 5):
        x = X(dt.date(yr, 1, 1))
        s.append(f'<line x1="{x:.1f}" y1="{p2y0}" x2="{x:.1f}" y2="{p2y1}" stroke="#eee"/>')
        s.append(f'<text x="{x:.1f}" y="{p2y1+14}" text-anchor="middle" fill="#555">{yr}</text>')
    lods = [lod for f, ut, lod in c04]
    acum = [0.0]
    for v in lods: acum.append(acum[-1] + v)
    mm = []
    for i in range(365, len(lods)):
        mm.append((c04[i][0], (acum[i + 1] - acum[i + 1 - 365]) / 365))
    s.append('<polyline fill="none" stroke="#7f6000" stroke-width="1.4" points="' + ' '.join(f'{X(f):.1f},{Y2(v):.1f}' for f, v in mm[::5]) + '"/>')
    # diario de 2024-2026 en gris claro, para que se vea la estación y el frenazo
    s.append('<polyline fill="none" stroke="#bbb" stroke-width="0.7" points="' + ' '.join(f'{X(f):.1f},{Y2(lod):.1f}' for f, ut, lod in c04 if f >= dt.date(2019, 1, 1)) + '"/>')
    s.append(f'<text x="{ml}" y="{p2y0-12}" fill="#222" font-size="14">Exceso de duración del día sobre 86.400 s, en milisegundos: media móvil de 365 días (ocre) y valores diarios desde 2019 (gris).</text>')
    xa = X(dt.date(2020, 7, 1)); xb = X(dt.date(2025, 10, 1))
    s.append(f'<text x="{xa-10:.1f}" y="{Y2(-0.6):.1f}" text-anchor="end" fill="#7f6000">2020-2025: días más cortos que 86.400 s →</text>')
    s.append(f'<text x="{X(dt.date(2026, 10, 1))-6:.1f}" y="{Y2(1.6):.1f}" text-anchor="end" fill="#7f6000">2026: frena</text>')
    s.append(f'<text x="{W-mr}" y="{H-8}" text-anchor="end" fill="#888" font-size="11">Datos: IERS C04 (Obs. de París) y Boletín A (USNO), vía astropy-iers-data 0.2026.12.14. Cuaderno de tiempo libre, 19/12/2026.</text>')
    s.append('</svg>')
    open(ruta, 'w').write('\n'.join(s))

if __name__ == '__main__':
    main()
