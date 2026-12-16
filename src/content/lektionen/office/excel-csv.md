---
titel: Wie öffne ich eine CSV-Datei richtig in Excel?
thema: office
gruppe: Excel im Büro
nummer: 25
niveau: Fortgeschritten
dauer: 10
darum: Viele Programme und das Online-Banking geben Listen als CSV-Datei aus. Öffnen Sie sie mit einem Doppelklick, stehen oft alle Angaben in einer Spalte oder Umlaute sind kaputt. So holen Sie die Liste sauber in Excel.
brauchen:
  - eine CSV-Datei, zum Beispiel Ihre Kontoumsätze aus dem Online-Banking
suchwoerter: [CSV, Export, Import, Umsätze exportieren, Online-Banking, alles in einer Spalte, Semikolon, Trennzeichen, Umlaute kaputt, komische Zeichen, Text in Spalten, Daten aus Text, aufteilen]
---

## Die Datei über Excel öffnen

1. Öffnen Sie Excel mit einer leeren Arbeitsmappe. Machen Sie **keinen** [Doppelklick](../../glossar/#doppelklick) auf die CSV-Datei.
2. Klicken Sie oben auf den Reiter **Daten**.
3. Klicken Sie ganz links auf **Aus Text/CSV**.
4. Suchen Sie die Datei, zum Beispiel im Ordner **Downloads**. Klicken Sie darauf und dann auf **Importieren**.

## Die Vorschau prüfen

1. Ein Fenster zeigt eine Vorschau der Liste. Prüfen Sie drei Dinge.
2. **Sind die Umlaute richtig?** Steht dort „MÃ¼nchen“ statt „München“, wählen Sie oben bei **Dateiursprung** einen anderen Eintrag. Meist hilft **65001: Unicode (UTF-8)** oder **1252: Westeuropäisch (Windows)**.
3. **Stehen die Angaben in eigenen Spalten?** Wenn nicht, wählen Sie bei **Trennzeichen** den Eintrag **Semikolon**.
4. **Sehen Beträge und Daten richtig aus?** Dann klicken Sie unten auf **Laden**.
5. Excel legt ein neues Blatt mit der Liste an. Sie ist als Tabelle mit Filterpfeilen formatiert.

> **Gut zu wissen:** CSV heißt „durch Komma getrennte Werte“. Es ist eine ganz einfache Textdatei. Sie enthält keine Formeln, Farben oder mehrere Blätter. Speichern Sie Ihre Arbeit deshalb danach als normale Excel-Datei.

## Eine Spalte nachträglich aufteilen

1. Steht doch einmal alles in einer Spalte, markieren Sie diese Spalte.
2. Klicken Sie im Reiter **Daten** auf **Text in Spalten**.
3. Wählen Sie **Getrennt** und klicken Sie auf **Weiter**.
4. Setzen Sie ein Häkchen bei **Semikolon** und klicken Sie auf **Fertig stellen**.

> **Im Büro:** Exporte aus Buchhaltung, Warenwirtschaft oder anderen Programmen kommen oft als CSV. Achten Sie besonders auf Nummern mit Nullen am Anfang. Lesen Sie dazu [„Warum verschwinden Nullen am Anfang meiner Nummer?“](../excel-lange-nummern/). Wie Sie die Liste danach mit einer anderen verbinden, steht in [„Wie verbinde ich zwei Listen mit SVERWEIS?“](../excel-sverweis/).

## Jetzt Sie!

Laden Sie in Ihrem Online-Banking die Umsätze des letzten Monats als CSV-Datei herunter. Öffnen Sie die Datei über **Daten** und **Aus Text/CSV**. Prüfen Sie Umlaute und Spalten und speichern Sie das Ergebnis als Excel-Datei. Haben Sie kein Online-Banking, nehmen Sie die Beispiel-Umsätze von der Seite [„Excel Schritt für Schritt“](../../excel-kurs/).

## Hat nicht geklappt?

- **Ich finde „Aus Text/CSV“ nicht:** Das Excel-Fenster ist sehr schmal. Machen Sie es größer, dann erscheinen alle Knöpfe.
- **Aus Beträgen wie 12.50 wurde ein Datum:** Die Datei nutzt einen Punkt statt eines Kommas. Klicken Sie in der Vorschau auf **Daten transformieren**, wenn Sie sich sicher fühlen. Sonst fragen Sie {{helfer}}.
- **Excel zeigt mehrere Hundert leere Zeilen:** Das ist in manchen Exporten so. Markieren Sie die leeren Zeilen und löschen Sie sie, wie in [„Wie füge ich eine Zeile ein oder lösche sie?“](../excel-liste-aendern/).
