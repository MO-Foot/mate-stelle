# Genera le figurine originali "Amici del bosco" (disegni nostri, stile tondo e carino).
# Uso: python3 sorgente/animali.py  (dalla radice del repo) -> figurine/*.svg
import os, math

W, H = 300, 400
CX, HY = 150, 175          # centro testa
HR = 78                    # raggio testa

def stars(col):
    pts = [(40, 50), (255, 70), (60, 300), (250, 280), (30, 170), (270, 180)]
    out = ''
    for i, (x, y) in enumerate(pts):
        r = 7 if i % 2 else 5
        out += star(x, y, r, col)
    return out

def star(x, y, r, col):
    p = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * .45
        p.append(f'{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{col}" opacity=".8"/>'

def eyes(lash=False, y=HY + 5, dx=30):
    s = ''
    for sx in (-1, 1):
        x = CX + sx * dx
        s += f'<ellipse cx="{x}" cy="{y}" rx="11" ry="13" fill="#2a1a2e"/><circle cx="{x + 4}" cy="{y - 5}" r="4.5" fill="#fff"/><circle cx="{x - 3}" cy="{y + 5}" r="2" fill="#fff"/>'
        if lash:
            s += f'<path d="M{x + sx*8} {y - 10} l{sx*7} -6 M{x + sx*11} {y - 4} l{sx*8} -3" stroke="#2a1a2e" stroke-width="3" stroke-linecap="round"/>'
    return s

def blush(y=HY + 28, dx=48):
    return ''.join(f'<ellipse cx="{CX + sx * dx}" cy="{y}" rx="13" ry="8" fill="#ff7aa8" opacity=".55"/>' for sx in (-1, 1))

def smile(y=HY + 40, w=10):
    return f'<path d="M{CX - w} {y} q{w/2} 7 {w} 0 q{w/2} 7 {w} 0" fill="none" stroke="#2a1a2e" stroke-width="3" stroke-linecap="round"/>'

def snout(col, y=HY + 30, rx=30, ry=22, nose='#2a1a2e', nw=12):
    return (f'<ellipse cx="{CX}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}"/>'
            f'<ellipse cx="{CX}" cy="{y - 8}" rx="{nw}" ry="{nw*0.7:.1f}" fill="{nose}"/>'
            f'<path d="M{CX} {y - 2} v6 M{CX - 9} {y + 9} q9 7 18 0" fill="none" stroke="#2a1a2e" stroke-width="3" stroke-linecap="round"/>')

def body(col, belly=None, y=315, rx=68, ry=62):
    s = f'<ellipse cx="{CX}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}"/>'
    if belly:
        s += f'<ellipse cx="{CX}" cy="{y + 8}" rx="{rx*0.6:.0f}" ry="{ry*0.68:.0f}" fill="{belly}"/>'
    # piedini
    s += ''.join(f'<ellipse cx="{CX + sx * 38}" cy="{y + ry - 6}" rx="24" ry="14" fill="{col}"/>' for sx in (-1, 1))
    return s

def arms(col, y=300):
    return ''.join(f'<ellipse cx="{CX + sx * 66}" cy="{y}" rx="16" ry="26" fill="{col}" transform="rotate({sx * -25} {CX + sx * 66} {y})"/>' for sx in (-1, 1))

def head(col):
    return f'<circle cx="{CX}" cy="{HY}" r="{HR}" fill="{col}"/>'

def round_ears(col, inner, r=26, dx=58, dy=-55):
    return ''.join(f'<circle cx="{CX + sx*dx}" cy="{HY + dy}" r="{r}" fill="{col}"/><circle cx="{CX + sx*dx}" cy="{HY + dy}" r="{r*0.55:.0f}" fill="{inner}"/>' for sx in (-1, 1))

def pointy_ears(col, inner, tip=None, h=70, spread=58):
    s = ''
    for sx in (-1, 1):
        bx = CX + sx * spread
        s += f'<path d="M{bx - sx*30} {HY - 40} L{bx + sx*8} {HY - 40 - h} L{bx + sx*30} {HY - 30} Z" fill="{col}" stroke-linejoin="round"/>'
        s += f'<path d="M{bx - sx*16} {HY - 45} L{bx + sx*6} {HY - 40 - h + 22} L{bx + sx*18} {HY - 38} Z" fill="{inner}"/>'
        if tip:
            s += f'<path d="M{bx - sx*3} {HY - 40 - h + 22} L{bx + sx*8} {HY - 40 - h} L{bx + sx*17} {HY - 40 - h + 26} Z" fill="{tip}"/>'
    return s

def card(bg1, bg2, name, inner):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<!-- Figurina "Amici del bosco" — disegno originale di Mate Stelle -->
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="26" fill="url(#bg)"/>
{stars("#fff")}
<ellipse cx="{CX}" cy="382" rx="95" ry="10" fill="#000" opacity=".08"/>
{inner}
</svg>'''

A = {}

# Pinguino
A['pinguino'] = ('#bfe7ff', '#e9f6ff', 'Pinguino',
    body('#2b3a55', '#ffffff') +
    ''.join(f'<ellipse cx="{CX + sx*70}" cy="300" rx="14" ry="34" fill="#2b3a55" transform="rotate({sx*-30} {CX + sx*70} 300)"/>' for sx in (-1, 1)) +
    ''.join(f'<ellipse cx="{CX + sx*30}" cy="372" rx="22" ry="10" fill="#ff9f1c"/>' for sx in (-1, 1)) +
    head('#2b3a55') +
    f'<path d="M{CX} {HY - 30} C{CX - 20} {HY - 62} {CX - 70} {HY - 40} {CX - 62} {HY + 5} C{CX - 58} {HY + 45} {CX - 30} {HY + 68} {CX} {HY + 70} C{CX + 30} {HY + 68} {CX + 58} {HY + 45} {CX + 62} {HY + 5} C{CX + 70} {HY - 40} {CX + 20} {HY - 62} {CX} {HY - 30} Z" fill="#fff"/>' +
    eyes() + blush() +
    f'<path d="M{CX - 14} {HY + 28} L{CX + 14} {HY + 28} L{CX} {HY + 46} Z" fill="#ff9f1c" stroke="#e07b00" stroke-width="2" stroke-linejoin="round"/>' +
    f'<path d="M{CX - 50} {HY - 70} q50 -30 100 0" fill="none" stroke="#e63946" stroke-width="14" stroke-linecap="round"/>')  # fascia rossa

# Lupo grigio
def wolf(col, light, scarf):
    return (body(col, light) + arms(col) +
            pointy_ears(col, '#ffc2d4') + head(col) +
            f'<path d="M{CX - 70} {HY + 10} Q{CX - 40} {HY + 70} {CX} {HY + 72} Q{CX + 40} {HY + 70} {CX + 70} {HY + 10} Q{CX + 30} {HY + 40} {CX} {HY + 20} Q{CX - 30} {HY + 40} {CX - 70} {HY + 10} Z" fill="{light}"/>' +
            eyes(y=HY - 5) + blush(y=HY + 22, dx=52) +
            snout(light, y=HY + 32, rx=26, ry=20) +
            f'<path d="M{CX - 60} 252 q60 26 120 0 l4 18 q-64 28 -128 0 Z" fill="{scarf}"/><rect x="{CX + 28}" y="262" width="20" height="40" rx="6" fill="{scarf}"/>')
A['lupo-grigio'] = ('#cfd8ff', '#eef1ff', 'Lupo grigio', wolf('#8a94a6', '#e4e8f0', '#3a86ff'))
A['lupo-marrone'] = ('#ffe1c2', '#fff4e6', 'Lupo marrone', wolf('#9c6b4a', '#f1dcc8', '#2ec4b6'))

# Maialino
A['maialino'] = ('#ffd6e6', '#fff0f6', 'Maialino',
    body('#ffa8c5', '#ffc7da') + arms('#ffa8c5') +
    ''.join(f'<path d="M{CX + sx*40} {HY - 62} L{CX + sx*78} {HY - 82} L{CX + sx*72} {HY - 36} Z" fill="#ff8fb5" stroke="#ff8fb5" stroke-width="6" stroke-linejoin="round"/>' for sx in (-1, 1)) +
    head('#ffa8c5') + eyes(y=HY - 8) + blush(y=HY + 22, dx=55) +
    f'<ellipse cx="{CX}" cy="{HY + 28}" rx="30" ry="22" fill="#ff8fb5"/><ellipse cx="{CX - 10}" cy="{HY + 28}" rx="5" ry="8" fill="#c2406f"/><ellipse cx="{CX + 10}" cy="{HY + 28}" rx="5" ry="8" fill="#c2406f"/>' +
    smile(y=HY + 58, w=8) +
    f'<path d="M{CX + 66} 330 q18 -6 12 -18 q-8 -10 -14 2 q-6 12 10 10" fill="none" stroke="#ff8fb5" stroke-width="5" stroke-linecap="round"/>')

# Capretta
A['capretta'] = ('#e6f7d9', '#f6fff0', 'Capretta',
    body('#f6efe4', '#fffaf2') + arms('#f6efe4') +
    ''.join(f'<path d="M{CX + sx*26} {HY - 66} q{sx*10} -40 {sx*40} -44" fill="none" stroke="#c9a46b" stroke-width="14" stroke-linecap="round"/>' for sx in (-1, 1)) +
    ''.join(f'<ellipse cx="{CX + sx*88}" cy="{HY - 10}" rx="34" ry="15" fill="#e8dcc8" transform="rotate({sx*20} {CX + sx*88} {HY - 10})"/>' for sx in (-1, 1)) +
    head('#f6efe4') + eyes(y=HY - 5) + blush(y=HY + 22, dx=52) +
    snout('#ffe2ea', y=HY + 32, rx=26, ry=20, nose='#c2406f', nw=9) +
    f'<path d="M{CX - 10} {HY + 52} L{CX} {HY + 86} L{CX + 10} {HY + 52} Z" fill="#e8dcc8"/>' +
    f'<circle cx="{CX}" cy="262" r="12" fill="#ffd23f" stroke="#e0a800" stroke-width="3"/>')

# Orso forzuto (con il manubrio)
A['orso-forzuto'] = ('#ffe3b3', '#fff6e0', 'Orso forzuto',
    body('#8b5a2b', '#c99a6b', rx=76) +
    f'<rect x="40" y="282" width="220" height="12" rx="6" fill="#555"/>' +
    ''.join(f'<rect x="{x}" y="258" width="22" height="60" rx="6" fill="#e63946"/>' for x in (22, 256)) +
    ''.join(f'<circle cx="{CX + sx*70}" cy="288" r="20" fill="#8b5a2b"/>' for sx in (-1, 1)) +
    round_ears('#8b5a2b', '#c99a6b') + head('#8b5a2b') +
    f'<path d="M{CX - 74} {HY - 34} q74 -34 148 0 l-3 16 q-71 -30 -142 0 Z" fill="#e63946"/>' +
    eyes(y=HY) + blush() + snout('#c99a6b', y=HY + 36) +
    f'<path d="M{CX - 48} {HY - 18} l22 6 M{CX + 48} {HY - 18} l-22 6" stroke="#2a1a2e" stroke-width="5" stroke-linecap="round"/>')

# Orsa (con fiocco)
A['orsa'] = ('#ffd6ec', '#fff0f8', 'Orsa',
    body('#b07a4a', '#e2bf98') + arms('#b07a4a') +
    round_ears('#b07a4a', '#e2bf98') + head('#b07a4a') +
    eyes(lash=True, y=HY) + blush() + snout('#e2bf98', y=HY + 36) +
    f'<path d="M{CX + 30} {HY - 62} l-26 -20 v40 Z M{CX + 30} {HY - 62} l26 -20 v40 Z" fill="#ff5fa2" stroke="#e0337f" stroke-width="3" stroke-linejoin="round"/><circle cx="{CX + 30}" cy="{HY - 62}" r="9" fill="#e0337f"/>' +
    ''.join(f'<circle cx="{CX - 30 + i*15}" cy="{258 + (i%2)*4}" r="6" fill="#fff" stroke="#ffd23f" stroke-width="2"/>' for i in range(5)))

# Coniglietto
A['coniglietto'] = ('#e8ddff', '#f7f2ff', 'Coniglietto',
    body('#ffffff', '#ffe8f0') + arms('#ffffff') +
    ''.join(f'<ellipse cx="{CX + sx*32}" cy="{HY - 95}" rx="20" ry="58" fill="#fff" transform="rotate({sx*12} {CX + sx*32} {HY - 95})"/><ellipse cx="{CX + sx*32}" cy="{HY - 95}" rx="10" ry="44" fill="#ffc2d4" transform="rotate({sx*12} {CX + sx*32} {HY - 95})"/>' for sx in (-1, 1)) +
    head('#ffffff') + eyes() + blush() +
    f'<ellipse cx="{CX}" cy="{HY + 26}" rx="9" ry="6" fill="#ff7aa8"/>' + smile(y=HY + 38, w=9) +
    f'<rect x="{CX - 8}" y="{HY + 44}" width="16" height="12" rx="3" fill="#fff" stroke="#ddd" stroke-width="2"/>' +
    f'<path d="M{CX + 70} 330 l18 -30 l10 6 l-18 30 Z" fill="#ff9f1c"/><path d="M{CX + 88} 300 l6 -14 M{CX + 92} 304 l12 -8" stroke="#2ec4b6" stroke-width="5" stroke-linecap="round"/>')

# Scoiattolo
A['scoiattolo'] = ('#ffe0c7', '#fff4ea', 'Scoiattolo',
    f'<path d="M{CX + 40} 350 C{CX + 150} 340 {CX + 150} 200 {CX + 90} 170 C{CX + 60} 160 {CX + 60} 220 {CX + 100} 230 C{CX + 120} 260 {CX + 90} 320 {CX + 40} 330 Z" fill="#e07b39"/>' +
    f'<path d="M{CX + 100} 205 C{CX + 125} 230 {CX + 120} 290 {CX + 80} 320" fill="none" stroke="#f5b07a" stroke-width="10" stroke-linecap="round"/>' +
    body('#e07b39', '#fbe3c8') + arms('#e07b39') +
    pointy_ears('#e07b39', '#fbe3c8', tip='#a8501b', h=56, spread=52) + head('#e07b39') +
    f'<ellipse cx="{CX}" cy="{HY + 25}" rx="50" ry="38" fill="#fbe3c8"/>' +
    eyes(y=HY - 5) + blush(y=HY + 22, dx=56) +
    f'<ellipse cx="{CX}" cy="{HY + 18}" rx="9" ry="6" fill="#2a1a2e"/>' + smile(y=HY + 30, w=9) +
    f'<ellipse cx="{CX}" cy="282" rx="22" ry="18" fill="#a0612f"/><path d="M{CX - 20} 272 q20 -22 40 0 Z" fill="#6b3f1d"/>')

# Riccio
spikes = ''.join(f'<path d="M{CX + (HR + 2) * math.cos(a):.1f} {HY + (HR + 2) * math.sin(a):.1f} L{CX + (HR + 32) * math.cos(a + .14):.1f} {HY + (HR + 32) * math.sin(a + .14):.1f} L{CX + (HR + 2) * math.cos(a + .28):.1f} {HY + (HR + 2) * math.sin(a + .28):.1f} Z" fill="#6b4226"/>'
                 for a in [math.pi * (0.85 + i * 0.09) for i in range(15)])
A['riccio'] = ('#d9f2e6', '#f0fbf5', 'Riccio',
    body('#6b4226', '#f3dcc0') + arms('#c9a47e') + spikes +
    f'<circle cx="{CX}" cy="{HY}" r="{HR}" fill="#6b4226"/>' +
    f'<path d="M{CX - 70} {HY - 10} C{CX - 60} {HY - 70} {CX + 60} {HY - 70} {CX + 70} {HY - 10} C{CX + 70} {HY + 60} {CX + 30} {HY + 76} {CX} {HY + 76} C{CX - 30} {HY + 76} {CX - 70} {HY + 60} {CX - 70} {HY - 10} Z" fill="#f3dcc0"/>' +
    eyes(y=HY + 5) + blush() +
    f'<ellipse cx="{CX}" cy="{HY + 30}" rx="10" ry="7" fill="#2a1a2e"/>' + smile(y=HY + 44, w=9) +
    f'<circle cx="{CX + 66}" cy="{HY - 70}" r="14" fill="#e63946"/><path d="M{CX + 66} {HY - 84} q4 -10 12 -10" fill="none" stroke="#2ec4b6" stroke-width="4"/>')

# Panda
A['panda'] = ('#d6f5d6', '#f1fff1', 'Panda',
    body('#2a2a2e', '#ffffff') + arms('#2a2a2e') +
    round_ears('#2a2a2e', '#2a2a2e') + head('#ffffff') +
    ''.join(f'<ellipse cx="{CX + sx*30}" cy="{HY + 4}" rx="20" ry="26" fill="#2a2a2e" transform="rotate({sx*-25} {CX + sx*30} {HY + 4})"/>' for sx in (-1, 1)) +
    ''.join(f'<circle cx="{CX + sx*30 + 3}" cy="{HY}" r="9" fill="#fff"/><circle cx="{CX + sx*30 + 3}" cy="{HY + 2}" r="6" fill="#2a1a2e"/><circle cx="{CX + sx*30 + 5}" cy="{HY - 1}" r="2.5" fill="#fff"/>' for sx in (-1, 1)) +
    blush(dx=52) +
    f'<ellipse cx="{CX}" cy="{HY + 30}" rx="10" ry="7" fill="#2a1a2e"/>' + smile(y=HY + 42, w=9) +
    f'<path d="M{CX - 80} 300 l40 -60" stroke="#7cc36a" stroke-width="10" stroke-linecap="round"/><path d="M{CX - 60} 270 q-20 -10 -26 -26 q20 2 26 26" fill="#7cc36a"/>')

# Volpe
A['volpe'] = ('#ffe9c7', '#fff7ea', 'Volpe',
    f'<path d="M{CX - 40} 350 C{CX - 150} 350 {CX - 150} 250 {CX - 100} 230 C{CX - 80} 260 {CX - 80} 310 {CX - 40} 330 Z" fill="#f07b22"/><path d="M{CX - 128} 300 C{CX - 140} 335 {CX - 100} 350 {CX - 60} 345 C{CX - 95} 340 {CX - 118} 325 {CX - 128} 300 Z" fill="#fff"/>' +
    body('#f07b22', '#fff3e6') + arms('#f07b22') +
    pointy_ears('#f07b22', '#fff3e6', tip='#3a2a20', h=66) + head('#f07b22') +
    f'<path d="M{CX - 76} {HY + 6} Q{CX - 40} {HY + 74} {CX} {HY + 74} Q{CX + 40} {HY + 74} {CX + 76} {HY + 6} Q{CX + 40} {HY + 26} {CX} {HY + 10} Q{CX - 40} {HY + 26} {CX - 76} {HY + 6} Z" fill="#fff3e6"/>' +
    eyes(y=HY - 6) + blush(y=HY + 24, dx=54) +
    f'<ellipse cx="{CX}" cy="{HY + 30}" rx="10" ry="7" fill="#2a1a2e"/>' + smile(y=HY + 42, w=9))

def label(name):
    w = 18 * len(name) + 40
    return f'<rect x="{CX - w/2}" y="12" width="{w}" height="40" rx="20" fill="#fff" opacity=".9"/><text x="{CX}" y="40" text-anchor="middle" font-family="Baloo 2,Arial Rounded MT Bold,Arial,sans-serif" font-weight="800" font-size="26" fill="#5b2bb5">{name}</text>'

os.makedirs('figurine', exist_ok=True)
for key, (b1, b2, name, inner) in A.items():
    open(f'figurine/{key}.svg', 'w').write(card(b1, b2, name, inner))
print(len(A), 'figurine')
