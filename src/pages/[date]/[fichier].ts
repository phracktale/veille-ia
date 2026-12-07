// Sert, pour chaque épisode, ses images et son audio : le fichier fourni dans veille/<date>/,
// sinon une illustration SVG générée.
import { readFileSync } from 'node:fs';
import type { APIRoute } from 'astro';
import { lireEpisodes, nomsFichiers, svgAvatar, svgCouverture, HOTE } from '../../lib/veille';
import type { Episode } from '../../lib/veille';

const TYPES_MIME: Record<string, string> = {
  svg: 'image/svg+xml', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', mp3: 'audio/mpeg',
};

export function getStaticPaths() {
  return lireEpisodes().flatMap((ep) => {
    const n = nomsFichiers(ep);
    return [n.cover, n.guest, n.host, n.audio]
      .filter((f): f is string => Boolean(f))
      .map((fichier) => ({ params: { date: ep.date, fichier }, props: { ep } }));
  });
}

export const GET: APIRoute = ({ params, props }) => {
  const ep = props.ep as Episode;
  const fichier = params.fichier as string;
  const n = nomsFichiers(ep);
  const source = { [n.cover]: ep.fichiers.cover, [n.guest]: ep.fichiers.guest, [n.host]: ep.fichiers.host, [n.audio ?? '']: ep.fichiers.audio }[fichier];
  const mime = TYPES_MIME[fichier.split('.').pop()!];
  if (source) return new Response(readFileSync(source), { headers: { 'Content-Type': mime } });

  const genere =
    fichier === 'cover.svg' ? svgCouverture(ep)
    : fichier === 'guest.svg' ? svgAvatar(ep.invite, ep.invite_type, '#b388ff', true)
    : svgAvatar(HOTE, 'host du podcast', '#00ff9c', false);
  return new Response(genere, { headers: { 'Content-Type': mime } });
};
