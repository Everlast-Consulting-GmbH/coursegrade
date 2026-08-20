# Coursegrade Lesson Standards

Wie eine Kurs-Lektion gebaut wird. Dieses Dokument beschreibt nur das, was NICHT aus dem Code
ablesbar ist: Reihenfolge, Denkweise, Textregeln und die Fallen, die schon Zeit gekostet haben.
Das CSS selbst kommt aus `templates/lesson.html` und den bereits gebauten Lektionen.

Version: siehe `.snapshot-version`.

---

## Referenz-Seiten

| Zweck | Datei |
|---|---|
| Grundaufbau, Sektions-Rhythmus, Chip-Demo | `templates/lesson.html` |
| Alles Weitere | die zuletzt abgenommene Lektion im selben Modul |

Eine neue Lektion wird IMMER als vollständige Datei aus einer dieser Vorlagen abgeleitet, nie aus
dem Kopf neu erfunden. Die Vorlage trägt bereits Topbar, Footer, Guard, Reveal, Hover, Responsive
und den Token-Block. Wer bei null anfängt, baut die Hälfte davon schlechter nach.

---

## Ablauf beim Bauen einer Lektion

1. **Outline lesen.** Die eigene Lektion und die Nachbarlektionen, damit nichts doppelt erklärt wird.
2. **Slug aus `course.config.json`** ableiten und den Ordner anlegen: `modules/<modul-slug>/<lektions-slug>/<lektions-slug>.html`.
3. **Referenz-Seite lesen**, CSS-Basis und Markup-Konventionen übernehmen.
4. **Inhalt vor Design denken.** Welche Kernaussage, welches Bild, welches Takeaway. Erst danach HTML.
5. **Datei in EINEM Rutsch schreiben.** Ein einziger Schreibvorgang, kein stückweises Zusammensetzen.
   Das erzeugt konsistentes Spacing und spart die meisten Nacharbeiten.
6. **Prüfen:** Gedankenstriche suchen, dann `.claude/references/qa-umbruch.sh`, dann
   `.claude/references/qa-visual.sh`, dann im Browser öffnen.

---

## Der Sektions-Rhythmus

Jede Lektion folgt demselben Takt. Sechs bis acht Sektionen in dieser Dramaturgie:

1. **Hero.** Eyebrow, H1 mit farbigem Akzentwort, Lead aus drei bis vier Sätzen. Der Lead stellt die
   Frage, die die Lektion beantwortet.
2. **Der Kern.** Definition, Bild oder Einordnung. Hier steht die eine Aussage, an die man sich
   erinnern soll.
3. **Die Auffächerung.** Karten, Profile, Gründe, Ebenen. Zwei bis sechs Elemente, nie mehr.
4. **Eine interaktive Mini-Demo** in genau einer Sektion. Umschalter mit Chips, der Text und ein Maß
   (Balken, Werte, Detailpanel) verändert. Nie zwei Demos pro Lektion.
5. **Der ehrliche Gegenpol**, nur wenn er trägt. Gehört auf Seiten zu Methoden, Werkzeugen und
   Empfehlungen, wo eine Aussage tatsächlich an Grenzen stößt. Entfällt auf Seiten mit Daten,
   Definitionen und Grundlagen: dort wird nichts empfohlen, also gibt es nichts einzuwenden, und eine
   erfundene Einschränkung wirkt wie Pflichtprogramm. Faustregel: Gibt es keinen konkreten Fall, in
   dem die Aussage nicht gilt, kommt die Sektion nicht rein.
6. **Takeaway** als Abschluss-Panel. Danach endet die Seite. Kein Ausblick auf die nächste Lektion.

**Kein Pull-Quote, kein Kernsatz-Block.** Eine Sektion, die nur einen zugespitzten Satz groß setzt,
liefert keinen Inhalt und wirkt wie Füllmaterial. Was die Lektion sagen will, steht im Lead und im
Takeaway.

---

## Textregeln

