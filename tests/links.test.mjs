import assert from 'node:assert/strict';
import { existsSync, statSync } from 'node:fs';
import { join, posix } from 'node:path';
import { test } from 'node:test';
import { DIST, seiten } from './hilfen.mjs';

const BASIS = `${(process.env.BASE_PATH || '/Digital-Helfer').replace(/\/$/, '')}/`;
const entschluesseln = (t) => t.replaceAll('&amp;', '&').replaceAll('&#38;', '&').replaceAll('&quot;', '"');
// Skripte und Kommentare enthalten keine Links der Seite.
const ohneSkripte = (html) => html.replace(/<script\b[\s\S]*?<\/script>/g, '').replace(/<!--[\s\S]*?-->/g, '');

const alle = seiten().map(({ datei, html }) => {
  const sichtbar = ohneSkripte(html);
  return {
    datei,
    ids: new Set([...sichtbar.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1])),
    links: [...sichtbar.matchAll(/\s(?:href|src|action)="([^"]*)"/g)].map((m) => entschluesseln(m[1])),
  };
});
const nachDatei = new Map(alle.map((s) => [s.datei, s]));

/** Gibt den Fehler zurück oder nichts, wenn der Link stimmt. */
function fehler(seite, link) {
  if (link.startsWith('data:') || link.startsWith('tel:')) return;
  // Beispiel-Adressen sollen nicht anklickbar sein, schon gar nicht die eines Betrügers.
  if (link.startsWith('mailto:')) return 'E-Mail-Adresse ist anklickbar, bitte „@<!-- -->“ schreiben';
  if (/^[a-z]+:/i.test(link) || link.startsWith('//')) {
    return link.startsWith('https://') && URL.canParse(link) ? undefined : 'fremder Link ohne https';
  }
  const eigene = `${BASIS}${seite.datei.replace(/index\.html$/, '')}`;
  const [ohneAnker, anker = ''] = link.split('#');
  const pfad = decodeURIComponent(ohneAnker.split('?')[0]);
  const ziel = pfad === '' ? eigene : posix.resolve(eigene, pfad) + (pfad.endsWith('/') ? '/' : '');
  const voll = ziel.replace(/\/\/$/, '/');
  if (!voll.startsWith(BASIS)) return 'zeigt aus der Seite heraus';
  let datei = voll.slice(BASIS.length);
  if (datei === '' || datei.endsWith('/')) datei += 'index.html';
  const aufPlatte = join(DIST, datei);
  if (!existsSync(aufPlatte)) return 'Ziel fehlt';
  if (statSync(aufPlatte).isDirectory()) return 'Schrägstrich am Ende fehlt';
  if (anker && !nachDatei.get(datei)?.ids.has(decodeURIComponent(anker))) return 'Sprungziel fehlt';
}

test('alle Links führen zu einem Ziel', () => {
  // Bricht die Suche nach Links, soll der Test nicht leer durchlaufen.
  assert.ok(alle.flatMap((s) => s.links).length > 1000, 'zu wenige Links gefunden');
  const kaputt = alle.flatMap((s) => s.links.map((l) => [l, fehler(s, l)]).filter(([, f]) => f).map(([l, f]) => `${s.datei}: ${l} (${f})`));
  assert.deepEqual([...new Set(kaputt)], []);
});
