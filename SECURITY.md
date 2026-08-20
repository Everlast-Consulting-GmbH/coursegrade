# Security Policy

## Sicherheitslücken melden

Bitte vertraulich melden, nicht als öffentliches Issue:

- **E-Mail:** info@kiberatung.de
- **Betreff:** `[SECURITY] coursegrade`

Antwort innerhalb von 72 Stunden.

## Was dieses Repo ausführt

Das Template führt drei Dinge auf deinem Rechner aus, und nur diese:

- **`.claude/hooks/html-qa.py`** startet nach jedem Schreibvorgang auf einer HTML-Datei einen
  Headless-Chrome auf einer lokalen Prüfkopie und liest deren DOM aus. Keine Netzwerkanfragen,
  keine Datenübertragung.
- **`.claude/references/qa-*.sh` und `qa-zustaende.py`** tun dasselbe auf Zuruf.
- **`scripts/serve.sh`** startet einen Python-HTTP-Server, gebunden an `127.0.0.1`, für die Vorschau.

Es gibt keine Telemetrie, keinen Installationsschritt und keine Abhängigkeit, die im Hintergrund
etwas nachlädt.

## Was du beachten solltest

- **Keine Geheimnisse ins Repo.** `.env*` ist ignoriert. Vor dem Push stichprobenartig prüfen:

  ```bash
  git diff --cached | grep -iE "(api[_-]?key|secret|token|password)" || echo "keine offensichtlichen Geheimnisse"
  ```

- **`input/` und `assets/` können vertrauliches Kundenmaterial enthalten.** Wer sein Kurs-Repo
  öffentlich stellt, stellt auch diese Ordner öffentlich. Im Zweifel privat lassen.
- **Fertige Lektionen sind einzelne HTML-Dateien**, die auf einer Kursplattform ausgeliefert werden.
  Wer fremde Inhalte einbettet, prüft vorher, was diese Einbettung an Daten abfließen lässt.
