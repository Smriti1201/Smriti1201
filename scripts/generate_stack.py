
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import base64
import math

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

def icon(name, label, size=30):
    path = ASSETS / "icons" / f"{name}.svg"

    if path.exists():
        try:
            ET.parse(path)
            data = base64.b64encode(
                path.read_bytes()
            ).decode("ascii")

            return f'''
            <image x="{-size/2}" y="{-size/2}"
                width="{size}" height="{size}"
                xlink:href="data:image/svg+xml;base64,{data}"/>
            '''
        except ET.ParseError:
            pass

    return f'''
    <text y="4" text-anchor="middle"
        font-size="11" font-weight="bold"
        fill="#f9a8d4">{escape(label)}</text>
    '''

# Orbital paths
orbits = [
    (195, 75, -25, "#ec4899", 18),
    (155, 95, 35, "#a855f7", 24),
    (105, 145, 0, "#f9a8d4", 30)
]

paths = ""
planets = ""

groups = [
    [("cplusplus", "C++"),
     ("python", "Python"),
     ("linux", "Linux"),
     ("qt", "Qt")],

    [("espressif", "ESP32"),
     ("arduino", "Arduino"),
     ("docker", "Docker"),
     ("git", "Git")],

    [("raspberrypi", "RPi"),
     ("kicad", "KiCad"),
     ("verilog", "RTL"),
     ("stmicroelectronics", "STM32")]
]

for i, (rx, ry, angle, color, duration) in enumerate(orbits):

    paths += f'''
    <ellipse cx="0" cy="0"
        rx="{rx}" ry="{ry}"
        transform="rotate({angle})"
        fill="none" stroke="{color}"
        stroke-width="1"
        stroke-opacity="0.45"
        stroke-dasharray="5 6"/>
    '''

    for j, (name, label) in enumerate(groups[i]):

        positions = []

        for k in range(121):
            t = 2 * math.pi * (
                k / 120 + j / len(groups[i])
            )

            x = rx * math.cos(t)
            y = ry * math.sin(t)

            a = math.radians(angle)

            px = x * math.cos(a) - y * math.sin(a)
            py = x * math.sin(a) + y * math.cos(a)

            positions.append(
                f"{px:.2f},{py:.2f}"
            )

        motion = ";".join(positions)

        planets += f'''
        <g transform="translate({positions[0]})">
            <animateTransform
                attributeName="transform"
                type="translate"
                values="{motion}"
                dur="{duration}s"
                repeatCount="indefinite"/>

            <circle r="24"
                fill="#211629"
                stroke="{color}"
                stroke-width="1.5"/>

            {icon(name, label)}

            <text y="38"
                text-anchor="middle"
                font-size="10"
                fill="#e9d5ff">
                {escape(label)}
            </text>
        </g>
        '''

# Processor pins
pins = ""

for p in range(-24, 25, 12):
    pins += f'''
    <path d="M{p} -48 V-35
             M{p} 35 V48
             M-48 {p} H-35
             M35 {p} H48"
        stroke="#f9a8d4"
        stroke-width="3"
        stroke-linecap="round"/>
    '''

# Grouped skill badges
categories = [
    ("PROGRAMMING",
     ["C", "C++", "Python"]),

    ("EMBEDDED SYSTEMS",
     ["ESP32", "STM32", "Arduino", "Raspberry Pi"]),

    ("VLSI & HARDWARE",
     ["Verilog", "Icarus Verilog", "GTKWave",
      "KiCad", "Proteus"]),

    ("NETWORKING",
     ["CAN Bus", "TCP/IP", "MQTT", "DHCP"]),

    ("SYSTEMS & GUI",
     ["Linux", "Bash", "Docker", "Git",
      "Qt", "QML", "PySide6"]),

    ("DATA & ANALYTICS",
     ["Pandas", "NumPy", "Streamlit", "Plotly"])
]

chips = ""
count = 0

for i, (category, skills) in enumerate(categories):

    y = 100 + i * 94

    chips += f'''
    <text x="495" y="{y}"
        font-family="monospace"
        font-size="11"
        fill="#c084fc">
        {escape(category)}
    </text>
    '''

    x = 495
    cy = y + 12

    for skill in skills:

        width = max(48, len(skill) * 7 + 20)

        if x + width > 875:
            x = 495
            cy += 31

        chips += f'''
        <rect x="{x}" y="{cy}"
            width="{width}" height="25"
            rx="7" fill="#281a30"
            stroke="#503047">

            <animate attributeName="stroke"
                values="#503047;#ec4899;#503047"
                dur="5s"
                begin="{count * 0.15}s"
                repeatCount="indefinite"/>
        </rect>

        <text x="{x+width/2}" y="{cy+16}"
            text-anchor="middle"
            font-size="11"
            fill="#f9a8d4">
            {escape(skill)}
        </text>
        '''

        x += width + 7
        count += 1

svg = f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    width="900" height="700"
    viewBox="0 0 900 700"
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
                stop-opacity="0.3"/>
            <stop offset="1" stop-color="#ec4899"
                stop-opacity="0"/>
        </radialGradient>

        <pattern id="dots" width="18" height="18"
            patternUnits="userSpaceOnUse">
            <circle cx="2" cy="2" r="0.7"
                fill="#f9a8d4" opacity="0.1"/>
        </pattern>
    </defs>

    <rect x="1" y="1" width="898" height="698"
        rx="22" fill="url(#bg)"
        stroke="url(#border)"/>

    <rect x="2" y="2" width="896" height="696"
        rx="21" fill="url(#dots)"/>

    <text x="25" y="32"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        03 // TECH UNIVERSE
    </text>

    <text x="25" y="65"
        font-size="28" font-weight="bold"
        fill="#f9a8d4">
        My Technology Stack
    </text>

    <path d="M25 80 H875" stroke="#503047"/>

    <!-- Orbital system -->
    <g transform="translate(235 330)">

        <circle r="180" fill="url(#glow)">
            <animate attributeName="opacity"
                values="0.5;1;0.5"
                dur="4s"
                repeatCount="indefinite"/>
        </circle>

        {paths}

        <!-- Central microprocessor -->
        <g>
            {pins}

            <rect x="-35" y="-35"
                width="70" height="70" rx="10"
                fill="#352039"
                stroke="#ec4899"
                stroke-width="2"/>

            <rect x="-25" y="-25"
                width="50" height="50" rx="5"
                fill="#100d16"
                stroke="#a855f7"/>

            <text y="-3" text-anchor="middle"
                font-size="11" font-weight="bold"
                fill="#f9a8d4">SAKURA</text>

            <text y="13" text-anchor="middle"
                font-family="monospace"
                font-size="10"
                fill="#c084fc">CORE</text>
        </g>

        {planets}

    </g>

    <text x="235" y="560"
        text-anchor="middle"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        TECHNOLOGY IN MOTION
    </text>

    <text x="235" y="590"
        text-anchor="middle"
        font-size="14" fill="#e9d5ff">
        Hardware meets software.
    </text>

    <path d="M470 100 V640"
        stroke="#503047"/>

    {chips}

    <path d="M25 655 H875"
        stroke="#503047"/>

    <text x="25" y="680"
        font-family="monospace"
        font-size="10" fill="#c084fc">
        SAKURA CIRCUIT // CONTINUOUS LEARNING
    </text>

</svg>'''

ET.fromstring(svg)

output = ASSETS / "stack.svg"
output.write_text(svg, encoding="utf-8")

print("Technology orbit generated successfully!")
print("XML validation: PASSED")
print(f"Technologies listed: {count}")
print(f"Size: {output.stat().st_size / 1024:.2f} KB")
