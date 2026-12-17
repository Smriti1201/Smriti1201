
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

petals = ""

for i in range(18):
    x = 25 + i * 49
    y = 20 + (i * 37) % 280

    petals += f'''
    <ellipse cx="{x}" cy="{y}"
        rx="5" ry="2.5"
        fill="#f9a8d4" opacity="0.25"
        transform="rotate(35 {x} {y})">

        <animate attributeName="opacity"
            values="0.1;0.6;0.1"
            dur="{4+i%3}s"
            begin="{i*0.3}s"
            repeatCount="indefinite"/>

        <animateTransform
            attributeName="transform"
            type="translate"
            values="0 0;15 20;0 0"
            dur="{6+i%4}s"
            repeatCount="indefinite"/>
    </ellipse>
    '''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
    width="900" height="350"
    viewBox="0 0 900 350"
    font-family="Arial, sans-serif">

    <defs>
        <linearGradient id="bg" x2="1" y2="1">
            <stop stop-color="#100d16"/>
            <stop offset="1" stop-color="#241329"/>
        </linearGradient>

        <linearGradient id="border">
            <stop stop-color="#ec4899"/>
            <stop offset="1" stop-color="#a855f7"/>
        </linearGradient>

        <radialGradient id="glow">
            <stop stop-color="#ec4899"
                stop-opacity="0.25"/>
            <stop offset="1" stop-color="#ec4899"
                stop-opacity="0"/>
        </radialGradient>

        <clipPath id="cardClip">
            <rect x="2" y="2" width="896"
                height="346" rx="21"/>
        </clipPath>
    </defs>

    <rect x="1" y="1" width="898" height="348"
        rx="22" fill="url(#bg)"
        stroke="url(#border)"/>

    <g clip-path="url(#cardClip)">
        {petals}
    </g>

    <text x="450" y="30"
        text-anchor="middle"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        07 // ESTABLISH CONNECTION
    </text>

    <circle cx="450" cy="105" r="75"
        fill="url(#glow)">
        <animate attributeName="opacity"
            values="0.4;1;0.4"
            dur="3s" repeatCount="indefinite"/>
    </circle>

    <path d="M25 70 H220 L255 105 H410
             M25 140 H220 L255 105
             M490 105 H645 L680 70 H875
             M645 105 L680 140 H875"
        fill="none" stroke="#a855f7"
        stroke-width="1.5"
        stroke-dasharray="7 6">

        <animate attributeName="stroke-dashoffset"
            values="0;-26"
            dur="2s" repeatCount="indefinite"/>
    </path>

    <circle cx="450" cy="105" r="37"
        fill="#211629" stroke="#ec4899"
        stroke-width="2"/>

    <circle cx="450" cy="105" r="29"
        fill="none" stroke="#c084fc"
        stroke-dasharray="6 5">

        <animateTransform
            attributeName="transform"
            type="rotate"
            from="0 450 105"
            to="360 450 105"
            dur="8s" repeatCount="indefinite"/>
    </circle>

    <rect x="433" y="94"
        width="34" height="22"
        rx="3" fill="none"
        stroke="#f9a8d4" stroke-width="2"/>

    <path d="M433 94 L450 107 L467 94"
        stroke="#f9a8d4" stroke-width="2"
        fill="none"/>

    <text x="450" y="185"
        text-anchor="middle"
        font-size="30" font-weight="bold"
        fill="#f9a8d4">
        Let's Build Something Together
    </text>

    <text x="450" y="214"
        text-anchor="middle"
        font-size="14" fill="#d8b4fe">
        Open to engineering opportunities and collaborations.
    </text>

    <text x="450" y="249"
        text-anchor="middle"
        font-size="15" font-style="italic"
        fill="#f9a8d4">
        Powered by curiosity. Driven by engineering.
    </text>

    <path d="M100 273 H800" stroke="#503047"/>

    <text x="450" y="300"
        text-anchor="middle"
        font-family="monospace"
        font-size="12" fill="#c084fc">
        DESIGNED &amp; DEVELOPED BY SMRITI SINGH
    </text>

    <text x="450" y="327"
        text-anchor="middle"
        font-family="monospace"
        font-size="10" fill="#f472b6">
        SAKURA CIRCUIT // END OF TRANSMISSION
    </text>

</svg>'''

ET.fromstring(svg)

output = ASSETS / "footer.svg"
output.write_text(svg, encoding="utf-8")

print("Contact footer generated successfully!")
print("XML validation: PASSED")
