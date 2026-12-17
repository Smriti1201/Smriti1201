import base64

from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

PALETTE = {
    "#c8b5cf": "#69465f",
    "#392039": "#fbcfe8",
    # Backgrounds
    "#100d16": "#fff7fb",
    "#211629": "#fce7f3",
    "#241329": "#fdf2f8",
    "#15101c": "#ffffff",
    "#18101f": "#fff1f7",
    "#352039": "#fbcfe8",
    "#30234d": "#ede9fe",
    "#281a30": "#fce7f3",
    "#0d1117": "#ffffff",

    # Borders
    "#63314e": "#f9a8d4",
    "#503047": "#f9a8d4",

    # Accent colours
    "#ec4899": "#db2777",
    "#f472b6": "#be185d",
    "#a855f7": "#9333ea",
    "#c084fc": "#7e22ce",

    # Text colours
    "#f9a8d4": "#9d174d",
    "#d8b4fe": "#6b21a8",
    "#e9d5ff": "#69465f",
    "#ffffff": "#4a1942",
    "#fff": "#4a1942",

    # Status colours
    "#4ade80": "#15803d",
    "#38bdf8": "#0284c7",
    "#7dd3fc": "#0369a1",
    "#fbbf24": "#b45309",
}

FILES = [
    "hero.svg",
    "about-life.svg",
    "stack.svg",
    "experience.svg",
    "identity.svg",
    "projects.svg",
    "footer.svg",
]

pattern = re.compile(
    r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b"
)

def replace_colour(match):
    colour = match.group(0).lower()
    return PALETTE.get(colour, match.group(0))

def convert_theme(filename):

    source = ASSETS / filename

    if not source.exists():
        raise FileNotFoundError(source)

    svg = source.read_text(encoding="utf-8")

    # Protect embedded image and font data.
    parts = re.split(
        r'(data:[^"\']+)',
        svg
    )

    converted = []

    for part in parts:
        if part.startswith("data:"):
            converted.append(part)
        else:
            converted.append(
                pattern.sub(replace_colour, part)
            )

    light_svg = "".join(converted)

    # Light-mode availability badge.
    if filename == "hero.svg":
        light_svg = light_svg.replace(
            'fill="#30172d"',
            'fill="#dcfce7"',
            1
        )

        light_svg = re.sub(
            r'fill="#9d174d"(\s*>\s*OPEN TO OPPORTUNITIES)',
            r'fill="#166534"\1',
            light_svg
        )


    # Embed pastel character in hero and identity cards.
    if filename in ("hero.svg", "identity.svg"):
        pastel = ASSETS / "character-light.png"

        if not pastel.exists():
            raise FileNotFoundError(pastel)

        image_data = base64.b64encode(
            pastel.read_bytes()
        ).decode("ascii")

        light_svg, count = re.subn(
            r'data:image/png;base64,[A-Za-z0-9+/=]+',
            lambda m: "data:image/png;base64," + image_data,
            light_svg,
            count=1
        )

        if count != 1:
            raise ValueError(
                f"Character image not found in {filename}"
            )

        print(f"Pastel artwork embedded in {filename}")

    # Validate XML before saving.
    ET.fromstring(light_svg)

    output = ASSETS / (
        source.stem + "-light.svg"
    )

    output.write_text(
        light_svg,
        encoding="utf-8"
    )

    print(
        f"PASS: {output.name} "
        f"({output.stat().st_size / 1024:.2f} KB)"
    )

print("\nSAKURA CIRCUIT // LIGHT THEME")
print("-" * 45)

for filename in FILES:
    convert_theme(filename)

print("-" * 45)
print("All seven light variants generated.")
print("Original dark SVGs preserved.")
