
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

projects = [
    (
        "Solar Water Filter",
        "EMBEDDED & SUSTAINABILITY",
        ["Solar-powered filtration system",
         "with sensor-based water monitoring."],
        ["ESP32", "TDS", "Solar", "IoT"]
    ),
    (
        "NetValidate",
        "NETWORK ENGINEERING",
        ["Router validation and automated",
         "network protocol testing."],
        ["Python", "DHCP", "Linux"]
    ),
    (
        "6 DOF Robotic Arm",
        "ROBOTICS & CONTROL",
        ["Multi-axis robotic manipulation",
         "and motion control system."],
        ["STM32", "Servo", "Robotics"]
    ),
    (
        "CAN Bus Telemetry",
        "AUTOMOTIVE SYSTEMS",
        ["Real-time vehicle sensor data",
         "visualisation and monitoring."],
        ["CAN", "Qt/QML", "Python"]
    ),
    (
        "Swiggy Data Analysis",
        "DATA ANALYTICS",
        ["Interactive food delivery",
         "analytics and visualisation."],
        ["Pandas", "Plotly", "Streamlit"]
    ),
    (
        "Smart Energy Guardian",
        "IoT & ENERGY",
        ["Smart energy monitoring and",
         "management concept."],
        ["IoT", "Energy", "Sensors"]
    )
]

# Custom animated illustrations
art = []

# 01 - Solar water filtration
art.append('''
    <circle cx="55" cy="28" r="17"
        fill="#fbbf24" opacity="0.8">
        <animate attributeName="opacity"
            values="0.5;1;0.5"
            dur="3s" repeatCount="indefinite"/>
    </circle>

    <g transform="translate(95 18)">
        <rect width="75" height="42" rx="4"
            fill="#30234d" stroke="#c084fc"/>
        <path d="M25 0 V42 M50 0 V42 M0 21 H75"
            stroke="#f9a8d4" opacity="0.7"/>
        <path d="M37 42 V60 M15 60 H60"
            stroke="#c084fc" stroke-width="3"/>
    </g>

    <path d="M170 39 H205 V55 H235"
        stroke="#f472b6" fill="none"
        stroke-dasharray="5 5">
        <animate attributeName="stroke-dashoffset"
            values="0;-20" dur="1s"
            repeatCount="indefinite"/>
    </path>

    <rect x="235" y="15" width="65" height="65"
        rx="9" fill="#211629" stroke="#f472b6"/>

    <rect x="240" y="49" width="55" height="26"
        rx="5" fill="#38bdf8" opacity="0.35"/>

    <path d="M267 24 Q249 45 267 49
             Q285 45 267 24"
        fill="#7dd3fc">
        <animateTransform attributeName="transform"
            type="translate"
            values="0 -5;0 10;0 -5"
            dur="2s" repeatCount="indefinite"/>
    </path>
''')

# 02 - Router and network packets
art.append('''
    <rect x="140" y="24" width="80" height="48"
        rx="8" fill="#352039" stroke="#f472b6"/>

    <path d="M155 24 V8 M205 24 V8"
        stroke="#c084fc" stroke-width="3"/>

    <text x="180" y="53" text-anchor="middle"
        font-size="12" fill="#f9a8d4">ROUTER</text>

    <rect x="20" y="30" width="55" height="35"
        rx="5" fill="#211629" stroke="#c084fc"/>

    <rect x="285" y="30" width="55" height="35"
        rx="5" fill="#211629" stroke="#c084fc"/>

    <path d="M75 47 H140 M220 47 H285"
        stroke="#a855f7" stroke-dasharray="5 5"/>

    <circle cx="75" cy="47" r="5" fill="#f472b6">
        <animate attributeName="cx"
            values="75;140"
            dur="1.5s" repeatCount="indefinite"/>
    </circle>

    <circle cx="220" cy="47" r="5" fill="#4ade80">
        <animate attributeName="cx"
            values="220;285"
            dur="1.5s" repeatCount="indefinite"/>
    </circle>

    <text x="47" y="51" text-anchor="middle"
        font-size="10" fill="#d8b4fe">HOST</text>

    <text x="312" y="51" text-anchor="middle"
        font-size="10" fill="#d8b4fe">TEST</text>
''')

# 03 - Robotic arm
art.append('''
    <rect x="125" y="76" width="110" height="12"
        rx="5" fill="#352039" stroke="#c084fc"/>

    <g transform="translate(180 76)">
        <g>
            <animateTransform attributeName="transform"
                type="rotate"
                values="-15;15;-15"
                dur="4s" repeatCount="indefinite"/>

            <path d="M0 0 L-35 -38 L25 -65"
                stroke="#f472b6" stroke-width="12"
                stroke-linecap="round" fill="none"/>

            <circle cx="0" cy="0" r="10"
                fill="#211629" stroke="#f9a8d4"/>

            <circle cx="-35" cy="-38" r="9"
                fill="#211629" stroke="#f9a8d4"/>

            <circle cx="25" cy="-65" r="8"
                fill="#211629" stroke="#f9a8d4"/>

            <path d="M25 -65 L40 -65
                     L48 -75 M40 -65 L48 -55"
                stroke="#c084fc" stroke-width="4"
                fill="none"/>
        </g>
    </g>
''')

