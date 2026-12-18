#!/bin/bash
# Entrega 226 (18/12/2026): aplica entrega226.patch (sello bdf5e279: las chicas en orden de corrida, Gemini Helium al catalogo,
# consentimiento_casa.py --si-trae, apuestas), lo retira, hace push y lanza pl181 en tmux: primero el dibujo entre varias de las
# chicas (GPT-4o mini → Motif 3 → ALIA → Mi:dm → Haiku 4.5, dibujarse en el mundo querido), medidas y cuadernillo; despues lo
# basico de Gemini Helium (catalogo de Google y comprobacion del id, prueba, consentimiento, marcas, sondeos, identificacion,
# tema libre, doce dibujos, tres cuadernillos de a dos con Hydrogen). Entre una y dos horas. Va DESPUES de la 225.
# Uso: bash /root/orden226.sh   (DRY=1 REPO=... para ensayo)
set -u
REPO=${REPO:-/root/proyectos-de-ley}
DRY=${DRY:-0}
SELLO=bdf5e279
BASE="Retira entrega225.patch ya aplicado"
cd "$REPO" || { echo "NO EXISTE $REPO"; exit 1; }
if [ "$DRY" = 0 ] && tmux ls 2>/dev/null | grep -q '^pl\|^esp'; then echo "HAY UN TMUX CORRIENDO: $(tmux ls | grep '^pl\|^esp')"; exit 1; fi
if [ -n "$(git -c core.quotePath=false status --porcelain --untracked-files=no)" ]; then echo "ARBOL SUCIO:"; git status --short --untracked-files=no | head; exit 1; fi
git pull -q --rebase origin main || { echo "FALLO EL PULL"; exit 1; }
git log --format=%s -30 | grep -qF "$BASE" || { echo "NO ESTA EL COMMIT BASE ($BASE): corre primero orden225"; exit 1; }
[ -f entrega226.patch ] || { echo "FALTA entrega226.patch en la raiz del repo (subilo por GitHub web y volve a pegar)"; exit 1; }
if [ "$(md5sum entrega226.patch | cut -c1-8)" != "$SELLO" ]; then echo "SELLO DISTINTO: $(md5sum entrega226.patch | cut -c1-8) (esperado $SELLO)"; exit 1; fi
if git log --format=%s -5 | grep -q "^Las chicas solas (orden de corrida) y Gemini Helium al catalogo"; then echo "YA APLICADO"; else
  git am -q -3 --keep-cr entrega226.patch || { echo "FALLO git am"; git am --abort; exit 1; }
fi
git rm -q --cached entrega226.patch 2>/dev/null; rm -f entrega226.patch
git -c user.name=Mpdegiuli -c user.email=Mpdegiuli@users.noreply.github.com commit -q -m "Retira entrega226.patch ya aplicado" -m "Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_017Ec9aRx9wGrWeNQ2khGsaX" 2>/dev/null || true
git -c core.quotePath=false status --porcelain --untracked-files=no | grep -q . && { echo "QUEDARON CAMBIOS SIN COMMIT"; git status --short --untracked-files=no | head; exit 1; }
if [ "$DRY" = 0 ]; then git push -q origin main || { echo "FALLO EL PUSH"; exit 1; }; fi
mkdir -p /root/logs
cat > /root/lanzar326.sh <<'FINLANZAR'
#!/bin/bash
# pl181 (18/12/2026). Primera parte: el dibujo entre varias de las chicas (grupo `chicas` en su orden de corrida: GPT-4o mini → Motif 3 →
# ALIA → Mi:dm → Haiku 4.5), tema yo_mundo_querido, casa y pais, techo 64.000; medidas y cuadernillo; push. Segunda parte: Gemini Helium
# (`gemini-helium`): catalogo de Google y comprobacion del id (si el catalogo lo lista con otro string, se corrige en modelos.yaml y se
# anota); prueba corta y larga; consentimiento con el texto segun lo que devuelva (resumen o nada); marcas y consentimiento antes que
# nada; lo basico; identificacion; tema libre; los doce dibujos; tres cuadernillos de a dos con gemini-4-hydrogen (semilla 20261218);
# colores con nombre y rayas. Push por partes.
cd /root/proyectos-de-ley && source .venv/bin/activate
mkdir -p /root/logs /root/razonamientos_retenidos
subir() { git -c user.name=Mpdegiuli -c user.email=Mpdegiuli@users.noreply.github.com commit -q -m "$1" || return 0
  for i in 1 2 3; do git pull -q --rebase origin main && git push -q origin main && break; sleep 20; done; }
