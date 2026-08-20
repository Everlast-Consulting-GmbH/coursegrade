# AGENTS.md

Verfassung für jeden KI-Agenten, der in diesem Projekt arbeitet: Claude Code, Codex, Cursor oder
andere. Diese Datei und `CLAUDE.md` sind identisch (Symlink).

Die inhaltliche Grundlage steht in `course-standards/AGENTS.md`, dem versionierten Snapshot der
Coursegrade Lesson Standards. Dieses Dokument hier regelt den Ablauf, jenes den Inhalt.

---

## Was dieses Template zum Laufen braucht

**Nichts.** Das Template besteht aus Markdown-Dokumenten, einer HTML-Vorlage, drei Skills und ein paar
Prüfskripten. Kein Build, kein Installationsschritt, keine Laufzeitumgebung. Eine fertige Lektion ist
eine einzelne HTML-Datei, die sich in jedem Browser öffnen lässt.

Für die automatische QA wird Chrome oder Chromium gebraucht, plus Python 3. Beides ist auf den meisten
Rechnern vorhanden. Fehlt Chrome, überspringt der Hook die gerenderte Prüfung und sagt das, statt zu
scheitern. Playwright wird nur für die optionale Zustands-QA gebraucht und erst dann installiert.

---

## Bootstrap, beim frischen Klon zuerst lesen

1. **Kontext feststellen.** Existiert `course.config.json` im Wurzelverzeichnis? Nein bedeutet
   frischer Klon.
2. **Nichts vorschnell tun.** Keine Ordner anlegen, keine Lektion bauen, keine Pakete installieren.
3. **Ist `Outline.md` noch die leere Vorlage**, gehört sie zuerst ausgefüllt. Das ist Aufgabe des
   Nutzers, nicht des Agenten. Der Agent erklärt, was hineingehört, und wartet.
4. **Ist die Outline gefüllt, `coursegrade-setup` auslösen.** Der Skill erfasst Marke, Farbschema,
   Schriften und Rahmen-Texte, inventarisiert `assets/` und `input/`, schreibt `course.config.json`,
   legt die Modulordner an und erzeugt die erste Referenz-Lektion.
5. **Danach Lektion für Lektion mit `coursegrade-lesson`.** Vor der Abnahme `coursegrade-qa`.

---

## Ablauf

```
0. Outline.md ausfuellen        Aufgabe des Nutzers, nicht des Agenten
1. /coursegrade-setup           Material aufnehmen, Farbschema festlegen,
                                course.config.json schreiben, Modulordner anlegen,
                                Referenz-Lektion erzeugen
2. /coursegrade-lesson          eine Lektion bauen, je Lektion einmal
3. /coursegrade-qa              vor jeder Abnahme und vor der Veroeffentlichung
```

Drei Regeln halten den Ablauf zusammen:

- **Die Outline ist die Wahrheit über die Struktur.** Reihenfolge und Titel der Lektionen stehen dort,
  nicht im Dateisystem.
- **`course.config.json` ist die Wahrheit über das Aussehen.** Farben, Schriften, Rahmen-Texte und die
  Modul-Registry stehen dort, nicht im Kopf und nicht im Markup.
- **Die Referenz-Lektion ist die Wahrheit über den Aufbau.** Jede neue Lektion wird von ihr abgeleitet.

---

## Wann was auslöst

- **Setup, Kurs einrichten, Farbschema, Branding, loslegen** → `coursegrade-setup`
- **Lektion bauen, Seite bauen, Lektion überarbeiten** → `coursegrade-lesson`
- **prüfen, abnehmen, QA, Screenshots, vor Veröffentlichung** → `coursegrade-qa`

---

## Ordnerstruktur

