
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import base64

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

capabilities = [
    ("01", "Embedded Systems", "Firmware, ESP32, STM32"),
    ("02", "VLSI & FPGA", "Verilog, RTL, digital logic"),
    ("03", "Network Engineering", "Protocols, router validation"),
    ("04", "IoT & Robotics", "Sensors, automation, control"),
    ("05", "Linux & Automation", "Bash, Docker, embedded Linux"),
    ("06", "Software Development", "Python, C++, Qt/QML")
]

hobbies = [
    ("singing", "Singing", "Finding my voice beyond code."),
    ("painting", "Painting", "Turning imagination into colour."),
    ("music", "Music", "Life sounds better with music."),
    ("travelling", "Travelling", "Collecting memories, not things.")
]

rows = ""

for i, (num, title, desc) in enumerate(capabilities):
    y = 100 + i * 58

    rows += f'''
    <g>
        <rect x="25" y="{y}" width="400"
              height="50" rx="10"
              fill="#211629" stroke="#503047">
            <animate attributeName="stroke"
                values="#503047;#ec4899;#503047"
                dur="6s" begin="{i * 0.5}s"
                repeatCount="indefinite"/>
        </rect>

        <rect x="35" y="{y+8}" width="34"
              height="34" rx="8" fill="#392039"/>

        <text x="52" y="{y+29}"
              text-anchor="middle"
              font-family="monospace"
              font-size="13" fill="#f472b6">
            {num}
        </text>

        <text x="82" y="{y+20}"
              font-size="15" font-weight="bold"
              fill="#f9a8d4">
            {escape(title)}
        </text>

        <text x="82" y="{y+38}"
              font-size="12" fill="#c8b5cf">
            {escape(desc)}
        </text>
    </g>
    '''

slides = ""
progress = ""

for i, (filename, title, caption) in enumerate(hobbies):

    data = base64.b64encode(
        (ASSETS / "hobbies" / f"{filename}.jpg").read_bytes()
    ).decode("ascii")

    values = ["1" if j == i else "0" for j in range(4)]
    values.append(values[0])
    opacity = ";".join(values)

    slides += f'''
    <g opacity="{1 if i == 0 else 0}">
        <animate attributeName="opacity"
                 values="{opacity}"
                 keyTimes="0;0.25;0.5;0.75;1"
                 calcMode="discrete"
                 dur="16s"
                 repeatCount="indefinite"/>

        <g clip-path="url(#hobbyClip)">
            <image x="475" y="112"
                   width="400" height="225"
                   preserveAspectRatio="xMidYMid slice"
                   xlink:href="data:image/jpeg;base64,{data}"/>
        </g>

        <text x="675" y="366"
              text-anchor="middle"
              font-size="23" font-weight="bold"
              fill="#f9a8d4">
            {escape(title)}
        </text>

        <text x="675" y="388"
              text-anchor="middle"
              font-size="13" fill="#d8b4fe">
            {escape(caption)}
        </text>
    </g>
    '''

    x = 475 + i * 102

    progress += f'''
    <rect x="{x}" y="98" width="94"
          height="4" rx="2" fill="#503047"/>

    <g opacity="{1 if i == 0 else 0}">
        <animate attributeName="opacity"
                 values="{opacity}"
                 keyTimes="0;0.25;0.5;0.75;1"
                 calcMode="discrete"
                 dur="16s"
                 repeatCount="indefinite"/>

        <rect x="{x}" y="98" width="94"
              height="4" rx="2" fill="#f472b6">
            <animate attributeName="width"
                     values="0;94"
                     dur="4s"
                     repeatCount="indefinite"/>
        </rect>
    </g>
    '''

rings = ""

for i, label in enumerate(["Create", "Explore", "Learn"]):
    x = 540 + i * 135
    color = ["#ec4899", "#a855f7", "#f9a8d4"][i]

    rings += f'''
    <circle cx="{x}" cy="425" r="18"
            fill="none" stroke="#38253d"
            stroke-width="4"/>

    <circle cx="{x}" cy="425" r="18"
            fill="none" stroke="{color}"
            stroke-width="4"
            stroke-linecap="round"
            stroke-dasharray="113.1"
            stroke-dashoffset="25"
            transform="rotate(-90 {x} 425)">
        <animate attributeName="stroke-dashoffset"
                 values="113.1;15;15;113.1"
                 dur="{5+i}s"
                 repeatCount="indefinite"/>
    </circle>

    <text x="{x}" y="429"
          text-anchor="middle"
          font-size="12" fill="{color}">*</text>

    <text x="{x}" y="459"
          text-anchor="middle"
          font-size="11" fill="#d8b4fe">
        {label}
    </text>
    '''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    width="900" height="485"
    viewBox="0 0 900 485"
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

        <clipPath id="hobbyClip">
            <rect x="475" y="112"
                  width="400" height="225" rx="12"/>
        </clipPath>
    </defs>

    <!-- Engineering card -->
    <rect x="1" y="1" width="443" height="483"
          rx="20" fill="url(#bg)"
          stroke="url(#border)"/>

    <rect x="2" y="2" width="441" height="481"
          rx="19" fill="url(#dots)"/>

    <text x="25" y="32"
          font-family="monospace"
          font-size="11" fill="#c084fc">
        01 // ENGINEERING
    </text>

    <text x="25" y="65"
          font-size="27" font-weight="bold"
          fill="#f9a8d4">
        What I Build
    </text>

    <path d="M25 80 H425"
          stroke="#503047"/>

    {rows}

    <text x="25" y="468"
          font-family="monospace"
          font-size="10" fill="#c084fc">
        HARDWARE + SOFTWARE + CURIOSITY
    </text>

    <!-- Hobbies card -->
    <rect x="456" y="1" width="443" height="483"
          rx="20" fill="url(#bg)"
          stroke="url(#border)"/>

    <rect x="457" y="2" width="441" height="481"
          rx="19" fill="url(#dots)"/>

    <text x="475" y="32"
          font-family="monospace"
          font-size="11" fill="#c084fc">
        02 // LIFE OUTSIDE CODE
    </text>

    <text x="475" y="65"
          font-size="27" font-weight="bold"
          fill="#f9a8d4">
        Beyond Engineering
    </text>

    <path d="M475 80 H875"
          stroke="#503047"/>

    {progress}
    {slides}
    {rings}

</svg>'''

# Validate before saving
ET.fromstring(svg)

output = ASSETS / "about-life.svg"
output.write_text(svg, encoding="utf-8")

print("Sakura Circuit about-life generated!")
print("XML validation: PASSED")
print(f"File: {output}")
print(f"Size: {output.stat().st_size / 1024:.2f} KB")