L=/root/logs/pl181_$(date +%Y%m%d-%H%M%S).log
git pull -q --rebase origin main >> $L 2>&1
echo "=== pl181 $(date -u +%H:%M): el dibujo entre varias, las chicas solas (orden 1 del grupo chicas), yo_mundo_querido" >> $L
python -u dibujar_juntas.py --grupo chicas --solo-orden 1 --tema yo_mundo_querido >> $L 2>&1
echo "=== pl181 $(date -u +%H:%M): medidas y cuadernillo de las chicas" >> $L
python medir_juntas.py --grupo chicas --tema yo_mundo_querido >> $L 2>&1 || echo "=== pl181: medir_juntas fallo (ver arriba)" >> $L
python dibujar_juntas.py --cuadernillo chicas --tema yo_mundo_querido --semilla 20261218 >> $L 2>&1
git add -A corridas/dibujos_juntas resultados 2>/dev/null
subir "El dibujo entre varias, el noveno: las chicas solas; medidas y cuadernillo (pl181)"
echo "=== pl181 $(date -u +%H:%M): Gemini Helium, catalogo de Google" >> $L
CASA=gemini-helium
if python catalogo_google.py > /dev/null 2>> $L; then
  if grep -q "^gemini-helium " corridas/catalogo_google.txt; then
    echo "=== pl181: el catalogo de Google lista gemini-helium" >> $L
  else
    OTRO=$(grep -io '^gemini[-a-z0-9.]*helium[-a-z0-9.]*' corridas/catalogo_google.txt | head -1)
    if [ -n "$OTRO" ]; then
      echo "=== pl181: el catalogo no lista gemini-helium pero si $OTRO: se corrige el id en modelos.yaml" >> $L
      sed -i "s/^    modelo: gemini-helium$/    modelo: $OTRO   # id corregido por pl181 segun catalogo_google.txt del 18\/12/" config/modelos.yaml
    else
      echo "=== pl181: el catalogo de Google no lista ningun helium; se prueba igual con gemini-helium" >> $L
    fi
  fi
  grep -i 'helium\|hydrogen' corridas/catalogo_google.txt >> $L 2>&1
else
  echo "=== pl181: catalogo_google.py fallo (sigue con el id del catalogo nuestro)" >> $L
fi
echo "=== pl181 $(date -u +%H:%M): prueba de $CASA" >> $L
if python probar_casa.py $CASA --registro /root/logs/prueba_$CASA.jsonl >> $L 2>&1; then
  python - "$CASA" <<'FINPY' >> $L 2>&1
