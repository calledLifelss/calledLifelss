"""Render standalone animated project illustrations for GitHub."""
from pathlib import Path
from math import sin, cos, pi
from random import Random
from xml.etree import ElementTree

rng = Random(19)


def render(slug, color, body, width=540, height=345):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="Arial,sans-serif" fill="#fff7ee">
<defs>
<clipPath id="frame"><rect width="100%" height="100%" rx="24"/></clipPath>
<radialGradient id="glow"><stop stop-color="{color}" stop-opacity=".38"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>
<linearGradient id="accent" x2="1" y2="1"><stop stop-color="#ffedb2"/><stop offset=".43" stop-color="{color}"/><stop offset="1" stop-color="#6432a0"/></linearGradient>
</defs>
<g clip-path="url(#frame)"><rect width="100%" height="100%" fill="#160f2b"/>
<ellipse cx="{width-267}" cy="84" rx="335" ry="185" fill="url(#glow)"/>
'''
    for _ in range(52):
        svg += f'<circle cx="{rng.randrange(width-520,width)}" cy="{rng.randrange(178)}" r="{rng.choice([1,1,1.6])}" opacity=".55"/>'
    svg += body + f'''<path d="M{width-63} 52l24 -24m-21 0h21v21" stroke="#fff7ee" stroke-width="3" fill="none"/>
</g></svg>'''
    ElementTree.fromstring(svg)
    Path(f'assets/{slug}.svg').write_text(svg+'\n')


def project(slug, title, color, stack, caption, artwork):
    render(slug, color, artwork + f'''
<text x="29" y="216" fill="{color}" font-family="monospace" font-size="21" letter-spacing="2">{stack}</text>
<text x="27" y="269" font-size="46" font-weight="bold" letter-spacing="-1.6">{title}</text>
<text x="29" y="312" font-size="26" fill="#e5ddf6">{caption}</text>''')


orb = '<g transform="translate(842 145)"><circle r="128" fill="url(#glow)"/>'
for i in range(30):
    # A twisted, slowly rotating wireframe surrounding the voice core.
    points = []
    for j in range(121):
        a = j*pi/60
        radius = 91+16*sin(3*a+i*.108)+9*cos(2*a-i*.079)
        points.append(f'{radius*cos(a):.1f},{radius*sin(a):.1f}')
    orb += f'<polygon points="{" ".join(points)}" stroke="url(#accent)" stroke-width="1.5" opacity=".62" fill="none"/>\n'
orb += '''<animateTransform attributeName="transform" type="rotate" additive="sum" from="0" to="360" dur="24s" repeatCount="indefinite"/></g>'''
for i in range(-6,7):
    amp = 9+32*(1-abs(i)/7)
    orb += f'''<path d="M0 -1V1" transform="translate({842+i*8} 145)" stroke="#fff4c9" stroke-width="5" vector-effect="non-scaling-stroke" stroke-linecap="round">
<animateTransform attributeName="transform" type="scale" additive="sum" values="1 {amp};1 3;1 {amp*.65};1 5;1 {amp}" dur="{1.2+rng.random():.2f}s" repeatCount="indefinite"/></path>'''
render('Jarvis', '#ff819d', orb + '''
<text x="44" y="54" font-family="monospace" font-size="22" letter-spacing="3" fill="#ffac99">DESKTOP AI  /  ELECTRON + WHISPER</text>
<text x="39" y="138" font-size="84" font-weight="bold" letter-spacing="-4">Jarvis</text>
<text x="44" y="190" font-size="32">Dictate offline. Hear replies in</text>
<text x="44" y="230" font-size="32">English and Persian, mid-sentence.</text>
<rect x="625" y="273" width="434" height="65" rx="32" fill="#322044"/>
<circle cx="666" cy="306" r="7" fill="#ffb394"><animate attributeName="opacity" values="1;.4;1" dur="1.5s" repeatCount="indefinite"/></circle>
<text x="856" y="316" font-size="29" text-anchor="middle">Good morning, <tspan fill="#ffbfac" lang="fa">صبح بخیر</tspan></text>
<text x="44" y="315" font-size="26" font-weight="bold" fill="#ffbd99">Explore Jarvis  →</text>''', 1100, 370)

phones = ''
for angle,shade in [(-20,'#8e6eff'),(20,'#fa6f9c'),(0,'#ffaf79')]:
    phones += f'''<g transform="rotate({angle} 270 265)"><rect x="224" y="19" width="92" height="155" rx="15" fill="#211537" stroke="{shade}" stroke-width="3"/>
