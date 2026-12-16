---
titel: Wie rechne ich mit einem festen Wert und runde auf Cent?
thema: office
gruppe: Excel im Büro
nummer: 19
niveau: Fortgeschritten
dauer: 12
darum: Manchmal sollen alle Zeilen mit derselben Zelle rechnen, zum Beispiel mit einem Prozentsatz. Mit dem Dollarzeichen hält Excel diese Zelle fest. Mit RUNDEN stimmen die Cent-Beträge.
brauchen:
  - eine Excel-Liste mit Beträgen
suchwoerter: [Dollarzeichen, "$", fester Bezug, absoluter Bezug, F4, Zelle festhalten, Formel kopieren falsch, runden, RUNDEN, Cent, Mehrwertsteuer, Prozentsatz, Rundungsfehler, ein Cent Unterschied]
---

## Das Problem

1. Schreiben Sie in **E1** einen Prozentsatz, zum Beispiel **19%**.
2. Schreiben Sie in **B2** bis **B5** vier Beträge.
3. Klicken Sie auf **C2** und tippen Sie **=B2\*E1**. Das Ergebnis stimmt.
4. Ziehen Sie die Formel mit dem [Ausfüllkästchen](../../glossar/#ausfuellkaestchen) nach unten. In C3 bis C5 steht plötzlich **0**.
5. Der Grund: Excel passt beim Ziehen **alle** Zellnamen an. In C3 steht **=B3\*E2**. Aber E2 ist leer.

## Die Zelle mit $ festhalten

1. Klicken Sie wieder auf **C2**.
2. Ändern Sie die Formel in **=B2\*$E$1**. Die Dollarzeichen bedeuten: Diese Zelle bleibt beim Ziehen immer gleich.
3. Schneller geht es so: Klicken Sie in der Formel auf **E1** und drücken Sie die Taste <kbd>F4</kbd>. Excel setzt die Dollarzeichen selbst.
4. Drücken Sie <kbd>↵ Enter</kbd> und ziehen Sie die Formel wieder nach unten. Jetzt rechnet jede Zeile mit E1.

> **Gut zu wissen:** Ändern Sie den Prozentsatz in E1, rechnen alle Zeilen sofort neu. Das ist der Vorteil gegenüber einer festen Zahl in jeder Formel.

## Auf Cent runden

1. Excel zeigt Euro-Beträge mit zwei Stellen. Im Hintergrund rechnet es aber mit allen Stellen weiter, zum Beispiel mit 3,8095.
2. Zählen Sie solche Beträge zusammen, weicht die Summe manchmal um einen Cent von Ihrer Rechnung auf Papier ab.
3. Packen Sie die Formel deshalb in **RUNDEN**: **=RUNDEN(B2\*$E$1;2)**. Die **2** heißt: zwei Stellen nach dem Komma.
4. Ziehen Sie die Formel nach unten. Jetzt rechnet Excel mit genau den Cent-Beträgen, die Sie sehen.

> **Im Büro:** Mehrwertsteuer, Gebühren, Zinsen und Rabatte sollten Sie immer auf Cent runden. Sonst passt die Summe in Excel nicht zur Summe auf der Rechnung, und die Suche nach dem fehlenden Cent dauert lange.

## Jetzt Sie!

Legen Sie eine Liste mit fünf Netto-Beträgen an. Schreiben Sie in eine eigene Zelle **19%**. Rechnen Sie für jede Zeile die Mehrwertsteuer mit **$** und **RUNDEN** aus. Ändern Sie danach den Satz auf **7%**.

## Hat nicht geklappt?

- **Excel zeigt #NAME?:** Der Name der Funktion ist falsch geschrieben. Es heißt **RUNDEN**, nicht **RUNDE**.
- **F4 tut nichts:** Auf manchen Laptops müssen Sie zusätzlich die Taste <kbd>Fn</kbd> gedrückt halten.
- **Die Formel hat einen Fehler:** Achten Sie auf das Semikolon **;** vor der 2. Ein Komma wird in deutschem Excel als Dezimalkomma gelesen.
