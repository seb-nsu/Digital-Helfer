// Telefonnummer und E-Mail der Hilfsperson gehören nicht ins Repository.
// Der Test kennt sie nicht. Er meldet deshalb jede E-Mail-Adresse und jede Nummer, die nicht unten
// als Beispiel oder öffentliche Nummer steht. Gemeldet werden nur Datei und Zeile, nie der Wert.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { test } from 'node:test';
import { inflateRawSync } from 'node:zlib';
import { WURZEL } from './hilfen.mjs';

const ERLAUBTE_NUMMERN = new Set([
  '491701234567', // Beispiel in README und src/helfer.mjs
  '01701234567', // dasselbe Beispiel, deutsch geschrieben
  '08003301000', // Störungsstelle der Telekom, öffentlich
]);

// +49 …, 0049 …, 49… (WhatsApp) oder 0… mit 9 bis 15 Ziffern, auch mit Leerzeichen, Klammern, / . und -.
const NUMMER = /(?<![\w.,/#-])(?:\+\s?[1-9]|00[1-9]|49[1-9]|\(?0[1-9])(?:[ ()/.\u00a0\u2011\u2013-]{0,3}\d){6,13}(?![\w])/g;
const ADRESSE = /[\w.%+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}/gi;

export function funde(text) {
  return text.split('\n').flatMap((zeile, i) => {
    const nummern = [...zeile.matchAll(NUMMER)].map((m) => m[0]).filter((n) => {
      // Ein Datum wie 01.12.2026 ist keine Telefonnummer.
      if (/^\d{2}\.\d{2}\.\d{4}/.test(n)) return false;
      const ziffern = n.replace(/\D/g, '').replace(/^00/, '');
      return ziffern.length >= 9 && !ERLAUBTE_NUMMERN.has(ziffern);
    });
    const adressen = [...zeile.matchAll(ADRESSE)];
    return nummern.length + adressen.length ? [i + 1] : [];
  });
}

/** Excel-Dateien sind ZIP-Archive. Hier kommt der Text aller Teile heraus. */
function zipText(puffer) {
  const teile = [];
  const ende = puffer.lastIndexOf('PK\x05\x06', undefined, 'latin1');
  assert.ok(ende >= 0, 'kein lesbares Archiv');
  let pos = puffer.readUInt32LE(ende + 16);
  for (let n = puffer.readUInt16LE(ende + 10); n > 0; n--) {
    const art = puffer.readUInt16LE(pos + 10);
    const groesse = puffer.readUInt32LE(pos + 20);
    const kopf = puffer.readUInt32LE(pos + 42);
    const start = kopf + 30 + puffer.readUInt16LE(kopf + 26) + puffer.readUInt16LE(kopf + 28);
    const roh = puffer.subarray(start, start + groesse);
    teile.push((art === 8 ? inflateRawSync(roh) : roh).toString('utf8'));
    pos += 46 + puffer.readUInt16LE(pos + 28) + puffer.readUInt16LE(pos + 30) + puffer.readUInt16LE(pos + 32);
  }
  // Jeder Zelltext kommt in eine eigene Zeile, damit Zahlen nicht zusammenwachsen.
  return teile.join('\n').replace(/<[^>]*>/g, '\n');
}

test('die Suche erkennt Nummern und Adressen', () => {
  // Zusammengesetzt, damit diese Datei sich nicht selbst meldet.
  const n = ['987', '65', '43'];
  for (const probe of [`+49 151 ${n.join('')}`, `0049151${n.join('')}`, `49151${n.join('')}`, `0151 ${n.join(' ')}`, `(0711) ${n.join('')}`, `0711/${n.join('-')}`]) {
    assert.deepEqual(funde(`Text ${probe} Text`), [1], 'Nummer nicht erkannt');
  }
  assert.deepEqual(funde(['mail', 'firma.example'].join('@')), [1]);
  assert.deepEqual(funde('Am 01.12.2026 und 116 116, DE12 3456 7890 1234 5678 90'), []);
});

test('keine Telefonnummer und keine E-Mail der Hilfsperson im Repository', () => {
  const liste = execFileSync('git', ['ls-files', '-z', '--cached', '--others', '--exclude-standard'], { cwd: WURZEL, encoding: 'utf8' })
    .split('\0')
    .filter((d) => d && existsSync(join(WURZEL, d)));
  assert.ok(liste.length > 50, 'zu wenige Dateien gefunden');
  const treffer = liste.flatMap((datei) => {
    if (datei === 'package-lock.json' || /\.(png|jpe?g|webp|ico)$/.test(datei)) return [];
    const puffer = readFileSync(join(WURZEL, datei));
    const text = /\.(xlsx|docx)$/.test(datei) ? zipText(puffer) : puffer.toString('utf8');
    return funde(text).map((z) => `${datei}, Zeile ${z}`);
  });
  assert.deepEqual(treffer, [], 'Nummer oder Adresse gefunden (Wert wird nicht gezeigt)');
});
