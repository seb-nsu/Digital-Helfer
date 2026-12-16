---
titel: Wie zähle und addiere ich nach Art, zum Beispiel alle Lebensmittel?
thema: office
gruppe: Excel im Büro
nummer: 20
niveau: Fortgeschritten
dauer: 12
darum: Excel zählt für Sie, wie oft etwas vorkommt, und addiert nur die Beträge einer Art. So sehen Sie zum Beispiel, wie viel im März für Lebensmittel weggegangen ist.
brauchen:
  - ein Haushaltsbuch mit den Spalten Datum, Was, Art und Betrag
suchwoerter: [ZÄHLENWENN, SUMMEWENN, SUMMEWENNS, MITTELWERT, Durchschnitt, zählen, wie oft, nach Kategorie, nach Art, Summe einer Gruppe, Auswertung, je Monat, Bedingung]
---

## Ihr Haushaltsbuch

1. Ihre Liste hat in Spalte **A** das Datum, in **B** was Sie gekauft haben, in **C** die Art, zum Beispiel **Lebensmittel**, und in **D** den Betrag.
2. Die Liste geht von Zeile 2 bis Zeile 50. Schreiben Sie die Formeln unten in eine freie Spalte, zum Beispiel ab **G2**.

## Zählen: Wie oft kommt etwas vor?

1. Schreiben Sie in **F2** das Wort **Lebensmittel**.
2. Klicken Sie auf **G2** und tippen Sie: **=ZÄHLENWENN(C2:C50;F2)**.
3. Drücken Sie <kbd>↵ Enter</kbd>. Excel zeigt, wie oft Sie Lebensmittel eingekauft haben.
4. So lesen Sie die Formel: Zähle in **C2 bis C50**, wie oft dort steht, was in **F2** steht.

## Addieren: Wie viel war es zusammen?

1. Klicken Sie auf **H2** und tippen Sie: **=SUMMEWENN(C2:C50;F2;D2:D50)**.
2. Drücken Sie <kbd>↵ Enter</kbd>. Excel zählt nur die Beträge aus Spalte **D** zusammen, bei denen in Spalte **C** „Lebensmittel“ steht.
3. Schreiben Sie in **F3** und **F4** weitere Arten, zum Beispiel **Wohnen** und **Auto**. Ziehen Sie die Formeln in G und H mit dem [Ausfüllkästchen](../../glossar/#ausfuellkaestchen) nach unten.

> **Gut zu wissen:** Damit die Bereiche beim Ziehen nicht wandern, setzen Sie Dollarzeichen: **=SUMMEWENN($C$2:$C$50;F2;$D$2:$D$50)**. Mehr dazu in [„Wie rechne ich mit einem festen Wert?“](../excel-bezuege-runden/).

## Zwei Bedingungen: nur Lebensmittel im März

1. Tippen Sie in eine freie Zelle: **`=SUMMEWENNS(D2:D50;C2:C50;"Lebensmittel";A2:A50;">=01.03.2027";A2:A50;"<01.04.2027")`**.
2. Bei **SUMMEWENNS** steht der Bereich mit den Beträgen **vorne**. Danach folgen immer paarweise: wo suchen, was suchen.
3. Den Durchschnitt aller Ausgaben bekommen Sie mit **=MITTELWERT(D2:D50)**.

> **Im Büro:** Genauso zählen Sie Aufträge je Stand („offen“, „erledigt“) oder addieren Umsätze je Kunde und Monat. Damit das klappt, muss die Art immer gleich geschrieben sein. Eine [Auswahlliste](../excel-auswahlliste/) hilft dabei.

## Jetzt Sie!

Legen Sie ein Haushaltsbuch mit 15 Ausgaben in drei Arten an. Lassen Sie Excel für jede Art zählen und die Beträge addieren. Prüfen Sie: Ergeben die drei Summen zusammen die Gesamtsumme?

## Hat nicht geklappt?

- **Das Ergebnis ist 0:** Die Art ist in der Liste anders geschrieben als in F2, zum Beispiel mit Leerzeichen am Ende. Prüfen Sie beide Zellen genau.
- **Excel zeigt #NAME?:** Ein Funktionsname ist falsch geschrieben. Achten Sie auf **ZÄHLENWENN** mit Ä.
- **Die Formel wird nicht angenommen:** Trennen Sie die Teile mit Semikolon **;**, nicht mit Komma.
