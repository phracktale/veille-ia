import { statSync } from 'node:fs';
import type { APIRoute } from 'astro';
import { lireEpisodes, nomsFichiers, URL_RUBRIQUE } from '../lib/veille';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export const GET: APIRoute = () => {
  const items = lireEpisodes().map((ep) => {
    const url = `${URL_RUBRIQUE}${ep.date}/`;
    const audio = ep.fichiers.audio
      ? `<enclosure url="${url}${nomsFichiers(ep).audio}" length="${statSync(ep.fichiers.audio).size}" type="audio/mpeg"/>`
      : '';
    return `<item><title>${esc(`#${ep.numero} — ${ep.titre}`)}</title><link>${url}</link>
<guid isPermaLink="true">${url}</guid><pubDate>${new Date(`${ep.date}T06:00:00Z`).toUTCString()}</pubDate>
<description>${esc(ep.resume)}</description>${audio}</item>`;
  });
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>Veille IA — phracktale.com</title><link>${URL_RUBRIQUE}</link>
<description>Veille hebdomadaire sur l'intelligence artificielle, chaque lundi.</description>
<language>fr-fr</language>
${items.join('\n')}
</channel></rss>
`;
  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
};
