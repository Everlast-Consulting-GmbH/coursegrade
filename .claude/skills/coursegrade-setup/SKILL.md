---
name: coursegrade-setup
description: Richtet einen frischen Coursegrade-Klon für einen konkreten Kurs ein. Liest die ausgefüllte Outline.md, erfasst Marke, Farbschema, Schriften und Rahmen-Texte, inventarisiert das Material in assets/ und input/, schreibt course.config.json, legt die Modulordner an und erzeugt die erste Referenz-Lektion. PFLICHT-TRIGGER: Setup, Kurs einrichten, Workspace einrichten, loslegen, starten, Farbschema festlegen, Branding einrichten, coursegrade setup. Aktiviere diesen Skill immer, wenn course.config.json noch fehlt und jemand mit dem Kurs anfangen will.
---

# Coursegrade Setup

Der einzige Skill, der beim Start gebraucht wird. Er verwandelt den leeren Template-Klon in einen
Workspace für einen konkreten Kurs. Danach übernehmen `coursegrade-lesson` und `coursegrade-qa`.

Sprache: mit dem Nutzer in der Sprache reden, die er benutzt. Dateiinhalte in der Kurssprache.

---

## Was dieser Skill nicht tut

**Er schreibt keine Outline.** Die Kursstruktur kommt vom Nutzer. `Outline.md` liegt als leere Vorlage
im Repo und muss ausgefüllt sein, bevor das Setup läuft. Wer keine Outline hat, hat noch keinen Kurs,
sondern eine Idee, und dafür ist dieses Werkzeug nicht da.

**Er erfindet keine Inhalte.** Alles, was in `course.config.json` landet, stammt aus der Outline, aus
`assets/`, aus `input/` oder aus einer Antwort des Nutzers.

---

## Ablauf

### Schritt 0: Kontext feststellen

- Existiert `course.config.json` im Wurzelverzeichnis? Dann ist der Kurs bereits eingerichtet. Nicht
  überschreiben, sondern fragen, was geändert werden soll, und nur diesen Teil anfassen.
- Existiert sie nicht, ist es ein frischer Klon. Weiter mit Schritt 1.

### Schritt 1: Harte Sperre auf die Outline

Lies `Outline.md`.

**Enthält sie noch die Vorlagen-Platzhalter oder weniger als zwei Module, brich hier ab.** Erkläre in
drei Sätzen, was hineingehört (Module in Reihenfolge, je Modul die Lektionen mit sprechenden Titeln),
verweise auf die Vorlage in der Datei und biete an, eine vorhandene Struktur aus einem Dokument, einer
Tabelle oder einer Textdatei zu übernehmen, wenn der Nutzer sie hat. Dann warte.

Diese Sperre existiert, weil jeder spätere Schritt auf der Outline aufbaut. Ein Setup auf halber
Outline erzeugt Modulordner, die gleich wieder umbenannt werden müssen.

### Schritt 2: Material aufnehmen

Sieh dir an, was da ist, statt danach zu fragen:

- `assets/` auflisten: Logo, Schriftdateien, Bilder, Beispielfolien, Screenshots.
- `input/` auflisten: Handbücher, Transkripte, Recherche, alte Kursunterlagen.

Berichte in einer kurzen Liste, was gefunden wurde. Fehlt ein Logo, sag es und mach weiter, das Setup
funktioniert auch ohne.

### Schritt 3: Identität erfassen

Frag nach, was aus der Outline nicht hervorgeht. Nutze ein Rückfrage-Werkzeug mit anklickbaren
Optionen, wenn eines verfügbar ist, sonst nummerierte Vorschläge. Immer eine Option „etwas anderes,
ich schreibe es selbst".

1. **Kursname**, falls er nicht schon oben in der Outline steht.
2. **Zielgruppe** in einem Satz. Steuert später Ton und Beispieltiefe.
3. **Topbar links**: meist die Domain der Kursplattform.
4. **Badge rechts**: Vorschlag „Kursinterner Inhalt".
5. **Footer**: Vorschlag `© <Firma>. Alle Rechte vorbehalten.`
6. **Plattform**, auf der der Kurs ausgeliefert wird.

### Schritt 4: Farbschema festlegen

Das ist der Schritt, an dem der Kurs sein Gesicht bekommt. Reihenfolge:

1. **Liegt ein Logo in `assets/`?** Dominante Farben auslesen und als Ausgangspunkt vorschlagen.
2. **Sonst drei Richtungen anbieten**, jede mit einem Satz Begründung, zum Beispiel warmes Amber für
   Handwerk und Wissen, tiefes Teal für Technik und Ruhe, gebranntes Kupfer für Handel und Praxis.