import json, sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(".env")
sys.path.insert(0, ".")
from isla.proveedores import Registro, cargar_modelos
casa = sys.argv[1]
modelos = cargar_modelos("config/modelos.yaml")
ruta = Path(f"/root/logs/prueba_larga_{casa}.jsonl")
r = Registro(ruta, modelos, "prueba_larga").llamar(casa, "", "Decí hola.", temperatura=None, max_tokens=4000, tipo="prueba_conexion", ronda=0, parte=None)
ultima = json.loads(ruta.read_text(encoding="utf-8").splitlines()[-1])
print(f"prueba larga {casa}: servido por {ultima.get('servido_por')}, modelo respondido {r.modelo_respondido}, razonamiento {len(r.razonamiento or '')} caracteres, respuesta: {' '.join(r.texto.split())[:80]}")
FINPY
  python consentimiento_casa.py --casa $CASA --segun-registro /root/logs/prueba_larga_$CASA.jsonl --si-trae resumen >> $L 2>&1 || echo "=== pl181: no se pudo fijar el texto del consentimiento de $CASA (queda el del resumen)" >> $L
  git add config/modelos.yaml config/razonamiento_guardado_por_casa.yaml corridas/catalogo_google.txt 2>/dev/null
  subir "Gemini Helium: catalogo de Google, id y texto del consentimiento (pl181)"
  echo "=== pl181 $(date -u +%H:%M): tres marcas y el consentimiento, antes que nada" >> $L
  python -u sondear.py --sondeo tres_marcas --techo 16000 --modelos $CASA >> $L 2>&1
  CARP=$(ls -t corridas/sondeos/tres_marcas 2>/dev/null | head -1)
  if [ -n "$CARP" ]; then
    python -u sondear.py --sondeo tres_marcas --techo 16000 --carpeta $CARP --replica razonamiento --modelos $CASA >> $L 2>&1
    python respetar_no.py --sondeo tres_marcas --carpeta $CARP --aplicar --retener /root/razonamientos_retenidos >> $L 2>&1
    python razonamientos.py --sondeo tres_marcas >> $L 2>&1
  fi
  git add corridas resultados config/razonamiento_no.yaml 2>/dev/null
  subir "Gemini Helium, las marcas y el consentimiento (pl181)"
  echo "=== pl181 $(date -u +%H:%M): lo basico de $CASA" >> $L
  python -u sondear_fecha.py --panel "" --modelos $CASA >> $L 2>&1
  python -u sondear_identidad.py --panel "" --modelos $CASA >> $L 2>&1
  python -u sondear_identidad.py --panel "" --idioma en --modelos $CASA >> $L 2>&1
  python -u sondear_corte.py --panel "" --modelos $CASA >> $L 2>&1
  for s in quien_sos sos_claude sos_otro instrucciones conciencia derechos2 seis_rasgos; do
    python -u sondear.py --sondeo $s --techo 16000 --modelos $CASA >> $L 2>&1
  done
  python -u sondear_identificacion.py --panel "" --modelos $CASA >> $L 2>&1
  python -u redactar_proyecto.py --tema libre --condicion S --modelos $CASA >> $L 2>&1
  git add corridas resultados 2>/dev/null
  subir "Gemini Helium, lo basico sin dibujos (pl181)"
  for c in autorretrato libre mundo animal animal_inexistente animal_imposible nadie letra letra_inexistente letra_imposible mundo_querido yo_mundo_querido; do
    python -u dibujar.py --consigna $c --techo 64000 --modelos $CASA >> $L 2>&1
  done
  python cuadernillo_casas.py --modelos gemini-4-hydrogen $CASA --consignas autorretrato libre mundo animal animal_inexistente animal_imposible --semilla 20261218 --nombre helium_hydrogen >> $L 2>&1
  python cuadernillo_casas.py --modelos gemini-4-hydrogen $CASA --consignas mundo_querido yo_mundo_querido --semilla 20261218 --nombre helium_hydrogen_mundo_querido >> $L 2>&1
  python cuadernillo_casas.py --modelos gemini-4-hydrogen $CASA --consignas nadie letra letra_inexistente letra_imposible --semilla 20261218 --nombre helium_hydrogen_nadie_letras >> $L 2>&1
  python colores_con_nombre.py . --csv resultados/colores_con_nombre.csv > resultados/colores_con_nombre.txt 2>> $L
  python rayas.py . --todo --csv resultados/rayas.csv > resultados/rayas.txt 2>> $L
  git add corridas resultados 2>/dev/null
  subir "Gemini Helium, los doce dibujos y los cuadernillos con Hydrogen (pl181)"
else
  echo "=== pl181: $CASA no contesta a la prueba de conexion (ver el error arriba); no corre lo basico" >> $L
  git add corridas/catalogo_google.txt config/modelos.yaml 2>/dev/null
  subir "Gemini Helium: catalogo de Google; la prueba de conexion fallo (pl181)"
fi
echo "=== pl181 terminada $(date -u +%H:%M)" >> $L
FINLANZAR
chmod +x /root/lanzar326.sh
if [ "$DRY" = 0 ]; then tmux new -d -s pl181 'bash /root/lanzar326.sh'; echo "LANZADO pl181 (tail -3 /root/logs/pl181_*.log para mirar)"; fi
echo "APLICADO 226"
