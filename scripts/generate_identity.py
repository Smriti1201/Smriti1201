
from pathlib import Path
from xml.sax.saxutils import escape
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
import base64
import json
import os

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

USERNAME = "Smriti1201"
NAME = "Smriti Singh"

# Fetch actual public GitHub statistics
headers = {
    "User-Agent": "Sakura-Circuit",
    "Accept": "application/vnd.github+json"
}

token = os.environ.get("GITHUB_TOKEN")

if token:
    headers["Authorization"] = f"Bearer {token}"

try:
    request = Request(
        f"https://api.github.com/users/{USERNAME}",
        headers=headers
    )

    with urlopen(request, timeout=15) as response:
        stats = json.load(response)

    print("GitHub API: SUCCESS")

except Exception as error:
    stats = {}
    print(f"GitHub API unavailable: {error}")

# Embed personalised artwork
portrait = base64.b64encode(
    (ASSETS / "character.png").read_bytes()
).decode("ascii")

metrics = [
    ("Public Repositories", "public_repos"),
    ("Followers", "followers"),
    ("Following", "following"),
    ("Public Gists", "public_gists")
]

cards = ""

for i, (label, key) in enumerate(metrics):

    x = 475 + (i % 2) * 205
    y = 155 + (i // 2) * 125

    value = escape(str(stats.get(key, "--")))

    cards += f'''
    <rect x="{x}" y="{y}"
        width="195" height="112" rx="12"
        fill="#211629" stroke="#63314e">

        <animate attributeName="stroke"
            values="#63314e;#ec4899;#63314e"
            dur="5s" begin="{i*0.5}s"
            repeatCount="indefinite"/>
    </rect>

    <text x="{x+15}" y="{y+22}"
        font-family="monospace"
        font-size="10" fill="#c084fc">
        METRIC_0{i+1}
    </text>

    <text x="{x+15}" y="{y+65}"
        font-size="34" font-weight="bold"
        fill="#f472b6">{value}</text>

    <text x="{x+15}" y="{y+92}"
        font-size="12" fill="#d8b4fe">
        {escape(label)}
    </text>
    '''

# Decorative barcode
barcode = ""

for i in range(55):

    width = [1, 3, 2, 1, 2][i % 5]

    barcode += f'''
    <rect x="{117+i*4}" y="550"
        width="{width}" height="27"
        fill="#f9a8d4"/>
    '''

svg = f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    width="900" height="680"
    viewBox="0 0 900 680"
    font-family="Arial, sans-serif">

    <defs>
        <linearGradient id="bg" x2="1" y2="1">
            <stop stop-color="#100d16"/>
            <stop offset="1" stop-color="#241329"/>
        </linearGradient>

        <linearGradient id="holo">
            <stop stop-color="#ec4899"/>
            <stop offset="0.3" stop-color="#a855f7"/>
            <stop offset="0.6" stop-color="#f9a8d4"/>
            <stop offset="1" stop-color="#ec4899"/>
        </linearGradient>

        <linearGradient id="shine">
            <stop stop-color="#ffffff" stop-opacity="0"/>
            <stop offset="0.5"
                stop-color="#ffffff" stop-opacity="0.2"/>
            <stop offset="1"
                stop-color="#ffffff" stop-opacity="0"/>
        </linearGradient>

        <clipPath id="portraitClip">
            <rect x="117" y="247"
                width="220" height="170" rx="12"/>
        </clipPath>

        <clipPath id="badgeClip">
            <rect x="92" y="200"
                width="270" height="410" rx="18"/>
        </clipPath>

        <pattern id="dots" width="18" height="18"
            patternUnits="userSpaceOnUse">
            <circle cx="2" cy="2" r="0.7"
                fill="#f9a8d4" opacity="0.09"/>
        </pattern>
    </defs>

    <rect x="1" y="1" width="898" height="678"
        rx="22" fill="url(#bg)" stroke="url(#holo)"/>

    <rect x="2" y="2" width="896" height="676"
        rx="21" fill="url(#dots)"/>

    <text x="25" y="32"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        05 // DEVELOPER IDENTITY
    </text>

    <text x="25" y="65"
        font-size="28" font-weight="bold"
        fill="#f9a8d4">Behind the Circuit</text>

    <path d="M25 80 H875" stroke="#503047"/>

    <!-- Swinging identity badge -->
    <g>
        <animateTransform
            attributeName="transform"
            type="rotate"
            values="-4 227 95;4 227 95;-4 227 95"
            dur="5s"
            repeatCount="indefinite"/>

        <!-- Lanyard -->
        <path d="M165 95 L227 180 L289 95"
            fill="none" stroke="#ec4899"
            stroke-width="17"
            stroke-linejoin="round"/>

        <path d="M165 95 L227 180 L289 95"
            fill="none" stroke="#f9a8d4"
            stroke-width="1.5"
            stroke-dasharray="5 5"/>

        <rect x="218" y="175"
            width="18" height="30"
            rx="5" fill="#c084fc"/>

        <!-- Badge body -->
        <rect x="92" y="200"
            width="270" height="410"
            rx="18" fill="#211629"
            stroke="url(#holo)" stroke-width="2"/>

        <text x="227" y="229"
            text-anchor="middle"
            font-family="monospace"
            font-size="12" font-weight="bold"
            fill="#f9a8d4">SAKURA CIRCUIT</text>

        <g clip-path="url(#portraitClip)">
            <image x="117" y="247"
                width="220" height="170"
                preserveAspectRatio="xMidYMid slice"
                xlink:href="data:image/png;base64,{portrait}"/>
        </g>

        <text x="227" y="447"
            text-anchor="middle"
            font-size="23" font-weight="bold"
            fill="#f9a8d4">{escape(NAME)}</text>

        <text x="227" y="470"
            text-anchor="middle"
            font-size="11" fill="#d8b4fe">
            Electronics &amp; Telecommunication
        </text>

        <text x="227" y="486"
            text-anchor="middle"
            font-size="11" fill="#d8b4fe">
            Engineering
        </text>

        <path d="M117 498 H337" stroke="#503047"/>

        <text x="227" y="516"
            text-anchor="middle"
            font-size="10" fill="#c8b5cf">
            International Institute of
        </text>

        <text x="227" y="531"
            text-anchor="middle"
            font-size="10" fill="#c8b5cf">
            Information Technology, Pune
        </text>

        {barcode}

        <text x="227" y="595"
            text-anchor="middle"
            font-family="monospace"
            font-size="10" fill="#c084fc">
            DEV-SAKURA-1201
        </text>

        <!-- Holographic reflection -->
        <g clip-path="url(#badgeClip)">
            <rect x="-150" y="170"
                width="100" height="500"
                fill="url(#shine)"
                transform="rotate(15 227 400)">

                <animate attributeName="x"
                    values="-150;500;500"
                    keyTimes="0;0.65;1"
                    dur="6s"
                    repeatCount="indefinite"/>
            </rect>
        </g>

    </g>

    <!-- Dashboard -->
    <text x="475" y="115"
        font-size="22" font-weight="bold"
        fill="#f9a8d4">Developer Dashboard</text>

    <text x="475" y="137"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        @{USERNAME}
    </text>

    {cards}

    <!-- Status terminal -->
    <rect x="475" y="410"
        width="400" height="190" rx="13"
        fill="#15101c" stroke="#503047"/>

    <circle cx="493" cy="428" r="4" fill="#fb7185"/>
    <circle cx="507" cy="428" r="4" fill="#facc15"/>
    <circle cx="521" cy="428" r="4" fill="#4ade80"/>

    <text x="675" y="432"
        text-anchor="middle"
        font-family="monospace"
        font-size="10" fill="#c084fc">
        sakura@circuit:~
    </text>

    <path d="M475 443 H875" stroke="#503047"/>

    <g font-family="monospace" font-size="12">

        <text x="490" y="465" fill="#f472b6">
            $ whoami
        </text>

        <text x="490" y="486" fill="#d8b4fe">
            Electronics Engineer in the Making
        </text>

        <text x="490" y="512" fill="#f472b6">
            $ cat interests.txt
        </text>

        <text x="490" y="533" fill="#d8b4fe">
            Embedded | VLSI | Networks | Robotics
        </text>

        <text x="490" y="560" fill="#f472b6">
            $ echo "Always learning."
        </text>

        <text x="490" y="582" fill="#f9a8d4">
            &gt; Always learning.
        </text>

        <rect x="630" y="571"
            width="7" height="13" fill="#ec4899">

            <animate attributeName="opacity"
                values="1;0;1"
                dur="1s"
                calcMode="discrete"
                repeatCount="indefinite"/>
        </rect>
    </g>

    <path d="M25 645 H875" stroke="#503047"/>

    <text x="25" y="665"
        font-family="monospace"
        font-size="10" fill="#c084fc">
        SAKURA CIRCUIT // BUILD. LEARN. CREATE.
    </text>

</svg>'''

ET.fromstring(svg)

output = ASSETS / "identity.svg"
output.write_text(svg, encoding="utf-8")

print("Identity dashboard generated!")
print("XML validation: PASSED")
print(f"File size: {output.stat().st_size / 1024:.2f} KB")
