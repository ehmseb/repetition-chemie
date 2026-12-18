# Repetition Chemie Klasse 1: Leitprogramm (Weg B)

Geführtes Leitprogramm für die selbständige Repetition der Chemie aus Klasse 1 zu Beginn
der 2. Klasse. Fünf Themen mit Lernzielen, Blitzlicht, Leseportionen (Buchseiten und
Skriptkapitel), Übungen mit Lösungen und Multiple-Choice-Lernchecks.

- `index.html` ist die ganze Seite, ohne Server und ohne KI-Anbindung.
- Der Fortschritt bleibt im Browser (localStorage) und lässt sich als Datei sichern.
- Der Link zum Lernassistenten auf GymiMate steht in `quelle/shell.html` als `GYMIMATE_URL`.

## Inhalt ändern

Texte, Übungen und Lernchecks stehen in `quelle/content.js`, die SOL-Fragen in
`quelle/fragen.json`, Layout und Logik in `quelle/shell.html`. Danach neu bauen:

```
python3 quelle/build.py index.html
```

## Veröffentlichung

Jeder Push auf `main` veröffentlicht `index.html` über GitHub Pages
(Settings → Pages → Source: GitHub Actions).
