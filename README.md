# Coursegrade

[![License: Proprietary](https://img.shields.io/badge/License-Proprietary-red.svg)](LICENSE)

Vorlage und Produktionsstandard für Online-Kurse, die als scrollbare HTML-Lektionen ausgeliefert
werden. Eine Lektion ist eine einzelne, in sich geschlossene Datei: kein Build, keine Abhängigkeiten,
läuft in jedem Browser und in jeder Kursplattform, die HTML einbetten kann.

Der eigentliche Wert liegt nicht in der HTML-Vorlage, sondern in dem, was daneben liegt: ein
Sektions-Rhythmus, der sich in der Praxis bewährt hat, harte Textregeln, ein Zeilenumbruch-Guard, der
Waisenzeilen misst statt hofft, und eine QA, die nach jedem Speichern automatisch anspringt.

Bedient wird das Ganze über einen KI-Agenten und drei Skills.

---

## So wird es benutzt

1. Oben auf **„Use this template"** klicken und ein eigenes Repository erzeugen
2. Das neue Repo in **Claude Code** öffnen (oder Codex, Cursor)
3. **`Outline.md` ausfüllen:** Module und Lektionen in ihrer Reihenfolge
4. Material in **`assets/`** (Logo, Schriften, Beispielfolien) und **`input/`** (Transkripte,
   Handbücher, Recherche) ablegen
5. **„Setup"** sagen

Der Agent nimmt das Material auf, legt mit dir das Farbschema fest, schreibt `course.config.json`,
legt die Modulordner an und erzeugt die erste Referenz-Lektion in deinem Branding. Danach entsteht
jede weitere Lektion mit **„bau die Lektion &lt;Titel&gt;"**, und vor der Abnahme läuft **„QA"**.

---

## Was du installiert brauchst

- **Einen Browser**
- **Einen KI-Agenten**, zum Beispiel Claude Code
- **Python 3** und **Chrome oder Chromium** für die automatische QA (auf den meisten Rechnern
  ohnehin vorhanden)

Sonst nichts. Kein Node, keine globalen CLIs, kein Build. Playwright kommt nur dazu, wenn du die
optionale Zustands-QA für interaktive Demos nutzen willst, und wird erst dann installiert.

---

## Was drin ist

- **Coursegrade Lesson Standards** (`course-standards/`): der versionierte Wissens-Snapshot.
  Sektions-Rhythmus, Textregeln, Zeichenbudget, wiederkehrende Bausteine, Design-Tokens, Light-Mode,
  Video-Prompts, Pflicht-Checkliste und die Fallen, die schon Zeit gekostet haben. Diese Dateien
  funktionieren auch ohne das Template als Referenz, etwa als Anlage zu einem Produktionsvertrag.
- **Drei Skills** (`.claude/skills/`):
  - `coursegrade-setup` richtet den Workspace ein: Outline prüfen, Material aufnehmen, Farbschema
    festlegen, Config schreiben, Modulordner anlegen, Referenz-Lektion erzeugen
  - `coursegrade-lesson` baut eine einzelne Lektion nach den Standards
  - `coursegrade-qa` prüft eine Lektion oder den ganzen Kurs vor der Abnahme
- **Automatische QA** (`.claude/hooks/html-qa.py`): läuft nach jedem Schreibvorgang auf HTML, rendert
  headless auf drei Breiten und meldet Umbruchfehler, fehlende Pflichtteile und Gedankenstriche
  zurück an den Agenten, bevor eine Datei als fertig gilt.
- **Zeilenumbruch-Guard** (`.claude/references/no-orphans.js`): misst nach dem Layout, wie viele
  Wörter tatsächlich in jeder Zeile stehen, und zieht zu kurze Zeilen nach oben. `text-wrap: balance`
  und `pretty` sind Heuristiken und reichen nachweislich nicht.
- **QA-Skripte** (`.claude/references/`): Umbruchprüfung über fünf Breiten, Geometrieprüfung plus
  Screenshots über drei Breiten, Zustandsprüfung für interaktive Demos.
- **Referenz-Lektion** (`templates/lesson.html`): vollständige, lauffähige Seite mit Topbar,
  Fortschrittsbalken, Sektions-Rhythmus, Karten, Chip-Demo, Note-Box, Takeaway, Hover-System,
  Responsive-Stufen und eingebautem Guard. Jede neue Lektion wird von ihr abgeleitet.

---

## Die Regeln, die den Unterschied machen

Vier Dinge, die in fast jedem selbstgebauten Kurs schieflaufen und die hier durchgesetzt werden:

1. **Niemals ein einzelnes Wort allein in einer Zeile.** Und keine Zeile, die deutlich kürzer ist als
   die darüber. Das ist der Unterschied zwischen „sieht professionell aus" und „sieht selbstgemacht
   aus", und es lässt sich mit CSS allein nicht erreichen.
2. **Genau eine interaktive Demo pro Lektion.** Zwei heben sich gegenseitig auf.
3. **Die Überschrift benennt das Thema, nicht eine Pointe.** Der Lernende muss wissen, wo er ist.
4. **Kein Ausblick am Ende.** Die Lektion endet inhaltlich, nicht mit einem Teaser.

Die vollständige Fassung steht in [`course-standards/AGENTS.md`](course-standards/AGENTS.md).

---

## Was NICHT drin ist

- **Die Outline.** Die Kursstruktur kommt von dir. `Outline.md` liegt als leere Vorlage bereit, und
  das Setup bricht ab, solange sie nicht ausgefüllt ist.
- **Fertige Kursinhalte.** Das Template liefert Form und Handwerk, nicht den Stoff.
- **Ein Branding.** Die Vorlage trägt eine neutrale Platzhalter-Palette. Dein Farbschema entsteht im
  Setup, gemeinsam mit dem Agenten.
- **`course.config.json`.** Entsteht im Setup, ist zugleich der Marker dafür, dass ein Klon
  eingerichtet ist.
- **Eine Videoproduktion.** `course-standards/video-prompts.md` liefert Stil-Block und Prompt-Regeln,
  das Rendering selbst passiert bei einem Anbieter deiner Wahl.
- **CI/CD.** Für Kurs-Repos bewusst weggelassen.

---

## Der Weg ohne Agent

Möglich, aber mühsam: `templates/lesson.html` kopieren, Token-Block und Rahmen-Texte von Hand
ersetzen, Inhalte austauschen, `course-standards/checklist.md` abarbeiten und die QA-Skripte selbst
aufrufen. Die Standards funktionieren als Referenz auch ohne den Skill-Ablauf.

---

## Pflege

Best effort, keine Zusage über Reaktionszeiten, keine Gewährleistung, siehe [`LICENSE`](LICENSE).
Der Versionsstand der Standards steht in `course-standards/.snapshot-version`.

Updates kommen über dieses Repo. Wer bereits eigene Lektionen gebaut hat, holt sich Änderungen
gezielt aus `course-standards/` und `.claude/`, statt den ganzen Klon zu überschreiben.

`scripts/sync-guard.py` zieht eine Änderung am Zeilenumbruch-Guard in alle bereits gebauten
Lektionen nach. Ohne Argument ist es ein Trockenlauf, mit `--schreib` schreibt es.

---

## Lizenz

© 2026 Everlast Consulting GmbH. Alle Rechte vorbehalten. Proprietäre Software.
Die Nutzung ist ausschließlich Kunden von Everlast gestattet, allein für deren eigene Zwecke und auf
Grundlage einer gesonderten Vereinbarung. Keine Weitergabe, kein Weiterverkauf, keine Überlassung an
Dritte. Siehe [`LICENSE`](LICENSE).
