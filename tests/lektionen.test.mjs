import assert from 'node:assert/strict';
import { test } from 'node:test';
import { glossar, lektionen, seiten } from './hilfen.mjs';

const alle = lektionen();
const woerter = glossar();
const JETZT = 'Jetzt Sie!';
const HILFE = 'Hat nicht geklappt?';

test('es gibt Lektionen und Glossareinträge', () => {
  assert.ok(alle.length > 0);
  assert.ok(woerter.length > 0);
});

for (const l of alle) {
  test(`Lektion vollständig: ${l.id}`, () => {
    for (const feld of ['titel', 'thema', 'nummer', 'dauer', 'darum']) {
      assert.match(l.kopf, new RegExp(`^${feld}: *\\S`, 'm'), `${feld} fehlt`);
    }
    assert.match(l.kopf, /^suchwoerter: *\[[^\]]*[^\]\s][^\]]*\]$/m, 'suchwoerter fehlen');
    assert.equal(l.kopf.match(/^thema: *(\S+)/m)?.[1], l.id.split('/')[0], 'thema passt nicht zum Ordner');

    const abschnitte = l.text
      .split(/^## /m)
      .slice(1)
      .map((a) => ({ titel: a.split('\n')[0].trim(), inhalt: a.split('\n').slice(1).join('\n').trim() }));
    const titel = abschnitte.map((a) => a.titel);
    for (const a of abschnitte) assert.ok(a.inhalt, `Abschnitt „${a.titel}“ ist leer`);
    assert.equal(titel.filter((t) => t === JETZT).length, 1, `„${JETZT}“ muss genau einmal vorkommen`);
    const ende = titel.slice(titel.indexOf(JETZT));
    assert.ok(
      ende.length === 1 || (ende.length === 2 && ende[1] === HILFE),
      `nach „${JETZT}“ darf nur noch „${HILFE}“ kommen`,
    );
    assert.match(l.text, /^1\. \S/m, 'keine Schritte gefunden');
  });
}

test('jede Lektion ist auf der gebauten Seite', () => {
  const gebaut = new Set(seiten().map((s) => s.datei));
  assert.deepEqual(alle.map((l) => l.id).filter((id) => !gebaut.has(`${id}/index.html`)), []);
});

test('Glossar: Einträge sind vollständig und eindeutig', () => {
  const ids = woerter.map((w) => w.id);
  assert.deepEqual(ids.filter((id, i) => ids.indexOf(id) !== i), [], 'doppelte id');
  assert.deepEqual(ids.filter((id) => !/^[a-z0-9-]+$/.test(id)), [], 'id mit unerlaubten Zeichen');
  assert.deepEqual(woerter.filter((w) => !w.wort || !w.erklaerung).map((w) => w.id), [], 'Wort oder Erklärung fehlt');
});

test('Glossarverweise zeigen auf einen vorhandenen Eintrag', () => {
  const ids = new Set(woerter.map((w) => w.id));
  const verweise = alle.flatMap((l) => [...l.text.matchAll(/\]\(([^)]*glossar[^)]*)\)/g)].map((m) => ({ l: l.id, ziel: m[1] })));
  assert.ok(verweise.length > 0, 'keine Verweise gefunden');
  const falsch = verweise.filter(({ ziel }) => {
    const id = ziel.match(/^\.\.\/\.\.\/glossar\/#(.+)$/)?.[1];
    return !id || !ids.has(id);
  });
  assert.deepEqual(falsch.map((f) => `${f.l}: ${f.ziel}`), []);
});
