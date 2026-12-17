
from pathlib import Path
import base64
import random
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

image = base64.b64encode(
    (ASSETS / "character.png").read_bytes()
).decode("ascii")

roles = [
    "Embedded Systems",
    "VLSI / FPGA",
    "Network Engineering",
    "IoT Engineering",
    "Robotics",
    "Linux & Automation",
    "Software Development"
]

duration = len(roles) * 3
role_elements = ""

for i, role in enumerate(roles):
    values = ["1" if j == i else "0"
              for j in range(len(roles))]
    values.append(values[0])

    role_elements += f'''
    <text x="45" y="214"
          font-size="23"
          font-family="monospace"
          fill="#f9a8d4"
          opacity="{1 if i == 0 else 0}">
        &gt; {escape(role)}
        <animate attributeName="opacity"
                 values="{";".join(values)}"
                 calcMode="discrete"
                 dur="{duration}s"
                 repeatCount="indefinite"/>
    </text>
    '''

# Generate decorative circuit traces
random.seed(12)
circuits = ""

for i in range(18):
    x = random.randint(10, 450)
    y = random.randint(15, 350)
    length = random.randint(25, 90)

    circuits += f'''
    <path d="M{x},{y} h{length} l20,20 h25"
          fill="none"
          stroke="#ec4899"
          stroke-width="0.8"
          opacity="0.12"/>

    <circle r="2" fill="#f9a8d4">
        <animateMotion
            path="M{x},{y} h{length} l20,20 h25"
            dur="{random.randint(3, 8)}s"
            repeatCount="indefinite"/>
        <animate attributeName="opacity"
                 values="0;0.8;0"
                 dur="4s"
                 repeatCount="indefinite"/>
    </circle>
    '''

# Floating sakura petals
petals = ""

