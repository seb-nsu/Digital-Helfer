---
titel: Wie rechne ich mit Datum und Fristen?
thema: office
gruppe: Excel im Büro
nummer: 21
niveau: Fortgeschritten
dauer: 12
darum: Excel weiß, welcher Tag heute ist, und rechnet Tage, Monate und Arbeitstage aus. So sehen Sie, wann eine Garantie abläuft oder eine Frist endet.
brauchen:
  - eine Excel-Liste mit Datumsangaben, zum Beispiel Kaufdaten
suchwoerter: [Datum, heute, HEUTE, Frist, Tage bis, Tage zwischen, Monate dazu, EDATUM, Arbeitstage, ARBEITSTAG, NETTOARBEITSTAGE, Garantie, Wiedervorlage, Fälligkeit, Zahlungsziel, abgelaufen]
---

## Das heutige Datum

1. Klicken Sie auf **A1** und tippen Sie **=HEUTE()**. Die beiden Klammern gehören dazu, auch wenn nichts darin steht.
2. Drücken Sie <kbd>↵ Enter</kbd>. Excel zeigt das heutige Datum. Morgen zeigt die Zelle von selbst das neue Datum.

> **Gut zu wissen:** Möchten Sie das heutige Datum fest eintragen, das sich nicht mehr ändert, drücken Sie <kbd>Strg</kbd> + <kbd>.</kbd> (Punkt).

## Wie viele Tage noch?

1. Schreiben Sie in **B2** ein Datum in der Zukunft, zum Beispiel das Ende Ihrer Garantie: **30.06.2027**.
2. Klicken Sie auf **C2** und tippen Sie **=B2-HEUTE()**. Drücken Sie <kbd>↵ Enter</kbd>.
3. Excel zeigt die Zahl der Tage bis dahin. Ist die Zahl kleiner als null, ist das Datum schon vorbei.

## Monate oder Arbeitstage dazurechnen

1. Sie haben am **15.01.2027** etwas gekauft, mit zwei Jahren Garantie. Schreiben Sie das Kaufdatum in **B4**.
2. Tippen Sie in **C4**: **=EDATUM(B4;24)**. Die **24** sind 24 Monate. Das Ergebnis ist der **15.01.2029**. Steht dort eine große Zahl, lesen Sie unten unter „Hat nicht geklappt?“ nach.
3. Für Fristen in Arbeitstagen nehmen Sie **ARBEITSTAG**. **=ARBEITSTAG(B4;10)** zeigt den Tag, der 10 Arbeitstage später ist. Samstage und Sonntage zählt Excel nicht mit.
4. Wie viele Arbeitstage zwischen zwei Daten liegen, zeigt **=NETTOARBEITSTAGE(B4;C4)**.

> **Im Büro:** So rechnen Sie Wiedervorlagen („in 3 Monaten wieder anschauen“), Zahlungsziele („14 Tage nach Rechnungsdatum“) und Lieferfristen aus. Feiertage kennt Excel nicht von selbst. Schreiben Sie sie in eine kleine Liste und geben Sie diese als dritten Teil an: **=ARBEITSTAG(B4;10;F2:F12)**.

## Jetzt Sie!

Schreiben Sie drei Geräte aus Ihrem Haushalt mit Kaufdatum in eine Liste. Lassen Sie Excel mit **EDATUM** ausrechnen, wann jeweils die Garantie von 24 Monaten endet. Rechnen Sie danach aus, wie viele Tage noch übrig sind.

## Hat nicht geklappt?

- **Statt einer Zahl steht ein seltsames Datum, zum Beispiel 12.05.1900:** Die Zelle hat das Format Datum. Stellen Sie im Reiter **Start** im Feld mit dem Format **Standard** ein.
- **Statt eines Datums steht eine große Zahl wie 47133:** Excel speichert Daten als Zahlen. Stellen Sie im Reiter **Start** das Format **Datum, kurz** ein.
- **Excel zeigt #WERT!:** Das Datum wurde als Text eingetippt, zum Beispiel mit Leerzeichen. Tippen Sie es neu ein, mit Punkten und ohne Leerzeichen.
