# Protocole de la veille IA hebdomadaire (chaque lundi)

Objectif : produire un épisode daté dans `veille/AAAA-MM-JJ/`, le construire, le publier sur la branche de travail.

## 1. Recherche (une recherche étendue par thème)

| Fichier | Thème | À chercher |
|---|---|---|
| `01-science.md` | Veille scientifique | avancées **théoriques** et **pratiques** de la semaine (arXiv, Nature, revues) |
| `02-dev.md` | IA pour développeurs | modèles cloud et **modèles à poids ouverts / locaux** (licences, tailles, quantification) |
| `03-entreprise.md` | Automatisation en entreprise | administration, marketing, ventes, process internes, gouvernance |
| `04-robotique.md` | Robotique, électronique, DIY | humanoïdes, ESP32, Raspberry Pi, IA embarquée |
| `05-seo-geo.md` | SEO et GEO | Google (AI Overviews, AI Mode, core updates), visibilité dans les moteurs de réponse |
| `06-niche.md` | Sujets de niche | un sujet différent chaque semaine (musique, jeu, accessibilité, éducation, santé, AI Act…) |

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
- Facultatif, à déposer dans le dossier du jour : `cover.(jpg|png|webp|svg)`, `guest.(…)`, `episode.mp3`. Sans eux, le build génère une illustration et un portrait.
- Terminer `06-niche.md` ou `script.md` par les sujets « à creuser » de la semaine suivante.

## 4. Build et publication

```bash
pip install markdown        # une fois
python3 scripts/build.py    # génère site/veille/ia/
```

Valider : ouvrir `site/veille/ia/<date>/index.html`, vérifier que chaque item a une source. Puis commiter `veille/<date>/` et `site/`, pousser sur la branche de travail. La mise en ligne sur Heimdall se fait avec `scripts/publier.sh` (voir README).
