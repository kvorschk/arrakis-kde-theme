#!/usr/bin/env python3
"""Generate the Arrakis KDE theme packages from the Omarchy Arrakis palette."""
from __future__ import annotations

import gzip
import json
import re
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
H = ROOT

PALETTE = {
    "background": "#1a120d",
    "dark_background": "#120c09",
    "darker_background": "#0b0706",
    "lighter_background": "#2d2018",
    "foreground": "#ecdcc4",
    "dark_foreground": "#927c6b",
    "light_foreground": "#d8c4a8",
    "bright_foreground": "#fbf1e2",
    "accent": "#ee9b52",
    "selection": "#4a2f20",
    "muted": "#978370",
    "red": "#e06c5a",
    "yellow": "#e8b45e",
    "orange": "#f09a54",
    "green": "#a3b06f",
    "cyan": "#7fb0aa",
    "blue": "#8aa6c9",
    "magenta": "#c58ca0",
    "brown": "#ad7a55",
    "bright_red": "#ff8772",
    "bright_yellow": "#f7cc82",
    "bright_green": "#bfd08b",
    "bright_cyan": "#9bcac4",
    "bright_blue": "#a7c2e4",
    "bright_magenta": "#e0a8bb",
    "icon_main": "#f09b54",
    "icon_main_end": "#f7c56f",
    "icon_mark": "#f5c66f",
}


def rgb(hex_color: str) -> str:
    h = hex_color.lstrip("#")
    return f"{int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)}"


P = {k: rgb(v) for k, v in PALETTE.items()}
P["raise_alt"] = rgb("#3a2a20")
P["sel_alt"] = rgb("#5a3b28")
P["tooltip_alt"] = rgb("#241811")
P["header_inactive"] = rgb("#150f0b")
P["hover"] = rgb(PALETTE["icon_main_end"])

LOOKANDFEEL_ID = "org.kvorschk.arrakis.desktop"
AUTHORS = [
    {"Name": "Ryan Wolfe (kvorschk)"},
    {"Name": "OpenCode (DeepSeek V4.1 Flash 1214)"},
]
WALLPAPERS = [
    ("Arrakis", "Arrakis — Worm Stampede", "1-worm-stampede.jpg", "Arrakis"),
    ("ArrakisWormEncounter", "Arrakis — Worm Encounter", "2-worm-encounter.jpg", "Arrakis Worm Encounter"),
    ("ArrakisDesertWalk", "Arrakis — Desert Walk", "3-desert-walk.jpg", "Arrakis Desert Walk"),
    ("ArrakisLoneWanderer", "Arrakis — Lone Wanderer", "4-lone-wanderer.jpg", "Arrakis Lone Wanderer"),
]


# ---------------------------------------------------------------------------
# Color scheme files
# ---------------------------------------------------------------------------
def color_section(bg, alt, *, fg=None, inactive=None, active=None, link=None,
                  visited=None, negative=None, neutral=None, positive=None,
                  focus=None, hover=None):
    return {
        "BackgroundAlternate": alt,
        "BackgroundNormal": bg,
        "DecorationFocus": focus or P["accent"],
        "DecorationHover": hover or P["hover"],
        "ForegroundActive": active or P["accent"],
        "ForegroundInactive": inactive or P["muted"],
        "ForegroundLink": link or P["orange"],
        "ForegroundNegative": negative or P["red"],
        "ForegroundNeutral": neutral or P["yellow"],
        "ForegroundNormal": fg or P["foreground"],
        "ForegroundPositive": positive or P["green"],
        "ForegroundVisited": visited or P["magenta"],
    }


