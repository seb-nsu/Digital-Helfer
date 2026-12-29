# Digital-Helfer

Ruhige Website mit Anleitungen in einfacher Sprache für ältere Menschen (PC, Office, iPhone,
Videoanrufe, Sicherheit, KI). Astro als statische Seite, Suche mit Pagefind, Veröffentlichung auf GitHub Pages.

## Befehle

- Entwickeln: `npm ci`, dann `npm run dev`
- Bauen: `npm run build` (Seite und Suchindex)
- Prüfen: `npm test` (baut die Seite, dann Links, Lektionen, Glossar und persönliche Daten)

## Aufbau

- `src/content/lektionen/<thema>/<name>.md`: eine Anleitung je Datei, Kopfdaten siehe README
- `src/content/glossar.yaml`: Fachwörter; `src/abschnitte.ts`, `src/config.ts`: Themen und Einstellungen
- `src/components/`, `src/layouts/`, `src/pages/`, `src/styles/`

## Regeln

- Alle Texte in einfacher Sprache und Sie-Form. Kurze Sätze, ein Schritt je Nummer.
- Jede Anleitung endet mit `## Jetzt Sie!` und, wenn sinnvoll, `## Hat nicht geklappt?`.
- Fachwörter beim ersten Vorkommen ins Glossar verlinken.
- Name und Telefonnummer der Hilfsperson nie ins Repository; sie kommen beim Bauen aus Umgebungsvariablen.
- Suchmaschinen bleiben ausgesperrt. Höchstens 9 Themen-Kacheln auf der Startseite.
- Kontrast, große Schrift und Bedienung per Tastatur nicht verschlechtern.