for i in range(14):
    x = random.randint(20, 880)
    y = random.randint(10, 350)
    speed = random.randint(6, 12)

    petals += f'''
    <g opacity="0.3">
        <path d="M0,0 Q-8,-12 0,-18
                 Q8,-12 0,0Z"
              fill="#f472b6"/>
        <animateTransform
            attributeName="transform"
            type="translate"
            values="{x},{y};{x-35},{y+80};{x},{y}"
            dur="{speed}s"
            repeatCount="indefinite"/>
        <animate attributeName="opacity"
                 values="0.1;0.5;0.1"
                 dur="{speed}s"
                 repeatCount="indefinite"/>
    </g>
    '''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    width="900" height="380"
    viewBox="0 0 900 380">

    <defs>
        <linearGradient id="background"
                        x2="1" y2="1">
            <stop stop-color="#100d16"/>
            <stop offset="1"
                  stop-color="#241329"/>
        </linearGradient>

        <linearGradient id="pinkGradient">
            <stop stop-color="#f9a8d4"/>
            <stop offset="0.5"
                  stop-color="#ec4899"/>
            <stop offset="1"
                  stop-color="#a855f7"/>
            <animateTransform
                attributeName="gradientTransform"
                type="translate"
                values="0 0;0.4 0;0 0"
                dur="5s"
                repeatCount="indefinite"/>
        </linearGradient>

        <pattern id="dots" width="20" height="20"
                 patternUnits="userSpaceOnUse">
            <circle cx="2" cy="2" r="0.8"
                    fill="#f9a8d4" opacity="0.1"/>
        </pattern>

        <clipPath id="portraitClip">
            <rect x="550" y="40"
                  width="310" height="300"
                  rx="18"/>
        </clipPath>

        <clipPath id="cardClip">
            <rect x="1" y="1" width="898"
                  height="378" rx="22"/>
        </clipPath>
    </defs>

    <g clip-path="url(#cardClip)">

        <rect width="900" height="380"
              rx="22" fill="url(#background)"/>

        <rect width="900" height="380"
              fill="url(#dots)"/>

        {circuits}

        <!-- Availability pill -->
        <rect x="45" y="42"
              width="225" height="30" rx="15"
              fill="#30172d"
              stroke="#ec4899"
              stroke-opacity="0.5"/>

        <circle cx="62" cy="57" r="4"
                fill="#4ade80">
            <animate attributeName="opacity"
                     values="1;0.25;1"
                     dur="2s"
                     repeatCount="indefinite"/>
        </circle>

        <text x="76" y="61"
              font-family="monospace"
              font-size="11" fill="#f9a8d4">
            OPEN TO OPPORTUNITIES
        </text>

        <!-- Introduction -->
        <text x="45" y="118"
              font-family="monospace"
              font-size="18" fill="#d8b4fe">
            Hello World! I'm
        </text>

        <text x="42" y="177"
              font-family="Arial, sans-serif"
              font-size="55" font-weight="bold"
              fill="url(#pinkGradient)">
            Smriti Singh
        </text>

        <!-- Cycling roles -->
        {role_elements}

        <rect x="45" y="236"
              width="75" height="2"
              fill="#ec4899"/>

        <text x="45" y="266"
              font-family="Arial, sans-serif"
              font-size="16" fill="#e9d5ff">
            Engineering the intersection of
        </text>

        <text x="45" y="290"
              font-family="Arial, sans-serif"
              font-size="16" fill="#e9d5ff">
            hardware and software.
        </text>

        <text x="45" y="325"
              font-family="monospace"
              font-size="12" fill="#c084fc">
            INDIA  /  SHE-HER  /  E&amp;TC
        </text>

        <!-- Character portrait -->
        <g clip-path="url(#portraitClip)">
            <image x="550" y="40"
                   width="310" height="300"
                   preserveAspectRatio="xMidYMid slice"
                   xlink:href="data:image/png;base64,{image}"/>

            <!-- Animated scanner -->
            <rect x="550" y="40"
                  width="310" height="2"
                  fill="#f9a8d4" opacity="0.7">
                <animate attributeName="y"
                         values="40;338;40"
                         dur="7s"
                         repeatCount="indefinite"/>
            </rect>
        </g>

        <rect x="550" y="40"
              width="310" height="300" rx="18"
              fill="none"
              stroke="url(#pinkGradient)"
              stroke-width="1.5"/>

        <!-- Viewfinder corners -->
        <path d="M560 75 V50 H585
                 M825 50 H850 V75
                 M560 305 V330 H585
                 M825 330 H850 V305"
              fill="none" stroke="#f9a8d4"
              stroke-width="2"/>

        <circle cx="575" cy="65" r="4"
                fill="#fb7185">
            <animate attributeName="opacity"
                     values="1;0.2;1"
                     dur="1.5s"
                     repeatCount="indefinite"/>
        </circle>

        <text x="586" y="69"
              font-size="11" font-family="monospace"
              fill="#ffffff">LIVE</text>

        {petals}

        <!-- Footer -->
        <rect x="45" y="347"
              width="815" height="2" rx="1"
              fill="#42213f"/>

        <rect x="45" y="347"
              width="0" height="2" rx="1"
              fill="url(#pinkGradient)">
            <animate attributeName="width"
                     values="0;815"
                     dur="7s"
                     repeatCount="indefinite"/>
        </rect>

        <text x="45" y="368"
              font-family="monospace"
              font-size="10" fill="#c084fc">
            SAKURA CIRCUIT // SYSTEM INITIALIZED
        </text>

        <text x="860" y="368"
              text-anchor="end"
              font-family="monospace"
              font-size="10" fill="#f9a8d4">
            v1.0
        </text>

    </g>

    <rect x="1" y="1"
          width="898" height="378" rx="22"
          fill="none"
          stroke="url(#pinkGradient)"
          stroke-width="1.5"/>
</svg>'''

output = ASSETS / "hero.svg"
output.write_text(svg, encoding="utf-8")

print("Sakura Circuit hero generated successfully!")
print(f"File: {output}")
print(f"Size: {output.stat().st_size / 1024:.2f} KB")
