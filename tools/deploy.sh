#!/bin/sh
# Publishes only the page and its data to Vercel (not osm.json, docs or tools). Run from the repo root: sh tools/deploy.sh
set -e
site=.site/umeda-underground
rm -rf "$site/data" && mkdir -p "$site/data"
cp index.html sw.js "$site/" && cp data/umeda-underground.json data/umeda-zones.json data/umeda-zone-anchors.json "$site/data/"
vercel deploy --prod --yes --cwd "$site"