- **Die H1 nennt das Thema der Lektion beim Namen.** Erste Zeile das Thema, zweite Zeile die Aussage
  dazu. Eine Headline, die nur eine Antithese baut, klingt nach beliebigem KI-Text und sagt dem
  Lernenden nicht, in welcher Lektion er gerade ist. Dasselbe gilt für jede H2: sie benennt den
  Abschnittsinhalt fachlich statt werbend.
- **Zweiter Satz konkretisiert den ersten.** Behauptung, dann Beleg oder Bild. Nie zwei Behauptungen
  hintereinander.
- **Zahlen und Konkreta statt Adjektive.** „Zwei Wochen werden ein Nachmittag" statt „deutlich schneller".
- **Der Leser wird ernst genommen.** Keine Ausrufezeichen, kein Hype, keine Superlative ohne Beleg.
- **Wo etwas stark ist, steht daneben, wo es nicht trägt.** Das gilt für Empfehlungen und Methoden,
  nicht für belegte Zahlen: ein Messwert braucht keinen Einwand, sondern eine Quelle und ein Jahr.
- **Keine Gedankenstriche.** Kein em-dash, kein en-dash. Stattdessen Doppelpunkt, Komma, Klammer,
  Punkt oder Zeilenumbruch. Der einfache Bindestrich als Bindewort bleibt erlaubt.
- **Umlaute und ß immer korrekt ausschreiben**, auch in Prompt-Blöcken mit Monospace-Schrift.
- **Keine Lektionsnummern** („Lektion 7") und keine Kapitel-Kicker („Kapitel 2"). Der Modulname und
  ein inhaltlicher Kicker reichen.
- **Keine Verweise auf andere Kurse im Fließtext.** Jede Lektion steht für sich. Ein Kurs-Hinweis ist
  nur als eigener, klar abgegrenzter Hinweis-Block erlaubt.
- **Kein aktuelles Datum als Jetzt-Marker.** Kursteilnehmer schauen die Lektion auch zwölf Monate
  später. Historische Ereignisse mit festem Datum sind in Ordnung, weil sie dauerhaft korrekt bleiben.
- **Fachbegriffe beim ersten Auftreten erklären**, danach normal verwenden.
- **NIEMALS rechtsbündiger Text.** Kein `text-align: right`, auch nicht für Werte in Kennzahl-Zeilen.
  Label-Wert-Paare als Kacheln bauen: Label klein darüber, Wert darunter, beides linksbündig.

---

## Zeichenbudget beim Texten

Bei Container `max-width: 960px`:

| Element | Zeichen pro Zeile |
|---|---|
| H1 | rund 28 |
| H2 | rund 41 |
| Kartentitel | rund 34 |

Wer darüber textet, erzeugt Umbrüche, die der Guard nur noch abmildern kann. Erst zählen, dann schreiben.

---

## Vertikaler Rhythmus

- `section { padding: 68px 0 }`, Hero `112px 0 72px`, ab 900px `52px` beziehungsweise `92px 0 60px`.
- `.sh-block { margin-bottom: 34px }`.
- Der Section-Divider bekommt eine kleine gedrehte Raute in der Mitte. Ohne diesen Anker liest sich
  der Abstand zwischen zwei Sektionen wie ein Loch statt wie eine gewollte Pause.
- Endet eine Sektion mit einer vollbreiten Box, wirkt jeder Abstand größer als er ist. Dann knapper
  setzen statt großzügiger.

---

## Wiederkehrende Bausteine

Aus den Referenz-Seiten kopieren, nicht neu bauen:

- **Topbar mit Scroll-Fortschritt**, Footer, Section-Divider, Eyebrow, Kicker-Zeile mit auslaufender Linie.
- **Karte mit linkem Akzentbalken** (`::before`, Verlauf, bei Hover volle Deckkraft).
- **Ghost-Nummer** im Kartenhintergrund, wandert bei Hover nach oben.
- **Chip-Umschalter**: aktiver Chip mit Farbrand, Glow und skaliertem Punkt.
- **Spec-Kacheln** statt Label-Wert-Zeilen: Label klein in Mono darüber, Wert darunter fett, beides
  linksbündig, oberer Rand in der Akzentfarbe der aktiven Auswahl.
