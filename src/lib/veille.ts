// Lecture des fichiers Markdown de veille/<date>/ : épisode, thèmes, items, script.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { marked } from 'marked';

const DOSSIER_VEILLE = join(process.cwd(), 'veille');

export const HOTE = 'Thierry Cazalet';
export const URL_RUBRIQUE = 'https://phracktale.com/veille/ia/';

const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];

export const CONFIANCE: Record<string, { libelle: string; classe: string }> = {
  'primaire': { libelle: 'Source primaire', classe: 'ok' },
  'secondaire': { libelle: 'Source secondaire', classe: 'mid' },
  'à vérifier': { libelle: 'À vérifier', classe: 'warn' },
};
export const TYPES: Record<string, string> = {
  'théorique': 'Théorique',
  'pratique': 'Pratique',
  'mixte': 'Théorique et pratique',
};

export interface Item {
  titre: string;
  type: string;
  confiance: string;
  sources: { nom: string; url: string }[];
  resume: string;
}
export interface Theme { slug: string; titre: string; intro: string; items: Item[] }
export interface Replique { genre: 'host' | 'guest' | 'note'; texte: string }
export interface Episode {
  numero: number;
  date: string;
  titre: string;
  invite: string;
  invite_type: string;
  invite_detail: string;
  resume: string;
  themes: Theme[];
  script: Replique[];
  fichiers: { cover?: string; guest?: string; host?: string; audio?: string };
}

export function dateLongue(iso: string): string {
  const [a, m, j] = iso.split('-').map(Number);
  return `${j} ${MOIS[m - 1]} ${a}`;
}

/** Sépare l'en-tête « clé: valeur » (entre deux lignes ---) du corps. */
function separerEntete(texte: string): { meta: Record<string, string>; corps: string } {
  if (!texte.startsWith('---\n')) return { meta: {}, corps: texte };
  const [entete, ...reste] = texte.slice(4).split('\n---\n');
  const meta: Record<string, string> = {};
  for (const ligne of entete.split('\n')) {
    const i = ligne.indexOf(':');
    if (i > 0) meta[ligne.slice(0, i).trim()] = ligne.slice(i + 1).trim();
  }
  return { meta, corps: reste.join('\n---\n').replace(/^\n+/, '') };
}

const md = (texte: string): string => marked.parse(texte, { async: false }) as string;

function lireTheme(chemin: string, nomFichier: string): Theme {
  const { meta, corps } = separerEntete(readFileSync(chemin, 'utf-8'));
  const [intro, ...blocs] = corps.split(/^### /m);
  const items = blocs.map((bloc): Item => {
    const [titre, ...lignes] = bloc.split('\n');
    const champs: Record<string, string> = {};
    const resume: string[] = [];
    for (const ligne of lignes) {
      const m = ligne.match(/^- \*\*(\w+)\*\* : (.*)$/);
      if (m) champs[m[1].toLowerCase()] = m[2];
      else resume.push(ligne);
    }
    const sources = [...(champs.source ?? '').matchAll(/\[(.+?)\]\((https?:\/\/[^)]+)\)/g)]
      .map((m) => ({ nom: m[1], url: m[2] }));
    return {
      titre: titre.trim(),
      type: champs.type ?? 'mixte',
      confiance: champs.confiance ?? 'secondaire',
      sources,
      resume: md(resume.join('\n').trim()),
    };
  });
  const slug = nomFichier.replace(/\.md$/, '').replace(/^\d+-/, '');
  return { slug, titre: meta.titre ?? slug, intro: md(intro.trim()), items };
}

function lireScript(chemin: string): Replique[] {
  const repliques: Replique[] = [];
  for (const brut of readFileSync(chemin, 'utf-8').split('\n')) {
    const ligne = brut.trim();
    if (ligne.startsWith('HOST:')) repliques.push({ genre: 'host', texte: ligne.slice(5).trim() });
    else if (ligne.startsWith('GUEST:')) repliques.push({ genre: 'guest', texte: ligne.slice(6).trim() });
    else if (ligne.startsWith('[') && ligne.endsWith(']')) repliques.push({ genre: 'note', texte: ligne.slice(1, -1) });
  }
  return repliques;
}

/** Cherche un fichier « nom.(jpg|png|webp|svg) » dans le dossier de l'épisode, puis dans static/. */
function trouverImage(dossiers: string[], nom: string): string | undefined {
  for (const dossier of dossiers)
    for (const ext of ['jpg', 'jpeg', 'png', 'webp', 'svg']) {
      const f = join(dossier, `${nom}.${ext}`);
      if (existsSync(f)) return f;
    }
}

