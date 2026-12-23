#!/bin/sh
# Publishes the committed main site to Cloudflare Pages (project mazlusek-web).
# Needs CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID and wrangler reachable through npx.
set -eu
repo=$(git rev-parse --show-toplevel)
site=$(mktemp -d)
trap 'rm -rf "$site"' EXIT
git -C "$repo" archive HEAD | tar -x -C "$site"
rm -rf "$site/_preview-wip" "$site/.gitignore" "$site/.nojekyll"
npx wrangler pages deploy "$site" --project-name mazlusek-web --branch main
