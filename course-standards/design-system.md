# Design-System

Single Source of Truth für das Aussehen aller Kurs-Lektionen. Alle Werte hier sind Tokens: sie stehen
einmal in `course.config.json` und einmal als CSS-Variablen im `:root`-Block jeder Lektion. Wer eine
Farbe hart ins Markup schreibt, bricht das System.

---

## Grundlagen

- **Format:** scrollbare Standalone-HTML-Datei, keine 16:9 Folien. Eine Datei pro Lektion, alles
  darin, keine externen Abhängigkeiten außer den Web-Fonts.
- **Container:** `max-width: 960px` als Standard. Für tabellenlastige Lektionen bis `1200px` zulässig.
- **Grundmodus:** Dark. Der Light Mode ist die Abwechslungs-Variante für Daten- und Diagramm-Lektionen.

---

## Token-Block

Der Setup-Skill ersetzt genau diesen Block. Alles darunter rechnet nur noch mit Variablen.

```css
:root{
  --brand:#E8C468;              /* Markenfarbe, das Einzige was hier zählt */
  --brand-light:#FFF3D0;        /* helle Variante für Verläufe */
  --brand-rgb:232,196,104;      /* dasselbe als Tripel, für rgba() */
  --dark:#0a0a0f;               /* Seitengrund */
  --dark-card:#111118;          /* Karten oben */
  --dark-surface:#16161f;       /* Karten unten, Verlaufsende */
  --dark-border:#1e1e2a;        /* Kartenrand */
  --text:#e0e0e8;               /* Fließtext */
  --text-muted:#8888a0;         /* Sekundärtext */
  --green:#70FAA0;              /* funktioniert */
  --blue:#70B8FA;               /* Werkzeug und Technik */
  --red:#FA7070;                /* funktioniert nicht */
  --orange:#FAB870;             /* Warnung, Übergang */
  --violet:#B18AFA;             /* Zukunft und Karriere */
  --container:960px;
}
```

**Die Markenfarbe darf nicht Blau, Grün, Rot oder Violett sein.** Diese vier tragen im Kurs eine feste
Bedeutung. Eine grüne Marke würde jede „funktioniert"-Aussage entwerten. Gelb, Amber, Sand, Teal,
Magenta und Kupfer sind sichere Bereiche.

**Kontrast prüfen, bevor eine Farbe gesetzt wird.** Fließtext braucht 4.5:1 gegen den Grund, große
Schrift ab 24px oder 18.66px fett braucht 3:1. Eine Markenfarbe, die als Fließtext durchfällt, bleibt
Fläche: Marker, Rand, Glow, Balken.

---

## Typografie

| Element | Font | Weight | Größe | Extras |
|---|---|---|---|---|
| H1 | Display | 800 | `clamp(2.2rem,5.2vw,3.9rem)` | `letter-spacing:-.01em`, `line-height:1.06` |
| H2 | Display | 700 | `clamp(1.6rem,3.2vw,2.4rem)` | `line-height:1.18` |
| H3 | Display | 700 | `1.05rem` | `line-height:1.34` |
| Body | Body | 400 | 16px | `line-height:1.7` |
| Lead | Body | 400 | `1.06rem` | `max-width:780px`, muted |
| Labels | Display | 700 | `.54rem` bis `.7rem` | uppercase, `letter-spacing:1.5px` bis `2px` |

Zwei Schriften, nicht mehr: eine Display-Schrift (Mono oder eine markante Grotesk) für Überschriften
und Labels, eine gut lesbare Body-Schrift für den Fließtext. Die Vorlage nutzt JetBrains Mono und
Inter, beides frei verfügbar. Wer eine Hausschrift hat, tauscht sie in `course.config.json`.

**Gradient-Text** auf Akzentwörtern in der H1:

```css
.gradient-text{
  background:linear-gradient(135deg,var(--brand),var(--brand-light),var(--brand));
  background-size:200% 200%;
  -webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:transparent;
  animation:shimmer 8s ease-in-out infinite;
  text-shadow:none;
}
```

