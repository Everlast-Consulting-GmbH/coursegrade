# Video-Prompts für Kurs-Clips

Lebendes Dokument. Jede neue Video-Runde ergänzt unten die Learnings, bevor der nächste Prompt
rausgeht. Wer das überspringt, macht denselben Fehler zweimal.

---

## Wofür überhaupt ein Clip

Nur wenn das Bild etwas erklärt, was Text nicht schafft. Ein Clip als Dekoration kostet Rendering-Zeit,
Ladezeit und Aufmerksamkeit, ohne etwas beizutragen. Vor jedem Clip die Frage beantworten: Welche
Aussage der Lektion wird durch Bewegung verständlicher.

Einbindung immer als lokale Datei neben der HTML:

```html
<video src="name.mp4" autoplay loop muted playsinline></video>
```

Nie als Plattform-Einbettung, wenn der Clip selbst erzeugt wurde. Lokale Dateien laufen auch über
`file://`, jede Einbettung tut das nicht.

---

## Setup

- **Modell:** jedes Text-zu-Video-Modell, das 5 Sekunden in 720p und 16:9 liefert. Der Stil-Block
  unten ist modellunabhängig formuliert und funktioniert bei allen gängigen Anbietern.
- **Parameter:** Dauer 5 Sekunden, Auflösung 720p, Seitenverhältnis 16:9, Audio aus.
- **Wo das eingetragen wird:** `course.config.json` unter `video.tool` und `video.styleBlock`.

Fünf Sekunden sind bewusst kurz. Ein Clip in einer Lektion läuft in einer Schleife, längere Clips
erzeugen einen sichtbaren Sprung am Loop-Punkt und kosten ein Vielfaches.

---

## Der Stil-Block

**Unverändert an JEDEN Prompt anhängen.** Er ist die Stil-Klammer über alle Videos eines Kurses und
wird nicht pro Clip variiert, sonst driften Kameraführung, Polygondichte und Lichtstimmung
auseinander.

Die Vorlage arbeitet mit einem Low-Poly-Stil, weil er drei Vorteile hat: er altert nicht wie
fotorealistische Renderings, er wirft keine Rechtefragen auf, und er lässt sich mit einer einzigen
Akzentfarbe steuern.

```
Low poly 3D animation, flat shaded faceted polygons, hard polygon edges, matte deep black background,
charcoal and dark grey materials, single warm KEY_COLOR key light and glowing KEY_COLOR accents,
faceless minimal low poly human figures, clean three quarter camera, locked camera with very slow subtle
motion, soft volumetric light, cinematic depth of field, seamless loop, no text, no letters, no logos,
no watermarks, no captions
```

`KEY_COLOR` wird einmal durch die Markenfarbe in Worten ersetzt („golden yellow", „deep teal",
„warm amber") und steht danach fest in `course.config.json`.

---

## Regeln für den Szenen-Prompt

1. **Nur die Szene beschreiben**, nie den Stil. Der Stil kommt aus dem Block oben.
2. **Bildaufbau explizit festlegen:** was liegt links, was rechts, was in der Mitte. Ohne Angabe
   komponiert das Modell frei und die Aussage kippt.
3. **Zielrichtung von Bewegung immer benennen und beenden.** Nicht „walks along the path", sondern
   „walks from A toward B and arrives at B, stepping under the scaffolding". Sonst läuft die Figur aus
   dem Bild oder ins Nichts.
4. **Wege und Linien begrenzen:** „the path ends at the scaffolding and does not continue past it",
   sonst führt der Weg über den Bildrand hinaus und entwertet das Bild.
5. **Alles Wichtige im Bild halten:** „both buildings stay fully inside the frame".
6. **Die Akzentfarbe ist die einzige Lichtfarbe** und markiert immer das Objekt, das die Bedeutung
   trägt. Nie mehrere farbige Hauptobjekte in einer Szene.
7. **Kein Text im Bild.** Steht im Stil-Block, trotzdem nie Beschriftungen, Schilder oder Displays mit
   Inhalt anfragen.
8. **Figuren bleiben gesichtslos.** Sobald Gesichter entstehen, wirkt es wie eine andere Bildwelt.

---

## Prüfung nach der Generierung

Ein Einzelbild aus jedem Clip ziehen und alle nebeneinander vergleichen:

```
ffmpeg -y -i clip.mp4 -vf "select=eq(n\,40),scale=640:-1" -vframes 1 chk.jpg
```

Geprüft wird auf gleiche Lichtstimmung, gleiche Polygondichte, gleiche Kamerahöhe. Weicht ein Clip ab,
neu generieren statt akzeptieren. Ein einzelner abweichender Clip fällt im fertigen Kurs sofort auf.

---

## Learnings

Hier tragen alle nach jeder Runde ein, was schiefgelaufen ist und wie der Prompt danach aussah. Format:
ein Absatz je Fall, mit dem Clip-Namen, dem Fehler und der Korrektur.

<!-- Beispiel:
### kreislauf.mp4, Runde 1
Fehler: Die Figur lief an der Baustelle vorbei ins Leere, weil der Weg kein Ende hatte.
Korrektur: Zielpunkt und Wegende explizit benannt, siehe Regel 3 und 4.
-->