- **Balken-Vergleich** für Zeitverläufe und Anteile.
- **Note-Box** mit farbigem Left-Border für Hinweise und Einschränkungen.
- **Takeaway-Panel** mit Top-Accent-Linie.
- **Gleich hohe Karten**: Jedes Karten-Raster bekommt `grid-auto-rows: 1fr`. Ohne das ist nur jede
  Reihe in sich gleich hoch und das Raster wirkt über mehrere Reihen zerfranst. Soll ein Fußstreifen
  immer bündig unten sitzen, bekommt die Karte `display: flex; flex-direction: column` und der
  Streifen `margin-top: auto`.
- **Reveal mit Staffelung**: `.fade-up` plus `--rd` aus dem Geschwister-Index.
- **Kachelraster für Mengenverhältnisse**: Für alles, was ein Teil von einem Ganzen ist, ein Raster
  aus zählbaren Kacheln bauen statt eines Balkens. Die Gesamtzahl teilt sich glatt durch alle
  Spaltenzahlen der Breakpoints (80 Kacheln: 20, 10 und 8 Spalten). Kachelhöhe fest
  (`grid-auto-rows: 34px`), NIE `aspect-ratio`, sonst wird das Raster auf schmalen Breiten meterhoch.
- **Regler mit echter Trefferfläche**: `input[type=range]` bekommt `height: 44px` plus
  `background: transparent`, die sichtbare Bahn kommt aus `::-webkit-slider-runnable-track` und
  `::-moz-range-track`. Ein 6px hoher Regler ist auf dem Handy nicht bedienbar.
- **Alle Regler einer Reihe behalten dieselbe Skala.** Wird ein Maximum dynamisch gesenkt, stehen
  gleiche Werte an verschiedenen Stellen und der Vergleich kippt. Stattdessen den Wert beim Setzen
  begrenzen und `max` unangetastet lassen.
- **Oberflächen nachbauen statt Screenshots**: Dashboards, Benachrichtigungen, Tabellen und
  Chat-Verläufe als reines HTML und CSS im Kursdesign. Bleibt scharf in jeder Zoomstufe, altert nicht
  mit dem Original und vermeidet Marken- und Rechtefragen. Immer dazuschreiben, dass es nachgebaute
  Muster mit Beispielzahlen sind.
- **Sechs gleiche Textkarten sind keine Sektion, sondern eine Wand.** Sobald ein Raster mehr als vier
  gleichartige Karten hat, braucht jede Karte ein eigenes kleines Bild (Sparkline, Balkengruppe,
  Punktreihe). Das kostet wenig Code und ist der Unterschied zwischen „alles sieht gleich aus" und
  einer Übersicht, die man scannen kann.
- **Gleiche Aussage, gleiche Seite.** Wenn mehrere Blöcke untereinander dieselbe Gegenüberstellung
  zeigen, muss die Zuordnung in allen Blöcken auf derselben Seite liegen. Wechselt sie, liest der
  Betrachter automatisch falsch.

**Farbcode für Nebenakzente:** Blau für Werkzeug und Technik, Violett für Zukunft und Karriere, Grün
für funktioniert, Rot für funktioniert nicht, die Markenfarbe ausschließlich für das, worauf es hier
ankommt.

---

## Keine Waisen-Elemente in Reihen

In einer Chip-, Button-, Toggle- oder Kartenreihe darf NIEMALS ein einzelnes Element allein in der
letzten Zeile stehen. Solche Reihen deshalb nicht mit `flex-wrap` bauen, sondern als `grid` mit
fester Spaltenzahl, und die Spaltenzahl je Breakpoint so wählen, dass die Elementanzahl glatt aufgeht:

