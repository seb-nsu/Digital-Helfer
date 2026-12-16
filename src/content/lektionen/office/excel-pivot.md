---
titel: Wie werte ich eine lange Liste mit einer Pivot-Tabelle aus?
thema: office
gruppe: Excel im Büro
nummer: 27
niveau: Fortgeschritten
dauer: 15
darum: Eine Pivot-Tabelle fasst eine lange Liste mit ein paar Klicks zusammen, ganz ohne Formeln. Zum Beispiel sehen Sie Ihre Ausgaben je Art und je Monat in einer kleinen Übersicht. Diese Anleitung ist freiwillig.
brauchen:
  - eine Excel-Liste mit Überschriften, zum Beispiel das Blatt „Haushaltsbuch“ aus der Übungsmappe
suchwoerter: [Pivot, Pivot-Tabelle, PivotTable, zusammenfassen, Auswertung, Übersicht, je Monat, je Art, Kreuztabelle, ohne Formel, auswerten, aktualisieren, Bericht]
---

## Die Pivot-Tabelle einfügen

1. Klicken Sie auf irgendeine Zelle in Ihrer Liste, zum Beispiel **A2**.
2. Klicken Sie oben auf den Reiter **Einfügen** und ganz links auf **PivotTable**.
3. Ein Fenster öffnet sich. Excel hat Ihre Liste schon mit einer gestrichelten Linie umrandet. Prüfen Sie, ob alle Zeilen dabei sind.
4. Lassen Sie den Punkt bei **Neues Arbeitsblatt** und klicken Sie auf **OK**.
5. Excel legt ein neues Blatt an. Links ist eine leere Fläche, rechts steht die Liste **PivotTable-Felder** mit Ihren Überschriften.

## Felder hineinziehen

1. Rechts unten sehen Sie vier Kästen: **Filter**, **Spalten**, **Zeilen** und **Werte**.
2. Ziehen Sie mit gedrückter linker Maustaste das Feld **Art** in den Kasten **Zeilen**. Links erscheint jede Art einmal untereinander.
3. Ziehen Sie das Feld **Betrag** in den Kasten **Werte**. Daneben steht jetzt die Summe je Art und unten das Gesamtergebnis.
4. Ziehen Sie das Feld **Datum** in den Kasten **Spalten**. Excel fasst die Tage meist von selbst zu Monaten zusammen. Jetzt sehen Sie die Ausgaben je Art und je Monat.

> **Gut zu wissen:** Sie können nichts kaputt machen. Die Pivot-Tabelle ist nur eine Ansicht. Ihre Liste bleibt unverändert. Ziehen Sie ein Feld einfach wieder aus dem Kasten heraus, verschwindet es aus der Übersicht.

## Zählen statt addieren

1. Klicken Sie im Kasten **Werte** auf **Summe von Betrag**.
2. Wählen Sie **Wertfeldeinstellungen**.
3. Wählen Sie **Anzahl** und klicken Sie auf **OK**. Jetzt zeigt die Tabelle, wie oft Sie für jede Art etwas bezahlt haben.

## Nach Änderungen aktualisieren

1. Ändern oder ergänzen Sie etwas in Ihrer Liste.
2. Die Pivot-Tabelle rechnet **nicht** von selbst neu. Machen Sie einen [Rechtsklick](../../glossar/#rechtsklick) in die Pivot-Tabelle.
3. Klicken Sie auf **Aktualisieren**. Jetzt stimmen die Zahlen wieder.

<div class="warnung">

**Achtung:** Neue Zeilen unter der Liste kennt die Pivot-Tabelle nicht. Klicken Sie in die Pivot-Tabelle, dann oben auf den Reiter **PivotTable-Analyse** und auf **Datenquelle ändern**. Markieren Sie die Liste mit den neuen Zeilen noch einmal.

</div>

> **Im Büro:** Mit einer Pivot-Tabelle beantworten Sie Fragen wie „Umsatz je Kunde und Monat“ oder „Wie viele Aufträge hat jeder Stand?“ in einer Minute. Formeln wie [SUMMEWENN](../excel-zaehlen-summen/) brauchen Sie dafür nicht.

## Jetzt Sie!

Öffnen Sie in der Übungsmappe das Blatt **Haushaltsbuch**. Legen Sie eine Pivot-Tabelle an, die die Ausgaben je Art und je Monat zeigt. Prüfen Sie: Stimmt die Summe für Lebensmittel mit Ihrem Ergebnis aus SUMMEWENN überein?

## Hat nicht geklappt?

- **Rechts ist keine Feldliste zu sehen:** Klicken Sie einmal in die Pivot-Tabelle. Bleibt die Liste weg, klicken Sie oben im Reiter **PivotTable-Analyse** auf **Feldliste**.
- **Statt der Summe steht „Anzahl von Betrag“:** In der Spalte Betrag steht irgendwo ein Wort oder eine leere Zelle. Ändern Sie es über **Wertfeldeinstellungen** in **Summe**.
- **Die Zahlen sind alt:** Machen Sie einen Rechtsklick in die Pivot-Tabelle und klicken Sie auf **Aktualisieren**.
