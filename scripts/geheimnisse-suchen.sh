#!/usr/bin/env bash
# Durchsucht die ganze Git-Historie mit Gitleaks.
# Aufruf: bash scripts/geheimnisse-suchen.sh <Pfad zu gitleaks>
#
# Ausgegeben werden nur Datei und Commit, nie der gefundene Wert.
# Ergebnis: 0 = nichts gefunden, 1 = Fund, 2 = Prüfung nicht gelaufen.
set -uo pipefail

gitleaks="${1:?Pfad zu gitleaks fehlt}"
ordner="$(mktemp -d)"
trap 'rm -rf "$ordner"' EXIT
bericht="$ordner/bericht.json"

if [ "$(git rev-parse --is-shallow-repository)" != "false" ]; then
  echo "Fehler: Die Historie ist nicht vollständig geladen." >&2
  exit 2
fi

# Eigene Fehlernummer für Funde. So bleibt ein Absturz von einem Fund unterscheidbar.
FUND=42
"$gitleaks" git . --log-opts="--all" --redact --no-banner --log-level=warn \
  --exit-code="$FUND" --report-format=json --report-path="$bericht" >"$ordner/ausgabe.txt" 2>&1
code=$?

case "$code" in
  0)
    echo "Nichts gefunden. Geprüft: $(git rev-list --all --count) Commits."
    ;;
  "$FUND")
    echo "Gitleaks hat etwas gefunden. Der Wert wird absichtlich nicht gezeigt."
    # Steuerzeichen entfernen, damit ein Dateiname das Protokoll nicht verändern kann.
    jq -r '[.[] | {File, Commit}] | unique[]
      | "Datei: \(.File | gsub("[[:cntrl:]]"; "?")), Commit: \(.Commit)"' "$bericht" || exit 2
    echo "Bitte den Schlüssel austauschen. Die Historie nicht umschreiben."
    exit 1
    ;;
  *)
    # Die Ausgabe von Gitleaks bleibt verborgen, sie könnte einen Wert enthalten.
    echo "Fehler: Gitleaks ist nicht durchgelaufen (Code $code)." >&2
    exit 2
    ;;
esac