| Elemente | Spalten (breit, mittel, schmal) |
|---|---|
| 3 | 3, 3, 1 |
| 4 | 4, 2, 1 |
| 5 | 5, 5, 1 |
| 6 | 3, 2, 1 |

Die QA meldet einen Verstoß als `WAISE`. Ein bewusst gesetztes Diagramm-Layout, in dem eine
einelementige Zeile die Aussage ist, wird mit `data-qa="layout"` am Container ausgenommen.

---

## Prompts zum Kopieren

Sobald eine Lektion einen Prompt ausliefert, gelten diese Regeln.

**Pflicht-Baustein für jeden Prompt, der eine Antwort vom Nutzer braucht.** Wortlaut so übernehmen:

```
Biete mir zu jeder Frage drei kurze Antwortmöglichkeiten an.
Hast du ein Werkzeug für Rückfragen (zum Beispiel AskUserQuestion),
nutze es, damit ich anklicken statt tippen kann. Sonst nummeriere
die Möglichkeiten und ich antworte mit der Ziffer.
Eine Möglichkeit lautet immer "etwas anderes, ich schreibe es selbst".
```

Der Block nennt das Werkzeug, verlangt es aber nicht: in einer Agenten-Oberfläche entstehen echte
Klick-Optionen, überall sonst nummerierte Vorschläge. Die letzte Option mit dem Freitext ist nicht
optional, sonst übernimmt der Nutzer eine fremde Formulierung. Die meisten Prompts scheitern nicht am
Modell, sondern daran, dass jemand vor einem leeren Feld sitzt.

**Pflicht-Baustein für die Ausgabe.** Jeder Prompt, der ein Ergebnis liefert, schreibt es zusätzlich
als Datei:

```
DATEIEN AM ENDE
Lege das Ergebnis zusätzlich als zwei Dateien an:
- <name>.md mit dem Block als Markdown
- <name>.pdf mit demselben Inhalt
Kannst du keine Dateien schreiben, gib den Markdown-Block so aus, dass
ich ihn direkt kopieren kann, und sag mir das in einem Satz.
```

Was nur im Chatverlauf steht, ist nach zwei Tagen weg. Der Fallback ist Pflicht, damit derselbe
Prompt auch in Oberflächen ohne Dateizugriff sauber endet.

**Keine Platzhalter im Prompt.** Ein Prompt darf nichts enthalten, was der Nutzer vor dem Einfügen
ausfüllen muss. Kein `[hier deine Aufgabe einsetzen]`, kein `[Branche, Größe]`. Stattdessen fragt der
Agent selbst danach:

```
0. Frag mich zuerst nach [dem, was du sonst als Platzhalter gesetzt hättest]
   und warte meine Antwort ab, bevor du weitermachst.
```

Auch im Ausgabeblock keine eckigen Klammern. Statt `ZWECK: [ein Satz]` schreibt man `ZWECK, ein Satz`.
Jeder Platzhalter ist eine Hürde, an der Leute abbrechen, und beim Kopieren aus dem Browser bleiben
halb ausgefüllte Klammern stehen. Ausnahme sind ausdrückliche Vorlagen zum Ausfüllen: dort sind die
Felder der Zweck, und der Knopf heißt „Vorlage kopieren" statt „Prompt kopieren".

**Weitere Regeln:**

- **Untergrenze vor Abbruchbedingung.** Ohne Boden beendet das Modell ein Interview schon nach der
  ersten Antwort. Immer „MINDESTENS N FRAGEN. Vor meiner N-ten Antwort prüfst du keine einzige
  Stopp-Regel" plus „Beginne jede Frage mit 'Frage N:' und zähle sichtbar mit".
- **Abbruch an Zahlen, nie an Stichwörtern.** Eine Bedingung wie „nennt eine Geschäftsgröße" feuert,
  sobald das Wort irgendwo vorkommt. Stattdessen: „enthält eine konkrete Kennzahl mit Zahl oder
  Richtung, ein bloßes Stichwort reicht ausdrücklich NICHT." Dazu die Auffangregel „Greift keine Regel
  eindeutig, stellst du die nächste Frage."
