#!/usr/bin/env bash
# Publie le site généré sur Heimdall. Prérequis : accès SSH à « heimdall ».
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build.py
rsync -av --delete site/veille/ia/ heimdall:/var/www/phracktale/veille/ia/
echo "En ligne : https://phracktale.com/veille/ia/"
