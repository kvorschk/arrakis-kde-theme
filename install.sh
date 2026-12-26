#!/usr/bin/env bash
# Install the Arrakis KDE theme into the current user's Plasma data dirs.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"

mkdir -p "$DATA/color-schemes" "$DATA/plasma/desktoptheme" "$DATA/plasma/look-and-feel" "$DATA/wallpapers"

install -m 644 "$ROOT/color-schemes/Arrakis.colors" "$DATA/color-schemes/Arrakis.colors"

rm -rf "$DATA/plasma/desktoptheme/Arrakis"
cp -a "$ROOT/plasma/desktoptheme/Arrakis" "$DATA/plasma/desktoptheme/Arrakis"

rm -rf "$DATA/plasma/look-and-feel/org.kvorschk.arrakis.desktop"
cp -a "$ROOT/plasma/look-and-feel/org.kvorschk.arrakis.desktop" "$DATA/plasma/look-and-feel/org.kvorschk.arrakis.desktop"

for w in "$ROOT"/plasma/wallpapers/*; do
    name="$(basename "$w")"
    rm -rf "$DATA/wallpapers/$name"
    cp -a "$w" "$DATA/wallpapers/$name"
done

# Also provide the wallpapers as plain JPG files, so they can be picked
# directly in Plasma's "Add…" file dialog without digging into package folders.
mkdir -p "$HOME/Pictures/Arrakis" "$HOME/Pictures/walls"
for img in 1-worm-stampede.jpg 2-worm-encounter.jpg 3-desert-walk.jpg 4-lone-wanderer.jpg; do
    install -m 644 "$ROOT/wallpapers/$img" "$HOME/Pictures/Arrakis/$img"
    install -m 644 "$ROOT/wallpapers/$img" "$HOME/Pictures/walls/$img"
done

# Refresh the Plasma service caches so the new theme names show up.
command -v kbuildsycoca6 >/dev/null && kbuildsycoca6 >/dev/null 2>&1 || true

echo "Installed Arrakis KDE theme to $DATA"