- **Fester Ausgabeblock.** Immer dieselben Felder, „ausschließlich mit diesem Block, ohne Einleitung
  und ohne Nachwort", plus als letzte Zeile „Stelle jetzt deine erste Frage und sonst nichts".
- **Kopier-Knopf mit Fallback.** `navigator.clipboard` ist unter `file://` nicht überall erlaubt,
  deshalb immer der Textarea-Fallback mit `execCommand('copy')` und ein sichtbarer Zustand „Kopiert".
- **Nicht alles ist ein Prompt.** Merksätze und Selbstchecks bekommen keinen Terminal-Block und keinen
  Kopier-Knopf, sondern eine Merk-Karte mit einer großen Frage.

---

## Pflichtteile

Ohne diese Teile gilt eine Lektion als unfertig:

- Sticky Topbar mit dem Text aus `course.config.json` (`frame.topbarLeft` links, `frame.topbarBadge`
  rechts) und Footer mit `frame.footer`.
- Hover-State auf jedem Karten-, Zeilen- und Chip-Element: Border-Glow in der Akzentfarbe des
  Elements, Shadow, `translateY(-2px)`.
- Zeilenumbruch-Guard als eigener `<script>`-Block, byte-identisch zu
  `.claude/references/no-orphans.js`, plus `p, li { text-wrap: pretty; }` im CSS.
- `prefers-reduced-motion`-Block am Ende des CSS.
- Responsive-Stufen bei 900px und 540px, Hover-Transforms auf Mobil deaktiviert.

---

## Fallen, die schon Zeit gekostet haben

- **In Flex-Listenpunkten den Inhalt IMMER in einen `<span>` fassen.** Liegen `<strong>`-Label und
  Text lose im `li` mit `display: flex`, macht Flexbox aus jedem Knoten ein eigenes Flex-Item: das
  Label wird zur schmalen Spalte, der Text bricht daneben zerrissen um.
- **Guard-Snippet niemals mit literalem geschütztem Leerzeichen schreiben.** Immer die Escape-Schreibweise
  `'\u00A0'` benutzen. Ein literales Zeichen wird beim Kopieren still zu einem normalen Leerzeichen, der Guard
  ersetzt dann Leerzeichen durch Leerzeichen und wirkt scheinbar gar nicht. Kontrolle: im fertigen
  File darf kein einziges geschütztes Leerzeichen im Quelltext stehen, dafür genau vier Vorkommen
  von `u00A0`. Sicherster Weg: den Block programmatisch aus `no-orphans.js` einsetzen statt abtippen.
- **Guard mehrfach anstoßen.** `load` allein reicht nicht, die externe Font-Datei verzögert das Event.
  DOMContentLoaded, load, `fonts.ready` und zwei Timeouts.
- **Nach jedem dynamischen Text-Update per JS** ein `window.dispatchEvent(new Event('resize'))`, sonst
  läuft der Guard über den neuen Text nicht.
- **Niemals per Skript ab einem Marker wie `/* ═` ersetzen.** Dieser Marker steht auch in den
  CSS-Kommentaren. Änderungen an bestehenden Dateien nur über eindeutige, mehrzeilige Suchmuster.
- **Interaktive Panels brauchen `min-height` auf Titelzeilen**, sonst springt das Layout beim Umschalten.
- **`aspect-ratio` plus `align-items: stretch` sprengt jedes Grid.** Das Item bekommt die Zeilenhöhe
  zugewiesen und rechnet daraus seine Breite. Entweder `align-self: start` setzen oder das Element
  über die volle Breite legen.
- **Silbentrennung immer begrenzen.** Nacktes `hyphens: auto` trennt in schmalen Karten so aggressiv,
  dass „die meis-ten" entsteht. Immer zusammen setzen: `hyphenate-limit-chars: 11 5 4` plus die
  `-webkit-hyphenate-limit-before` und `-after`-Paare. Danach können vorher kaschierte Waisen
  auftauchen, also QA erneut laufen lassen.
