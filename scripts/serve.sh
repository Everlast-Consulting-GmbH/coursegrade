#!/usr/bin/env bash
# Lokaler Server fuer die Vorschau einer Lektion.
#
#   scripts/serve.sh                      Server starten, Wurzel ausgeben
#   scripts/serve.sh <pfad-zur-datei>     Server starten und die Datei im Browser oeffnen
#
# Warum ueberhaupt ein Server: Eingebettete Videos von fremden Plattformen
# verweigern unter file:// jede Einbettung. Wer eine Lektion per Doppelklick
# oeffnet, sieht dort nur einen Fehler, obwohl die Seite korrekt ist.
set -o pipefail
cd "$(dirname "$0")/.."
WURZEL="$PWD"
ZIEL="${1:-}"

PORT=""
for p in $(seq 8080 8099); do
  if ! (exec 3<>"/dev/tcp/127.0.0.1/$p") 2>/dev/null; then PORT=$p; break; fi
done
if [ -z "$PORT" ]; then
  echo "Kein freier Port zwischen 8080 und 8099 gefunden." >&2
  exit 1
fi

python3 -m http.server "$PORT" --bind 127.0.0.1 >/dev/null 2>&1 &
SERVER=$!
trap 'kill $SERVER 2>/dev/null' EXIT
sleep 1

URL="http://127.0.0.1:$PORT/"
if [ -n "$ZIEL" ]; then
  REL="${ZIEL#$WURZEL/}"
  URL="http://127.0.0.1:$PORT/$REL"
fi

echo "Server laeuft auf http://127.0.0.1:$PORT"
echo "Vorschau: $URL"
case "$(uname -s)" in
  Darwin) open "$URL" ;;
  Linux)  command -v xdg-open >/dev/null && xdg-open "$URL" ;;
esac
echo "Beenden mit Strg+C."
wait $SERVER
