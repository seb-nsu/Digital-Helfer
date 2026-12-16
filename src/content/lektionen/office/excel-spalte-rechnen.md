---
titel: Wie rechne ich eine ganze Spalte auf einmal?
thema: office
gruppe: Excel
nummer: 9
dauer: 10
darum: Sie schreiben eine Rechnung nur einmal und ziehen sie nach unten. Excel rechnet dann jede Zeile für sich, zum Beispiel Menge mal Preis auf der Einkaufsliste.
brauchen:
  - einen Computer mit Microsoft Excel
  - eine kleine Einkaufsliste mit Mengen und Preisen
suchwoerter: [Formel kopieren, Formel nach unten ziehen, mal, multiplizieren, Menge mal Preis, Einkaufsliste, ganze Spalte, jede Zeile, Ausfüllkästchen, Gesamtpreis, Zeilen rechnen]
---

## Die Einkaufsliste anlegen

1. Öffnen Sie eine leere Arbeitsmappe.
2. Schreiben Sie in die erste Zeile vier Überschriften: **Artikel** in A1, **Menge** in B1, **Preis** in C1 und **Gesamt** in D1.
3. Tragen Sie ab Zeile 2 fünf Einkäufe ein. Zum Beispiel: **Äpfel**, **3**, **0,60**. Schreiben Sie Preise ohne Euro-Zeichen und mit Komma.

## Die erste Zeile rechnen

1. Klicken Sie auf **D2**.
2. Tippen Sie **=B2\*C2**. Das Sternchen **\*** bedeutet „mal“. Sie finden es auf der Tastatur rechts beim Ziffernblock oder mit <kbd>⇧ Umschalt</kbd> + <kbd>+</kbd>.
3. Drücken Sie <kbd>↵ Enter</kbd>. In D2 steht jetzt der Preis für alle Äpfel, zum Beispiel **1,8**.

## Die Rechnung nach unten ziehen

1. Klicken Sie wieder auf **D2**.
2. Zeigen Sie mit der Maus auf das kleine Quadrat unten rechts am grünen Rahmen, das [Ausfüllkästchen](../../glossar/#ausfuellkaestchen). Der Mauszeiger wird zu einem dünnen, schwarzen Kreuz.
3. Halten Sie die linke Maustaste gedrückt und ziehen Sie bis zur letzten Zeile Ihrer Liste. Lassen Sie los.
4. Jetzt steht in jeder Zeile der richtige Gesamtpreis.
5. Klicken Sie zur Probe auf **D4**. Oben in der Leiste steht **=B4\*C4**. Excel hat die Zeilennummer in jeder Zeile von selbst angepasst.

> **Gut zu wissen:** Statt zu ziehen, können Sie auch einen [Doppelklick](../../glossar/#doppelklick) auf das Ausfüllkästchen machen. Dann füllt Excel die Formel bis zur letzten Zeile der Liste aus.

## Die Summe darunter

1. Klicken Sie in die leere Zelle unter der letzten Zahl in Spalte **D**.
2. Klicken Sie im Reiter **Start** auf **Σ AutoSumme** und drücken Sie <kbd>↵ Enter</kbd>.
3. Das ist der Betrag für den ganzen Einkauf. Wie die AutoSumme funktioniert, steht auch in [„Wie lasse ich Excel rechnen?“](../excel-rechnen/).

## Jetzt Sie!

Legen Sie die Einkaufsliste mit fünf Artikeln an. Rechnen Sie in D2 Menge mal Preis und ziehen Sie die Rechnung nach unten. Ändern Sie danach eine Menge und schauen Sie, wie sich Gesamtpreis und Summe ändern.

## Hat nicht geklappt?

- **In allen Zeilen steht dasselbe Ergebnis:** Oben im Reiter **Formeln** steht ganz rechts **Berechnungsoptionen**. Wählen Sie dort **Automatisch**.
- **Excel zeigt #WERT!:** In der Zeile steht ein Wort oder ein Preis mit Euro-Zeichen. Schreiben Sie nur die Zahl, zum Beispiel **0,60**.
- **Die Formel steht als Text in der Zelle:** Das Gleichheitszeichen **=** fehlt am Anfang.
- **Das Ergebnis hat nur eine Stelle nach dem Komma:** Das ist richtig gerechnet. Wie Sie Euro-Beträge mit zwei Stellen zeigen, lesen Sie in [„Wie mache ich meine Tabelle übersichtlich?“](../excel-uebersichtlich/).