export function lireEpisodes(): Episode[] {
  const episodes = readdirSync(DOSSIER_VEILLE, { withFileTypes: true })
    .filter((d) => d.isDirectory() && existsSync(join(DOSSIER_VEILLE, d.name, 'episode.md')))
    .map((d): Episode => {
      const dossier = join(DOSSIER_VEILLE, d.name);
      const { meta } = separerEntete(readFileSync(join(dossier, 'episode.md'), 'utf-8'));
      const themes = readdirSync(dossier)
        .filter((f) => /^\d{2}-.+\.md$/.test(f))
        .sort()
        .map((f) => lireTheme(join(dossier, f), f));
      const script = join(dossier, 'script.md');
      const statique = join(process.cwd(), 'static');
      const mp3 = join(dossier, 'episode.mp3');
      return {
        numero: Number(meta.numero),
        date: meta.date,
        titre: meta.titre,
        invite: meta.invite,
        invite_type: meta.invite_type,
        invite_detail: meta.invite_detail,
        resume: meta.resume,
        themes,
        script: existsSync(script) ? lireScript(script) : [],
        fichiers: {
          cover: trouverImage([dossier], 'cover'),
          guest: trouverImage([dossier], 'guest'),
          host: trouverImage([dossier, statique], 'host'),
          audio: existsSync(mp3) ? mp3 : undefined,
        },
      };
    });
  return episodes.sort((a, b) => b.date.localeCompare(a.date));
}

// ---------- illustrations générées (SVG) quand aucune image n'est fournie ----------

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

export function svgCouverture(ep: Episode): string {
  const octets = createHash('sha256').update(ep.date).digest();
  const barres = Array.from({ length: 48 }, (_, i) => {
    const h = 40 + (octets[i % 32] ^ (i * 37)) % 220;
    const opacite = (0.35 + (i % 5) * 0.12).toFixed(2);
    return `<rect x="${60 + i * 23}" y="${330 - Math.floor(h / 2)}" width="12" height="${h}" rx="4" fill="url(#v)" opacity="${opacite}"/>`;
  }).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" role="img" aria-labelledby="t">
<title id="t">Illustration de l'épisode ${ep.numero} de la veille IA : ondes sonores sur fond sombre</title>
<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#00ff9c"/><stop offset="1" stop-color="#39c5bb"/></linearGradient>
<pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#1e2a3a" stroke-width="1"/></pattern></defs>
<rect width="1200" height="630" fill="#0a0e14"/><rect width="1200" height="630" fill="url(#g)"/>
${barres}
<text x="60" y="110" font-family="JetBrains Mono, monospace" font-size="30" fill="#00ff9c">$ veille --ia</text>
<text x="60" y="530" font-family="Space Grotesk, sans-serif" font-size="84" font-weight="700" fill="#e6edf5">Veille IA n° ${ep.numero}</text>
<text x="60" y="590" font-family="JetBrains Mono, monospace" font-size="34" fill="#39c5bb">${esc(dateLongue(ep.date))}</text>
</svg>`;
}

export function svgAvatar(nom: string, role: string, couleur: string, robot: boolean): string {
  const tete = robot
    ? `<rect x="70" y="60" width="100" height="90" rx="20" fill="#111922" stroke="${couleur}" stroke-width="4"/>
<circle cx="102" cy="100" r="9" fill="${couleur}"/><circle cx="138" cy="100" r="9" fill="${couleur}"/>
<path d="M105 128h30" stroke="${couleur}" stroke-width="5" stroke-linecap="round"/>
<path d="M120 60V40" stroke="${couleur}" stroke-width="4"/><circle cx="120" cy="36" r="6" fill="${couleur}"/>`
    : `<circle cx="120" cy="100" r="44" fill="#111922" stroke="${couleur}" stroke-width="4"/>
<text x="120" y="118" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-size="52" font-weight="700" fill="${couleur}">${esc(nom.slice(0, 1).toUpperCase())}</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-labelledby="t">
<title id="t">Portrait illustré de ${esc(nom)}, ${esc(role)}</title>
<rect width="240" height="240" rx="24" fill="#0a0e14"/><rect x="6" y="6" width="228" height="228" rx="20" fill="none" stroke="#1e2a3a" stroke-width="2"/>
${tete}
<path d="M40 232c0-46 36-64 80-64s80 18 80 64z" fill="#111922" stroke="${couleur}" stroke-width="4"/>
</svg>`;
}

/** Nom du fichier servi pour chaque image : celui de la vraie image, sinon un SVG généré. */
export function nomsFichiers(ep: Episode) {
  const nom = (chemin: string | undefined, defaut: string) => (chemin ? chemin.split('/').pop()! : defaut);
  return {
    cover: nom(ep.fichiers.cover, 'cover.svg'),
    guest: nom(ep.fichiers.guest, 'guest.svg'),
    host: nom(ep.fichiers.host, 'host.svg'),
    audio: ep.fichiers.audio ? 'episode.mp3' : undefined,
  };
}
