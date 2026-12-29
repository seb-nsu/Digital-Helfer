import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const WURZEL = fileURLToPath(new URL('..', import.meta.url));
export const DIST = join(WURZEL, 'dist');
export const LEKTIONEN = join(WURZEL, 'src/content/lektionen');

/** Alle Dateien unter einem Ordner, relativ und mit „/“. */
export function dateien(ordner, endung = '') {
  return readdirSync(ordner, { recursive: true, withFileTypes: true })
    .filter((d) => d.isFile() && d.name.endsWith(endung))
    .map((d) => join(d.parentPath, d.name).slice(ordner.length + 1).replaceAll('\\', '/'))
    .sort();
}

export function lektionen() {
  return dateien(LEKTIONEN, '.md').map((datei) => {
    const roh = readFileSync(join(LEKTIONEN, datei), 'utf8').replaceAll('\r\n', '\n');
    const teile = roh.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
    return { datei, id: datei.replace(/\.md$/, ''), kopf: teile?.[1] ?? '', text: teile?.[2] ?? '' };
  });
}

export function glossar() {
  const roh = readFileSync(join(WURZEL, 'src/content/glossar.yaml'), 'utf8').replaceAll('\r\n', '\n');
  return roh
    .split(/^- id: /m)
    .slice(1)
    .map((block) => ({
      id: block.split('\n')[0].trim(),
      wort: block.match(/^ {2}wort: *(\S.*)$/m)?.[1] ?? '',
      erklaerung: block.match(/^ {2}erklaerung: *(\S.*)$/m)?.[1] ?? '',
    }));
}

/** Die gebaute Seite. Ohne sie wären die Prüfungen leer und damit immer grün. */
export function seiten() {
  if (!existsSync(join(DIST, 'index.html'))) throw new Error('dist/ fehlt. Bitte „npm test“ aufrufen, das baut die Seite zuerst.');
  return dateien(DIST, '.html').map((datei) => ({ datei, html: readFileSync(join(DIST, datei), 'utf8') }));
}
