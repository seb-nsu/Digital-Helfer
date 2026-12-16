"""Erzeugt die Übungsdateien für den Kurs „Excel Schritt für Schritt“.

Aufruf (aus dem Hauptordner):  python3 scripts/excel-uebung.py
Ergebnis in public/downloads/:
  excel-uebung.xlsx   Übungsmappe ohne Formeln
  excel-loesung.xlsx  dieselbe Mappe mit Musterlösung
  excel-uebung-umsaetze.csv  Beispiel-Export für die Anleitung zu CSV-Dateien

Alle Namen, Firmen und Nummern sind erfunden. Benötigt: openpyxl.
Formeln werden mit englischen Funktionsnamen geschrieben; Excel zeigt sie auf Deutsch an.
"""
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

ZIEL = Path(__file__).resolve().parent.parent / 'public' / 'downloads'
EURO = '#,##0.00 "€"'
DATUM = 'DD.MM.YYYY'
FETT = Font(bold=True)
KOPF = PatternFill('solid', fgColor='DDE7F3')
LOESUNG = PatternFill('solid', fgColor='E6F4EA')
ROT = PatternFill('solid', fgColor='FFC7CE')

HAUSHALT = [
    (date(2027, 1, 2), 'Wocheneinkauf', 'Lebensmittel', 68.40),
    (date(2027, 1, 3), 'Miete', 'Wohnen', 620.00),
    (date(2027, 1, 5), 'Tanken', 'Auto', 54.10),
    (date(2027, 1, 9), 'Wocheneinkauf', 'Lebensmittel', 72.15),
    (date(2027, 1, 12), 'Kino', 'Freizeit', 19.00),
    (date(2027, 1, 15), 'Strom', 'Wohnen', 95.00),
    (date(2027, 1, 16), 'Wocheneinkauf', 'Lebensmittel', 59.80),
    (date(2027, 1, 20), 'Bäcker', 'Lebensmittel', 12.30),
    (date(2027, 1, 23), 'Wocheneinkauf', 'Lebensmittel', 81.25),
    (date(2027, 1, 28), 'Werkstatt', 'Auto', 189.90),
    (date(2027, 2, 3), 'Miete', 'Wohnen', 620.00),
    (date(2027, 2, 6), 'Wocheneinkauf', 'Lebensmittel', 64.70),
    (date(2027, 2, 8), 'Tanken', 'Auto', 49.60),
    (date(2027, 2, 13), 'Wocheneinkauf', 'Lebensmittel', 77.05),
    (date(2027, 2, 15), 'Strom', 'Wohnen', 95.00),
    (date(2027, 2, 18), 'Theater', 'Freizeit', 42.00),
    (date(2027, 2, 20), 'Wocheneinkauf', 'Lebensmittel', 70.35),
    (date(2027, 2, 27), 'Wocheneinkauf', 'Lebensmittel', 66.90),
    (date(2027, 3, 3), 'Miete', 'Wohnen', 620.00),
    (date(2027, 3, 6), 'Wocheneinkauf', 'Lebensmittel', 73.60),
    (date(2027, 3, 9), 'Tanken', 'Auto', 58.25),
    (date(2027, 3, 13), 'Wocheneinkauf', 'Lebensmittel', 61.45),
    (date(2027, 3, 15), 'Strom', 'Wohnen', 95.00),
    (date(2027, 3, 17), 'Blumen', 'Freizeit', 24.50),
    (date(2027, 3, 20), 'Wocheneinkauf', 'Lebensmittel', 79.10),
    (date(2027, 3, 24), 'Konzert', 'Freizeit', 55.00),
    (date(2027, 3, 27), 'Wocheneinkauf', 'Lebensmittel', 68.95),
    (date(2027, 3, 30), 'Bäcker', 'Lebensmittel', 9.80),
]
ARTEN_HH = ['Lebensmittel', 'Wohnen', 'Auto', 'Freizeit']

