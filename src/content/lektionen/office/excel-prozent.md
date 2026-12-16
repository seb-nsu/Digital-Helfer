---
titel: Wie rechne ich mit Prozent?
thema: office
gruppe: Excel
nummer: 10
niveau: Fortgeschritten
dauer: 10
darum: Wie viel spare ich bei 20 Prozent Rabatt? Was kostet der Strom, wenn er 8 Prozent teurer wird? Excel rechnet das für Sie aus, wenn Sie das Prozentzeichen mit eintippen.
brauchen:
  - eine leere Excel-Arbeitsmappe
suchwoerter: [Prozent, Prozentzeichen, "%", Rabatt, Preisnachlass, Preiserhöhung, teurer, billiger, Anteil, Mehrwertsteuer, Prozentrechnung, sparen]
---

## Den Rabatt ausrechnen

1. Schreiben Sie in **A1** das Wort **Preis**, in **B1** **Rabatt**, in **C1** **Ersparnis** und in **D1** **Neuer Preis**.
2. Schreiben Sie in **A2** den Preis, zum Beispiel **80**.
3. Schreiben Sie in **B2** den Rabatt **mit Prozentzeichen**: **20%**. Das Zeichen bekommen Sie mit <kbd>⇧ Umschalt</kbd> + <kbd>5</kbd>.
4. Klicken Sie auf **C2** und tippen Sie **=A2\*B2**. Drücken Sie <kbd>↵ Enter</kbd>. Excel zeigt **16**. So viele Euro sparen Sie.
5. Klicken Sie auf **D2** und tippen Sie **=A2-C2**. Drücken Sie <kbd>↵ Enter</kbd>. Excel zeigt **64**. Das ist der neue Preis.

> **Gut zu wissen:** Das Prozentzeichen ist wichtig. Für Excel bedeutet **20%** dasselbe wie **0,2**. Schreiben Sie nur **20**, rechnet Excel mit zwanzig mal dem Preis.

## Eine Preiserhöhung ausrechnen

1. Schreiben Sie in **A4** Ihren Strompreis im Monat, zum Beispiel **95**.
2. Klicken Sie auf **B4** und tippen Sie **=A4+A4\*8%**. Drücken Sie <kbd>↵ Enter</kbd>.
3. Excel zeigt **102,6**. So viel kostet der Strom nach der Erhöhung um 8 Prozent.

## Den Anteil in Prozent zeigen

1. Sie möchten wissen, wie viel Prozent Ihrer Ausgaben auf Lebensmittel fallen. Schreiben Sie in **A6** die Ausgaben im Monat, zum Beispiel **1200**. Schreiben Sie in **B6** die Lebensmittel, zum Beispiel **300**.
2. Klicken Sie auf **C6** und tippen Sie **=B6/A6**. Der Schrägstrich **/** bedeutet „geteilt“. Drücken Sie <kbd>↵ Enter</kbd>. Excel zeigt **0,25**.
3. Klicken Sie wieder auf **C6**. Klicken Sie im Reiter **Start** auf das Prozentzeichen **%**. Es steht in der Mitte, beim Feld mit dem Wort **Standard**.
4. Jetzt steht in der Zelle **25%**. Ein Viertel Ihrer Ausgaben geht für Lebensmittel weg.

## Jetzt Sie!

Ein Mantel kostet 129 Euro. Im Schlussverkauf gibt es 30 Prozent Rabatt. Lassen Sie Excel ausrechnen, wie viel Sie sparen und was der Mantel dann noch kostet.

## Hat nicht geklappt?

- **Das Ergebnis ist viel zu groß, zum Beispiel 1600:** Das Prozentzeichen fehlt. Schreiben Sie **20%**, nicht **20**.
- **Excel zeigt 0% oder 100%:** Die Zelle zeigt keine Stellen nach dem Komma. Das Ergebnis stimmt trotzdem. Mehr Stellen zeigen Sie mit dem Knopf **Dezimalstelle hinzufügen**. Er steht im Reiter **Start** kurz rechts neben dem Prozentzeichen.
- **Excel zeigt #DIV/0!:** Sie teilen durch eine leere Zelle oder durch null. Prüfen Sie die Zahl hinter dem Schrägstrich.
