#!/bin/sh
# Builds dist/ (the showcase page and only the files it loads) and deploys it to Cloudflare.
set -e
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist/project/components dist/pipeline dist/video/photos
cp index.html dist/
cp project/tokens.css dist/project/
cp project/components/bundle.css project/components/bundle.js dist/project/components/
cp pipeline/README.md dist/pipeline/
cp video/photos/*.jpg video/photos/manifest.json dist/video/photos/   # the photos the page shows, with their crops
[ "$1" = "--build-only" ] || npx wrangler deploy
