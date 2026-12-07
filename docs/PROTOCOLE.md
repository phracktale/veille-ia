# Protocole de la veille IA hebdomadaire (chaque lundi)

Treize thèmes, environ 5 items chacun (moins si la semaine est calme : dire alors qu'il n'y a rien de nouveau plutôt que remplir).

Objectif : produire un épisode daté dans `veille/AAAA-MM-JJ/`, le construire, le publier sur la branche de travail.

## 1. Recherche (une recherche étendue par thème)

| Fichier | Thème | À chercher |
|---|---|---|
| `01-science.md` | Veille scientifique | avancées **théoriques** et **pratiques** de la semaine (arXiv, Nature, revues) |
| `02-dev.md` | IA pour développeurs | modèles cloud et **modèles à poids ouverts / locaux** (licences, tailles, quantification) |
| `03-entreprise.md` | Automatisation en entreprise | administration, marketing, ventes, process internes, gouvernance |
| `04-robotique.md` | Robotique, électronique, DIY | humanoïdes, ESP32, Raspberry Pi, IA embarquée |
| `05-seo-geo.md` | SEO et GEO | Google (AI Overviews, AI Mode, core updates), visibilité dans les moteurs de réponse |
| `06-niche.md` | Sujets de niche | un sujet différent chaque semaine (musique, jeux, santé, énergie…) |
| `07-education.md` | IA et éducation | école, enseignement supérieur, formation professionnelle, outils et recherches |
| `08-accessibilite.md` | IA et accessibilité | WCAG, EN 301 549, RGAA, Acte européen sur l'accessibilité, assistants IA accessibles |
| `09-droit.md` | IA et droit | AI Act et calendrier, droit d'auteur, décisions de justice, RGPD |
| `10-cybersecurite.md` | IA et cybersécurité | injections de prompt, failles des agents et frameworks, incidents, CVE |
| `11-jeux.md` | IA, jeux et escape games | PNJ génératifs, jeux conversationnels, outils pour game designers |
| `12-sante.md` | IA et santé (covid long) | diagnostic, sous-diagnostic, sous-types ; chercher aussi HAS, Santé publique France, Inserm. Jamais d'avis médical |
| `13-frugale.md` | IA frugale | consommation énergétique, petits modèles, distillation, mesures réelles |

Période : les 7 derniers jours. Repartir de la liste « À creuser » de l'épisode précédent.

## 2. Règles de rédaction

- **Chaque item** : titre `###`, trois lignes de métadonnées, un résumé de 2 à 4 phrases.
  ```
  ### Titre factuel
  - **Type** : théorique | pratique | mixte
  - **Confiance** : primaire | secondaire | à vérifier
  - **Source** : [Nom](https://url) · [Autre nom](https://url)

  Résumé.
  ```
- **Aucune information sans lien source.** Ne jamais inventer d'URL : n'utiliser que des liens réellement rencontrés.
- **Confiance** : `primaire` = annonce de l'éditeur, article ou page officielle ouverte ; `secondaire` = presse, blog, agrégateur ; `à vérifier` = affirmation spectaculaire, chiffre auto-déclaré ou non recoupé.
- Ne pas présenter une annonce d'entreprise comme un résultat établi. Écrire « affirme », « d'après ».
- Français correct, accents compris. Pas de superlatifs de communication.
- Environ 5 items par thème.

## 3. Épisode

- `episode.md` : `numero` (précédent + 1), `date`, `titre`, `invite`, `invite_type`, `invite_detail`, `resume`.
- **Invité** : un **modèle d'IA** ou une **organisation / produit** au cœur de l'actualité de la semaine. Jamais le portrait ni la voix d'une personne réelle. Le guest est un personnage : ses répliques sont fictives et ne citent que la veille.
- `script.md` : dialogue de 8 à 10 minutes. Lignes `HOST:` et `GUEST:`, indications de scène entre crochets `[Thème 1 — Science]`. Le host est Thierry (tutoiement avec l'invité).
- Facultatif, à déposer dans le dossier du jour : `cover.(jpg|png|webp|svg)`, `guest.(…)`, `episode.mp3`. Sans eux, le build génère une illustration (SVG) et un portrait.
- Terminer `script.md` par les sujets « à creuser » de la semaine suivante.

## 4. Build et publication

```bash
yarn install        # une fois
yarn build          # génère dist/ (Astro)
```

Valider : le build doit passer sans erreur et `dist/<date>/index.html` doit exister ; vérifier que chaque item a une source. Puis commiter `veille/<date>/` seulement (`dist/` n'est pas versionné) et pousser sur la branche de travail. La mise en ligne est décrite dans le README (« Publication »).
