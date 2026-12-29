/** Abgehakte Anleitungen aus dem Browser-Speicher. Ist der Eintrag kaputt oder gesperrt, gilt die Liste als leer. */
export function erledigteLesen(): string[] {
  try {
    const wert: unknown = JSON.parse(localStorage.getItem('dh-erledigt') ?? '[]');
    return Array.isArray(wert) ? wert.filter((x) => typeof x === 'string') : [];
  } catch {
    return [];
  }
}

/** Speichert die Liste. false heißt: Der Browser hat sie nicht angenommen. */
export function erledigteSpeichern(liste: string[]): boolean {
  try {
    localStorage.setItem('dh-erledigt', JSON.stringify(liste));
    return true;
  } catch {
    return false;
  }
}