- **`DELLE` ist keine Waise und keine Treppe**, sondern eine Zeile mittendrin, die unter 62 Prozent
  der Breite fällt. Ursache ist fast immer ein zu langer unteilbarer Block in der Folgezeile. Lösung
  ist Umtexten mit kürzeren Wörtern, nicht mehr Guard.
- **`TREPPE` nicht per Zeichenzählen bekämpfen.** Bei kurzen Texten in gleichförmigen Karten-Grids
  stattdessen `text-wrap: balance` auf die Karten-Absätze legen: das gleicht die Zeilen auf allen
  Breiten aus, wo Umtexten nur eine Breite fixt und die nächste bricht. Umtexten bleibt das Mittel
  für lange Fließtexte.
- **Videos blockieren Headless-Chrome.** Die QA-Skripte entfernen sie deshalb in ihrer Prüfkopie.
- **Der Video-Wechsel steht als LETZTE Anweisung im Umschalter.** Läuft er vorher und das Element
  fehlt (genau der Fall in der QA-Prüfkopie), wirft er und alle Textzuweisungen danach werden
  übersprungen. Die QA misst dann stillschweigend immer denselben Zustand und meldet sauber.
  Zusätzlich in die Funktion: `if (!video || typeof video.load !== 'function') return;`.
- **Niemals `transition: all` auf Elementen in einem ein- und ausblendbaren Overlay.** Steht am
  Container `visibility: hidden` plus `transition: visibility`, erben die Kinder die Sichtbarkeit,
  starten aber wegen `all` ihre eigene Visibility-Transition. Die Folge sind Knöpfe, die unsichtbar
  bleiben, obwohl sie im DOM korrekt liegen. Immer die Eigenschaften einzeln listen.
- **Künstliche `resize`-Events zerstören jeden Zoomzustand.** Der Guard und jede Demo feuern
  `window.dispatchEvent(new Event('resize'))`. Wer darauf mit einem Neu-Einpassen reagiert, setzt dem
  Nutzer den Zoom ständig zurück. Immer die tatsächliche Größe vergleichen und nur bei echter
  Änderung reagieren.
- **SVG `<use>` ignoriert Nachfahren-Selektoren.** Der geklonte Inhalt liegt in einem Shadow-Tree.
  Nur Vererbung kommt durch: `fill` und `stroke` auf die umgebende Gruppe legen, nie auf die Formen
  im `<defs>`-Block.
- **Beschriftungen gehören IN die Fläche, die sie benennen.** Ein Label auf der Linie ist unlesbar,
  ein Label knapp außerhalb wird der Nachbarzone zugeordnet. Position herleiten und danach am
  Screenshot prüfen, geschätzte Koordinaten sitzen fast nie auf Anhieb.
- **Die QA sieht nur den Startzustand einer Demo.** Hat eine Lektion einen Umschalter, müssen die
  übrigen Zustände separat geprüft werden. Dafür `.claude/references/qa-zustaende.py` nutzen:
  es klickt jeden Chip durch und legt von jedem Zustand einen Screenshot ab. Kartentitel in schmalen
  Spalten sind die häufigste Fundstelle.
- **Interaktionen nach dem Laden lassen sich nicht per Screenshot prüfen.** Headless-Chrome nimmt den
  Frame zu früh auf. Für solche Prüfungen den Zustand per `--dump-dom` auslesen statt sich auf das
  Bild zu verlassen.

---

## Struktur-Check nach jedem Skript-Umbau

Wer Markup per Skript oder regulärem Ausdruck ersetzt, erzeugt früher oder später ein `</div>` zu
viel oder zu wenig. Der sichtbare Schaden ist immer derselbe: ein Block bricht aus dem Container aus
und läuft über die volle Fensterbreite. Der Umbruch-Hook merkt davon nichts, weil der Text an sich
korrekt bricht.

