# veille-ia

Veille hebdomadaire sur l'IA, publiée chaque lundi sur <https://phracktale.com/veille/ia/> sous forme d'épisode de podcast (host : Thierry Cazalet, invité : un modèle d'IA ou un acteur de l'actualité).

## Structure

```
veille/AAAA-MM-JJ/     un dossier par veille (Markdown)
  episode.md           métadonnées de l'épisode
  01-science.md … 13-frugale.md   les treize thèmes, chaque item avec sa source
  script.md            dialogue host / invité
  cover.* guest.* episode.mp3   facultatifs
src/lib/veille.ts      lecture des Markdown (épisode, thèmes, items, script)
src/pages/             pages Astro : accueil, épisode, images/audio, RSS, sitemap
src/layouts/ src/styles/ src/scripts/   gabarit, CSS (design phracktale.com), lecteur
static/                photo du host (host.jpg)
scripts/publier.sh     publication manuelle sur Heimdall (scp + cp -a)
scripts/heimdall-pull.sh   publication automatique : à installer sur Heimdall
.github/workflows/     construit le site à chaque fusion sur main
docs/PROTOCOLE.md      le mode d'emploi de la veille (lu par la tâche du lundi)
```

## Utilisation

```bash
yarn install
yarn dev            # http://localhost:4321/veille/ia/
yarn build          # génère dist/
```

Le site est configuré avec `base: '/veille/ia'` (voir `astro.config.mjs`) : le contenu de `dist/` se dépose tel quel dans `/var/www/phracktale/veille/ia/` (racine du vhost `phracktale.com`), sans changement nginx. Seuls les Markdown de `veille/` sont versionnés ; `dist/` se régénère.

## Publication sur Heimdall

Heimdall n'a pas `rsync` : on suit la méthode du dépôt homelab (`scp -O` puis `sudo cp -a`).

**Automatique (recommandé)**

```
fusion sur main → GitHub Actions construit → branche « deploy » (dist/ seul) → Heimdall la récupère
```

GitHub ne peut pas joindre Heimdall (derrière la box) : c'est Heimdall qui vient chercher le site, avec `git` seulement. Installation une fois sur Heimdall :

```bash
sudo install -m 755 scripts/heimdall-pull.sh /usr/local/bin/veille-ia-pull
sudo mkdir -p /var/lib/veille-ia
# toutes les 15 minutes, avec l'utilisateur qui peut écrire dans /var/www/phracktale/veille
echo '*/15 * * * * root /usr/local/bin/veille-ia-pull >> /var/log/veille-ia-pull.log 2>&1' | sudo tee /etc/cron.d/veille-ia
sudo /usr/local/bin/veille-ia-pull        # premier passage manuel
```

Le script est silencieux quand rien n'a changé. Le dossier git est dans `/var/lib/veille-ia`, hors de la racine web : `.git` n'est jamais exposé. Le dépôt étant public, aucune clé n'est nécessaire.

**Manuel** : `./scripts/publier.sh`, ou depuis le dépôt homelab `python -m scripts.deploy veille-ia` (entrée `veille-ia` du manifest).

**Chaque lundi** : la session planifiée pousse l'épisode sur sa propre branche. Fusionner cette branche sur `main` (pull request ou fusion directe) suffit à tout enclencher : le site est en ligne dans les 15 minutes.

## Ajouter un thème

Créer `veille/<date>/10-mon-theme.md` (en-tête `titre:`, puis des items `###`). Le sommaire et les pages s'adaptent seuls ; mettre à jour la liste de la page d'accueil dans `src/pages/index.astro` et le tableau de `docs/PROTOCOLE.md`.

## Photo du host et voix

- **Portrait** : déposer `static/host.jpg` (ou `.png`, `.webp`) ; sinon un portrait illustré est généré.
- **Voix** : sans `episode.mp3`, la page propose une lecture par les voix de synthèse du navigateur. Pour l'audio final, enregistrer ou synthétiser les voix, puis déposer `veille/<date>/episode.mp3` : le lecteur et le flux RSS le prennent en compte au prochain build.
- Les voix de synthèse sont **génériques** : ni clonage de personnes réelles, ni imitation. Cloner la voix de Thierry avec son accord, sur son propre compte d'un service de synthèse, reste possible plus tard.

## Rubriques

Treize thèmes (voir `docs/PROTOCOLE.md`). Proposition pour plus tard : IA et emploi/métiers, IA et open data.
