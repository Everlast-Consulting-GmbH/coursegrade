---
name: coursegrade-qa
description: Prüft eine oder alle Kurs-Lektionen vor der Abnahme. Führt die Umbruch-QA über fünf Breiten, die visuelle Geometrie-QA über drei Breiten und die Zustands-QA für interaktive Demos aus, sieht sich die Screenshots an und meldet die Funde sortiert nach Schwere. PFLICHT-TRIGGER: QA, prüfen, abnehmen, Qualitätscheck, Lektion prüfen, alle Folien prüfen, Umbruch prüfen, Screenshots prüfen, coursegrade qa. Aktiviere diesen Skill immer, wenn eine Lektion abgenommen oder ein ganzer Kurs vor Veröffentlichung geprüft werden soll.
---

# Coursegrade QA

Prüft Lektionen vor der Abnahme. Der Skill findet Fehler, er behebt sie nicht automatisch: bei jedem
Fund gehört eine Entscheidung dazu, ob umgetextet, umgebaut oder die Regel bewusst ausgenommen wird.

---

## Die drei Prüfungen

| Prüfung | Skript | Findet |
|---|---|---|
| Umbruch | `.claude/references/qa-umbruch.sh` | `EINWORT`, `KURZ`, `TREPPE`, `DELLE` auf fünf Breiten |
| Geometrie und Bild | `.claude/references/qa-visual.sh` | `UEBERLAUF`, `RAUSGEFALLEN`, `PASST-NICHT`, plus Screenshots auf drei Breiten |
| Zustände | `.claude/references/qa-zustaende.py` | alles, was erst nach einem Klick sichtbar wird |

Dazu der statische Teil, den der Hook nach jedem Schreiben ohnehin ausführt: Gedankenstriche, fehlender
oder abweichender Guard, literales geschütztes Leerzeichen, fehlende Topbar oder Footer.

---

## Ablauf für eine einzelne Lektion

1. **Statisch:** `grep -n "—\|–" <datei>` und den Guard gegen `.claude/references/no-orphans.js`
   diffen. Er muss byte-identisch sein.
2. **Umbruch:** `qa-umbruch.sh` laufen lassen. Ziel ist `SAUBER` auf allen fünf Breiten.
3. **Geometrie:** `qa-visual.sh` laufen lassen.
4. **Screenshots wirklich ansehen.** Der Geometrie-Check findet nur harte Fehler, keine hässlichen
   Abstände, keine falsch platzierten Beschriftungen, keine Karte, die aus dem Raster fällt.
   Screenshots nie mit einer Full-Page-Option aufnehmen: die Sektionen starten auf `opacity: 0` und
   werden erst beim Scrollen eingeblendet, ein Full-Page-Shot liefert leere Flächen.
5. **Zustände:** Hat die Seite Chips, Regler oder Akkordeons, `qa-zustaende.py` durchlaufen und die
   Bilder ansehen. Kartentitel in schmalen Spalten sind die häufigste Fundstelle.
6. **Zeitbezüge:** Prüfmuster aus `course-standards/AGENTS.md` laufen lassen und jede Fundstelle
   bewerten. Ein Beispiel, das ans Tagesgeschehen gehängt ist, ist in drei Monaten falsch.

---

## Ablauf für einen ganzen Kurs

Alle Lektionen einsammeln (`modules/**/*.html`, versteckte Dateien und Prüfkopien ausgenommen), jede
durch Schritt 1 bis 3 schicken und die Funde in einer Tabelle sammeln: Datei, Meldung, Breite,
Textstelle.

Danach sortiert berichten:

1. **Blocker:** `EINWORT`, `UEBERLAUF`, `RAUSGEFALLEN`, fehlender Guard, Gedankenstrich. Diese Funde
   verhindern die Abnahme.
2. **Zu beheben:** `KURZ`, `TREPPE`, `DELLE`, `WAISE`.
3. **Anzusehen:** alles, was nur im Screenshot auffällt.

**Niemals still kürzen.** Wenn nur ein Teil der Lektionen geprüft wurde, gehört das in den Bericht:
„geprüft wurden 12 von 34 Lektionen" statt einer Liste, die aussieht wie ein vollständiger Befund.

---

## Wie die Funde behoben werden

| Meldung | Ursache | Lösung |
|---|---|---|
| `EINWORT` | Zeile mit einem Wort | umtexten, nie erzwungener Umbruch |
| `KURZ` | Überschriftenzeile unter drei Wörtern | Überschrift kürzen |
| `TREPPE` | letzte Zeile unter 30 Prozent | bei kurzen Kartentexten `text-wrap: balance`, bei langen Fließtexten umtexten |
| `DELLE` | Zeile mittendrin unter 62 Prozent | kürzere Wörter, meist blockiert ein unteilbarer Ausdruck die Folgezeile |
| `WAISE` | letztes Element allein in der Reihe | Grid-Spaltenzahl anpassen, nicht `flex-wrap` benutzen |
| `UEBERLAUF` | Inhalt breiter als sein Kasten | Padding, Breite oder Silbentrennung prüfen |
| `PASST-NICHT` | SVG-Text passt nicht in seinen Kreis | Text kürzen oder Radius anpassen |

Der Guard ersetzt kein gutes Texten. Wenn er drei Wörter nach unten ziehen muss, ist der Text zu lang.

---

## Bekannte Grenzen der QA

- Der Hook und die Skripte sehen nur den **Startzustand** interaktiver Demos.
- **Videos blockieren Headless-Chrome**, die Skripte entfernen sie deshalb in ihrer Prüfkopie. Ein
  Umschalter, der das Video zuerst wechselt und dann die Texte setzt, wirft in dieser Prüfkopie und
  überspringt alle Zuweisungen danach. Die QA misst dann immer denselben Zustand und meldet sauber.
  Deshalb steht der Video-Wechsel als letzte Anweisung im Umschalter.
- **Ein Statuscode-Check auf Links beweist nichts.** Inhalt gegenlesen.
- **Kontrast und Trefferflächen** prüfen die Skripte nicht. Bei farbigen Sonderfällen von Hand
  nachrechnen: 4.5:1 für Fließtext, 3:1 für große Schrift, 44px Höhe für alles Anklickbare auf Mobil.