EINKAUF = [('Äpfel', 3, 0.60), ('Brot', 1, 3.49), ('Milch', 2, 1.15), ('Käse', 1, 4.99), ('Kaffee', 2, 6.79)]
STROM = [('Januar', 104.20), ('Februar', 98.75), ('März', 91.30), ('April', 82.10), ('Mai', 74.60), ('Juni', 69.90)]
GERAETE = [('Waschmaschine', date(2025, 4, 12), 24), ('Fernseher', date(2026, 11, 28), 24), ('Staubsauger', date(2025, 1, 5), 24), ('Kaffeemaschine', date(2026, 6, 30), 36)]
ARTEN = [('Edeka', 'Lebensmittel'), ('Stadtwerke', 'Wohnen'), ('Hausverwaltung Sonne', 'Wohnen'), ('Tankstelle am Ring', 'Auto'), ('Stadttheater', 'Freizeit')]
UMSAETZE = [('Hausverwaltung Sonne', 620.00), ('Edeka', 68.40), ('Tankstelle am Ring', 54.10), ('Stadtwerke', 95.00), ('Edeka', 72.15),
            ('Stadttheater', 42.00), ('Edeka', 59.80), ('Tankstelle am Ring', 49.60), ('Buchladen Seite 7', 23.90), ('Edeka', 81.25)]
GAESTE = ['Anna', 'Bernd', 'Clara', 'Dieter', 'Erika', 'Fritz', 'Gisela', 'Clara', 'Heinz', 'Ingrid', 'Jürgen']
ZUSAGEN = ['Bernd', 'Erika', 'Ingrid', 'Anna', 'Heinz', 'Fritz']
KUNDEN = [('04711', 'Muster GmbH', 'Musterstadt'), ('00815', 'Beispiel & Söhne', 'Beispielheim'), ('01234', 'Probe AG', 'Probedorf'),
          ('07070', 'Übung KG', 'Lernstadt'), ('00042', 'Testbau GmbH', 'Musterstadt')]
RECHNUNGEN = [('2027-0001', '04711', date(2027, 1, 4), 1250.00), ('2027-0002', '00815', date(2027, 1, 11), 389.90), ('2027-0003', '01234', date(2027, 1, 19), 74.99),
              ('2027-0004', '07070', date(2027, 2, 2), 2310.45), ('2027-0005', '04711', date(2027, 2, 9), 99.95), ('2027-0006', '00042', date(2027, 2, 16), 515.00),
              ('2027-0004', '07070', date(2027, 2, 2), 2310.45), ('2027-0007', '00815', date(2027, 3, 1), 1830.60), ('2027-0008', '09999', date(2027, 3, 8), 45.50)]


def kopf(ws, werte, zeile=1):
    for i, w in enumerate(werte, start=1):
        c = ws.cell(zeile, i, w)
        c.font = FETT
        c.fill = KOPF
    ws.freeze_panes = ws.cell(zeile + 1, 1)


def breiten(ws, *b):
    for i, w in enumerate(b):
        ws.column_dimensions[chr(65 + i)].width = w


def aufgabe(ws, zelle, text):
    c = ws[zelle]
    c.value = text
    c.font = Font(italic=True, color='555555')
    c.alignment = Alignment(wrap_text=True, vertical='top')


def loesung(c, formel, fmt=None):
    c.value = formel
    c.fill = LOESUNG
    if fmt:
        c.number_format = fmt


