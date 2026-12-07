#!/usr/bin/env bash
# Construit le site Astro et le publie sur Heimdall. Prérequis : yarn, accès SSH à « heimdall ».
set -euo pipefail
cd "$(dirname "$0")/.."
yarn install --frozen-lockfile
yarn build
rsync -av --delete dist/ heimdall:/var/www/phracktale/veille/ia/
echo "En ligne : https://phracktale.com/veille/ia/"