def write_kv_file(path: Path, sections: list[tuple[str, dict[str, str]]], header: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [header] if header else []
    for name, values in sections:
        lines.append(f"[{name}]")
        for k, v in values.items():
            lines.append(f"{k}={v}")
        lines.append("")
    path.write_text("\n".join(lines).rstrip() + "\n")


def color_effects() -> list[tuple[str, dict[str, str]]]:
    return [
        ("ColorEffects:Disabled", {
            "Color": "56,56,56", "ColorAmount": "0", "ColorEffect": "0",
            "ContrastAmount": "0.65", "ContrastEffect": "1",
            "IntensityAmount": "0.1", "IntensityEffect": "2",
        }),
        ("ColorEffects:Inactive", {
            "ChangeSelectionColor": "true", "Color": "112,111,110",
            "ColorAmount": "0.025", "ColorEffect": "2",
            "ContrastAmount": "0.1", "ContrastEffect": "2",
            "Enable": "false", "IntensityAmount": "0", "IntensityEffect": "0",
        }),
    ]


def full_color_scheme() -> list[tuple[str, dict[str, str]]]:
    sections = color_effects()
    sections += [
        ("Colors:Button", color_section(P["lighter_background"], P["raise_alt"])),
        ("Colors:Complementary", color_section(P["dark_background"], P["background"])),
        ("Colors:Header", color_section(P["dark_background"], P["background"], fg=P["bright_foreground"])),
        ("Colors:Header][Inactive", color_section(
            P["header_inactive"], P["background"], fg=P["light_foreground"],
            inactive=P["dark_foreground"], active=P["accent"],
            link=P["orange"], focus=P["dark_foreground"], hover=P["dark_foreground"],
        )),
        ("Colors:Selection", color_section(
            P["selection"], P["sel_alt"], fg=P["bright_foreground"],
            inactive=P["light_foreground"], active=P["icon_main_end"],
            link=P["orange"], visited=P["bright_magenta"], negative=P["bright_red"],
            neutral=P["bright_yellow"], positive=P["bright_green"],
            focus=P["accent"], hover=P["icon_main_end"],
        )),
        ("Colors:Tooltip", color_section(P["lighter_background"], P["tooltip_alt"], fg=P["bright_foreground"])),
        ("Colors:View", color_section(P["dark_background"], P["background"])),
        ("Colors:Window", color_section(P["background"], P["dark_background"])),
    ]
    return sections


def generate_color_scheme() -> None:
    sections = full_color_scheme() + [
        ("General", {"ColorScheme": "Arrakis", "Name": "Arrakis", "shadeSortColumn": "true"}),
        ("KDE", {"contrast": "4", "frameContrast": "0.2"}),
        ("WM", {
            "activeBackground": P["dark_background"],
            "activeBlend": P["bright_foreground"],
            "activeForeground": P["bright_foreground"],
            "inactiveBackground": P["background"],
            "inactiveBlend": P["muted"],
            "inactiveForeground": P["muted"],
        }),
    ]
    header = (
        "# Arrakis color scheme for KDE Plasma\n"
        "# Based on the Omarchy Arrakis theme by kvorschk\n"
        "# SPDX-License-Identifier: GPL-2.0-only\n"
    )
    write_kv_file(H / "color-schemes/Arrakis.colors", sections, header)


# ---------------------------------------------------------------------------
# Desktop theme
# ---------------------------------------------------------------------------
DEFAULT_THEME = Path("/usr/share/plasma/desktoptheme/default")


def read_default_svg(rel: str) -> str:
    base = rel[:-4] if rel.endswith(".svg") else rel
    p = DEFAULT_THEME / (base + ".svgz")
    if not p.exists():
        p = DEFAULT_THEME / (base + ".svg")
    if not p.exists():
        raise FileNotFoundError(p)
    data = p.read_bytes()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data.decode("utf-8")


def write_svg(theme: Path, rel: str, text: str) -> None:
    svg = theme / rel
    svg.parent.mkdir(parents=True, exist_ok=True)
    svg.write_text(text)
    svgz = svg.with_suffix(".svgz")
    svgz.write_bytes(gzip.compress(text.encode("utf-8"), compresslevel=9, mtime=0))


def set_path_style(text: str, element_id: str, style: str) -> str:
    """Replace the style attribute of the element with the given id and strip class."""
    pat = re.compile(r'(<(?:path|rect)\b[^>]*\bid="' + re.escape(element_id) + r'"[^>]*?)(/?>)', re.S)
    m = pat.search(text)
    if not m:
        return text
    tag = m.group(0)
    if 'style="' in tag:
        tag = re.sub(r'style="[^"]*"', f'style="{style}"', tag, count=1)
    else:
        tag = tag.replace(m.group(2), f' style="{style}"' + m.group(2), 1)
    tag = re.sub(r'\s*class="[^"]*"', '', tag)
    return text[:m.start()] + tag + text[m.end():]


def generate_desktop_theme() -> None:
    theme = H / "plasma/desktoptheme/Arrakis"
    theme.mkdir(parents=True, exist_ok=True)
    write_kv_file(theme / "colors", full_color_scheme() + [
        ("General", {"ColorScheme": "Arrakis", "Name": "Arrakis", "shadeSortColumn": "true"}),
        ("KDE", {"contrast": "4"}),
    ])
    metadata = {
        "KPlugin": {
            "Authors": AUTHORS,
            "Description": "Arrakis — warm spice-and-sandstone theme for KDE Plasma",
            "EnabledByDefault": False,
            "Id": "Arrakis",
            "License": "GPL-2.0-only",
            "Name": "Arrakis",
            "Version": "1.0.0",
        },
        "X-Plasma-API": "5.0",
    }
    (theme / "metadata.json").write_text(json.dumps(metadata, indent=4) + "\n")
    (theme / "plasmarc").write_text(
        "[Wallpaper]\ndefaultWallpaperTheme=Arrakis\ndefaultFileSuffix=.jpg\n"
        "defaultWidth=1920\ndefaultHeight=1080\n\n"
        "[AdaptiveTransparency]\nenabled=true\n"
    )


def generate_panel_background() -> None:
    """Recolour the Breeze panel SVG slices and add a spice-orange rim."""
    theme = H / "plasma/desktoptheme/Arrakis"
    bg, accent = PALETTE["background"], PALETTE["accent"]

    # Base variant (Breeze's normal panel background).
    text = read_default_svg("widgets/panel-background.svg")
    text = text.replace('style="opacity:0.85;fill:currentColor"', f'style="opacity:0.90;fill:{bg}"')
    text = text.replace('style="opacity:0.5;fill:currentColor"', f'style="opacity:0.70;fill:{bg}"')
    for pid, d_style in [
        ("path1337", f"opacity:0.65;fill:{accent};fill-rule:nonzero"),
        ("path1671", f"opacity:0.65;fill:{accent};fill-rule:nonzero"),
        ("path1785", f"opacity:0.65;fill:{accent};fill-rule:nonzero"),
        ("path1902", f"opacity:0.65;fill:{accent};fill-rule:nonzero"),
    ]:
        text = set_path_style(text, pid, d_style)
    write_svg(theme, "widgets/panel-background.svg", text)

    # Solid variant.
    text = read_default_svg("solid/widgets/panel-background.svg")
    text = text.replace("fill:currentColor", f"fill:{bg}")
    text = re.sub(r'class="ColorScheme-Background"', '', text)
    for pid in ("path1337", "path1671", "path1785", "path1902"):
        text = set_path_style(text, pid, f"opacity:0.65;fill:{accent};fill-rule:nonzero")
    write_svg(theme, "solid/widgets/panel-background.svg", text)

    # Translucent variant (slightly more transparent).
    text = read_default_svg("translucent/widgets/panel-background.svg")
    text = text.replace("fill:currentColor", f"fill:{bg}")
    text = re.sub(r'class="ColorScheme-Background"', '', text)
    text = text.replace("opacity:0.85", "opacity:0.78")
    for pid in ("path1337", "path1671", "path1785", "path1902"):
        text = set_path_style(text, pid, f"opacity:0.65;fill:{accent};fill-rule:nonzero")
    write_svg(theme, "translucent/widgets/panel-background.svg", text)

    # Opaque variant has a separate frame layer -> paint it as spice rim.
    text = read_default_svg("opaque/widgets/panel-background.svg")
    text = text.replace("fill:currentColor", f"fill:{bg}")
    text = re.sub(r'class="ColorScheme-Background"', '', text)
    text = text.replace('style="fill:currentColor;fill-rule:evenodd;stroke:none"',
                        f'style="fill:{accent};fill-opacity:0.75;fill-rule:evenodd;stroke:none"')
    text = text.replace('style="fill:currentColor;stroke:none"',
                        f'style="fill:{accent};fill-opacity:0.75;stroke:none"')
    write_svg(theme, "opaque/widgets/panel-background.svg", text)


# ---------------------------------------------------------------------------
# Wallpapers
# ---------------------------------------------------------------------------
def generate_wallpapers() -> None:
    src_dir = H / "wallpapers"
    for wid, name, filename, short in WALLPAPERS:
        pkg = H / "plasma/wallpapers" / wid
        img_dir = pkg / "contents/images"
        img_dir.mkdir(parents=True, exist_ok=True)
        src = src_dir / filename
        dst = img_dir / filename
        if src.exists() and src.resolve() != dst.resolve():
            dst.write_bytes(src.read_bytes())
        metadata = {
            "KPlugin": {
                "Authors": AUTHORS,
                "Description": f"{short} wallpaper from the Omarchy Arrakis theme",
                "Id": wid,
                "License": "GPL-2.0-only",
                "Name": name,
            }
        }
        (pkg / "metadata.json").write_text(json.dumps(metadata, indent=4) + "\n")
        # preview screenshot
        with Image.open(dst) as im:
            im = im.convert("RGB")
            im.thumbnail((960, 540))
            im.save(pkg / "contents/screenshot.png")


# ---------------------------------------------------------------------------
# Splash screen
# ---------------------------------------------------------------------------
SPLASH_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2d2018"/>
      <stop offset="0.48" stop-color="#1a120d"/>
      <stop offset="1" stop-color="#0b0706"/>
    </linearGradient>
    <radialGradient id="haze" cx="0.64" cy="0.38" r="0.55">
      <stop offset="0" stop-color="#ee9b52" stop-opacity="0.30"/>
      <stop offset="0.45" stop-color="#ee9b52" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#1a120d" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sun1" cx="0.40" cy="0.35" r="0.75">
      <stop offset="0" stop-color="#fbe3a8"/>
      <stop offset="0.55" stop-color="#f7c56f"/>
      <stop offset="1" stop-color="#ee9b52"/>
    </radialGradient>
    <linearGradient id="duneFar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#5a3a26"/>
      <stop offset="1" stop-color="#2d2018"/>
    </linearGradient>
    <linearGradient id="duneMid" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3a2519"/>
      <stop offset="1" stop-color="#1a120d"/>
    </linearGradient>
    <linearGradient id="duneNear" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#241710"/>
      <stop offset="1" stop-color="#0b0706"/>
    </linearGradient>
    <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f7c56f"/>
      <stop offset="0.5" stop-color="#ee9b52"/>
      <stop offset="1" stop-color="#978370"/>
    </linearGradient>
  </defs>
  <rect width="1920" height="1080" fill="url(#sky)"/>
  <rect width="1920" height="1080" fill="url(#haze)"/>
  <g fill="#fbf1e2">
    <circle cx="240" cy="180" r="2" opacity="0.55"/>
    <circle cx="420" cy="280" r="1.5" opacity="0.35"/>
    <circle cx="650" cy="150" r="2" opacity="0.45"/>
    <circle cx="820" cy="260" r="1.3" opacity="0.35"/>
    <circle cx="1050" cy="120" r="1.8" opacity="0.45"/>
    <circle cx="1560" cy="180" r="2" opacity="0.5"/>
    <circle cx="1740" cy="320" r="1.4" opacity="0.4"/>
    <circle cx="1480" cy="420" r="1.5" opacity="0.3"/>
    <circle cx="150" cy="420" r="1.4" opacity="0.3"/>
  </g>
  <!-- Twin suns of Arrakis -->
  <circle cx="1290" cy="330" r="118" fill="#ee9b52" opacity="0.12"/>
  <circle cx="1290" cy="330" r="92" fill="url(#sun1)" opacity="0.93"/>
  <circle cx="1462" cy="282" r="58" fill="#f09a54" opacity="0.58"/>
  <!-- Dunes -->
  <path d="M0 760 C 220 690 430 760 680 735 C 930 710 1120 790 1380 745 C 1580 710 1770 755 1920 730 L1920 1080 L0 1080 Z" fill="url(#duneFar)"/>
  <path d="M0 840 C 260 780 470 855 760 825 C 1050 795 1240 870 1520 835 C 1700 812 1830 838 1920 820 L1920 1080 L0 1080 Z" fill="url(#duneMid)"/>
  <path d="M0 930 C 300 870 560 950 880 915 C 1180 882 1450 960 1920 905 L1920 1080 L0 1080 Z" fill="url(#duneNear)"/>
  <path d="M0 760 C 220 690 430 760 680 735 C 930 710 1120 790 1380 745 C 1580 710 1770 755 1920 730" fill="none" stroke="url(#rim)" stroke-width="3" opacity="0.28"/>
  <path d="M0 840 C 260 780 470 855 760 825 C 1050 795 1240 870 1520 835 C 1700 812 1830 838 1920 820" fill="none" stroke="url(#rim)" stroke-width="2" opacity="0.20"/>
  <!-- Sandworm maw crest in the deep foreground -->
  <g transform="translate(960 1030)" fill="none" stroke="#ee9b52" stroke-opacity="0.22" stroke-width="4">
    <circle cx="0" cy="0" r="150"/>
    <circle cx="0" cy="0" r="104" stroke-dasharray="14 18"/>
    <circle cx="0" cy="0" r="58" stroke-dasharray="9 14"/>
  </g>
</svg>
"""

BUSY_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f7c56f"/>
      <stop offset="0.55" stop-color="#ee9b52"/>
      <stop offset="1" stop-color="#ee9b52" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <circle cx="48" cy="48" r="36" fill="none" stroke="#ee9b52" stroke-width="7" opacity="0.16"/>
  <path d="M48 12 A36 36 0 0 1 82.9 61.5" fill="none" stroke="url(#g)" stroke-width="7" stroke-linecap="round"/>
  <circle cx="48" cy="12" r="4" fill="#f7c56f"/>
</svg>
"""

SPLASH_QML = """/*
    Arrakis splash screen for KDE Plasma
    Based on Breeze's Splash.qml (SPDX-FileCopyrightText: 2014 Marco Martin)
    SPDX-License-Identifier: GPL-2.0-or-later
*/

import QtQuick
import org.kde.kirigami as Kirigami

Rectangle {
    id: root
    color: "#0b0706"

    property int stage

    onStageChanged: {
        if (stage == 2) {
            introAnimation.target = content;
            introAnimation.from = 0;
            introAnimation.to = 1;
            introAnimation.running = true;
        } else if (stage == 5) {
            introAnimation.target = busyIndicator;
            introAnimation.from = 1;
            introAnimation.to = 0;
            introAnimation.running = true;
        }
    }

    Image {
        anchors.fill: parent
        source: "images/arrakis-sky.svg"
        fillMode: Image.PreserveAspectCrop
        asynchronous: true
        smooth: true
    }

    Item {
        id: content
        anchors.fill: parent
        opacity: 0

        Column {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -Kirigami.Units.gridUnit * 2
            spacing: Kirigami.Units.largeSpacing

            Text {
                anchors.horizontalCenter: parent.horizontalCenter
                text: "ARRAKIS"
                color: "#f7c56f"
                font.family: "Noto Serif"
                font.pixelSize: Math.round(Kirigami.Units.gridUnit * 4.4)
                font.weight: Font.Medium
                font.letterSpacing: Kirigami.Units.gridUnit * 1.1
                font.styleName: "Raised"
                Accessible.name: text
                Accessible.role: Accessible.StaticText
                textFormat: Text.PlainText
            }

            Rectangle {
                anchors.horizontalCenter: parent.horizontalCenter
                width: Kirigami.Units.gridUnit * 8
                height: 2
                color: "#ee9b52"
                opacity: 0.65
            }

            Text {
                anchors.horizontalCenter: parent.horizontalCenter
                text: "SPICE · SAND · SHADOW"
                color: "#d8c4a8"
                font.family: "Noto Sans"
                font.pixelSize: Math.max(10, Math.round(Kirigami.Units.gridUnit * 0.85))
                font.letterSpacing: Kirigami.Units.gridUnit * 0.42
                Accessible.name: text
                Accessible.role: Accessible.StaticText
                textFormat: Text.PlainText
            }
        }

        Image {
            id: busyIndicator
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.verticalCenter
            anchors.topMargin: Kirigami.Units.gridUnit * 4.5
            source: "images/busywidget.svg"
            sourceSize.height: Kirigami.Units.gridUnit * 3.0
            sourceSize.width: Kirigami.Units.gridUnit * 3.0
            asynchronous: true
            RotationAnimator on rotation {
                from: 0
                to: 360
                duration: 2200
                loops: Animation.Infinite
                running: Kirigami.Units.longDuration > 1
            }
        }

        Text {
            anchors {
                bottom: parent.bottom
                horizontalCenter: parent.horizontalCenter
                bottomMargin: Kirigami.Units.gridUnit
            }
            text: "KDE Plasma"
            color: "#978370"
            font.family: "Noto Sans"
            font.pixelSize: Math.max(9, Math.round(Kirigami.Units.gridUnit * 0.8))
            opacity: 0.8
            Accessible.name: text
            Accessible.role: Accessible.StaticText
            textFormat: Text.PlainText
        }
    }

    OpacityAnimator {
        id: introAnimation
        running: false
        target: content
        from: 0
        to: 1
        duration: Kirigami.Units.veryLongDuration * 2
        easing.type: Easing.InOutQuad
    }
}
"""


def generate_splash(lf: Path) -> None:
    splash = lf / "contents/splash"
    (splash / "images").mkdir(parents=True, exist_ok=True)
    (splash / "Splash.qml").write_text(SPLASH_QML)
    for name, content in [("arrakis-sky.svg", SPLASH_SVG), ("busywidget.svg", BUSY_SVG)]:
        (splash / "images" / name).write_text(content)
        subprocess.run(["rsvg-convert", "-o", str(splash / "images" / name.replace(".svg", ".svgz")),
                        str(splash / "images" / name)], check=False)


def render_svg(svg_text: str, out_png: Path, width: int, height: int) -> None:
    tmp = Path("/tmp/opencode/render.svg")
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(svg_text)
    subprocess.run(["rsvg-convert", "-w", str(width), "-h", str(height), "-o", str(out_png), str(tmp)], check=True)


def render_mock(width: int = 1920, height: int = 1080) -> Image.Image:
    """A stylised Arrakis desktop preview (16:9) built from the wallpaper."""
    base = Image.open(H / "wallpapers/1-worm-stampede.jpg").convert("RGB")
    scale = max(width / base.width, height / base.height)
    base = base.resize((round(base.width * scale), round(base.height * scale)), Image.LANCZOS)
    left = (base.width - width) // 2
    top = (base.height - height) // 2
    canvas = base.crop((left, top, left + width, top + height)).convert("RGBA")
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    from PIL import ImageDraw, ImageFont

    d = ImageDraw.Draw(overlay)
    k = width / 1200.0

    def s(v):
        return round(v * k)

    def box(x1, y1, x2, y2, r=0, **kw):
        coords = [s(x1), s(y1), s(x2), s(y2)]
        if r:
            d.rounded_rectangle(coords, radius=max(1, s(r)), **kw)
        else:
            d.rectangle(coords, **kw)

    def line(x1, y1, x2, y2, **kw):
        d.line([s(x1), s(y1), s(x2), s(y2)], **kw)

    # top panel with spice rim
    box(0, 0, 1200, 30, fill=(26, 18, 13, 238))
    line(0, 30, 1200, 30, fill=(238, 155, 82, 175), width=max(1, s(1)))
    box(18, 7, 86, 23, r=5, fill=(45, 32, 24, 235), outline=(238, 155, 82, 120), width=1)
    for i in range(4):
        box(108 + i * 30, 10, 128 + i * 30, 20, r=3, fill=(236, 220, 196, 70))
    box(566, 8, 634, 22, r=4, fill=(45, 32, 24, 220))
    for i in range(3):
        box(1120 + i * 24, 9, 1136 + i * 24, 21, r=4, fill=(236, 220, 196, 80))

    # mock window
    wx1, wy1, wx2, wy2 = 150, 96, 900, 600
    box(wx1, wy1, wx2, wy2, r=10, fill=(18, 12, 9, 246), outline=(238, 155, 82, 105), width=max(1, s(1)))
    box(wx1, wy1, wx2, wy1 + 36, r=10, fill=(26, 18, 13, 252))
    box(wx1, wy1 + 18, wx2, wy1 + 36, fill=(26, 18, 13, 252))
    line(wx1, wy1 + 36, wx2, wy1 + 36, fill=(74, 47, 32, 255), width=1)
    # window controls
    for i, col in enumerate([(224, 108, 90, 235), (232, 180, 94, 235), (163, 176, 111, 235)]):
        cx = wx2 - 20 - i * 18
        d.ellipse([s(cx - 4), s(wy1 + 14), s(cx + 4), s(wy1 + 22)], fill=col)
    # title text
    try:
        font_path = "/usr/share/fonts/noto/NotoSans-Regular.ttf"
        font = ImageFont.truetype(font_path, max(9, s(11)))
        title = "Arrakis — Home"
    except Exception:
        font = None
        title = ""
    if font is not None:
        d.text((s(wx1 + 18), s(wy1 + 11)), title, font=font, fill=(251, 241, 226, 230))

    # sidebar
    box(wx1, wy1 + 37, wx1 + 160, wy2, fill=(45, 32, 24, 240))
    line(wx1 + 160, wy1 + 37, wx1 + 160, wy2, fill=(74, 47, 32, 200), width=1)
    for i, y in enumerate(range(wy1 + 62, wy1 + 430, 34)):
        if i == 0:
            box(wx1 + 14, y, wx1 + 146, y + 22, r=5, fill=(74, 47, 32, 255))
            box(wx1 + 22, y + 7, wx1 + 138, y + 15, r=3, fill=(238, 155, 82, 205))
        else:
            box(wx1 + 14, y, wx1 + 146, y + 22, r=5, fill=(58, 42, 32, 185))
            box(wx1 + 22, y + 7, wx1 + 100 + (i * 13) % 40, y + 15, r=3, fill=(151, 131, 112, 110))

    # main content rows
    for i, y in enumerate(range(wy1 + 62, wy1 + 476, 40)):
        alpha = 155 if i % 2 == 0 else 105
        box(wx1 + 192, y, wx2 - 34, y + 26, r=6, fill=(236, 220, 196, alpha))
        box(wx1 + 202, y + 9, wx2 - 70 - (i * 23) % 90, y + 17, r=3, fill=(18, 12, 9, 160))
        if i == 2:
            box(wx1 + 192, y, wx2 - 34, y + 26, r=6, fill=(74, 47, 32, 180), outline=(238, 155, 82, 110), width=1)
    # accent action button
    box(wx2 - 112, wy2 - 48, wx2 - 28, wy2 - 18, r=7, fill=(238, 155, 82, 255))
    box(wx2 - 96, wy2 - 37, wx2 - 44, wy2 - 29, r=3, fill=(26, 18, 13, 185))

    # palette swatches on the wallpaper
    for i, col in enumerate(["#1a120d", "#2d2018", "#4a2f20", "#ee9b52", "#e8b45e", "#ecdcc4"]):
        c = tuple(int(col[j:j + 2], 16) for j in (1, 3, 5))
        x = 22 + i * 22
        y = 640
        d.rounded_rectangle([s(x), s(y), s(x + 18), s(y + 18)], radius=s(4), fill=c + (255,), outline=(251, 241, 226, 70))

    return Image.alpha_composite(canvas, overlay).convert("RGB")


def generate_previews(lf: Path) -> None:
    previews = lf / "contents/previews"
    previews.mkdir(parents=True, exist_ok=True)
    # Look-and-feel previews follow the standard KDE sizes (16:9).
    desktop = render_mock(1920, 1080)
    desktop.save(previews / "fullscreenpreview.jpg", quality=92)
    desktop.resize((600, 338), Image.LANCZOS).save(previews / "preview.png")
    # Splash preview, with the QML wordmark composited into the artwork.
    extra = """
  <g text-anchor="middle">
    <text x="960" y="522" font-family="Noto Serif" font-weight="500" font-size="80" letter-spacing="20" fill="#f7c56f">ARRAKIS</text>
    <rect x="840" y="552" width="240" height="2" fill="#ee9b52" opacity="0.65"/>
    <text x="960" y="594" font-family="Noto Sans" font-size="15" letter-spacing="8" fill="#d8c4a8">SPICE · SAND · SHADOW</text>
    <text x="960" y="1048" font-family="Noto Sans" font-size="14" fill="#978370" opacity="0.8">KDE Plasma</text>
  </g>
</svg>"""
    preview_svg = SPLASH_SVG.replace("</svg>", extra)
    render_svg(preview_svg, previews / "splash.png", 300, 169)


# ---------------------------------------------------------------------------
# Look and feel package
# ---------------------------------------------------------------------------
def generate_look_and_feel() -> None:
    lf = H / "plasma/look-and-feel" / LOOKANDFEEL_ID
    contents = lf / "contents"
    contents.mkdir(parents=True, exist_ok=True)
    metadata = {
        "KPackageStructure": "Plasma/LookAndFeel",
        "KPlugin": {
            "Authors": AUTHORS,
            "Description": "Arrakis — warm spice-and-sandstone KDE theme based on the Omarchy Arrakis theme",
            "EnabledByDefault": False,
            "Id": LOOKANDFEEL_ID,
            "License": "GPL-2.0-only",
            "Name": "Arrakis",
            "Version": "1.0.0",
        },
    }
    (lf / "metadata.json").write_text(json.dumps(metadata, indent=4) + "\n")
    defaults = f"""[kdeglobals][General]
ColorScheme=Arrakis
AccentColor={P['accent']}

[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][Icons]
Theme=buuf-nestort

[plasmarc][Theme]
name=Arrakis

[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze

[ksplashrc][KSplash]
Theme={LOOKANDFEEL_ID}

[kcminputrc][Mouse]
cursorTheme=Oxygen_Zion

[Wallpaper]
Image=Arrakis
"""
    (contents / "defaults").write_text(defaults)
    generate_splash(lf)
    generate_previews(lf)


def main() -> None:
    generate_color_scheme()
    generate_desktop_theme()
    generate_panel_background()
    generate_wallpapers()
    generate_look_and_feel()
    print("generated theme files")


if __name__ == "__main__":
    main()