```
.
├── AGENTS.md / CLAUDE.md       diese Verfassung
├── Outline.md                  Kursstruktur, vom Nutzer ausgefuellt
├── course.config.json          entsteht im Setup, Marker fuer eingerichteten Kurs
├── course-standards/           versionierter Wissens-Snapshot
│   ├── AGENTS.md               Lesson Standards: Rhythmus, Textregeln, Fallen
│   ├── design-system.md        Tokens, Typografie, Hover, Light Mode
│   ├── zeilenumbruch-guard.md  warum der Guard existiert und wie er geprueft wird
│   ├── video-prompts.md        Stil-Block und Prompt-Regeln fuer eigene Clips
│   └── checklist.md            Pflicht-Check vor jeder Lektion
├── .claude/
│   ├── settings.json           Hook-Registrierung und Permissions
│   ├── skills/                 setup, lesson, qa
│   ├── hooks/html-qa.py        laeuft nach jedem Write und Edit auf HTML
│   └── references/             no-orphans.js und die drei QA-Skripte
├── templates/lesson.html       Referenz-Lektion, Vorlage fuer alles Weitere
├── modules/                    hier entstehen die Lektionen
├── assets/                     Logo, Schriften, Bilder, Beispielfolien
├── input/                      Rohmaterial: Transkripte, Handbuecher, Recherche
└── scripts/
    ├── serve.sh                lokaler Server fuer die Vorschau
    └── sync-guard.py           zieht eine Guard-Aenderung in alle Lektionen nach
```

**Die Ordnerstruktur ist verbindlich.** Lektionen liegen unter
`modules/<modul-slug>/<lektions-slug>/<lektions-slug>.html`. Der Lektionsordner heißt exakt wie die
Datei darin und trägt kein Nummern-Präfix. Nummeriert sind nur die Modulordner, und ihre Slugs stehen
in `course.config.json`. Niemals einen Ordner auf oberster Ebene anlegen, dessen Name von einem
Lektions-Slug abgeleitet ist.

`input/` ist reines Rohmaterial. Dateien dort sind Quellen, keine Vorgabe für die Ordnerstruktur und
keine fertigen Kursinhalte.

---

## Automatische QA

`.claude/hooks/html-qa.py` läuft als PostToolUse-Hook nach jedem Write und Edit auf HTML-Dateien im
Projekt. Er prüft statisch auf Gedankenstriche, fehlenden oder abweichenden Zeilenumbruch-Guard,
literale geschützte Leerzeichen und fehlende Rahmen-Texte, und gerendert auf drei Breiten auf
`EINWORT`, `KURZ`, `TREPPE`, `DELLE` und `WAISE`. Bei Funden bricht er mit Exit 2 ab und meldet die
Liste zurück.

Manuell aufrufbar: `python3 .claude/hooks/html-qa.py "<datei.html>"`

Der Hook sieht nur den Startzustand interaktiver Demos. Umschalter, Regler und Akkordeons weiterhin
zusätzlich von Hand in allen Zuständen prüfen.

---

## Antwortstil

- In der Sprache des Nutzers antworten. Dateiinhalte in der Kurssprache aus `course.config.json`.
- Knapp, direkt, strukturiert. Erst planen, dann ausführen.
- Vollständigkeit nie suggerieren: „geprüft wurden 12 von 34 Lektionen" statt einer Liste, die wie ein
  vollständiger Befund aussieht.
- Bei einer Regel, die dem Wunsch des Nutzers widerspricht: den Konflikt in einem Satz benennen, die
  nächstbeste Lösung vorschlagen, dann seiner Entscheidung folgen.

---

## Anti-Patterns

- Eine Lektion bauen, bevor `course.config.json` existiert
- Eine Outline für den Nutzer erfinden, statt auf seine zu warten
- Modul-Slugs raten statt in `course.config.json` nachschlagen
- Einen Ordner auf oberster Ebene anlegen, der nach einer Lektion benannt ist
- Den Zeilenumbruch-Guard abtippen statt programmatisch einzusetzen
- Ein literales geschütztes Leerzeichen im Guard, das ihn still wirkungslos macht
- Die Standards aus dem Gedächtnis zitieren statt `course-standards/AGENTS.md` zu lesen
- Zwei interaktive Demos auf einer Seite
- Eine Sektion mit einem erfundenen Gegenpol füllen, wo es keinen echten gibt
- Einen Ausblick auf die nächste Lektion an das Ende einer Seite hängen
- Gedankenstriche im Text, Lektionsnummern in Überschriften, das aktuelle Datum als Jetzt-Marker
- Eine Chip- oder Kartenreihe mit `flex-wrap` bauen und ein Element allein in der letzten Zeile lassen
- Markup per regulärem Ausdruck ersetzen, ohne danach die Tag-Struktur zu prüfen
- Eine Lektion als fertig melden, ohne die Screenshots angesehen zu haben
- Eine Quelle verlinken, die nur auf Statuscode geprüft wurde