def mappe(mit_loesung: bool) -> Workbook:
    wb = Workbook()
    L = mit_loesung

    # Start
    ws = wb.active
    ws.title = 'Start'
    ws['A1'] = 'Musterlösung zum Kurs „Excel Schritt für Schritt“' if L else 'Übungsmappe zum Kurs „Excel Schritt für Schritt“'
    ws['A1'].font = Font(bold=True, size=14)
    ws['A2'] = 'Alle Namen, Firmen und Nummern sind erfunden. Grüne Zellen enthalten die Lösung.' if L else 'Alle Namen, Firmen und Nummern sind erfunden. Unten auf jedem Blatt steht die Aufgabe.'
    kopf(ws, ['Blatt', 'Passende Anleitung'], 4)
    ws.freeze_panes = None
    for i, (b, a) in enumerate([
        ('Einkauf', 'Wie rechne ich eine ganze Spalte auf einmal? / Wie rechne ich mit Prozent?'),
        ('Haushaltsbuch', 'Filtern / Zählen und addieren nach Art / Automatisch färben / Pivot-Tabelle'),
        ('Strom', 'Wie mache ich aus Zahlen ein Diagramm?'),
        ('Geräte', 'Wie rechne ich mit Datum und Fristen?'),
        ('Umsätze und Arten', 'Wie verbinde ich zwei Listen mit SVERWEIS?'),
        ('Gäste und Zusagen', 'Wie finde ich doppelte oder fehlende Einträge?'),
        ('Büro Rechnungen und Büro Kunden', 'Excel im Büro: lange Nummern, Auswahlliste, $ und Runden, Fristen, SVERWEIS, Doppelte'),
    ], start=5):
        ws.cell(i, 1, b)
        ws.cell(i, 2, a)
    breiten(ws, 32, 95)

    # Einkauf
    ws = wb.create_sheet('Einkauf')
    kopf(ws, ['Artikel', 'Menge', 'Preis', 'Gesamt'])
    for r, (a, m, p) in enumerate(EINKAUF, start=2):
        ws.cell(r, 1, a); ws.cell(r, 2, m); ws.cell(r, 3, p).number_format = EURO
        if L:
            loesung(ws.cell(r, 4), f'=B{r}*C{r}', EURO)
    n = len(EINKAUF) + 1
    ws.cell(n + 1, 3, 'Summe').font = FETT
    ws['F1'] = 'Rabatt'; ws['F1'].font = FETT
    ws['G1'] = 0.2; ws['G1'].number_format = '0%'
    ws['F2'] = 'Ersparnis'; ws['F3'] = 'Neuer Preis'
    if L:
        loesung(ws.cell(n + 1, 4), f'=SUM(D2:D{n})', EURO)
        loesung(ws['G2'], f'=D{n + 1}*G1', EURO)
        loesung(ws['G3'], f'=D{n + 1}-G2', EURO)
    aufgabe(ws, 'A10', 'Aufgabe: Rechnen Sie in D2 Menge mal Preis und ziehen Sie die Formel nach unten. Bilden Sie in D7 die Summe. '
            'Rechnen Sie in G2 die Ersparnis bei 20 % Rabatt und in G3 den neuen Preis.')
    ws.merge_cells('A10:G12')
    breiten(ws, 14, 9, 11, 12, 3, 13, 12)

    # Haushaltsbuch
    ws = wb.create_sheet('Haushaltsbuch')
    kopf(ws, ['Datum', 'Was', 'Art', 'Betrag'])
    for r, (d, w, a, b) in enumerate(HAUSHALT, start=2):
        ws.cell(r, 1, d).number_format = DATUM
        ws.cell(r, 2, w); ws.cell(r, 3, a); ws.cell(r, 4, b).number_format = EURO
    letzte = len(HAUSHALT) + 1
    for c, t in zip('FGH', ['Art', 'Anzahl', 'Summe']):
        ws[f'{c}1'] = t; ws[f'{c}1'].font = FETT; ws[f'{c}1'].fill = KOPF
    for i, a in enumerate(ARTEN_HH, start=2):
        ws.cell(i, 6, a)
        if L:
            loesung(ws.cell(i, 7), f'=COUNTIF($C$2:$C${letzte},F{i})')
            loesung(ws.cell(i, 8), f'=SUMIF($C$2:$C${letzte},F{i},$D$2:$D${letzte})', EURO)
    ws['F7'] = 'Lebensmittel im März'; ws['F8'] = 'Durchschnitt'; ws['F9'] = 'Gesamt'
    if L:
        loesung(ws['H7'], f'=SUMIFS(D2:D{letzte},C2:C{letzte},"Lebensmittel",A2:A{letzte},">="&DATE(2027,3,1),A2:A{letzte},"<"&DATE(2027,4,1))', EURO)
        loesung(ws['H8'], f'=AVERAGE(D2:D{letzte})', EURO)
        loesung(ws['H9'], f'=SUM(D2:D{letzte})', EURO)
        ws.conditional_formatting.add(f'D2:D{letzte}', CellIsRule(operator='greaterThan', formula=['100'], fill=ROT))
    aufgabe(ws, 'F11', 'Aufgabe: Zeigen Sie mit dem Filter nur die Lebensmittel. Zählen und addieren Sie in G2 bis H5 je Art '
            '(ZÄHLENWENN, SUMMEWENN). Rechnen Sie in H7 bis H9. Färben Sie alle Beträge über 100 € rot. '
            'Zum Schluss: eine Pivot-Tabelle mit den Ausgaben je Art.')
    ws.merge_cells('F11:J16')
    breiten(ws, 12, 16, 14, 12, 3, 22, 9, 13, 10, 10)

    # Strom
    ws = wb.create_sheet('Strom')
    kopf(ws, ['Monat', 'Stromkosten'])
    for r, (m, b) in enumerate(STROM, start=2):
        ws.cell(r, 1, m); ws.cell(r, 2, b).number_format = EURO
    if L:
        ch = BarChart()
        ch.title = 'Strom im ersten Halbjahr'
        ch.add_data(Reference(ws, min_col=2, min_row=1, max_row=7), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=7))
        ch.legend = None
        ws.add_chart(ch, 'D2')
    aufgabe(ws, 'A10', 'Aufgabe: Markieren Sie A1 bis B7 und fügen Sie ein Säulendiagramm ein. Geben Sie ihm den Titel „Strom im ersten Halbjahr“.')
    ws.merge_cells('A10:C13')
    breiten(ws, 12, 14, 3)

    # Geräte
    ws = wb.create_sheet('Geräte')
    kopf(ws, ['Gerät', 'Kaufdatum', 'Garantie (Monate)', 'Garantie bis', 'Tage übrig'])
    for r, (g, d, m) in enumerate(GERAETE, start=2):
        ws.cell(r, 1, g); ws.cell(r, 2, d).number_format = DATUM; ws.cell(r, 3, m)
        if L:
            loesung(ws.cell(r, 4), f'=EDATE(B{r},C{r})', DATUM)
            loesung(ws.cell(r, 5), f'=D{r}-TODAY()', '0')
    if L:
        ws.conditional_formatting.add('E2:E5', CellIsRule(operator='lessThan', formula=['0'], fill=ROT))
    aufgabe(ws, 'A8', 'Aufgabe: Rechnen Sie mit EDATUM aus, bis wann die Garantie gilt, und mit HEUTE, wie viele Tage noch übrig sind. '
            'Färben Sie abgelaufene Garantien rot.')
    ws.merge_cells('A8:E10')
    breiten(ws, 16, 12, 18, 13, 11)

    # Umsätze und Arten
    ws = wb.create_sheet('Umsätze')
    kopf(ws, ['Empfänger', 'Betrag', 'Art (SVERWEIS)', 'Art (XVERWEIS)'])
    for r, (e, b) in enumerate(UMSAETZE, start=2):
        ws.cell(r, 1, e); ws.cell(r, 2, b).number_format = EURO
        if L:
            loesung(ws.cell(r, 3), f'=VLOOKUP(A{r},Arten!A:B,2,FALSE)')
            loesung(ws.cell(r, 4), f'=_xlfn.XLOOKUP(A{r},Arten!A:A,Arten!B:B,"fehlt")')
    aufgabe(ws, 'A14', 'Aufgabe: Holen Sie in Spalte C mit SVERWEIS die Art vom Blatt „Arten“. Bei einem Empfänger erscheint #NV, '
            'weil er in den Arten fehlt. Tragen Sie ihn dort nach. In Spalte D: dasselbe mit XVERWEIS (nur Microsoft 365 und Excel 2021).')
    ws.merge_cells('A14:D17')
    breiten(ws, 24, 12, 18, 18)
    ws = wb.create_sheet('Arten')
    kopf(ws, ['Empfänger', 'Art'])
    for r, (e, a) in enumerate(ARTEN, start=2):
        ws.cell(r, 1, e); ws.cell(r, 2, a)
    breiten(ws, 24, 14)

    # Gäste und Zusagen
    ws = wb.create_sheet('Gäste')
    kopf(ws, ['Name', 'Hat zugesagt?'])
    for r, g in enumerate(GAESTE, start=2):
        ws.cell(r, 1, g)
        if L:
            loesung(ws.cell(r, 2), f'=COUNTIF(Zusagen!A:A,A{r})')
    if L:
        ws.conditional_formatting.add(f'A2:A{len(GAESTE) + 1}', FormulaRule(formula=[f'COUNTIF($A$2:$A${len(GAESTE) + 1},A2)>1'], fill=ROT))
    aufgabe(ws, 'D2', 'Aufgabe: Ein Name steht doppelt. Färben Sie doppelte Werte. Zählen Sie in Spalte B mit ZÄHLENWENN, '
            'ob der Gast auf dem Blatt „Zusagen“ steht. 0 heißt: noch keine Zusage.')
    ws.merge_cells('D2:H6')
    breiten(ws, 14, 15)
    ws = wb.create_sheet('Zusagen')
    kopf(ws, ['Name'])
    for r, g in enumerate(ZUSAGEN, start=2):
        ws.cell(r, 1, g)
    breiten(ws, 14)

    # Büro
    ws = wb.create_sheet('Büro Rechnungen')
    kopf(ws, ['Rechnungsnr.', 'Kundennr.', 'Kunde', 'Rechnungsdatum', 'Netto', 'MwSt.', 'Brutto', 'Zahlbar bis', 'Stand'])
    for r, (nr, k, d, netto) in enumerate(RECHNUNGEN, start=2):
        ws.cell(r, 1, nr)
        c = ws.cell(r, 2, k); c.number_format = '@'
        ws.cell(r, 4, d).number_format = DATUM
        ws.cell(r, 5, netto).number_format = EURO
        if L:
            loesung(ws.cell(r, 3), f'=IFERROR(VLOOKUP(B{r},\'Büro Kunden\'!A:B,2,FALSE),"Kunde fehlt")')
            loesung(ws.cell(r, 6), f'=ROUND(E{r}*$L$1,2)', EURO)
            loesung(ws.cell(r, 7), f'=E{r}+F{r}', EURO)
            loesung(ws.cell(r, 8), f'=WORKDAY(D{r},14)', DATUM)
            loesung(ws.cell(r, 9), 'bezahlt' if r < 6 else 'offen')
    ws['K1'] = 'MwSt.-Satz'; ws['K1'].font = FETT
    ws['L1'] = 0.19; ws['L1'].number_format = '0%'
    letzte = len(RECHNUNGEN) + 1
    if L:
        dv = DataValidation(type='list', formula1='"offen,bezahlt"', allow_blank=True)
        ws.add_data_validation(dv); dv.add(f'I2:I{letzte}')
        ws.conditional_formatting.add(f'H2:H{letzte}', FormulaRule(formula=['AND($I2="offen",$H2<TODAY())'], fill=ROT))
        ws.conditional_formatting.add(f'A2:A{letzte}', FormulaRule(formula=[f'COUNTIF($A$2:$A${letzte},A2)>1'], font=Font(color='9C0006', bold=True)))
    aufgabe(ws, 'K3', 'Aufgaben: (1) Holen Sie in C den Kundennamen mit SVERWEIS vom Blatt „Büro Kunden“. Eine Kundennummer fehlt dort. '
            '(2) Rechnen Sie in F die MwSt. mit $L$1 und RUNDEN, in G das Brutto. (3) Zahlbar bis: 14 Arbeitstage nach Rechnungsdatum (ARBEITSTAG). '
            '(4) Legen Sie in I eine Auswahlliste „offen;bezahlt“ an. (5) Färben Sie offene Rechnungen rot, deren Frist vorbei ist. '
            '(6) Eine Rechnung ist doppelt erfasst. Finden Sie sie.')
    ws.merge_cells('K3:P14')
    breiten(ws, 13, 11, 18, 15, 12, 11, 12, 13, 10, 3, 12, 8)
    ws = wb.create_sheet('Büro Kunden')
    kopf(ws, ['Kundennr.', 'Name', 'Ort'])
    for r, (k, n, o) in enumerate(KUNDEN, start=2):
        c = ws.cell(r, 1, k); c.number_format = '@'
        ws.cell(r, 2, n); ws.cell(r, 3, o)
    breiten(ws, 11, 20, 14)

    wb.calculation.fullCalcOnLoad = True
    return wb


def csv_export():
    zeilen = ['Buchungstag;Empfänger;Verwendungszweck;Betrag']
    for i, (e, b) in enumerate(UMSAETZE):
        tag = date(2027, 1, 2 + i * 2)
        zweck = 'Miete Januar' if 'Hausverwaltung' in e else 'Einkauf' if e == 'Edeka' else 'Abschlag Strom' if e == 'Stadtwerke' else 'Kartenzahlung'
        betrag = f'-{b:.2f}'.replace('.', ',')
        zeilen.append(f'{tag:%d.%m.%Y};{e};{zweck};{betrag}')
    # UTF-8 ohne BOM: Beim Doppelklick zeigt Excel die Umlaute falsch. Genau das übt die Anleitung.
    (ZIEL / 'excel-uebung-umsaetze.csv').write_text('\r\n'.join(zeilen) + '\r\n', encoding='utf-8')


if __name__ == '__main__':
    ZIEL.mkdir(parents=True, exist_ok=True)
    mappe(False).save(ZIEL / 'excel-uebung.xlsx')
    mappe(True).save(ZIEL / 'excel-loesung.xlsx')
    csv_export()
    print('fertig:', *sorted(p.name for p in ZIEL.iterdir()))
