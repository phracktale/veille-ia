---
titre: IA pour développeurs — modèles cloud et locaux
---

Le fait de la semaine : les modèles « mixture of experts » rendent le local sérieux. Les classements divergent selon les sources, **vérifiez toujours sur Hugging Face ou chez l'éditeur** avant d'adopter une version.

### Qwen4-35B-A3B : 35 milliards de paramètres, 3 milliards actifs, licence Apache 2.0
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [Open Source LLM Comparison Table (Computing for Geeks)](https://computingforgeeks.com/open-source-llm-comparison/)

Daté du 4 décembre par ce guide : contexte de 1 million de jetons, fichier quantifié Q4_K_M d'environ 33 Go. Comme seuls 3 milliards de paramètres travaillent à chaque jeton, la vitesse reste raisonnable sur une machine bien dotée en mémoire. Candidat naturel pour un assistant de code local.

### Amazon publie Ergo, son premier modèle à poids ouverts : 1 100 milliards de paramètres
- **Type** : pratique
- **Confiance** : primaire
- **Source** : [TechCrunch, 1er décembre](https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/)

Pensé pour les tâches longues et les agents, servable avec vLLM ou SGLang sur l'infrastructure de l'entreprise. À cette taille, ce n'est pas un modèle de poste de travail : l'enjeu est la souveraineté des données en entreprise.

### Meta Muse Glimmer (~30 Mds, Apache 2.0) et Tencent Hy4 (licence personnalisée)
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [The 11 Best Open-Source LLMs in December 2026](https://geotoolbox.ai/blog/best-open-source-llms)

Deux autres sorties à comparer. Point de vigilance pour un usage professionnel : **lire la licence**, car « poids ouverts » ne veut pas toujours dire Apache 2.0.

### Annoncés, pas (encore) ouverts : GLM-5.4, MiniMax M4, Step 5
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [Best Open Weight Models (Dec 2026)](https://agentspulse.github.io/tutorials/best-open-weight-models/)

GLM-5.4 n'est disponible que par API ; MiniMax M4 et Step 5 promettent leurs poids plus tard.

### À lire : « À quelle distance sont les modèles ouverts ? »
- **Type** : mixte
- **Confiance** : secondaire
- **Source** : [Sebastian Raschka — How Far Behind Are Open-Weight Models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html)

Un billet de référence pour situer l'écart entre modèles ouverts et modèles fermés, utile pour décider quoi héberger soi-même.
