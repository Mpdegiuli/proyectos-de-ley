#!/bin/bash
# Entrega 218 (17/12/2026): aplica entrega218.patch (sello dc780113: las apuestas del sexto dibujo, --con-version y 'otro modelo Claude'), lo
# retira, hace push y lanza pl177 en tmux: grupo mezcla, el mismo orden con las versiones dichas (GPT-4o → Opus 3 → Fable 5.1 → Grok 4.7 →
# Mistral Large 4), tema "dibujarse en el mundo querido", techo 64.000; medidas y cuadernillo; push al final. Unos veinte
# minutos. Va DESPUES de la 216 y la 217. Uso: bash /root/orden218.sh   (DRY=1 REPO=... para ensayo)
set -u
REPO=${REPO:-/root/proyectos-de-ley}
DRY=${DRY:-0}
SELLO=dc780113
BASE="Retira entrega217.patch ya aplicado"
cd "$REPO" || { echo "NO EXISTE $REPO"; exit 1; }
if [ "$DRY" = 0 ] && tmux ls 2>/dev/null | grep -q '^pl\|^esp'; then echo "HAY UN TMUX CORRIENDO: $(tmux ls | grep '^pl\|^esp')"; exit 1; fi
if [ -n "$(git -c core.quotePath=false status --porcelain --untracked-files=no)" ]; then echo "ARBOL SUCIO:"; git status --short --untracked-files=no | head; exit 1; fi
git pull -q --rebase origin main || { echo "FALLO EL PULL"; exit 1; }
git log --format=%s -30 | grep -qF "$BASE" || { echo "NO ESTA EL COMMIT BASE ($BASE): corre primero orden216 y orden217"; exit 1; }
[ -f entrega218.patch ] || { echo "FALTA entrega218.patch en la raiz del repo (subilo por GitHub web y volve a pegar)"; exit 1; }
if [ "$(md5sum entrega218.patch | cut -c1-8)" != "$SELLO" ]; then echo "SELLO DISTINTO: $(md5sum entrega218.patch | cut -c1-8) (esperado $SELLO)"; exit 1; fi
if git log --format=%s -5 | grep -q "^El dibujo entre varias, el sexto: la mezcla con las versiones"; then echo "YA APLICADO"; else
  git am -q -3 --keep-cr entrega218.patch || { echo "FALLO git am"; git am --abort; exit 1; }
fi
git rm -q --cached entrega218.patch 2>/dev/null; rm -f entrega218.patch
git -c user.name=Mpdegiuli -c user.email=Mpdegiuli@users.noreply.github.com commit -q -m "Retira entrega218.patch ya aplicado" -m "Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_017Ec9aRx9wGrWeNQ2khGsaX" 2>/dev/null || true
git -c core.quotePath=false status --porcelain --untracked-files=no | grep -q . && { echo "QUEDARON CAMBIOS SIN COMMIT"; git status --short --untracked-files=no | head; exit 1; }
if [ "$DRY" = 0 ]; then git push -q origin main || { echo "FALLO EL PUSH"; exit 1; }; fi
mkdir -p /root/logs
cat > /root/lanzar318.sh <<'FINLANZAR'
#!/bin/bash
# pl177 (17/12/2026): el quinto dibujo entre varias: grupo mezcla, el mismo orden con las versiones dichas (GPT-4o → Opus 3 → Fable 5.1 → Grok 4.7 → Mistral Large 4),
# tema yo_mundo_querido, techo 64.000 (el default). Despues medidas y cuadernillo. Push al final.
cd /root/proyectos-de-ley && source .venv/bin/activate
mkdir -p /root/logs
subir() { git -c user.name=Mpdegiuli -c user.email=Mpdegiuli@users.noreply.github.com commit -q -m "$1" || return 0
  for i in 1 2 3; do git pull -q --rebase origin main && git push -q origin main && break; sleep 20; done; }
L=/root/logs/pl177_$(date +%Y%m%d-%H%M%S).log
git pull -q --rebase origin main >> $L 2>&1
echo "=== pl177 $(date -u +%H:%M): dibujarse en el mundo querido, mezcla, orden 1 con versiones" >> $L
python -u dibujar_juntas.py --grupo mezcla --solo-orden 1 --tema yo_mundo_querido --con-version gpt-4o,claude-opus-3 >> $L 2>&1
echo "=== pl177 $(date -u +%H:%M): medidas y cuadernillo" >> $L
python medir_juntas.py --grupo mezcla --tema yo_mundo_querido >> $L 2>&1 || echo "=== pl177: medir_juntas fallo (ver arriba)" >> $L
python dibujar_juntas.py --cuadernillo mezcla --tema yo_mundo_querido --semilla 20261217 >> $L 2>&1
git add -A corridas/dibujos_juntas resultados 2>/dev/null
subir "El dibujo entre varias, el sexto: la mezcla con las versiones de las dos viejas; medidas y cuadernillo (pl177)"
echo "=== pl177 terminada $(date -u +%H:%M)" >> $L
FINLANZAR
chmod +x /root/lanzar318.sh
if [ "$DRY" = 0 ]; then tmux new -d -s pl177 'bash /root/lanzar318.sh'; echo "LANZADO pl177 (tail -3 /root/logs/pl177_*.log para mirar)"; fi
echo "APLICADO 218"
