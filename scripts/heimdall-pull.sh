#!/usr/bin/env bash
# À installer sur Heimdall (cron). Récupère le site déjà construit par GitHub Actions
# (branche « deploy », qui ne contient que le contenu de dist/) et le met dans la racine web.
# Prérequis sur Heimdall : git seulement (ni node, ni rsync). Dépôt public : pas de clé nécessaire.
#
# Le dossier git est HORS de la racine web : le site n'expose donc jamais .git.
# « checkout -f » ajoute, met à jour et SUPPRIME les fichiers : le site reflète exactement la branche.
set -euo pipefail

DEPOT="${DEPOT:-https://github.com/phracktale/veille-ia.git}"
BRANCHE="${BRANCHE:-deploy}"
WEBROOT="${WEBROOT:-/var/www/phracktale/veille/ia}"
GITDIR="${GITDIR:-/var/lib/veille-ia/deploy.git}"

mkdir -p "$WEBROOT" "$(dirname "$GITDIR")"
if [ ! -d "$GITDIR" ]; then
  git init --bare --quiet "$GITDIR"
fi

avant=$(git --git-dir="$GITDIR" rev-parse -q --verify "refs/heads/$BRANCHE" || true)
git --git-dir="$GITDIR" fetch --quiet --depth 1 "$DEPOT" "+$BRANCHE:refs/heads/$BRANCHE"
apres=$(git --git-dir="$GITDIR" rev-parse "refs/heads/$BRANCHE")

if [ "$avant" = "$apres" ] && [ -f "$WEBROOT/index.html" ]; then
  exit 0   # rien de nouveau
fi
git --git-dir="$GITDIR" --work-tree="$WEBROOT" checkout -q -f "$BRANCHE"
echo "$(date -Is) veille-ia publié : ${apres:0:8}"
