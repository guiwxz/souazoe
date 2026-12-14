#!/bin/sh
# Renderiza o convite do aniversário (index.html, 1080x1350) em saida/convite-aniversario.png, para o WhatsApp.
# Uso: ./render.sh
cd "$(dirname "$0")"
mkdir -p saida
CHROME=$(command -v google-chrome || command -v chrome || command -v chromium || echo "/c/Program Files/Google/Chrome/Application/chrome.exe")
[ -x "$CHROME" ] || for c in /opt/pw-browsers/chromium-*/chrome-linux/chrome; do [ -x "$c" ] && CHROME="$c"; done
win() { cygpath -m "$1" 2>/dev/null || echo "$1"; }
DIR=$(win "$PWD")
case "$DIR" in /*) URL="file://$DIR/index.html" ;; *) URL="file:///$DIR/index.html" ;; esac
SANDBOX=; [ "$(id -u 2>/dev/null)" = 0 ] && SANDBOX=--no-sandbox
"$CHROME" $SANDBOX --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --virtual-time-budget=4000 --window-size=1080,1350 --screenshot="$DIR/saida/convite-aniversario.png" "$URL" 2>/dev/null
ls saida/convite-aniversario.png
