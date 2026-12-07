#!/usr/bin/env bash
# Publication manuelle sur Heimdall : build, puis scp -O + sudo cp -a (Heimdall n'a pas rsync,
# même méthode que « python -m scripts.deploy » du dépôt homelab).
# Prérequis : yarn, alias SSH « heimdall », sudo sans mot de passe pour cp et rm sur Heimdall.
set -euo pipefail
cd "$(dirname "$0")/.."
HOTE="${HOTE:-heimdall}"
WEBROOT="${WEBROOT:-/var/www/phracktale/veille/ia}"
STAGING="/tmp/veille-ia-staging"

yarn install --frozen-lockfile
yarn build
ssh "$HOTE" "rm -rf $STAGING && mkdir -p $STAGING"
scp -O -r dist/. "$HOTE:$STAGING/"
ssh "$HOTE" "sudo mkdir -p $WEBROOT && sudo cp -a $STAGING/. $WEBROOT/ && rm -rf $STAGING"
echo "En ligne : https://phracktale.com/veille/ia/"
