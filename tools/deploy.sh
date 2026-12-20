#!/bin/sh
# Publishes only the page and its data to Vercel (not osm.json, docs or tools). Run from the repo root: sh tools/deploy.sh
set -e
site=.site/umeda-underground
data="data/umeda-underground.json data/umeda-zones.json data/umeda-zone-anchors.json data/umeda-buildings.json data/umeda-outlines.json data/umeda-shop-info.json data/umeda-landmarks.json data/dotonbori-streets.json data/umeda-walk.json"
rm -rf "$site/data" "$site/api" && mkdir -p "$site/data"  # api/: a function left from an older deploy must not go live again
cp index.html package.json "$site/" && cp $data "$site/data/"
# The service worker's cache name is a hash of the page, sw.js and the data, so every changed deploy replaces the whole saved set on phones.
version=$(cat index.html sw.js $data | shasum -a 256 | cut -c1-12)
sed "s/VERSION = 'unstamped'/VERSION = '$version'/" sw.js > "$site/sw.js"
grep -q "VERSION = '$version'" "$site/sw.js" || { echo "deploy: could not stamp sw.js" >&2; exit 1; }
vercel deploy --prod --yes --cwd "$site"
