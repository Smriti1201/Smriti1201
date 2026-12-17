
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

metrics = [
    (50, "", "Trucks monitored"),
    (8, "", "Camera system"),
    (1, " ms", "Network latency"),
    (20, "%", "Camera cost reduction")
]

contributions = [
    (
        "Real-time CAN Bus telemetry",
        "Developed Qt/QML dashboards for live vehicle sensor data."
    ),
    (
        "Intelligent vehicle safety",
        "Integrated an 8-camera system with YOLOv3 detection."
    ),
    (
        "Embedded Linux and networking",
        "Customised U-Boot, flashed operating systems and tested Ethernet."
    ),
    (
        "Hardware prototyping",
        "Assisted with KiCad layouts, soldering and prototype validation."
    )
]

skills = [
    "Qt", "QML", "Python", "SocketCAN",
    "YOLOv3", "Linux", "U-Boot", "KiCad"
]

cards = ""

for i, (number, suffix, label) in enumerate(metrics):

    x = 25 + i * 215

    counters = ""

    for n in range(number + 1):

        start = n / (number + 1)
        end = (n + 1) / (number + 1)

        value = f"{n}{suffix}"

        if i == 2:
            value = f"~{n}{suffix}"

        if n == number:
            times = f"0;{start:.6f};1"
            values = "0;1;1"
        elif n == 0:
            times = f"0;{end:.6f};1"
            values = "1;0;0"
        else:
            times = f"0;{start:.6f};{end:.6f};1"
            values = "0;1;0;0"

        counters += f'''
        <text x="{x+15}" y="210"
            font-size="36" font-weight="bold"
            fill="#f472b6"
            opacity="{1 if n == number else 0}">
            {escape(value)}

            <animate attributeName="opacity"
                values="{values}"
                keyTimes="{times}"
                calcMode="discrete"
                dur="2s"
                fill="freeze"/>
        </text>
        '''

    cards += f'''
    <rect x="{x}" y="155"
        width="205" height="100" rx="13"
        fill="#211629" stroke="#63314e">

        <animate attributeName="stroke"
            values="#63314e;#ec4899;#63314e"
            dur="5s" begin="{i*0.5}s"
            repeatCount="indefinite"/>
    </rect>

    {counters}

    <text x="{x+15}" y="237"
        font-size="12" fill="#d8b4fe">
        {escape(label)}
    </text>
    '''

rows = ""

for i, (title, desc) in enumerate(contributions):

    y = 320 + i * 75

    rows += f'''
    <circle cx="40" cy="{y+10}" r="6"
        fill="#ec4899">

        <animate attributeName="opacity"
            values="0.4;1;0.4"
            dur="3s" begin="{i*0.4}s"
            repeatCount="indefinite"/>
    </circle>

    <rect x="60" y="{y-12}"
        width="815" height="62" rx="10"
        fill="#211629" stroke="#503047"/>

    <text x="78" y="{y+10}"
        font-size="16" font-weight="bold"
        fill="#f9a8d4">
        {escape(title)}
    </text>

    <text x="78" y="{y+32}"
        font-size="13" fill="#c8b5cf">
        {escape(desc)}
    </text>
    '''

badges = ""
x = 25

for i, skill in enumerate(skills):

    width = len(skill) * 8 + 28

    badges += f'''
    <rect x="{x}" y="645"
        width="{width}" height="30" rx="8"
        fill="#281a30" stroke="#63314e">

        <animate attributeName="stroke"
            values="#63314e;#f472b6;#63314e"
            dur="4s" begin="{i*0.3}s"
            repeatCount="indefinite"/>
    </rect>

    <text x="{x+width/2}" y="664"
        text-anchor="middle"
        font-size="12" fill="#f9a8d4">
        {escape(skill)}
    </text>
    '''

    x += width + 8

svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
    width="900" height="725"
    viewBox="0 0 900 725"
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

        <pattern id="dots" width="18" height="18"
            patternUnits="userSpaceOnUse">
            <circle cx="2" cy="2" r="0.7"
                fill="#f9a8d4" opacity="0.1"/>
        </pattern>
    </defs>

    <rect x="1" y="1" width="898" height="723"
        rx="22" fill="url(#bg)"
        stroke="url(#border)"/>

    <rect x="2" y="2" width="896" height="721"
        rx="21" fill="url(#dots)"/>

    <text x="25" y="32"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        04 // PROFESSIONAL EXPERIENCE
    </text>

    <text x="25" y="70"
        font-size="30" font-weight="bold"
        fill="#f9a8d4">
        Embedded Systems Intern
    </text>

    <text x="25" y="100"
        font-size="18" fill="#d8b4fe">
        DevNullX Technology Pvt. Ltd.
    </text>

    <text x="25" y="125"
        font-family="monospace"
        font-size="12" fill="#c8b5cf">
        SEP 2025 - MAR 2026 | IIT KANPUR INCUBATED
    </text>

    <path d="M25 140 H875" stroke="#503047"/>

    {cards}

    <text x="25" y="290"
        font-size="18" font-weight="bold"
        fill="#f9a8d4">
        Engineering Contributions
    </text>

    <path d="M40 330 V555"
        stroke="#a855f7"
        stroke-width="2"
        stroke-dasharray="6 5">

        <animate attributeName="stroke-dashoffset"
            values="0;-22"
            dur="2s"
            repeatCount="indefinite"/>
    </path>

    {rows}

    <text x="25" y="625"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        TECHNOLOGIES USED
    </text>

    {badges}

    <path d="M25 690 H875" stroke="#503047"/>

    <text x="25" y="710"
        font-family="monospace"
        font-size="10" fill="#c084fc">
        SAKURA CIRCUIT // INDUSTRY EXPERIENCE
    </text>

</svg>'''

ET.fromstring(svg)

output = ASSETS / "experience.svg"
output.write_text(svg, encoding="utf-8")

print("Experience card generated successfully!")
print("XML validation: PASSED")
print(f"File: {output}")
print(f"Size: {output.stat().st_size / 1024:.2f} KB")
