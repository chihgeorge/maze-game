#!/bin/sh
# Publishes only the page and its data to Vercel (not osm.json, docs or tools). Run from the repo root: sh tools/deploy.sh
set -e
site=.site/umeda-underground
rm -rf "$site/data" "$site/api" && mkdir -p "$site/data" "$site/api"
cp index.html sw.js package.json "$site/" && cp api/answers.mjs "$site/api/" && cp data/umeda-underground.json data/umeda-zones.json data/umeda-zone-anchors.json data/umeda-buildings.json data/umeda-outlines.json "$site/data/"
vercel deploy --prod --yes --cwd "$site"
