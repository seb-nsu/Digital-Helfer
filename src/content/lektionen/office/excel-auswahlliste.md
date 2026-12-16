---
titel: Wie lege ich eine Auswahlliste in einer Zelle an?
thema: office
gruppe: Excel im Büro
nummer: 17
niveau: Fortgeschritten
dauer: 8
darum: In eine Zelle kommt dann nur, was in der Auswahl steht, zum Beispiel „offen“ oder „erledigt“. So schreibt jeder alles gleich, und Filter und Zählen funktionieren zuverlässig.
brauchen:
  - eine Excel-Liste mit einer Spalte für den Stand, zum Beispiel „offen“ und „erledigt“
suchwoerter: [Auswahlliste, Dropdown, Auswahl, Liste in Zelle, Pfeil in Zelle, Datenüberprüfung, nur bestimmte Werte, offen erledigt, Status, einheitlich, Tippfehler vermeiden]
---

## Die Auswahl anlegen

1. Ihre Liste ist zum Beispiel eine Liste mit Rechnungen. In Spalte **D** soll stehen, ob die Rechnung **offen** oder **bezahlt** ist.
2. Markieren Sie die Zellen in Spalte D, in die später etwas kommen soll, zum Beispiel **D2** bis **D50**.
3. Klicken Sie oben auf den Reiter **Daten**.
4. Klicken Sie auf **Datenüberprüfung**. Das Symbol zeigt ein Häkchen und ein rotes Verbotszeichen.
5. Ein Fenster öffnet sich. Wählen Sie bei **Zulassen** den Eintrag **Liste**.
6. Schreiben Sie bei **Quelle** die erlaubten Einträge, getrennt mit Semikolon: **offen;bezahlt**.
7. Klicken Sie auf **OK**.

## Die Auswahl benutzen

1. Klicken Sie auf eine Zelle in Spalte D. Rechts daneben erscheint ein kleiner Pfeil.
2. Klicken Sie auf den Pfeil und wählen Sie **offen** oder **bezahlt**.
3. Tippt jemand etwas anderes ein, zum Beispiel **erledigt**, zeigt Excel eine Meldung und nimmt den Eintrag nicht an.

> **Im Büro:** Auswahllisten lohnen sich überall, wo mehrere Menschen in dieselbe Liste schreiben, zum Beispiel für den Stand eines Vorgangs, eine Abteilung oder eine Kategorie. Ohne Auswahl stehen dort bald „erl.“, „Erledigt“ und „fertig“, und keine Auswertung stimmt mehr.

## Jetzt Sie!

Legen Sie eine kleine Liste Ihrer Rechnungen im Haushalt an: **Datum**, **Firma**, **Betrag** und **Stand**. Legen Sie in der Spalte **Stand** eine Auswahl mit **offen** und **bezahlt** an und benutzen Sie sie in jeder Zeile.

## Hat nicht geklappt?

- **Im Fenster steht nur ein Eintrag „offen,bezahlt“:** Sie haben ein Komma statt eines Semikolons benutzt. Öffnen Sie **Datenüberprüfung** noch einmal und schreiben Sie **offen;bezahlt**.
- **Der Pfeil erscheint nur in einer Zelle:** Sie hatten vorher nur eine Zelle markiert. Markieren Sie alle Zellen der Spalte und legen Sie die Auswahl noch einmal an.
- **Ich möchte die Auswahl wieder loswerden:** Markieren Sie die Zellen, öffnen Sie **Datenüberprüfung** und klicken Sie unten links auf **Alle löschen**.
