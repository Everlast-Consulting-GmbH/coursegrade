# modules

Hier entstehen die Lektionen. Der Ordner ist beim frischen Klon leer, die Modulordner legt der
Setup-Skill aus der Outline an.

Struktur:

```
modules/
└── <modul-slug>/                          aus course.config.json, mit Nummer
    └── <lektions-slug>/                   ohne Nummer, benannt nach dem Thema
        ├── <lektions-slug>.html           die Lektion
        └── clip.mp4                       optionale Medien, neben der HTML
```

Bei Modulen mit Untermodulen kommt eine Ebene dazu:

```
modules/<modul-slug>/<untermodul-slug>/<lektions-slug>/<lektions-slug>.html
```

Drei Regeln:

- Der Lektionsordner heißt exakt wie die HTML-Datei darin und trägt **kein** Nummern-Präfix.
- Nummeriert sind nur Modul- und Untermodulordner, und ihre Slugs stehen in `course.config.json`.
- Die Lektionsreihenfolge steht in `Outline.md`, nicht im Dateisystem.
