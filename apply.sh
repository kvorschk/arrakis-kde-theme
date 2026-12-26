#!/usr/bin/env bash
# Apply the Arrakis KDE theme to the current user's Plasma session.
# Preserves the active Plasma panel layout, icon theme and cursor theme.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"

if [[ ! -d "$DATA/plasma/desktoptheme/Arrakis" ]]; then
    "$ROOT/install.sh"
fi

# Global theme defaults: Arrakis colors, Plasma style, Buuf icons,
# Breeze window decoration driven by Arrakis colors, Arrakis splash.
plasma-apply-lookandfeel -a org.kvorschk.arrakis.desktop

# Make sure the live session picks up the scheme and Plasma style.
plasma-apply-colorscheme Arrakis
plasma-apply-desktoptheme Arrakis

# Plasma's accent color is a separate global setting from the color scheme.
kwriteconfig6 --file kdeglobals --group General --key AccentColor "238,155,82"
kwriteconfig6 --file kdeglobals --group General --key LastUsedCustomAccentColor "238,155,82"

# Register the plain JPG copies as user wallpapers so they show up as image
# thumbnails in Desktop Folder Settings (instead of having to browse package
# folders under ~/.local/share/wallpapers).
python3 - "$HOME" <<'PY'
import os
import subprocess
import sys

home = sys.argv[1]
names = [
    "1-worm-stampede.jpg",
    "2-worm-encounter.jpg",
    "3-desert-walk.jpg",
    "4-lone-wanderer.jpg",
]
direct_dir = os.path.join(home, "Pictures", "Arrakis")
ours = [os.path.join(direct_dir, n) for n in names]
package_prefix = os.path.join(home, ".local", "share", "wallpapers", "Arrakis")

result = subprocess.run(
    ["kreadconfig6", "--file", "plasmarc", "--group", "Wallpapers", "--key", "usersWallpapers"],
    capture_output=True, text=True,
)
existing = [p for p in result.stdout.strip().split(",") if p]
merged = []
for path in existing + ours:
    # Drop the old package-internal path added when picking the JPG directly.
    if path.startswith(package_prefix):
        continue
    if path and path not in merged and os.path.exists(path):
        merged.append(path)

subprocess.run(
    ["kwriteconfig6", "--file", "plasmarc", "--group", "Wallpapers",
     "--key", "usersWallpapers", ",".join(merged)],
    check=False,
)
PY

# Default Arrakis wallpaper ("Worm Stampede") for all desktops.
# Use a direct image file path; this works reliably for every screen/containment.
plasma-apply-wallpaperimage "$HOME/Pictures/Arrakis/1-worm-stampede.jpg"

# Nudge KWin so titlebar/decorations follow the updated colors immediately.
qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true

echo "Applied Arrakis global theme."
