from pathlib import Path
from random import Random
from urllib.request import urlopen
import re
import xml.etree.ElementTree as ET

assets = Path(__file__).parent / 'assets'
assets.mkdir(exist_ok=True)
rng = Random(42)


def save(name, w, h, body):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif" fill="#faf7ff">
<clipPath id="edges"><rect width="100%" height="100%" rx="20"/></clipPath>
<g clip-path="url(#edges)"><rect width="100%" height="100%" fill="#111329"/>{body}</g></svg>'''
    ET.fromstring(svg)
    (assets / f'{name}.svg').write_text(svg + '\n')


sky = '''<defs>
<radialGradient id="sky" cx="76%" cy="108%" r="100%">
<stop stop-color="#ffc486"/><stop offset=".26" stop-color="#f97f92"/><stop offset=".54" stop-color="#764fab"/><stop offset="1" stop-color="#131536"/></radialGradient>
<linearGradient id="planet" x2=".4" y2="1"><stop stop-color="#ffdda4"/><stop offset=".55" stop-color="#ff9b92"/><stop offset="1" stop-color="#b95b9a"/></linearGradient>
</defs><rect width="100%" height="100%" fill="url(#sky)"/>'''
for i in range(190):
    x, y = rng.randrange(1080), rng.randrange(240)
    sky += f'<circle cx="{x}" cy="{y}" r="{rng.choice([.6,1,1.4])}" opacity=".6"/>'
    if i % 17 == 0 and x > 470:
        sky += f'<path transform="translate({x} {y})" d="M0 -8L1 -1 6 0 1 1 0 8 -1 1 -6 0 -1 -1Z"><animate attributeName="opacity" values="1;.2;1" dur="{3+i%5}s" repeatCount="indefinite"/></path>'
sky += '''<g transform="translate(823 134) rotate(-19)">
<ellipse rx="169" ry="27" fill="none" stroke="#ffd4b8" stroke-width="6"/>
<circle r="96" fill="url(#planet)"/><path d="M-169 0A169 27 0 0 0 169 0" fill="none" stroke="#ffe2bf" stroke-width="6"/>
<path d="M-185 0A185 34 0 0 0 185 0" fill="none" stroke="#ffdfca"/>
<circle cx="-150" cy="-47" r="10" fill="#fff0cc"/></g>
<text x="67" y="91" font-size="20" letter-spacing="4" fill="#ffc7ac">@calledLifelss</text>
<text x="60" y="184" font-size="99" font-weight="bold" letter-spacing="-5">Mahdiyar</text>
<path fill="#674379" d="M0 230L129 204 314 253 440 221 497 228 608 173 683 217 718 206 827 247 992 165 1080 184V340H0Z"/>
<path fill="#342856" d="M0 205L180 257 278 235 480 287 663 229 746 256 945 188 1080 230V340H0Z"/>
<path fill="#17162f" d="M0 230L205 292 383 266 576 315 745 281 877 272 1080 198V340H0Z"/>'''
for i in range(190):
    x = rng.randrange(1080)
    y = 332 - ((x-520)/58)**2
    scale = rng.uniform(.25, 1.1)
    sky += f'<path fill="#0c0e21" transform="translate({x} {y:.1f}) scale({scale:.2f})" d="M0 -65L-9 -35H-5L-15 -16H-9L-19 3H19L9 -16H15L5 -35H9Z"/>'
sky += '<path fill="#0c0e21" d="M0 251Q520 410 1080 240V340H0Z"/>'
save('sky', 1080, 340, sky)

colors = ['#78e2dd', '#ffdb8c', '#ff9d99', '#92c5ff', '#80e2ff', '#c4a5ff']
tools = ''
for i, label in enumerate(['Python', 'JavaScript', 'Java', 'Flutter', 'Go', 'Three.js']):
    x = 34 + i * 174
    tools += f'<path fill="{colors[i]}" d="M{x} 41l8 -8 8 8 -8 8Z"/><text x="{x+26}" y="49" font-size="24">{label}</text>'
save('tools', 1080, 82, tools)

cards = [
    ('Jarvis', 'Jarvis', 'Talk to AI in Persian and English.', 'Electron  /  JavaScript', colors[0], 'M5 19v10M14 10v28M24 4v40M34 13v22M43 20v8'),
    ('Connective', 'Connective', 'A desktop VPN client for Linux.', 'Flutter  /  Go', colors[3], 'M18 29l12 -12M14 23l-5 5a9 9 0 0 0 13 13l6 -6M34 25l5 -5a9 9 0 0 0 -13 -13l-6 6'),
    ('cosmic-explorer', 'Cosmic Explorer', 'Explore the solar system in 3D.', 'Three.js  /  JavaScript', colors[1], 'M8 24a16 16 0 1 0 32 0a16 16 0 1 0 -32 0M8 25Q-12 46 25 28T40 20'),
    ('wifi-child', 'Wi-Fi Usage', 'Set daily data limits on Android.', 'Java  /  Android', colors[2], 'M3 16Q24 -2 45 16M10 24Q24 11 38 24M17 32Q24 25 31 32M24 40v1'),
]
for slug, title, desc, stack, color, icon in cards:
    save(slug, 520, 185, f'''<circle cx="50" cy="49" r="33" fill="{color}" opacity=".1"/>
<path transform="translate(26 25)" d="{icon}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round"/>
<text x="99" y="60" font-size="33" font-weight="bold">{title}</text>
<path d="M462 58l22 -22m-19 0h19v19" stroke="{color}" fill="none" stroke-width="3"/>
<text x="28" y="110" font-size="26" fill="#e5e2f9">{desc}</text>
<text x="28" y="155" font-size="21" fill="{color}">{stack}</text>''')

html = urlopen('https://github.com/users/calledLifelss/contributions', timeout=30).read().decode()
dates = dict(re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-[\d-]+)"', html))
counts = dict(re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>(No|[\d,]+) contributions? on', html))
days = sorted(dates)[-182:]
if len(days) != 182:
    raise ValueError('Unexpected calendar length')
values = [int(counts[dates[d]].replace('No', '0').replace(',', '')) for d in days]
streak = longest = 0
for value in values:
    streak = streak + 1 if value else 0
    longest = max(streak, longest)
chart = ''
for i, (label, number) in enumerate([('Contributions', sum(values)), ('Active days', sum(map(bool, values))), ('Longest streak', f'{longest} days')]):
    chart += f'<text x="{38+i*348}" y="52" font-size="24" fill="#cec9ec">{label}</text><text x="{38+i*348}" y="104" font-size="43" font-weight="bold">{number}</text>'
weekly = [sum(values[i:i+7]) for i in range(0,182,7)]
points = ' '.join(f'{49+i*39},{237-100*n/max(1,max(weekly)):.1f}' for i,n in enumerate(weekly))
save('activity', 1080, 312, chart + f'''<polygon points="49,248 {points} 1024,248" fill="#ae83ff" opacity=".15"/>
<polyline points="{points}" fill="none" stroke="#bf9aff" stroke-width="4" stroke-linejoin="round"/>
<polyline points="{points}" fill="none" stroke="#ffce97" stroke-width="6" stroke-linecap="round" pathLength="100" stroke-dasharray="6 100"><animate attributeName="stroke-dashoffset" values="6;-100" dur="9s" repeatCount="indefinite"/></polyline>
<text x="38" y="286" font-size="21" fill="#cec9ec">Weekly contributions</text><text x="1042" y="286" text-anchor="end" font-size="21" fill="#cec9ec">{days[0]} — {days[-1]}</text>''')
