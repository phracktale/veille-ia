# veille-ia

Veille hebdomadaire sur l'IA, publiée chaque lundi sur <https://phracktale.com/veille/ia/> sous forme d'épisode de podcast (host : Thierry Cazalet, invité : un modèle d'IA ou un acteur de l'actualité).

## Structure

```
veille/AAAA-MM-JJ/     un dossier par veille (Markdown)
  episode.md           métadonnées de l'épisode
  01-science.md … 06-niche.md   les six thèmes, chaque item avec sa source
  script.md            dialogue host / invité
  cover.* guest.* episode.mp3   facultatifs
static/                CSS, JS du lecteur, photo du host (host.jpg)
scripts/build.py       Markdown → site statique (site/veille/ia/)
scripts/publier.sh     rsync vers Heimdall
docs/PROTOCOLE.md      le mode d'emploi de la veille (lu par la tâche du lundi)
site/                  sortie générée, commitée
```

## Utilisation

```bash
pip install markdown
python3 scripts/build.py
./scripts/publier.sh        # vers heimdall:/var/www/phracktale/veille/ia/
```

Les chemins sont relatifs : le dossier `site/veille/ia/` se dépose tel quel sous la racine du vhost `phracktale.com`, sans changement nginx.

## Photo du host et voix

- **Portrait** : déposer `static/host.jpg` (ou `.png`, `.webp`) ; sinon un portrait illustré est généré.
- **Voix** : sans `episode.mp3`, la page propose une lecture par les voix de synthèse du navigateur. Pour l'audio final, enregistrer ou synthétiser les voix, puis déposer `veille/<date>/episode.mp3` : le lecteur et le flux RSS le prennent en compte au prochain build.
- Les voix de synthèse sont **génériques** : ni clonage de personnes réelles, ni imitation. Cloner la voix de Thierry avec son accord, sur son propre compte d'un service de synthèse, reste possible plus tard.

## Rubriques suggérées en plus des six

IA et éducation (formation, pédagogie) · IA et accessibilité (OPQUAST, RGAA) · IA et sécurité / cyber · IA, droit et régulation (AI Act, droit d'auteur) · IA et jeux / escape games · IA et santé (lien avec la veille covid long) · IA frugale et énergie.