3. Für die gewählte Richtung die vollständigen Tokens berechnen: `brand`, `brandLight`, `brandRgb`.

**Zwei harte Regeln, die nicht verhandelbar sind:**

- **Die Markenfarbe darf nicht Blau, Grün, Rot oder Violett sein.** Diese vier tragen im Kurs eine
  feste Bedeutung (Technik, funktioniert, funktioniert nicht, Zukunft). Eine grüne Marke entwertet
  jede Aussage über etwas, das funktioniert. Wenn der Nutzer auf einer dieser Farben besteht, erkläre
  den Konflikt, schlage die nächstgelegene freie Farbe vor und folge dann seiner Entscheidung.
- **Kontrast prüfen, bevor die Farbe gesetzt wird.** Fließtext braucht 4.5:1 gegen den Grund, große
  Schrift 3:1. Fällt die gewählte Farbe als Text durch, wird sie im Kurs zur Fläche (Marker, Rand,
  Glow) und eine abgedunkelte Variante `brandDeep` übernimmt die Textrolle. Sag das dem Nutzer, statt
  es still zu tun.

Danach die Schriften klären: Display-Schrift für Überschriften, Body-Schrift für Fließtext. Hat der
Nutzer eine Hausschrift, deren Dateien in `assets/` liegen, diese einbinden. Sonst bei den Vorgaben
der Vorlage bleiben.

### Schritt 5: Bestätigung einholen

Fasse in einem kompakten Block zusammen: Kursname, Zielgruppe, Rahmen-Texte, Farbwerte, Schriften,
Anzahl Module und Lektionen aus der Outline. Erst nach einem klaren Ja weiterschreiben.

### Schritt 6: Schreiben

1. **`course.config.json`** aus `course.config.example.json` erzeugen, mit allen erfassten Werten.
   Die Modul-Registry aus der Outline ableiten: fortlaufende Nummer, Titel, Slug in Kleinbuchstaben
   mit Bindestrichen und führender Nummer (`1-einfuehrung`, `2-grundlagen`). Umlaute im Slug
   auflösen (`ä` wird `ae`), im Titel bleiben sie erhalten. Hat ein Modul Untermodule, kommen sie als
   `submodules` mit demselben Muster dazu.
2. **Modulordner anlegen** unter `modules/`, je Modul einen leeren Ordner. Keine Lektionsordner
   vorab anlegen, die entstehen beim Bauen.
3. **Erste Referenz-Lektion erzeugen:** `templates/lesson.html` in das erste Modul kopieren, den
   Token-Block durch die neuen Werte ersetzen, Topbar-, Badge- und Footer-Text austauschen. Der Rest
   der Datei bleibt unverändert. Sie dient ab jetzt als Muster für alle weiteren Lektionen.
4. **`video.styleBlock`** in der Config: `KEY_COLOR` durch die Markenfarbe in Worten ersetzen.

### Schritt 7: Prüfen

`.claude/references/qa-umbruch.sh` auf die erzeugte Referenz-Lektion laufen lassen. Sie muss auf allen
fünf Breiten `SAUBER` melden. Dann `.claude/references/qa-visual.sh` und die Screenshots ansehen.

Meldet die QA etwas, liegt es fast immer an einem zu langen Rahmen-Text in der Topbar oder an einem
Farbwert, der den Kontrast reißt. Beheben, bevor der Nutzer die Datei sieht.

### Schritt 8: Übergabe

Sag in fünf Zeilen, was jetzt da ist und was als Nächstes passiert:

- wo `course.config.json` liegt und was darin geändert werden kann
- welche Modulordner angelegt wurden
- wo die Referenz-Lektion liegt und dass jede weitere von ihr abgeleitet wird
- dass eine neue Lektion mit „bau die Lektion <Titel>" entsteht
- dass `scripts/serve.sh` die Vorschau im Browser öffnet

Kein Ausblick darüber hinaus, keine Aufzählung von Möglichkeiten, die niemand erfragt hat.

---

## Wenn der Nutzer später etwas ändern will

- **Farbe ändern:** Tokens in `course.config.json` anpassen, dann denselben Ersetzungslauf über alle
  bereits gebauten Lektionen fahren. Immer den kompletten `:root`-Block zwischen den beiden
  Kommentar-Markern austauschen, nie einzelne Hex-Werte per Suchen und Ersetzen: dieselben Werte
  stehen auch in Verläufen und Schatten.
- **Rahmen-Text ändern:** Config anpassen, danach in allen Lektionen austauschen. Der QA-Hook meldet
  jede Datei, die noch den alten Text trägt, das ist die Kontrolle.
- **Modul umbenennen:** Registry in der Config ändern, Ordner umbenennen, dann alle Verweise prüfen.