`text-shadow` zerstört Gradient-Text, weil dessen Füllung transparent ist und der Schatten
durchscheint. Deshalb steht `text-shadow: none` fest in der Regel.

---

## Hover, Pflicht auf allen interaktiven Elementen

Gilt für Karten, Boxen, Tags, Chips, Tabellenzeilen, Knöpfe und Kacheln.

**Der Glow trägt die Farbe des Elements, nicht pauschal die Marke.** Die Markenfarbe gilt nur für
Elemente ohne eigene Akzentfarbe. Sobald ein Element farbig markiert ist (grüner oder roter Balken,
farbiger Rand, farbiger Status), leuchtet es bei Hover in genau dieser Farbe. Eine grün berandete Box,
die in der Markenfarbe aufleuchtet, bricht die Farblogik der Seite.

Dafür trägt das Element seine Akzentfarbe als RGB-Tripel in einer Variable, und der Hover rechnet
damit. Eine Regel für alle Varianten:

```css
.karte           { --ac:var(--brand-rgb); }
.karte.positiv   { --ac:112,250,160; }   /* funktioniert */
.karte.negativ   { --ac:250,112,112; }   /* funktioniert nicht */
.karte::before   { background:linear-gradient(180deg,transparent,rgb(var(--ac)),transparent); }
.karte:hover{
  border-color:rgba(var(--ac),0.45);
  box-shadow:0 10px 40px rgba(0,0,0,0.44),0 0 30px rgba(var(--ac),0.12);
  transform:translateY(-2px);
}
```

- Große Elemente (Takeaway, Hero-Panel): `translateY(-2px)`, Shadow bis `rgba(0,0,0,0.5)`,
  Glow bis `0.15`.
- Top-Accent-Linie via `::before` wechselt bei Hover auf `opacity: 1`.
- Ab `max-width: 768px` alle Hover-Transforms auf `transform: none` setzen.

---

## Box-Styling

**Standard-Karte**

- `background: linear-gradient(145deg, var(--dark-card), var(--dark-surface))`
- `border: 1px solid var(--dark-border)`
- `border-radius: 16px` bis `22px` je nach Größe
- `padding: 24px` bis `34px` je nach Inhalt
- `box-shadow: 0 6px 26px rgba(0,0,0,0.32)`
- Akzentbalken via `::before`, links senkrecht oder oben waagerecht

**Highlight-Box (Takeaway, Hero-Panel)**

- Heller Verlauf: `linear-gradient(135deg, rgba(var(--brand-rgb),0.10), rgba(var(--brand-rgb),0.02))`
- Rand: `rgba(var(--brand-rgb),0.24)`
- Top-Accent als 3px-Verlaufslinie
- **Bei zentriertem Text niemals `border-left: 4px solid`.** Nur Top-Accent oder Rundum-Rand.

**Note-Box**

Linker Rand in der Akzentfarbe, Verlauf nach rechts auslaufend, Radius nur rechts.

---

## Section-Divider

```css
.section-divider{
  width:100%;height:1px;position:relative;
  background:linear-gradient(90deg,transparent,rgba(var(--brand-rgb),0.2),transparent);
}
.section-divider::after{
  content:'';position:absolute;top:50%;left:50%;width:6px;height:6px;
  background:var(--brand);box-shadow:0 0 16px rgba(var(--brand-rgb),0.6);
  transform:translate(-50%,-50%) rotate(45deg);
}
```

---

## Animationen

| Element | Dauer | Kurve |
|---|---|---|
| Glow-Orbs drift | 18s bis 30s | `ease-in-out infinite`, Translate 20px bis 40px |
| Gradient-Shimmer | 8s | `ease-in-out infinite`, background-position |
| Fade-up beim Scrollen | 0.8s | `cubic-bezier(.16,1,.3,1)`, opacity 0 nach 1, translateY 36px nach 0 |
| Zahlen-Countup | 1400ms | `ease-out`, ab 40 Prozent Sichtbarkeit |
| Zustandswechsel in Demos | 0.5s | `cubic-bezier(.16,1,.3,1)` |

