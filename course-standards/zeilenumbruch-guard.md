# Zeilenumbruch-Guard, Pflicht in jeder Lektion

## Das Problem

Die Regel „niemals ein einzelnes Wort allein in einer Zeile" lässt sich mit reinem CSS nicht
garantieren. `text-wrap: balance` und `text-wrap: pretty` sind Heuristiken: der Browser bricht
trotzdem in eine Waisenzeile, sobald die Zeichenzahl pro Zeile knapp wird, und bei erzwungenen `<br>`
greift die Balancierung nur innerhalb des jeweiligen Abschnitts.

Ebenso wenig hilft manuelles Umtexten allein: Was bei 1440px sauber umbricht, kippt bei 1180px wieder.

## Die Lösung: messen statt hoffen

Ein kleines Skript prüft nach dem Layout, wie viele Wörter tatsächlich in jeder gerenderten Zeile
stehen, und klebt zu kurze Zeilen mit geschützten Leerzeichen an die Zeile davor. Es läuft bei
`DOMContentLoaded`, bei `load`, nach `document.fonts.ready`, nach zwei Timeouts und bei jedem
`resize`.

**Das Skript ist Pflichtbestandteil jeder Lektion.** Vorlage: `.claude/references/no-orphans.js`,
1:1 in einen eigenen `<script>`-Block der Seite kopieren. Keine externe Datei einbinden, Lektionen
sind standalone.

## Was das Skript abdeckt

- Jede gerenderte Zeile in Überschriften, Leads, Punchlines, Zitaten und Kartentiteln.
- Mindestens 2 Wörter pro Zeile bei Fließtext, mindestens 3 Wörter bei Überschriften.
- Erzwungene `<br>` bleiben erhalten, jeder Abschnitt wird für sich geprüft.
- Reagiert auf Resize, Font-Load und Zoom, also auch auf die Viewports der Kursplattform.
- Nimmt jede Änderung zurück, die den Umbruch verschlechtert oder das Element überlaufen lässt.

## Was das Skript NICHT ersetzt

Gute Texte. Der Guard verhindert die Waisenzeile, er macht aus einer schlechten Überschrift keine
gute. Die Regel „Zeilen ungefähr gleich lang" bleibt Handarbeit beim Texten. Wenn der Guard drei
Wörter nach unten ziehen muss, ist die Überschrift zu lang: dann umtexten.

## Selektor-Konvention

Der Guard sucht seine Elemente selbst: jedes Element, das Text direkt enthält, keine Block-Kinder hat,
mindestens 24 Zeichen trägt und nicht in der Topbar oder im Footer liegt.

- Mindestwortzahl anheben: `data-guard="3"` am Element.
- Element ausnehmen: `data-guard="off"`.

Überschriften bekommen automatisch 3, alles andere 2.

## Die eine Falle

**Niemals ein literales geschütztes Leerzeichen in den Guard schreiben.** Immer die
Escape-Schreibweise. Ein literales Zeichen wird beim Kopieren still zu einem normalen Leerzeichen, der
Guard ersetzt dann Leerzeichen durch Leerzeichen und wirkt scheinbar gar nicht.

Kontrolle im fertigen File: kein einziges geschütztes Leerzeichen im Quelltext, dafür genau vier
Vorkommen von `u00A0`. Der sicherste Weg ist, den Block programmatisch aus `no-orphans.js` in die
Datei zu setzen statt ihn abzutippen.

Der QA-Hook prüft beides: er meldet ein literales Zeichen und er vergleicht den eingebauten Block
byte-genau gegen `no-orphans.js`.

## Prüfung vor der Abnahme

```
.claude/references/qa-umbruch.sh "<pfad-zur-lektion.html>"
```

Das Skript rendert die Seite headless auf 1440, 1200, 1024, 860 und 620 Pixel Breite, misst jede
gerenderte Zeile und meldet:

| Meldung | Bedeutung | Lösung |
|---|---|---|
| `EINWORT` | eine Zeile enthält nur ein Wort | Text umschreiben, darf nie vorkommen |
| `KURZ` | eine Überschriftenzeile hat unter drei Wörtern | Überschrift kürzen oder umformulieren |
| `TREPPE` | die letzte Zeile füllt unter 30 Prozent der Breite | umtexten, oder `text-wrap: balance` bei kurzen Kartentexten |
| `DELLE` | eine Zeile mittendrin fällt unter 62 Prozent | kürzere Wörter, meist ist ein unteilbarer Block in der Folgezeile schuld |
| `SAUBER` | nichts zu tun | |

Die Lektion gilt erst als fertig, wenn auf allen fünf Breiten `SAUBER` steht.

Faustregel beim Texten: Bei einem 960px-Container passen in eine H1-Zeile rund 28 Zeichen, in eine
H2-Zeile rund 41 Zeichen. Wer darüber textet, erzeugt den Umbruch, den der Guard danach nur noch
abmildern kann.
