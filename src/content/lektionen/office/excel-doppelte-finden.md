---
titel: Wie finde ich doppelte oder fehlende Einträge?
thema: office
gruppe: Excel im Büro
nummer: 23
niveau: Fortgeschritten
dauer: 12
darum: Excel färbt doppelte Einträge auf Wunsch ein und entfernt sie. Und es findet heraus, wer in einer Liste steht, aber in einer anderen fehlt.
brauchen:
  - eine Excel-Liste, zum Beispiel eine Adressliste oder eine Gästeliste
suchwoerter: [doppelt, Duplikate, Duplikate entfernen, zweimal, mehrfach, fehlt, fehlende Einträge, Listen vergleichen, abgleichen, wer fehlt, Gästeliste, Adressliste, ZÄHLENWENN]
---

## Doppelte Einträge färben

1. [Markieren](../../glossar/#markieren) Sie die Spalte, in der doppelte Einträge sein könnten, zum Beispiel die Namen.
2. Klicken Sie im Reiter **Start** auf **Bedingte Formatierung**.
3. Zeigen Sie auf **Regeln zum Hervorheben von Zellen** und klicken Sie auf **Doppelte Werte**.
4. Klicken Sie auf **OK**. Alle Namen, die mehr als einmal vorkommen, sind jetzt rot.

## Doppelte Zeilen entfernen

<div class="warnung">

**Achtung:** Das Entfernen lässt sich nur sofort mit <kbd>Strg</kbd> + <kbd>Z</kbd> rückgängig machen. Speichern Sie vorher eine Kopie der Datei.

</div>

1. Klicken Sie auf eine Zelle in Ihrer Liste.
2. Klicken Sie oben auf den Reiter **Daten** und dann auf **Duplikate entfernen**.
3. Ein Fenster zeigt alle Spalten mit Häkchen. Lassen Sie die Häkchen nur bei den Spalten, die gleich sein müssen, zum Beispiel **Name** und **Straße**.
4. Klicken Sie auf **OK**. Excel meldet, wie viele doppelte Zeilen es entfernt hat.

## Wer fehlt? Zwei Listen vergleichen

1. Sie haben eine Liste aller eingeladenen Gäste und eine Liste aller Zusagen. Beide stehen auf zwei Blättern derselben Arbeitsmappe. Die Blätter heißen **Einladungen** und **Zusagen**. Die Namen stehen jeweils in Spalte **A**.
2. Gehen Sie auf das Blatt **Einladungen**. Klicken Sie neben den ersten Namen, auf **B2**.
3. Tippen Sie: **=ZÄHLENWENN(Zusagen!A:A;A2)**.
4. Ziehen Sie die Formel mit dem [Ausfüllkästchen](../../glossar/#ausfuellkaestchen) nach unten.
5. Steht in einer Zeile **0**, hat dieser Gast noch nicht zugesagt. Eine **1** heißt: Er steht auf beiden Listen.

> **Im Büro:** Genauso prüfen Sie, welche Kunden aus einer Liste in einer anderen fehlen, oder ob eine Rechnung doppelt erfasst ist. Vergleichen Sie dabei möglichst Nummern statt Namen. „Meier“ und „Meyer“ sind für Excel zwei verschiedene Menschen.

## Jetzt Sie!

Legen Sie eine Gästeliste für ein Familienfest mit zehn Namen an und auf einem zweiten Blatt eine Liste mit sechs Zusagen. Finden Sie mit **ZÄHLENWENN** heraus, wer noch nicht zugesagt hat.

## Hat nicht geklappt?

- **Ein Name steht auf beiden Listen, aber Excel zeigt 0:** In einer Liste steht ein Leerzeichen zu viel. Lesen Sie in [„Wie verbinde ich zwei Listen?“](../excel-sverweis/), wie **GLÄTTEN** hilft.
- **Excel zeigt #NAME?:** Der Name des Blatts ist falsch geschrieben. Hat das Blatt Leerzeichen im Namen, schreiben Sie es in Hochkommas: **`'Meine Zusagen'!A:A`**.
- **Es wurden zu viele Zeilen entfernt:** Drücken Sie sofort <kbd>Strg</kbd> + <kbd>Z</kbd>. Setzen Sie beim nächsten Mal mehr Häkchen.