Am Ende jedes CSS steht ein `prefers-reduced-motion`-Block, der alle Animationen und Transitions
abschaltet und `.fade-up` sofort sichtbar macht.

---

## Responsive Breakpoints

```css
@media (max-width:900px){
  /* Mehrspaltige Raster auf eine Spalte, Sektions-Padding von 68px auf 52px */
}
@media (max-width:768px){
  /* Alle Hover-Transforms auf transform: none */
}
@media (max-width:540px){
  /* Container-Padding 14px, Glow-Orbs ausblenden */
}
```

---

## Light-Mode-Variante

Der Dark Mode bleibt Standard. Der Light Mode ist die Abwechslung für Daten- und Diagramm-Lektionen,
wo dunkle Flächen über mehrere Seiten hinweg erdrückend wirken.

```css
--paper:#F4F3EE;      /* Grund, warmes Off-White */
--paper-2:#FFFFFF;    /* Karten */
--ink:#14141A;        /* Überschriften */
--ink-2:#3B3B47;      /* Fließtext */
--muted:#6E6E7E;      /* Sekundärtext */
--line:#E3E1D8;       /* Kartenrand */
--line-2:#D6D3C7;     /* Achsen, Trenner */
--brand-deep:#A88A12; /* abgedunkelte Marke, überall wo Marke zu Text wird */
```

Drei Regeln, die auf Papier anders laufen als auf Schwarz:

1. **Neon-Akzente funktionieren nicht.** Die Dark-Mode-Werte für Blau, Grün, Rot und Orange sind für
   schwarzen Grund gemischt und verschwinden auf Weiß. Im Light Mode gelten abgedunkelte Varianten:
   `--blue:#2563C9`, `--red:#C62828`, `--amber:#B26A00`, `--violet:#6D3FC4`, `--green:#177F4B`.
2. **Eine helle Markenfarbe wird nie zu Text.** Sie bleibt Fläche: Marker hinter Headline-Wörtern,
   Hintergrund von Note- und Takeaway-Boxen, Glow-Orb. Wo sie als Schrift oder Rand nötig ist, kommt
   `--brand-deep` zum Einsatz.
3. **Tiefe kommt aus Schatten, nicht aus Rändern.** Jede Karte bekommt zwei Ebenen
   (`0 2px 5px rgba(20,20,26,0.035), 0 12px 30px rgba(20,20,26,0.045)`), beim Hover wandern beide
   Werte nach oben. Ein einzelner harter Schatten sieht nach Bootstrap aus.

Statt Gradient-Text bekommen Akzentwörter im Light Mode eine Markerfläche:

```css
.mark{
  position:relative;display:inline;color:var(--ink);
  background-image:linear-gradient(180deg,
    rgba(var(--brand-rgb),0) 12%, rgba(var(--brand-rgb),0.95) 12%,
    rgba(var(--brand-rgb),0.95) 92%, rgba(var(--brand-rgb),0) 92%);
  box-shadow:0 0 22px 6px rgba(var(--brand-rgb),0.55);
  padding:0 2px;
}
```

**Akzentfarbe je Sektion.** Statt einer Farbe für die ganze Seite trägt jede Sektion ihre eigene. Am
`<section>` steht `data-acc="blue"`, das CSS setzt daraus `--ac`, und alle Kinder lesen nur noch diese
Variable. Das hält die Seite farbig, ohne dass irgendwo eine Farbe hart im Markup steht.

**Diagramme.** Klassen für SVG-Charts, alle auf `--ac` bezogen: `.ax` und `.ax-d` für Achsen und
gestrichelte Hilfslinien, `.ax-t` für Beschriftung, `.bar` mit 0.75 Deckkraft, `.ln` und `.ar` für
Linie plus Fläche, `.band` für markierte Zeitfenster. Zwei Fallen: ein Deckkraft-Verlauf über gefüllte
Flächen mit heller Beschriftung darin wird unten unlesbar, deshalb nicht unter 0.85 ziehen. Und die
Geometrie immer vorher ausrechnen statt schätzen: Balkenpositionen, Nulllinie und Skalierung einmal
berechnen und die fertigen Werte ins SVG schreiben.
