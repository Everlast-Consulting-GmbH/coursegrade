# Pflicht-Check vor jeder Lektion

Kompakte Fassung der Standards. Vor dem Schreiben Punkt 1 bis 5, nach dem Schreiben Punkt 6 bis 10.

---

## Vor dem Schreiben

**1. Ordnerstruktur prüfen**
- [ ] Modul-Slug stammt aus `course.config.json`, nicht aus dem Gedächtnis
- [ ] Zielpfad ist `modules/<modul-slug>/<lektions-slug>/<lektions-slug>.html`
- [ ] Ordner heißt exakt wie die Datei darin, kein Nummern-Präfix am Lektionsordner
- [ ] Kein neuer Ordner auf oberster Ebene

**2. Referenz lesen**
- [ ] `templates/lesson.html` oder die zuletzt abgenommene Lektion im selben Modul gelesen
- [ ] Container-Breite, Eyebrow-Format, Topbar- und Footer-Markup übernommen

**3. Quellen prüfen**
- [ ] Zu dieser Lektion vorhandenes Material in `input/` gesichtet
- [ ] Fachbegriffe und Definitionen aus der Quelle übernommen, nicht paraphrasiert
- [ ] Jeder Link inhaltlich gegengelesen, nicht nur auf Statuscode geprüft

**4. Inhalt vor Design**
- [ ] Kernaussage steht fest
- [ ] Takeaway steht fest
- [ ] Entschieden, ob der Gegenpol trägt oder entfällt

**5. Zeichenbudget**
- [ ] H1-Zeilen unter 28 Zeichen, H2-Zeilen unter 41, Kartentitel unter 34

---

## Nach dem Schreiben

**6. Textregeln**
- [ ] Keine Gedankenstriche: `grep -n "—\|–" datei.html`
- [ ] Umlaute und ß korrekt ausgeschrieben, auch in Prompt-Blöcken
- [ ] Keine Lektionsnummern, keine Kapitel-Kicker
- [ ] Kein aktuelles Datum als Jetzt-Marker
- [ ] Kein Ausblick auf die nächste Lektion am Ende
- [ ] Kein Verweis auf einen anderen Kurs im Fließtext

**7. Pflichtteile**
- [ ] Topbar mit `frame.topbarLeft` und `frame.topbarBadge` aus der Config
- [ ] Footer mit `frame.footer`
- [ ] Zeilenumbruch-Guard byte-identisch zu `.claude/references/no-orphans.js`
- [ ] Kein literales geschütztes Leerzeichen im Quelltext, genau vier Vorkommen von `u00A0`
- [ ] `p, li { text-wrap: pretty; }` im CSS
- [ ] `prefers-reduced-motion`-Block am Ende des CSS
- [ ] Responsive-Stufen bei 900px und 540px, Hover-Transforms ab 768px deaktiviert

**8. Interaktion**
- [ ] Hover auf jedem Karten-, Zeilen- und Chip-Element, in der Farbe des Elements
- [ ] Genau eine Demo auf der Seite
- [ ] Chip- und Kartenreihen als Grid mit aufgehender Spaltenzahl, keine Waise in der letzten Zeile
- [ ] Nach jedem dynamischen Text-Update ein `window.dispatchEvent(new Event('resize'))`

**9. QA laufen lassen**
- [ ] `.claude/references/qa-umbruch.sh "<datei>"` meldet auf allen fünf Breiten `SAUBER`
- [ ] `.claude/references/qa-visual.sh "<datei>"` meldet `SAUBER`
- [ ] Die erzeugten Screenshots wirklich angesehen
- [ ] Bei Demos: `.claude/references/qa-zustaende.py` durchlaufen und die Bilder angesehen

**10. Im Browser prüfen**
- [ ] Über `scripts/serve.sh` geöffnet, nicht per Doppelklick auf die Datei
- [ ] Jeden Umschalter geklickt, alle Felder wechseln mit
- [ ] Auf schmaler Breite gescrollt, nichts läuft über den rechten Rand

---

Erst wenn alle Haken sitzen, gilt die Lektion als fertig.
