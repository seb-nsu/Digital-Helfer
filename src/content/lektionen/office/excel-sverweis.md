---
titel: Wie verbinde ich zwei Listen mit SVERWEIS?
thema: office
gruppe: Excel im Büro
nummer: 24
niveau: Fortgeschritten
dauer: 15
darum: SVERWEIS sucht einen Eintrag in einer anderen Liste und holt den passenden Wert, zum Beispiel den Preis zu einer Artikelnummer. Sie lernen auch XVERWEIS, die neuere und einfachere Fassung.
brauchen:
  - zwei Listen in einer Arbeitsmappe, die etwas gemeinsam haben, zum Beispiel eine Nummer oder einen Namen
suchwoerter: [SVERWEIS, XVERWEIS, Verweis, nachschlagen, suchen und holen, zwei Listen verbinden, Preisliste, zuordnen, Kategorie zuordnen, "#NV", nicht gefunden, GLÄTTEN, Leerzeichen]
---

## Das Beispiel

1. Sie möchten Ihre Kontoumsätze nach Art sortieren. Auf dem Blatt **Umsätze** stehen in Spalte **A** die Empfänger, zum Beispiel **Stadtwerke** oder **Edeka**, und in Spalte **B** die Beträge.
2. Auf einem zweiten Blatt **Arten** steht eine kleine Liste: in Spalte **A** der Empfänger, in Spalte **B** die Art. Zum Beispiel **Stadtwerke** und **Wohnen**, **Edeka** und **Lebensmittel**.
3. Excel soll in den Umsätzen zu jedem Empfänger die Art dazuschreiben.

## SVERWEIS schreiben

1. Gehen Sie auf das Blatt **Umsätze** und klicken Sie auf **C2**.
2. Tippen Sie: **=SVERWEIS(A2;Arten!A:B;2;FALSCH)**.
3. Drücken Sie <kbd>↵ Enter</kbd>. Neben **Stadtwerke** steht jetzt **Wohnen**.
4. Ziehen Sie die Formel mit dem [Ausfüllkästchen](../../glossar/#ausfuellkaestchen) nach unten.

So lesen Sie die vier Teile:

- **A2**: Was suche ich? Den Empfänger in dieser Zeile.
- **Arten!A:B**: Wo suche ich? Auf dem Blatt Arten, in den Spalten A und B. Gesucht wird immer in der **ersten** Spalte.
- **2**: Welche Spalte hole ich? Die zweite, also die Art.
- **FALSCH**: Nur einen genauen Treffer nehmen. Lassen Sie das nie weg.

<div class="warnung">

**Achtung:** Ohne **FALSCH** am Ende nimmt Excel bei fehlendem Eintrag einfach einen ähnlichen. Das Ergebnis sieht richtig aus, ist aber falsch.

</div>

## Die einfachere Fassung: XVERWEIS

1. In Microsoft 365 und ab Excel 2021 gibt es **XVERWEIS**. Er braucht keine Spaltennummer.
2. Tippen Sie: **`=XVERWEIS(A2;Arten!A:A;Arten!B:B;"fehlt")`**.
3. So lesen Sie das: Suche **A2** in **Arten!A:A** und hole den Wert aus **Arten!B:B**. Findest du nichts, schreibe **fehlt**.

> **Gut zu wissen:** Zeigt Excel bei XVERWEIS **#NAME?**, ist Ihre Excel-Version älter. Nehmen Sie dann SVERWEIS. Ihre Version sehen Sie unter **Datei** und **Konto**.

## Was #NV bedeutet

1. **#NV** heißt „nicht vorhanden“. Excel hat den Eintrag in der anderen Liste nicht gefunden.
2. Oft fehlt er dort wirklich. Dann tragen Sie ihn in der Liste **Arten** nach.
3. Manchmal steht er dort, aber mit einem Leerzeichen zu viel am Ende. Das sieht man nicht. Dann hilft **GLÄTTEN**: **=SVERWEIS(GLÄTTEN(A2);Arten!A:B;2;FALSCH)**.

> **Im Büro:** So holen Sie Preise zu Artikelnummern, Namen zu Kundennummern oder Ansprechpartner zu Firmen. Suchen Sie möglichst nach Nummern. Bei Namen stören Schreibweisen und Leerzeichen.

## Jetzt Sie!

Legen Sie ein Blatt **Arten** mit fünf Empfängern und ihrer Art an. Schreiben Sie auf ein Blatt **Umsätze** zehn Umsätze mit diesen Empfängern. Holen Sie die Art mit SVERWEIS. Zählen Sie danach mit [SUMMEWENN](../excel-zaehlen-summen/) die Beträge je Art zusammen.

## Hat nicht geklappt?

- **Überall steht #NV:** Prüfen Sie, ob der Suchbegriff in der **ersten** Spalte des Suchbereichs steht. SVERWEIS sucht nur dort.
- **Überall steht #BEZUG!:** Die Spaltennummer ist zu groß. Bei **Arten!A:B** gibt es nur die Spalten 1 und 2.
- **Bei Nummern steht #NV, obwohl sie da sind:** In einer Liste sind die Nummern Text, in der anderen Zahlen. Stellen Sie beide Spalten gleich ein. Siehe [„Warum verschwinden Nullen am Anfang meiner Nummer?“](../excel-lange-nummern/).
