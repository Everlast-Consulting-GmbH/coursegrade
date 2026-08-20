#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setzt den Zeilenumbruch-Guard in jede Lektion neu ein.

Der QA-Hook vergleicht den in einer Lektion eingebauten Guard-Block byte-genau
gegen .claude/references/no-orphans.js. Wer diese Datei aendert, macht damit jede
bestehende Lektion auffaellig. Dieses Skript zieht die Aenderung nach.

    python3 scripts/sync-guard.py            Trockenlauf, zeigt nur was passieren wuerde
    python3 scripts/sync-guard.py --schreib  schreibt die Aenderungen

Erkennungsmerkmal des Guard-Blocks ist die erste Zeile des Kommentarkopfs in
no-orphans.js. Fehlt sie in einer Datei, wird die Datei gemeldet und nicht
angefasst: dort fehlt der Guard ganz, und das ist ein Fall fuer den Menschen.
"""

import io
import os
import sys

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARD_DATEI = os.path.join(WURZEL, ".claude", "references", "no-orphans.js")


def lektionen():
    for basis in ("modules", "templates"):
        wurzel = os.path.join(WURZEL, basis)
        if not os.path.isdir(wurzel):
            continue
        for ordner, _, dateien in os.walk(wurzel):
            for name in sorted(dateien):
                if name.endswith(".html") and not name.startswith("."):
                    yield os.path.join(ordner, name)


def main():
    schreiben = "--schreib" in sys.argv
    if not os.path.exists(GUARD_DATEI):
        sys.stderr.write("no-orphans.js nicht gefunden: %s\n" % GUARD_DATEI)
        return 1
    guard = io.open(GUARD_DATEI, encoding="utf-8").read().strip()
    marker = guard.split("\n")[1].strip()  # Zeile mit "ZEILENUMBRUCH-GUARD ..."

    aktuell, geaendert, ohne_guard = [], [], []
    for pfad in lektionen():
        rel = os.path.relpath(pfad, WURZEL)
        h = io.open(pfad, encoding="utf-8").read()
        if guard in h:
            aktuell.append(rel)
            continue
        if marker not in h:
            ohne_guard.append(rel)
            continue
        # Den Script-Block finden, der den Marker traegt, und komplett ersetzen
        pos = h.index(marker)
        start = h.rindex("<script>", 0, pos)
        ende = h.index("</script>", pos)
        neu = h[:start] + "<script>\n" + guard + "\n" + h[ende:]
        if schreiben:
            io.open(pfad, "w", encoding="utf-8").write(neu)
        geaendert.append(rel)

    print("aktuell:      %d" % len(aktuell))
    print("%s: %d" % ("ersetzt     " if schreiben else "zu ersetzen ", len(geaendert)))
    for r in geaendert:
        print("  " + r)
    if ohne_guard:
        print("\nOHNE GUARD (nicht angefasst, bitte von Hand pruefen): %d" % len(ohne_guard))
        for r in ohne_guard:
            print("  " + r)
    if geaendert and not schreiben:
        print("\nNichts geschrieben. Mit --schreib erneut aufrufen.")
    if schreiben and geaendert:
        print("\nJetzt die QA ueber die geaenderten Dateien laufen lassen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
