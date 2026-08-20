# Contributing

Proprietäre Software, siehe [`LICENSE`](LICENSE). Diese Konventionen gelten für die Everlast
Consulting GmbH und autorisierte Mitwirkende, nicht für die Allgemeinheit.

## Branches

- `main` für den ausgelieferten Stand
- `feat/<thema>` für Neues
- `fix/<thema>` für Fehlerbehebungen
- `docs/<thema>` für Änderungen an den Standards
- `chore/<thema>` für Pflege

## Commits

[Conventional Commits](https://www.conventionalcommits.org/) als Empfehlung, ohne erzwingenden Hook:

```
feat: Zustands-QA fuer Akkordeons ergaenzt
fix: Guard erkennt geschuetzte Leerzeichen in verschachtelten Spans
docs: Falle mit aspect-ratio in Grids dokumentiert
chore: Snapshot-Version auf 1.1.0 gehoben
```

## Änderungen an den Standards

`course-standards/` ist ein versionierter Snapshot. Wer dort etwas ändert:

1. Die Regel im passenden Dokument ergänzen oder korrigieren, so knapp wie möglich. Eine Regel ist
   ein Satz, eine Falle ist ein Absatz mit Ursache und Lösung.
2. `.snapshot-version` heben. Patch für Formulierungen, Minor für neue Regeln, Major für Regeln, die
   bestehende Lektionen ungültig machen.
3. Prüfen, ob `templates/lesson.html` die Regel noch erfüllt, und die drei QA-Läufe darauf ansetzen.

**Keine Regel ohne Anlass.** In `course-standards/AGENTS.md` steht nur, was in der Produktion
tatsächlich schiefgegangen ist. Erfundene Vorsichtsmaßnahmen blähen das Dokument auf und werden dann
insgesamt nicht mehr gelesen.

## Änderungen am Guard

`.claude/references/no-orphans.js` ist die einzige Quelle für den Zeilenumbruch-Guard. Der Hook
vergleicht den in einer Lektion eingebauten Block byte-genau gegen diese Datei. Wer sie ändert, macht
damit jede bestehende Lektion auffällig. Deshalb: nur ändern, wenn es sein muss, und im selben Zug
einen Ersetzungslauf über alle Lektionen einplanen.

## Pull Requests

Eine logische Änderung pro PR. Mehrere unzusammenhängende Korrekturen in einem PR sind schwerer zu
prüfen und schwerer zurückzunehmen.
