# veille-ia

Veille hebdomadaire sur l'IA, publiée chaque lundi sur <https://phracktale.com/veille/ia/> sous forme d'épisode de podcast (host : Thierry Cazalet, invité : un modèle d'IA ou un acteur de l'actualité).

## Structure

```
veille/AAAA-MM-JJ/     un dossier par veille (Markdown)
  episode.md           métadonnées de l'épisode
  01-science.md … 09-droit.md   les neuf thèmes, chaque item avec sa source
  script.md            dialogue host / invité
  cover.* guest.* episode.mp3   facultatifs
src/lib/veille.ts      lecture des Markdown (épisode, thèmes, items, script)
src/pages/             pages Astro : accueil, épisode, images/audio, RSS, sitemap
src/layouts/ src/styles/ src/scripts/   gabarit, CSS (design phracktale.com), lecteur
static/                photo du host (host.jpg)
scripts/publier.sh     build + rsync vers Heimdall
docs/PROTOCOLE.md      le mode d'emploi de la veille (lu par la tâche du lundi)
```

## Utilisation

```bash
yarn install
yarn dev            # http://localhost:4321/veille/ia/
yarn build          # génère dist/
./scripts/publier.sh   # build + rsync vers heimdall:/var/www/phracktale/veille/ia/
```

Le site est configuré avec `base: '/veille/ia'` (voir `astro.config.mjs`) : le contenu de `dist/` se dépose tel quel dans `/var/www/phracktale/veille/ia/`, sans changement nginx. Seuls les fichiers Markdown de `veille/` sont versionnés ; `dist/` se régénère.

## Ajouter un thème

Créer `veille/<date>/10-mon-theme.md` (en-tête `titre:`, puis des items `###`). Le sommaire et les pages s'adaptent seuls ; mettre à jour la liste de la page d'accueil dans `src/pages/index.astro` et le tableau de `docs/PROTOCOLE.md`.

## Photo du host et voix

- **Portrait** : déposer `static/host.jpg` (ou `.png`, `.webp`) ; sinon un portrait illustré est généré.
- **Voix** : sans `episode.mp3`, la page propose une lecture par les voix de synthèse du navigateur. Pour l'audio final, enregistrer ou synthétiser les voix, puis déposer `veille/<date>/episode.mp3` : le lecteur et le flux RSS le prennent en compte au prochain build.
- Les voix de synthèse sont **génériques** : ni clonage de personnes réelles, ni imitation. Cloner la voix de Thierry avec son accord, sur son propre compte d'un service de synthèse, reste possible plus tard.

## Rubriques encore possibles

IA et sécurité / cyber · IA et jeux / escape games · IA et santé (lien avec la veille covid long) · IA frugale et énergie.
