---
titel: Warum verschwinden Nullen am Anfang meiner Nummer?
thema: office
gruppe: Excel im Büro
nummer: 16
niveau: Fortgeschritten
dauer: 8
darum: Excel hält Nummern für Zahlen. Dann fällt die 0 am Anfang weg, oder lange Nummern werden verändert. Mit dem Format „Text“ bleibt jede Nummer, wie Sie sie eintippen.
brauchen:
  - eine Excel-Liste, zum Beispiel mit Telefonnummern oder Postleitzahlen
suchwoerter: [führende Null, Null verschwindet, Postleitzahl, Telefonnummer, Kundennummer, Kartennummer, lange Zahl, E+, Hochkomma, Text, Format Text, Zahl als Text, Datum statt Zahl]
---

## Das Problem

1. Tippen Sie in eine Zelle die Postleitzahl **01067** und drücken Sie <kbd>↵ Enter</kbd>.
2. In der Zelle steht nur noch **1067**. Excel hält die Postleitzahl für eine Zahl und lässt die Null weg.
3. Bei sehr langen Nummern ist es noch schlimmer. Excel merkt sich nur 15 Ziffern. Bei einer 16-stelligen Kartennummer wird die letzte Ziffer zu einer **0**.

## Eine ganze Spalte als Text einstellen

1. Klicken Sie oben auf den Buchstaben der Spalte, zum Beispiel **C**. Die ganze Spalte ist markiert.
2. Im Reiter **Start** steht in der Mitte ein Feld, meist mit dem Wort **Standard**. Klicken Sie auf den kleinen Pfeil daneben.
3. Wählen Sie ganz unten **Text**.
4. Tippen Sie jetzt die Nummern ein. Sie bleiben genau so, wie Sie sie schreiben, mit allen Nullen.

<div class="warnung">

**Achtung:** Stellen Sie das Format **vor** dem Eintippen ein. Ist eine Ziffer schon verloren, bringt das Format sie nicht zurück. Tippen Sie die Nummer dann noch einmal ein.

</div>

## Eine einzelne Nummer schnell retten

1. Tippen Sie vor die Nummer ein Hochkomma **`'`**. Es liegt auf der Taste rechts neben dem Ä, zusammen mit <kbd>⇧ Umschalt</kbd>.
2. Schreiben Sie also **`'01067`** und drücken Sie <kbd>↵ Enter</kbd>.
3. In der Zelle steht **01067**. Das Hochkomma sehen Sie nur oben in der Leiste, nicht in der Zelle und nicht auf dem Ausdruck.

> **Gut zu wissen:** In der Ecke der Zelle erscheint manchmal ein kleines grünes Dreieck. Excel fragt damit: „Soll das wirklich Text sein?“ Bei Nummern ist das richtig. Sie können das Dreieck übersehen.

> **Im Büro:** Kundennummern, Artikelnummern, Vertragsnummern und Kartennummern sind keine Zahlen zum Rechnen. Stellen Sie solche Spalten immer auf **Text**. So bleiben sie vollständig und lassen sich später richtig vergleichen.

## Jetzt Sie!

Stellen Sie in einer leeren Arbeitsmappe die Spalte **A** auf **Text**. Tippen Sie drei Postleitzahlen ein, die mit 0 beginnen, und eine Telefonnummer mit Vorwahl. Prüfen Sie, ob alle Nullen da sind.

## Hat nicht geklappt?

- **Excel zeigt 1,23457E+15:** Die Nummer ist zu lang für die Anzeige als Zahl. Stellen Sie die Spalte auf **Text** und tippen Sie die Nummer neu ein.
- **Aus 1-2 wurde ein Datum (01. Feb):** Excel hat die Eingabe für ein Datum gehalten. Drücken Sie <kbd>Strg</kbd> + <kbd>Z</kbd> und schreiben Sie ein Hochkomma davor: **`'1-2`**.
- **Mit den Nummern kann ich nicht mehr rechnen:** Das ist bei Text so gewollt. Beträge und Mengen gehören in Spalten mit dem Format **Standard** oder **Währung**.