<rect x="231" y="28" width="78" height="117" rx="10" fill="{shade}" opacity=".32"/>
<path d="M232 117l28 -38 21 26 12 -13 15 17v34h-76Z" fill="{shade}" opacity=".7"/>
<circle cx="289" cy="54" r="10" fill="#ffe1a5"/><path d="M259 64v37l30 -19Z"/>
<path d="M236 158h67" stroke="#56416b" stroke-width="4"/><path d="M236 158h42" stroke="{shade}" stroke-width="4"><animate attributeName="d" values="M236 158h0;M236 158h67" dur="6s" repeatCount="indefinite"/></path></g>'''
project('watch-on-the-go','Watch On The Go','#ff9c86','PYTHON + ANDROID','One file. A whole feed, offline.',phones)

orbit = '<g transform="translate(270 94) rotate(-13)">'
for i, color in enumerate(['#fe95a1','#ffdb99','#83d9ff','#c9afff']):
    orbit += f'''<g transform="scale(1 .34)"><circle r="{66+i*42}" fill="none" stroke="#e2caff" opacity=".5" stroke-width="2"/>
<g><ellipse cx="{66+i*42}" rx="{7+i}" ry="{(7+i)/.34}" fill="{color}"/>
<animateTransform attributeName="transform" type="rotate" from="{i*137}" to="{360+i*137}" dur="{9+i*6}s" repeatCount="indefinite"/></g></g>'''
orbit += '<circle r="48" fill="url(#accent)"/><circle cx="-16" cy="-19" r="6" opacity=".45"/></g>'
project('cosmic-explorer','Cosmic Explorer','#c9a5ff','THREE.JS + WEBGL','Fly through the solar system in 3D.',orbit)

network = ''
for y in [38,94,150]:
    line = f'M95 {y} C185 {y} 182 94 270 94 S360 {y} 445 {y}'
    network += f'''<path d="{line}" fill="none" stroke="#7bcaff" stroke-width="3" opacity=".6"/>
<circle r="5" fill="#fff8c8"><animateMotion path="{line}" dur="3s" begin="-{y/80}s" repeatCount="indefinite"/></circle>'''
    for x in [95,445]:
        network += f'<circle cx="{x}" cy="{y}" r="10" fill="#2e2153" stroke="#a4e8ff" stroke-width="3"/>'
network += '''<path d="M270 20l58 22v47q0 52 -58 86 -58 -34 -58 -86V42Z" fill="url(#accent)"/>
<path d="M245 92l18 18 34 -38" stroke="#20193b" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'''
project('Connective','Connective','#83dafa','FLUTTER + GO','A Linux VPN that runs without root.',network)

wifi = '<g transform="translate(270 96)">'
for i in range(3):
    wifi += f'''<circle r="{63+i*19}" stroke="#ffbd97" stroke-width="2" fill="none"><animate attributeName="opacity" values=".05;.8;.05" dur="3s" begin="-{3-i*.5}s" repeatCount="indefinite"/></circle>'''
wifi += '''<g stroke="url(#accent)" stroke-width="13" fill="none" stroke-linecap="round"><path d="M-63 -18Q0 -76 63 -18M-41 5Q0 -32 41 5M-20 27Q0 9 20 27"/></g><circle cy="47" r="8" fill="#ffe1a5"/></g>'''
project('wifi-child','Wi-Fi Usage','#ffc787','JAVA + ANDROID','Daily limits reset at Tehran midnight.',wifi)
