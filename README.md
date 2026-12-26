# Arrakis for KDE Plasma

A warm spice-and-sandstone KDE Plasma theme adapted from the Omarchy
**Arrakis** theme by kvorschk, while keeping this machine's **Buuf**
(`buuf-nestort`) icon theme and `Oxygen_Zion` cursor theme.

## What's included

| Component | Name / package | Notes |
|---|---|---|
| Color scheme | `Arrakis` | Full Arrakis palette, including header, selection, tooltip, and WM colors |
| Plasma style | `Arrakis` | Breeze-based desktop theme overrides with dark sandstone panel and thin spice-orange rim |
| Global theme | `Arrakis` (`org.kvorschk.arrakis.desktop`) | Selectable in **System Settings → Colors & Themes → Global Theme**; includes previews and custom splash |
| Splash screen | Arrakis twin-suns splash | `org.kvorschk.arrakis.desktop` / `contents/splash/Splash.qml` |
| Wallpapers | `Arrakis` (Worm Stampede), `ArrakisWormEncounter`, `ArrakisDesertWalk`, `ArrakisLoneWanderer` | Four wallpapers from the Omarchy Arrakis theme |
| Window decoration | Breeze decoration + Arrakis titlebar/WM colors | Titlebars dark `#120c09`/`#1a120d`, text `#fbf1e2`, accent `#ee9b52` |
| Icons / cursor | Kept as `buuf-nestort` / `Oxygen_Zion` | Not changed by the theme |

### Palette

- Background `#1a120d`, dark `#120c09`, darker `#0b0706`, lighter `#2d2018`
- Foreground `#ecdcc4`, bright `#fbf1e2`, muted `#978370`
- Accent `#ee9b52`, selection `#4a2f20`, icon main `#f09b54` → `#f7c56f`
- Terminals: red `#e06c5a`, yellow `#e8b45e`, orange `#f09a54`, green `#a3b06f`, cyan `#7fb0aa`, blue `#8aa6c9`, magenta `#c58ca0`, brown `#ad7a55`

The global theme package intentionally has **no `layouts/` file**, so applying
it does not replace the current Plasma panels/widgets layout.

## Install and apply

From this directory, inside the running Plasma session:

```bash
./install.sh   # copy theme files into ~/.local/share
./apply.sh     # select Arrakis global theme, accent, and default wallpaper
```

Then, if needed:

- **System Settings → Colors & Themes → Global Theme** → select **Arrakis**
- **System Settings → Colors & Themes → Splash Screen** → select **Arrakis**
- **Desktop Folder Settings → Wallpaper → Images** → choose any of the four
  **Arrakis — …** thumbnails (or the plain `1-worm-stampede`, etc. thumbnails),
  then click **Apply / OK**
- **System Settings → Colors & Themes → Colors** → choose custom accent `#ee9b52`
  (238, 155, 82) if it is ever reset

### Choosing the wallpapers

The four wallpapers are installed in two forms:

1. **Wallpaper packages** in `~/.local/share/wallpapers/Arrakis*/`, which appear
   as thumbnails in Desktop Folder Settings named **Arrakis — Worm Stampede**,
   **Arrakis — Worm Encounter**, **Arrakis — Desert Walk**, and
   **Arrakis — Lone Wanderer**. The folders inside `~/.local/share/wallpapers/`
   are internal package folders, not the pictures themselves.
2. **Plain JPG files** in `~/Pictures/Arrakis/` (and copies in
   `~/Pictures/walls/`), which can be picked directly with **Add…** in the
   wallpaper chooser. `apply.sh` also registers these direct images so they
   appear as ordinary image thumbnails in the Images grid.

After picking a wallpaper, remember to click **Apply / OK** in the settings
window so Plasma saves it for the current desktop and screen.

## Files

- `generate.py` — regenerates all artifacts from the Arrakis palette and the
  copied wallpapers (run with `python3 generate.py`).
- `install.sh` — installs color scheme, Plasma style, global theme, and
  wallpapers into `~/.local/share`.
- `apply.sh` — applies the theme to the live session and sets the accent and
  default wallpaper.
- `wallpapers/` — source wallpapers copied from `diablo`'s Arrakis theme.

Installed locations:

