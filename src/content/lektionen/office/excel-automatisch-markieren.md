---
titel: Wie färbt Excel wichtige Zahlen von selbst?
thema: office
gruppe: Excel im Büro
nummer: 22
niveau: Fortgeschritten
dauer: 10
darum: Excel kann Zellen von selbst färben, zum Beispiel jede Ausgabe über 100 Euro rot. Mit WENN schreibt Excel außerdem ein Wort in eine Zelle, je nachdem, was in einer anderen steht.
brauchen:
  - eine Excel-Liste mit Beträgen oder Datumsangaben
suchwoerter: [bedingte Formatierung, automatisch färben, rot markieren, hervorheben, größer als, überfällig, abgelaufen, WENN, wenn dann, Ampel, Budget überschritten, farbig]
---

## Große Beträge rot färben

1. [Markieren](../../glossar/#markieren) Sie die Zellen mit den Beträgen.
2. Klicken Sie im Reiter **Start** auf **Bedingte Formatierung**.
3. Zeigen Sie auf **Regeln zum Hervorheben von Zellen** und klicken Sie auf **Größer als**.
4. Schreiben Sie links **100**. Rechts steht schon **Hellrote Füllung 2 mit dunkelrotem Text**.
5. Klicken Sie auf **OK**. Alle Beträge über 100 sind jetzt rot. Ändern Sie einen Betrag, passt Excel die Farbe sofort an.

## Abgelaufene Daten rot färben

1. Markieren Sie die Zellen mit Datumsangaben, zum Beispiel das Ende der Garantie.
2. Klicken Sie auf **Bedingte Formatierung**, **Regeln zum Hervorheben von Zellen** und **Kleiner als**.
3. Schreiben Sie links **=HEUTE()** und klicken Sie auf **OK**.
4. Jedes Datum, das schon vorbei ist, wird rot. Morgen prüft Excel von selbst wieder neu.

## Ein Wort schreiben lassen: WENN

1. In Spalte **B** stehen Ihre Ausgaben im Monat, in **C** soll „zu hoch“ oder „in Ordnung“ stehen.
2. Klicken Sie auf **C2** und tippen Sie: **`=WENN(B2>100;"zu hoch";"in Ordnung")`**.
3. So lesen Sie die Formel: **Wenn** B2 größer als 100 ist, **dann** schreibe „zu hoch“, **sonst** schreibe „in Ordnung“.
4. Drücken Sie <kbd>↵ Enter</kbd> und ziehen Sie die Formel mit dem [Ausfüllkästchen](../../glossar/#ausfuellkaestchen) nach unten.

> **Im Büro:** So markieren Sie überfällige Rechnungen, Wiedervorlagen von heute oder Beträge über einer Grenze. Wer die Liste öffnet, sieht auf einen Blick, was zu tun ist. Wie Sie Fristen ausrechnen, steht in [„Wie rechne ich mit Datum und Fristen?“](../excel-datum-fristen/).

## Eine Regel wieder entfernen

1. Markieren Sie die Zellen.
2. Klicken Sie auf **Bedingte Formatierung**, dann auf **Regeln löschen** und auf **Regeln in ausgewählten Zellen löschen**.

## Jetzt Sie!

Schreiben Sie Ihre Ausgaben von sechs Monaten untereinander. Färben Sie alle Monate über Ihrem Budget rot. Lassen Sie daneben mit **WENN** „zu hoch“ oder „in Ordnung“ schreiben.

## Hat nicht geklappt?

- **Alle Zellen sind rot:** Die Beträge sind als Text gespeichert, zum Beispiel mit Euro-Zeichen eingetippt. Tippen Sie die Zahlen neu, ohne Euro-Zeichen.
- **Die Formel wird nicht angenommen:** Wörter in der Formel stehen in geraden Anführungszeichen **`"`**, die Teile werden mit Semikolon **;** getrennt.
- **Ich sehe meine alte Regel immer noch:** Prüfen Sie unter **Bedingte Formatierung** und **Regeln verwalten**, welche Regeln es gibt.
