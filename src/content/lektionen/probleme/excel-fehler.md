---
titel: Excel zeigt einen Fehler statt einer Zahl
thema: probleme
nummer: 6
dauer: 5
darum: In der Zelle steht ##### oder ein Wort mit Rautezeichen, zum Beispiel #WERT!. Das ist kein Grund zur Sorge. Jeder Fehler hat eine eigene Bedeutung und meist eine einfache Lösung.
brauchen:
  - die Excel-Datei mit dem Fehler
suchwoerter: [Excel Fehler, Rauten, "#####", "#WERT!", "#NV", "#DIV/0!", "#NAME?", "#BEZUG!", grünes Dreieck, Zahl als Text, Formel falsch, Summe falsch, Fehlermeldung Excel]
---

## Welcher Fehler steht in der Zelle?

1. **#####**: Die Spalte ist zu schmal für die Zahl. Machen Sie einen [Doppelklick](../../glossar/#doppelklick) auf die Linie rechts neben dem Buchstaben der Spalte.
2. **#WERT!**: Die Formel rechnet mit einem Wort. Prüfen Sie die Zellen, auf die die Formel zeigt. Oft steht dort ein Betrag mit Euro-Zeichen oder ein Leerzeichen.
3. **#DIV/0!**: Die Formel teilt durch null oder durch eine leere Zelle. Tragen Sie die fehlende Zahl ein.
4. **#NAME?**: Excel kennt ein Wort in der Formel nicht. Meist ist der Name der Funktion falsch geschrieben, zum Beispiel **SUME** statt **SUMME**.
5. **#NV**: Ein Verweis hat nichts gefunden. Lesen Sie dazu [„Wie verbinde ich zwei Listen mit SVERWEIS?“](../../office/excel-sverweis/).
6. **#BEZUG!**: Die Formel zeigt auf eine Zelle, die gelöscht wurde. Drücken Sie <kbd>Strg</kbd> + <kbd>Z</kbd>, wenn Sie gerade etwas gelöscht haben.

> **Gut zu wissen:** Klicken Sie auf die Zelle mit dem Fehler. Daneben erscheint ein kleines gelbes Zeichen mit einem Ausrufezeichen. Ein Klick darauf zeigt eine Erklärung von Excel.

## Die Summe stimmt nicht

1. **Steht eine Zahl links in der Zelle?** Zahlen stehen in Excel rechts. Eine Zahl links ist Text, oft mit einem kleinen grünen Dreieck in der Ecke. Klicken Sie auf die Zelle, dann auf das gelbe Zeichen und auf **In eine Zahl umwandeln**.
2. **Ist ein Filter an?** Blaue Zeilennummern zeigen, dass Zeilen versteckt sind. Siehe [„Wie finde ich bestimmte Einträge in einer langen Liste?“](../../office/excel-filtern/).
3. **Fehlt ein Cent?** Excel rechnet mit mehr Stellen, als es zeigt. Siehe [„Wie rechne ich mit einem festen Wert und runde auf Cent?“](../../office/excel-bezuege-runden/).

## Jetzt Sie!

Öffnen Sie eine leere Excel-Datei. Tippen Sie in eine Zelle **=5/0** und drücken Sie <kbd>↵ Enter</kbd>. Excel zeigt einen Fehler. Machen Sie ihn mit <kbd>Strg</kbd> + <kbd>Z</kbd> wieder rückgängig.

## Hat nicht geklappt?

- **Ich weiß nicht, was ich zuletzt geändert habe:** Drücken Sie mehrmals <kbd>Strg</kbd> + <kbd>Z</kbd>, bis der Fehler weg ist.
- **Nichts hilft:** Speichern Sie die Datei und fragen Sie {{helfer}}. Schreiben Sie vorher auf, was in der Zelle steht und welche Formel oben in der Leiste zu sehen ist.