```
~/.local/share/color-schemes/Arrakis.colors
~/.local/share/plasma/desktoptheme/Arrakis/
~/.local/share/plasma/look-and-feel/org.kvorschk.arrakis.desktop/
~/.local/share/wallpapers/Arrakis*/
```

## Backup / reverting

The pre-theme config files were backed up to:

```
~/Projects/arrakis-kde-theme-backup/
```

That folder contains the original `kdeglobals`, `plasmarc`, `kwinrc`, and
`kcminputrc`. To revert to the previous look, apply the old global theme
(**Breeze Dark**) from System Settings, or restore those files and restart the
Plasma session.

## Credits

- **Arrakis palette and wallpapers** — adapted from
  [kvorschk/omarchy-arrakis-theme](https://github.com/kvorschk/omarchy-arrakis-theme)
  (GPL-2.0-only; third-party assets remain under their own terms).
- **KDE Plasma implementation** — built with [OpenCode](https://opencode.ai)
  (DeepSeek V4.1 Flash 1214) in collaboration with Ryan Wolfe (`kvorschk`):
  generation script, KDE color scheme, Plasma style, global theme package,
  custom splash screen, wallpaper packages, and install/apply scripts.
- **KDE Breeze Plasma style** — panel background geometry is derived from the
  Breeze default Plasma style (LGPL-2.0-or-later).
- **KDE Breeze Splash.qml** — the Arrakis splash is based on Breeze's
  `Splash.qml` by Marco Martin (GPL-2.0-or-later).
- **Wallpapers** — sourced via
  [kvorschk/omarchy-arrakis-theme](https://github.com/kvorschk/omarchy-arrakis-theme):

| # | Title | File | Wallhaven uploader | Source | Original / credit |
|---|---|---|---|---|---|
| 1 | Worm Stampede | `1-worm-stampede.jpg` | [MemphisRains](https://wallhaven.cc/user/MemphisRains) | [wallhaven.cc/w/1pm7ow](https://wallhaven.cc/w/1pm7ow) | *Dune: Part Two* still |
| 2 | Worm Encounter | `2-worm-encounter.jpg` | [sannukas0016](https://wallhaven.cc/user/sannukas0016) | [wallhaven.cc/w/1j3zvw](https://wallhaven.cc/w/1j3zvw) | Original artwork “Sandworm Sci-Fi 2D” by Mark Kent |
| 3 | Desert Walk | `3-desert-walk.jpg` | Uploader account since deleted | [wallhaven.cc/w/rde2gq](https://wallhaven.cc/w/rde2gq) | *Dune: Part Two* still featuring Paul Atreides |
| 4 | Lone Wanderer | `4-lone-wanderer.jpg` | [THEALLSTAR](https://wallhaven.cc/user/THEALLSTAR) | [wallhaven.cc/w/rr1qyq](https://wallhaven.cc/w/rr1qyq) | *Dune: Part Two* desert / silhouette still |

*Dune*, *Arrakis*, and all related names, characters, images, film stills, and
marks are the property of their respective rights holders, including Legendary
Entertainment and Warner Bros. Entertainment. This is an unofficial fan-made
theme and is not affiliated with, sponsored by, or endorsed by the filmmakers,
studios, or rights holders.

## License

Original work in this repository — the theme generation scripts, color scheme,
global theme configuration, splash QML, and documentation — is licensed under
the **GNU General Public License, version 2 only** (`GPL-2.0-only`). See
[LICENSE](LICENSE) for the full text.

Exceptions and third-party notices:

- **Breeze-derived panel backgrounds** (`plasma/desktoptheme/Arrakis/**/panel-background.svg*`)
  remain under the Breeze license, **LGPL-2.0-or-later**; see
  [LICENSES/LGPL-2.0-or-later.txt](LICENSES/LGPL-2.0-or-later.txt).
- **`contents/splash/Splash.qml`** is based on Breeze's `Splash.qml` and
  remains **GPL-2.0-or-later** as stated in its header; see
  [LICENSES/GPL-2.0-or-later.txt](LICENSES/GPL-2.0-or-later.txt).
- **Wallpapers are not relicensed by the GPL.** They remain the property of
  their original creators/rights holders and are redistributed with credit as
  described in [Credits](#credits).

