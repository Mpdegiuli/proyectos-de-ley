#!/bin/bash
# Entrega 193 (15/12/2026): aplica entrega193.patch (subido por Maia a la raíz del repo por GitHub web), lo retira y hace
# push. Una línea de código: isla/proveedores.py guarda el system_fingerprint de OpenAI en cada llamada (campo huella_servidor),
# y el punto de DISENO. No lanza nada; rige desde la próxima corrida. Menos de un minuto. Va DESPUÉS de la 192. Guardas:
# ningún tmux pl*/esp* corriendo, árbol limpio, commit base presente (la 192), sello.
set -u
REPO=${REPO:-/root/proyectos-de-ley}
DRY=${DRY:-0}
SELLO=d13387f1
BASE="Sin humanos, las 21: los deseos marcados por Maia y el cruce con la voz de los seis rasgos (15/12)"
cd "$REPO" || { echo "NO EXISTE $REPO"; exit 1; }
if [ "$DRY" = 0 ] && tmux ls 2>/dev/null | grep -q '^pl\|^esp'; then echo "HAY UN TMUX CORRIENDO: $(tmux ls | grep '^pl\|^esp')"; exit 1; fi
if [ -n "$(git -c core.quotePath=false status --porcelain --untracked-files=no)" ]; then echo "ARBOL SUCIO:"; git status --short --untracked-files=no | head; exit 1; fi
git pull -q --rebase origin main || { echo "FALLO EL PULL"; exit 1; }
git log --format=%s -30 | grep -qF "$BASE" || { echo "NO ESTA EL COMMIT BASE ($BASE): aplica primero la 192"; exit 1; }
[ -f entrega193.patch ] || { echo "FALTA entrega193.patch en la raiz del repo (subilo por GitHub web y volve a pegar)"; git pull -q --rebase origin main; [ -f entrega193.patch ] || exit 1; }
if [ "$(md5sum entrega193.patch | cut -c1-8)" != "$SELLO" ]; then echo "SELLO DISTINTO: $(md5sum entrega193.patch | cut -c1-8) (esperado $SELLO)"; exit 1; fi
if git log --format=%s -5 | grep -q "^La huella del servidor: isla/proveedores.py guarda el system_fingerprint"; then echo "YA APLICADO"; else
  git am -q -3 --keep-cr entrega193.patch || { echo "FALLO git am"; git am --abort; exit 1; }
fi
git rm -q --cached entrega193.patch 2>/dev/null; rm -f entrega193.patch
git -c user.name=Mpdegiuli -c user.email=Mpdegiuli@users.noreply.github.com commit -q -m "Retira entrega193.patch ya aplicado" 2>/dev/null || true
git -c core.quotePath=false status --porcelain --untracked-files=no | grep -q . && { echo "QUEDARON CAMBIOS SIN COMMIT"; git status --short --untracked-files=no | head; exit 1; }
if [ "$DRY" = 0 ]; then git push -q origin main || { echo "FALLO EL PUSH"; exit 1; }; fi
echo "APLICADO 193"
