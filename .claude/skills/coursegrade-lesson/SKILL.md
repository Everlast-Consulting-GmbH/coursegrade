---
name: coursegrade-lesson
description: Baut eine einzelne Kurs-Lektion als scrollbare Standalone-HTML-Seite nach den Coursegrade Lesson Standards. Leitet aus der Vorlage ab, hält den Sektions-Rhythmus ein, baut genau eine interaktive Demo ein und prüft die Seite anschließend über alle Breiten. PFLICHT-TRIGGER: Lektion bauen, Folie bauen, Seite bauen, neue Lektion, Lektion erstellen, Lektion überarbeiten, Kursseite, coursegrade lesson. Aktiviere diesen Skill immer, wenn eine Lektion aus der Outline in eine HTML-Seite verwandelt oder eine bestehende überarbeitet werden soll.
---

# Coursegrade Lesson

Baut eine Lektion. Eine Lektion ist eine scrollbare Standalone-HTML-Datei, keine 16:9 Folie.

**Vor dem ersten Zeichen Code lesen:**

1. `course-standards/AGENTS.md`, vollständig. Dort steht der Sektions-Rhythmus, die Textregeln, die
   wiederkehrenden Bausteine und die Fallen.
2. `course-standards/checklist.md`, als Arbeitsliste.
3. `course.config.json`, für Modul-Slugs, Rahmen-Texte und Design-Tokens.
4. Die Referenz-Lektion im selben Modul, vollständig. Ihr CSS ist die Basis.

Diese vier Schritte sind nicht optional. Eine Lektion aus dem Gedächtnis zu bauen erzeugt zuverlässig
eine Seite, die anders aussieht als der Rest des Kurses.

---

## Ablauf

### 1. Einordnen

- Lektion in `Outline.md` finden, die Nachbarlektionen mitlesen. Nichts doppelt erklären.
- Modul-Slug aus `course.config.json` holen. Nicht raten, nicht ableiten, nachschlagen.
- Zielpfad: `modules/<modul-slug>/<lektions-slug>/<lektions-slug>.html`. Der Ordner heißt exakt wie
  die Datei darin, ohne Nummern-Präfix. Nummeriert sind nur die Modulordner.

### 2. Material prüfen

Liegt zu dieser Lektion Quellmaterial in `input/`? Dann die Fachbegriffe und Definitionen daraus
übernehmen, statt sie zu paraphrasieren. Eine interaktive Demo bildet den Lehrstoff ab, nicht eine
frei erfundene Analogie.

Kommen Quellenangaben auf die Seite, jeden Link inhaltlich gegenlesen, nicht nur den Statuscode
prüfen. Ein toter Link beschädigt die Glaubwürdigkeit der ganzen Lektion, ein fehlender Link ist
harmlos.

### 3. Inhalt vor Design festlegen

Drei Fragen beantworten, bevor HTML entsteht:

- Welche eine Aussage soll hängen bleiben?
- Welches Bild, welche Zerlegung oder welcher Vergleich trägt sie?
- Was steht im Takeaway?

Dazu die Entscheidung: Trägt der Gegenpol? Er gehört auf Lektionen zu Methoden, Werkzeugen und
Empfehlungen. Er entfällt auf Lektionen mit Daten, Definitionen und Grundlagen. Gibt es keinen
konkreten Fall, in dem die Aussage nicht gilt, kommt die Sektion nicht rein.

### 4. Texten

Erst zählen, dann schreiben. Bei einem 960px-Container: H1-Zeile rund 28 Zeichen, H2-Zeile rund 41,
Kartentitel rund 34.

Die H1 nennt das Thema der Lektion beim Namen: erste Zeile das Thema, zweite Zeile die Aussage dazu.
Kein Werbeslogan, keine Küchenpsychologie, keine Antithese ohne Fachbegriff.

Alle weiteren Textregeln stehen in `course-standards/AGENTS.md`. Die vier, die am häufigsten verletzt
werden: keine Gedankenstriche, keine Lektionsnummern, kein aktuelles Datum als Jetzt-Marker, kein
Ausblick auf die nächste Lektion am Ende.

### 5. Bauen

**Die Datei in EINEM Schreibvorgang anlegen.** Kein stückweises Zusammensetzen. Das erzeugt
konsistentes Spacing und spart die meisten Nacharbeiten.

Sektions-Rhythmus: Hero, Kern, Auffächerung, genau eine Demo, optional der Gegenpol, Takeaway. Danach
endet die Seite.

Pflichtteile, ohne die eine Lektion unfertig ist:

- Topbar und Footer mit den Texten aus `course.config.json`
- Zeilenumbruch-Guard als eigener `<script>`-Block, byte-identisch zu
  `.claude/references/no-orphans.js`. **Programmatisch einsetzen, nicht abtippen.** Der häufigste
  Fehler ist ein literales geschütztes Leerzeichen, das den Guard still wirkungslos macht.
- `p, li { text-wrap: pretty; }`
- `prefers-reduced-motion`-Block am Ende des CSS
- Responsive-Stufen bei 900px und 540px, Hover-Transforms ab 768px aus
- Hover auf jedem interaktiven Element, in der Farbe des Elements

Chip-, Karten- und Buttonreihen als Grid mit fester Spaltenzahl bauen, nie mit `flex-wrap`. Die
Spaltenzahl je Breakpoint so wählen, dass die Elementanzahl glatt aufgeht, sonst steht ein Element
allein in der letzten Zeile und die QA meldet `WAISE`.

Nach jedem dynamischen Text-Update per JavaScript ein `window.dispatchEvent(new Event('resize'))`,
sonst läuft der Guard über den neuen Text nicht.

### 6. Prüfen

Der QA-Hook läuft automatisch nach dem Schreiben und meldet Umbruchfehler zurück. Zusätzlich von Hand:

```
grep -n "—\|–" <datei>
.claude/references/qa-umbruch.sh "<datei>"
.claude/references/qa-visual.sh "<datei>"
```

Die Lektion ist fertig, wenn beide Skripte auf allen Breiten `SAUBER` melden **und** die Screenshots
angesehen wurden. Hat die Seite eine Demo, zusätzlich `.claude/references/qa-zustaende.py` laufen
lassen: der Hook sieht nur den Startzustand.

Dann im Browser öffnen, über `scripts/serve.sh`, nicht per Doppelklick.

---

## Wenn eine bestehende Lektion überarbeitet wird

- Änderungen nur über eindeutige, mehrzeilige Suchmuster. Niemals ab einem Marker wie einem
  CSS-Kommentar ersetzen, dieser Marker steht meist mehrfach in der Datei.
- Nach jedem skriptgestützten Markup-Eingriff einen Tag-Stack-Check laufen lassen. Ein `</div>` zu
  viel bricht einen Block aus dem Container aus, und der Umbruch-Hook merkt davon nichts.
- Nach dem Umbau die QA erneut laufen lassen. Silbentrennung und Umbruch verschieben sich bei jeder
  Textänderung.