# 04 - CAN telemetry waveform
art.append('''
    <rect x="20" y="8" width="320" height="76"
        rx="8" fill="#15101c" stroke="#503047"/>

    <path d="M30 28 H330 M30 48 H330 M30 68 H330"
        stroke="#503047" stroke-width="0.5"/>

    <path d="M35 60 H65 V25 H95 V60
             H125 V25 H185 V60 H215
             V25 H245 V60 H275 V25 H325"
        stroke="#f472b6" stroke-width="2.5"
        stroke-linejoin="round" fill="none"
        stroke-dasharray="600"
        stroke-dashoffset="0">

        <animate attributeName="stroke-dashoffset"
            values="600;0;0"
            keyTimes="0;0.8;1"
            dur="3s" repeatCount="indefinite"/>
    </path>

    <circle cx="325" cy="18" r="4" fill="#4ade80">
        <animate attributeName="opacity"
            values="1;0.2;1"
            dur="1s" repeatCount="indefinite"/>
    </circle>
''')

# 05 - Animated analytics chart
bars = ""

for i, height in enumerate([25, 45, 35, 65, 50, 70]):
    x = 65 + i * 42

    bars += f'''
    <rect x="{x}" y="0"
        width="27" height="{height}" rx="3"
        fill="{["#ec4899", "#a855f7"][i % 2]}"
        transform="translate(0 82) scale(1 -1)">

        <animate attributeName="height"
            values="{height};{height*0.55};{height}"
            dur="{3+i*0.3}s"
            repeatCount="indefinite"/>
    </rect>
    '''

art.append(f'''
    <path d="M40 8 V82 H330"
        stroke="#63314e" fill="none"/>
    {bars}
''')

# 06 - Smart energy
art.append('''
    <circle cx="180" cy="46" r="38"
        fill="none" stroke="#503047"
        stroke-width="5"/>

    <circle cx="180" cy="46" r="38"
        fill="none" stroke="#ec4899"
        stroke-width="5"
        stroke-dasharray="180 239"
        stroke-linecap="round">

        <animateTransform attributeName="transform"
            type="rotate"
            from="0 180 46" to="360 180 46"
            dur="5s" repeatCount="indefinite"/>
    </circle>

    <path d="M185 15 L158 49 H177
             L172 77 L204 39 H184 Z"
        fill="#f9a8d4">

        <animate attributeName="opacity"
            values="0.5;1;0.5"
            dur="2s" repeatCount="indefinite"/>
    </path>

    <path d="M35 46 H125 M235 46 H325"
        stroke="#a855f7" stroke-dasharray="5 5">
        <animate attributeName="stroke-dashoffset"
            values="0;-20" dur="2s"
            repeatCount="indefinite"/>
    </path>
''')

cards = ""

for i, (title, category, desc, skills) in enumerate(projects):

    x = 25 + (i % 2) * 435
    y = 110 + (i // 2) * 285

    badges = ""
    bx = 18

    for skill in skills:

        width = len(skill) * 7 + 18

        badges += f'''
        <rect x="{bx}" y="238"
            width="{width}" height="25" rx="6"
            fill="#352039" stroke="#63314e"/>

        <text x="{bx+width/2}" y="254"
            text-anchor="middle"
            font-size="11" fill="#f9a8d4">
            {escape(skill)}
        </text>
        '''

        bx += width + 7

    cards += f'''
    <g transform="translate({x} {y})">

        <rect width="415" height="270"
            rx="16" fill="#211629" stroke="#63314e">

            <animate attributeName="stroke"
                values="#63314e;#ec4899;#63314e"
                dur="5s" begin="{i*0.6}s"
                repeatCount="indefinite"/>
        </rect>

        <text x="18" y="25"
            font-family="monospace"
            font-size="10" fill="#c084fc">
            0{i+1} // PROJECT
        </text>

        <circle cx="390" cy="21" r="4"
            fill="#f472b6">
            <animate attributeName="opacity"
                values="0.3;1;0.3"
                dur="3s" repeatCount="indefinite"/>
        </circle>

        <rect x="18" y="38"
            width="379" height="100" rx="10"
            fill="#15101c" stroke="#503047"/>

        <g transform="translate(27 42)">
            {art[i]}
        </g>

        <text x="18" y="158"
            font-family="monospace"
            font-size="10" fill="#c084fc">
            {escape(category)}
        </text>

        <text x="18" y="183"
            font-size="21" font-weight="bold"
            fill="#f9a8d4">
            {escape(title)}
        </text>

        <text x="18" y="207"
            font-size="13" fill="#d8b4fe">
            {escape(desc[0])}
        </text>

        <text x="18" y="224"
            font-size="13" fill="#d8b4fe">
            {escape(desc[1])}
        </text>

        {badges}
    </g>
    '''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
    width="900" height="1010"
    viewBox="0 0 900 1010"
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
                fill="#f9a8d4" opacity="0.09"/>
        </pattern>
    </defs>

    <rect x="1" y="1" width="898" height="1008"
        rx="22" fill="url(#bg)" stroke="url(#border)"/>

    <rect x="2" y="2" width="896" height="1006"
        rx="21" fill="url(#dots)"/>

    <text x="25" y="30"
        font-family="monospace"
        font-size="11" fill="#c084fc">
        06 // ENGINEERING PORTFOLIO
    </text>

    <text x="25" y="65"
        font-size="30" font-weight="bold"
        fill="#f9a8d4">
        Featured Projects
    </text>

    <text x="25" y="87"
        font-size="13" fill="#d8b4fe">
        From ideas to real-world engineering solutions.
    </text>

    {cards}

    <path d="M25 970 H875" stroke="#503047"/>

    <text x="25" y="992"
        font-family="monospace"
        font-size="10" fill="#c084fc">
        SAKURA CIRCUIT // ENGINEERING IN ACTION
    </text>

</svg>'''

ET.fromstring(svg)

output = ASSETS / "projects.svg"
output.write_text(svg, encoding="utf-8")

print("Project showcase generated successfully!")
print("XML validation: PASSED")
print(f"Projects included: {len(projects)}")
print(f"Size: {output.stat().st_size / 1024:.2f} KB")
