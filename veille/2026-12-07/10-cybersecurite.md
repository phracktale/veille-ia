---
titre: IA et cybersécurité
---

La recherche n'a remonté **aucun incident daté de cette semaine** : cette première édition est un état des lieux des attaques contre les agents IA en 2026. Les dates des sources sont parfois contradictoires. Fil rouge : dès qu'un agent lit un contenu qu'il ne maîtrise pas (page web, ticket, e-mail), ce contenu peut lui donner des ordres.

### Microsoft Semantic Kernel : une injection de prompt qui devient exécution de code sur l'hôte
- **Type** : pratique
- **Confiance** : primaire
- **Source** : [Microsoft Security Blog — When prompts become shells, mai 2026](https://www.microsoft.com/en-us/security/blog/2026/05/07/prompts-become-shells-rce-vulnerabilities-ai-agent-frameworks/)

Microsoft décrit deux failles (CVE-2026-25592 et CVE-2026-26030), corrigées, qui pouvaient transformer un prompt malveillant en exécution de code sur la machine hôte. Leçon : l'outil que vous donnez à un agent est une surface d'attaque.

### Check Point : 11 vulnérabilités dans de grands frameworks d'agents
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [The Register — Prompt injection isn't the bug, AI agent frameworks are, août 2026](https://www.theregister.com/security/2026/08/05/prompt-injection-isnt-the-bug-ai-agent-frameworks-are/5283585)

Selon l'article, le vrai défaut est qu'un contenu contrôlé par l'attaquant atteint la logique de confiance du framework. Le filtrage des prompts ne suffit pas ; il faut limiter ce que l'agent a le droit de faire.

### Agents de code dans les pipelines CI : des clés et jetons extraits via GitHub Actions
- **Type** : pratique
- **Confiance** : à vérifier
- **Source** : [The Next Web — AI agent bug bounties, no CVE](https://thenextweb.com/news/ai-agents-hijacked-prompt-injection-bug-bounties-no-cve) · [Cloud Security Alliance — prompt injection dans une GitHub Action](https://labs.cloudsecurityalliance.org/research/csa-research-note-claude-code-github-action-prompt-injection/)

Un chercheur aurait détourné des agents de trois grands éditeurs par leurs intégrations GitHub Actions ; des primes auraient été versées sans avis public ni CVE. C'est un rapport rapporté, pas recoupé. Pour vos propres pipelines : jetons à droits minimaux, pas de secrets exposés à un agent qui lit des contenus externes.

### Attaques réelles contre les agents qui naviguent sur le web
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [Cloud Security Alliance — Indirect Prompt Injection Goes Operational](https://labs.cloudsecurityalliance.org/research/csa-research-note-indirect-prompt-injection-in-the-wild-2026/) · [TechRepublic](https://www.techrepublic.com/article/news-ai-agents-prompt-injection-data-security/)

Des instructions cachées dans des pages web seraient déjà utilisées en conditions réelles : Google et Forcepoint en font état en avril 2026, Unit 42 en documente douze cas. À retenir pour un site : ne jamais mettre de texte caché destiné aux IA.

### Une chronologie des incidents sur les agents IA, 2024-2026
- **Type** : mixte
- **Confiance** : secondaire
- **Source** : [GitHub — awesome-ai-agent-attacks](https://github.com/webpro255/awesome-ai-agent-attacks)

Liste collaborative où chaque entrée est sourcée et datée. Utile pour alimenter une formation ou un audit.