Deshalb nach JEDEM skriptgestützten Markup-Eingriff einen Tag-Stack-Check laufen lassen (Python,
`html.parser`): Tags auf einem Stack mitzählen und melden, wenn ein schließendes Tag nicht zum
obersten offenen passt. Der Stack muss am Ende leer sein.

Ersetzungen immer an einem eindeutigen mehrzeiligen Muster verankern. Sicherer ist, den kompletten
Block zwischen zwei eindeutigen Markern auszutauschen, statt am Ende irgendein `</div>` mitzunehmen.

---

## Videos einbetten

**Eigene Clips immer als lokale Datei.** `<video src="name.mp4" autoplay loop muted playsinline>`
im Rahmen mit Caption unten links, Datei liegt neben der HTML. Das läuft auch über `file://`.

**Fremde Videos von einer Plattform nie als nacktes iframe.** Unter `file://` verweigern die meisten
Anbieter die Einbettung. Stattdessen eine Thumbnail-Fassade:

1. Ein `<button>` mit dem Vorschaubild und einem Play-Kreis darüber, `aspect-ratio: 16/9`.
2. Beim Klick setzt JavaScript das iframe direkt in die Seite ein.
3. **Niemals per `window.open` auf die Plattform weiterleiten.** Das Video muss in der Lektion laufen.

Darunter eine Meta-Zeile mit Titel, Kanal und Datum. Nebeneffekt: die Seite lädt kein fremdes Skript,
solange niemand auf Play drückt.

**Vorschau immer über HTTP, nie über `file://`.** Sonst ist jede Einbettung in der Vorschau tot.
Dafür liegt `scripts/serve.sh` bereit.

Stil-Block, Modell und Prompt-Regeln für eigene Clips stehen in `video-prompts.md`.

---

## Quellen prüfen, nicht nur den Statuscode

Ein Statuscode-Check auf 200 beweist gar nichts. Manche Seiten liefern für nicht existierende Pfade
eine vollwertige 200-Antwort mit einer Fehlerseite darin, andere eine leere JavaScript-Hülle. Beides
stünde sonst als „geprüfter Beleg" auf einer Lektion und führte beim ersten Klick ins Leere.

Ablauf für jede Quellenangabe:

1. Statuscode holen (schneller Ausschluss echter 404).
2. Inhalt gegenlesen: worum geht es hier, welcher Titel, welches Datum.
3. Erst wenn Titel und Thema zur Behauptung auf der Lektion passen, den Link setzen.

Lässt sich eine Quelle nicht verifizieren, kommt die Karte ohne Link aus und nennt die Fundstelle im
Klartext. Ein fehlender Link ist harmlos, ein toter Link beschädigt die Glaubwürdigkeit der ganzen
Lektion.

---

## Beispiele verankern, nicht ans Tagesgeschehen hängen

Ein Kurs läuft Jahre. Jede Formulierung, die ein Beispiel zum aktuellen Fall erklärt, gibt der
Lektion ein Verfallsdatum: „Das beste Beispiel dafür ist gerade X" ist in drei Monaten falsch, obwohl
der Inhalt stimmt, und zwingt zur Neuaufnahme des Videos.

Regel: Das Beispiel bekommt eine Jahreszahl, die Beschreibung steht im Präteritum, die Lehre daraus
im Präsens. Gleiches gilt für Kicker und Labels. Ebenso verboten sind Rangaussagen über die Zeit
(„der jüngste Fall", „der Neuzugang"), weil sie beim nächsten Ereignis falsch werden. Stattdessen die
Jahreszahl nennen und zählen.

Prüfmuster vor der Abnahme:

```
grep -oE '[^<>]*\b(gerade|aktuell[a-z]*|derzeit|momentan|jüngst[a-z]*|neuest[a-z]*|Neuzugang|inzwischen|mittlerweile|kürzlich)\b[^<>]*' datei.html
```

Unbedenklich bleiben allgemeine Zeitbezüge ohne Ereignisbindung, weil sie keine Behauptung über einen
einzelnen Vorgang aufstellen.
