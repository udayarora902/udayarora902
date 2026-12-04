"""Pixel-art desk scene: a coder at night, drawn on a 320x180 grid and animated with CSS.

Everything here is original art (no sprites from games or other artists).
Run: python3 scripts/scene.py  ->  assets/scene.svg
"""
import math, random
from kit import write, GREEN, JS, BLUE, TXT, SUB, DIM

W, H, S = 320, 152, 5          # logical grid and display scale
out = []                        # svg fragments, painted in order

# palette (night room, graphite + green)
WALL, WALL2, BRICK = '#14181B', '#171C1F', '#1B2125'
WOOD, WOOD2 = '#3A2E26', '#2B221C'
DESK, DESK2, DESK3 = '#22282C', '#1A1F22', '#121619'
BEZEL, SCREEN = '#08090A', '#0C1116'
SKIN, SKIN2, HAIR = '#C68B59', '#A06C43', '#18120F'
HOOD, HOOD2, HOOD3 = '#1F4D36', '#2A6447', '#163826'
CHAIR, CHAIR2 = '#1D2226', '#2A3136'
RED, PURPLE, ORANGE = '#F87171', '#C4B5FD', '#FDBA74'


def r(x, y, w, h, c, extra=''):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"{extra}/>')


def sprite(x, y, rows, pal, cls=''):
    """rows: list of strings, '.' transparent, other chars mapped through pal."""
    g = [f'<g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>']
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            ch = row[i]
            if ch == '.': i += 1; continue
            k = i
            while k < len(row) and row[k] == ch: k += 1
            g.append(f'<rect x="{x + i}" y="{y + j}" width="{k - i}" height="1" fill="{pal[ch]}"/>')
            i = k
    g.append('</g>')
    out.append(''.join(g))


def disc(cx, cy, rad, c):
    for yy in range(cy - rad, cy + rad):
        hw = int(math.sqrt(max(0, rad * rad - (yy - cy + .5) ** 2)) + .5)
        if hw: r(cx - hw, yy, 2 * hw, 1, c)


FONT = {  # 3x5 pixel font
    'S': '111100111001111', 'H': '101101111101101', 'I': '111010010010111', 'P': '111101111100100',
    'T': '111010010010010', 'O': '111101101101111', 'K': '101101110101101', '2': '111001111100111',
    '0': '111101101101111', 'N': '110101101101101', 'D': '110101101101110', 'E': '111100111100111',
    'J': '001001001101111', 'Y': '101101010010010', 'A': '010101111101101', 'R': '110101110101101',
    'G': '111100101101111', '.': '000000000000010', ' ': '0' * 15,
}


def text(x, y, s, c):
    for n, ch in enumerate(s):
        bits = FONT[ch]
        for j in range(5):
            for i in range(3):
                if bits[j * 3 + i] == '1': r(x + n * 4 + i, y + j, 1, 1, c)


# ---------------------------------------------------------------- wall
r(0, 0, W, H, WALL)
for row in range(0, 124, 6):                       # brick courses
    r(0, row, W, 1, BRICK)
    off = 0 if (row // 6) % 2 else 9
    for bx in range(off, W, 18): r(bx, row, 1, 6, BRICK)
for x0 in (0, 108, 214): r(x0, 0, 1, 124, WALL2)

# ---------------------------------------------------------------- window, night city
WX, WY, WR = 266, 44, 34
disc(WX, WY, WR + 3, '#2A3136')                   # frame
disc(WX, WY, WR, '#0C1626')
for k, c in enumerate(('#0E1A2D', '#102036', '#13263F')):
    out.append(f'<clipPath id="win"><circle cx="{WX}" cy="{WY}" r="{WR}"/></clipPath>') if k == 0 else None
out.append('<g clip-path="url(#win)">')
r(WX - WR, WY + 6, 2 * WR, 30, '#13263F')
r(WX - WR, WY + 16, 2 * WR, 30, '#16304D')
for sx, sy in ((242, 22), (251, 34), (285, 18), (296, 40), (258, 16), (274, 52), (238, 44)):
    r(sx, sy, 1, 1, '#9FB3C8', ' class="tw"')
disc(282, 28, 6, '#E9ECEE'); disc(284, 26, 5, '#0C1626')   # crescent moon
out.append('<g class="cloud">')
r(228, 34, 14, 2, '#1E2C3F'); r(231, 32, 7, 2, '#1E2C3F'); r(262, 22, 12, 2, '#1E2C3F'); r(265, 20, 5, 2, '#1E2C3F')
out.append('</g>')
random.seed(7)
bx = WX - WR
while bx < WX + WR:                                 # skyline
    bw = random.choice((5, 6, 7, 8)); bh = random.randint(10, 30)
    r(bx, WY + WR - bh, bw, bh, random.choice(('#0A111C', '#0D1522', '#0B1320')))
    for wy in range(WY + WR - bh + 2, WY + WR - 1, 3):
        for wx in range(bx + 1, bx + bw - 1, 2):
            if random.random() < .35:
                c = random.choice((JS, '#FDE68A', '#FDE68A', BLUE))
                d = f' class="lit" style="animation-delay:-{random.randint(0, 9)}s"' if random.random() < .3 else ''
                r(wx, wy, 1, 1, c, d)
    bx += bw
r(252, 16, 1, 12, '#0A111C'); r(251, 15, 3, 1, RED, ' class="beacon"')  # tower
out.append('<g class="star"><rect x="236" y="14" width="3" height="1" fill="#E9ECEE"/><rect x="233" y="13" width="3" height="1" fill="#E9ECEE" opacity=".4"/></g>')
out.append('</g>')
r(WX - 1, WY - WR, 3, 2 * WR, '#2A3136'); r(WX - WR, WY - 1, 2 * WR, 3, '#2A3136')
r(WX - WR + 2, WY + WR - 6, 2 * WR - 4, 3, '#2A3136')          # sill

# ---------------------------------------------------------------- neon sign </>
out.append('<g class="neon" filter="url(#glow)">')
for (x, y, w, h) in [  # <
    (126, 26, 3, 3), (123, 29, 3, 3), (120, 32, 3, 3), (123, 35, 3, 3), (126, 38, 3, 3),
    # /
    (147, 22, 3, 4), (145, 26, 3, 4), (143, 30, 3, 4), (141, 34, 3, 4), (139, 38, 3, 4),
    # >
    (156, 26, 3, 3), (159, 29, 3, 3), (162, 32, 3, 3), (159, 35, 3, 3), (156, 38, 3, 3)]:
    r(x, y, w, h, GREEN)
out.append('</g>')
r(116, 18, 54, 28, 'none', f' stroke="{GREEN}" stroke-opacity=".18" stroke-width="1"')

# ---------------------------------------------------------------- poster
r(6, 18, 30, 44, '#0F1316'); r(7, 19, 28, 42, '#1B2B22')
text(10, 23, 'SHIP', JS); text(14, 30, 'IT', JS)
for k in range(6): r(10 + k * 3, 42 - (k * k) % 7 - k, 2, 12 + (k * k) % 7 + k, GREEN if k > 3 else HOOD2)
text(10, 55, '200', GREEN); r(22, 55, 1, 5, DIM)
r(19, 16, 4, 3, '#6B7378')                       # tape

# ---------------------------------------------------------------- contribution calendar on the wall
r(192, 18, 30, 34, '#0F1316'); r(193, 19, 28, 32, '#161B1F'); r(205, 16, 4, 3, '#6B7378')
r(195, 21, 14, 2, SUB); r(211, 21, 8, 2, DIM)
random.seed(21)
for cx in range(6):
    for cy in range(6):
        c = random.choice(('#1E2A22', '#14532D', '#166534', '#22C55E', GREEN, '#1E2A22'))
        r(195 + cx * 4, 25 + cy * 4, 3, 3, c, ' class="lit" style="animation-delay:-%ds"' % random.randint(0, 9) if c == GREEN else '')

# ---------------------------------------------------------------- shelf 1 with creatures
r(40, 62, 64, 3, WOOD); r(40, 65, 64, 1, WOOD2); r(44, 66, 2, 4, WOOD2); r(98, 66, 2, 4, WOOD2)
out.append(f'<rect x="40" y="66" width="64" height="1" fill="{GREEN}" class="led"/>')
sprite(44, 50, ['....g.....', '....g.....', '.BBBBBBBB.', '.BKKBBKKB.', '.BKgBBKgB.', '.BBBBBBBB.',
                '.BBMMMMBB.', '..BBBBBB..', '.BBgBBgBB.', 'BBBBBBBBBB', '.BB....BB.', '.BB....BB.'],
       {'g': GREEN, 'B': SUB, 'K': '#0B0D0E', 'M': '#3A4146'}, 'bob')          # robot = backend
sprite(60, 51, ['...WWWW...', '..WWWWWW..', '.WWWWWWWW.', '.WKKWWKKW.', '.WKgWWKgW.', '.WWWWWWWW.',
                '.WWWMMWWW.', '.WWWWWWWW.', '.WWWWWWWW.', '.WWWWWWWW.', '.W.WW.WW.W'],
       {'W': TXT, 'K': '#0B0D0E', 'g': BLUE, 'M': '#6B7378'}, 'float')       # ghost = ai agent
sprite(76, 51, ['..LLLLLL..', '.LDDDDDDL.', 'LLLLLLLLLL', 'LBBBBBBBBL', 'LBggBBBBBL', 'LLLLLLLLLL',
                'LBBBBBBBBL', 'LBBBBBggBL', 'LLLLLLLLLL', 'LBBBBBBBBL', '.LLLLLLLL.'],
       {'L': '#7DA3C0', 'D': '#A9C7DD', 'B': '#3E5D75', 'g': GREEN})            # database
sprite(91, 54, ['..YY..', '.YYYY.', 'YYYYYY', 'YKYYKY', 'YYYYYY', '.YYYY.', 'YY..YY', 'YY..YY'],
       {'Y': JS, 'K': '#0B0D0E'})                                             # tiny js blob

# ---------------------------------------------------------------- shelf 2 under window
r(226, 88, 90, 3, WOOD); r(226, 91, 90, 1, WOOD2); r(232, 92, 2, 4, WOOD2); r(308, 92, 2, 4, WOOD2)
sprite(232, 76, ['......cc.cc.', '......cc.cc.', '...cc.cc.cc.', '...cc.cc.cc..w', 'BBBBBBBBBBBBBw',
                 'BBBBBBBBBBBBww', 'BKBBBBBBBBBBB.', 'BBBBBBBBBBBB..', '.BBBBBBBBBB...', '..WWWWWWW.....', '...WWWWW......',
                 '..............'],
       {'c': '#7DD3FC', 'B': '#2496ED', 'K': '#0B0D0E', 'w': '#2496ED', 'W': '#B9E2FB'}, 'swim')  # whale
sprite(252, 80, ['..RRRR..', '.RRRRRR.', 'RRRRRRRR', 'rrrrrrrr', 'RRRRRRRR', 'rrrrrrrr', 'RRRRRRRR', '.rrrrrr.'],
       {'R': '#E5484D', 'r': '#A3282C'})                                       # redis stack
sprite(266, 77, ['...gg.g..', '..ggg.gg.', '.g.gggg..', '..g.gg.g.', '....gg...', '..TTTTT..',
                 '..TTTTT..', '...TTT...', '...TTT...', '..TTTTT..', '..TTTTT..'],
       {'g': '#22C55E', 'T': '#8B5E3C'})                                      # plant
sprite(282, 78, ['.BBBBBB.', 'BBBBBBBB', 'BWWWWWWB', 'BWBBBBWB', 'BWBBBBWB', 'BWWWWWWB', 'BBBBBBBB', 'BBBBBBBB',
                 'BgBBBBBB', '.BBBBBB.'],
       {'B': '#2A3136', 'W': '#3E474D', 'g': GREEN})                         # book / nas box
for k, c in enumerate((GREEN, BLUE, JS, PURPLE, ORANGE)):
    r(294 + k * 3, 79 + (k % 2), 2, 9 - (k % 2), c)                          # books

# ---------------------------------------------------------------- server rack + cat
r(4, 88, 30, 92, '#0E1113'); r(5, 89, 28, 90, '#171B1E')
for k in range(7):
    y = 92 + k * 11
    r(7, y, 24, 9, '#0F1214'); r(8, y + 1, 22, 7, '#1C2125')
    for j in range(5): r(9 + j * 2, y + 3, 1, 3, '#2A3136')
    for j, c in enumerate((GREEN, GREEN, JS if k % 3 == 0 else GREEN, BLUE)):
        r(22 + j * 2, y + 4, 1, 1, c, f' class="blink" style="animation-delay:-{(k * 7 + j * 3) % 11 / 5:.1f}s"')
sprite(7, 77, ['.K...K.........', '.KK.KK.........', '.KKKKK.........', 'KKKKKKKKKKKK...', 'KeKKeKKKKKKKKK.',
               'KKKKKKKKKKKKKKK', 'KKpKKKKKKKKKKKK', '.KKKKKKKKKKKKK.', '..KKKKKKKKKKK..', '...............', '...............'],
       {'K': '#3A4248', 'e': '#1B2024', 'p': '#E8A0A0'})
out.append('<g class="tail">'); r(22, 85, 5, 1, '#3A4248'); r(26, 84, 2, 1, '#3A4248'); r(27, 83, 1, 1, '#3A4248'); out.append('</g>')
out.append('<g class="zz">'); r(14, 70, 3, 1, SUB); r(15, 71, 1, 1, SUB); r(14, 72, 3, 1, SUB); out.append('</g>')

# ---------------------------------------------------------------- light washes
out.append('<rect x="0" y="0" width="320" height="180" fill="url(#screenGlow)"/>')
out.append('<polygon points="283,104 292,104 312,122 262,122" fill="url(#lampCone)"/>')

# ---------------------------------------------------------------- desk
r(36, 122, 284, 4, DESK); r(36, 126, 284, 2, DESK2); r(36, 128, 284, 52, DESK3)
r(250, 132, 64, 18, DESK2); r(251, 133, 62, 16, '#151A1D'); r(278, 140, 8, 1, DIM)
r(40, 132, 60, 18, DESK2); r(41, 133, 58, 16, '#151A1D'); r(66, 140, 8, 1, DIM)
r(36, 128, 284, 1, '#0D1012')

# ---------------------------------------------------------------- second monitor: terminal
r(42, 80, 62, 40, BEZEL); r(44, 82, 58, 34, SCREEN)
r(70, 120, 6, 2, '#2A3136'); r(64, 121, 18, 1, '#2A3136')
out.append('<clipPath id="term"><rect x="44" y="82" width="58" height="34"/></clipPath><g clip-path="url(#term)"><g class="scroll-fast">')
random.seed(3)
for n in range(24):
    y = 84 + n * 3
    r(46, y, 1, 1, GREEN)
    meth = random.choice((('GET', BLUE, 6), ('POST', JS, 8), ('GET', BLUE, 6), ('PATCH', PURPLE, 9)))
    r(48, y, meth[2], 1, meth[1])
    r(48 + meth[2] + 2, y, random.randint(10, 22), 1, SUB)
    r(86, y, 6, 1, GREEN if random.random() < .9 else RED)
    r(94, y, random.randint(3, 6), 1, DIM)
out.append('</g></g>')
r(44, 82, 58, 3, '#111820'); r(46, 83, 1, 1, RED); r(48, 83, 1, 1, JS); r(50, 83, 1, 1, GREEN)

# ---------------------------------------------------------------- main monitor: code
r(108, 66, 80, 54, BEZEL); r(110, 68, 76, 48, SCREEN)
r(144, 120, 8, 2, '#2A3136'); r(136, 121, 24, 1, '#2A3136')
r(182, 118, 2, 1, GREEN)                                                      # power led
out.append('<clipPath id="code"><rect x="110" y="72" width="76" height="44"/></clipPath><g clip-path="url(#code)"><g class="scroll">')
random.seed(11)
indent = 0
for n in range(30):
    y = 74 + n * 3
    r(111, y, 2, 1, '#2A3136')                                               # gutter
    if n % 30 in (0,): indent = 0
    x = 116 + indent * 4
    toks = random.randint(1, 4)
    first = random.choice((PURPLE, PURPLE, BLUE, JS))
    for t in range(toks):
        w = random.randint(3, 11)
        c = first if t == 0 else random.choice((TXT, SUB, GREEN, ORANGE, BLUE, SUB))
        if x + w > 182: break
        r(x, y, w, 1, c); x += w + 2
    indent = max(0, min(3, indent + random.choice((-1, 0, 0, 1))))
out.append('</g></g>')
r(110, 68, 76, 4, '#111820'); r(112, 69, 12, 2, '#1C2733'); r(125, 69, 12, 2, '#151D27')
r(112, 70, 12, 1, JS)                                                         # active tab: app.js
r(150, 110, 1, 2, GREEN, ' class="cursor"')
r(175, 60, 11, 9, JS); r(175, 60, 11, 1, '#E8CF10'); text(177, 62, 'JS', '#0B0D0E')  # sticky note

# ---------------------------------------------------------------- desk items
r(122, 124, 40, 4, '#0F1214'); r(123, 124, 38, 3, '#262C30')                # keyboard
for k in range(9): r(124 + k * 4, 124, 3, 1, '#343B40')
r(124, 126, 36, 1, '#1E2428'); r(124 + 2, 125, 1, 1, GREEN)
r(166, 125, 6, 3, '#262C30'); r(168, 125, 2, 1, '#343B40')                  # mouse
# mug + steam
sprite(222, 114, ['WWWWWW..', 'WggggW..', 'WWWWWWWW', 'WWWWWW.W', 'WggWWWWW', 'WWWWWW..', 'WWWWWW..', '.WWWW...'],
       {'W': '#D7DCDF', 'g': GREEN})
for k, (sx, d) in enumerate(((223, 0), (225, 1.1), (227, .55))):
    out.append(f'<g class="steam" style="animation-delay:-{d}s"><rect x="{sx}" y="110" width="1" height="2" fill="#9AA3A8"/><rect x="{sx + 1}" y="108" width="1" height="2" fill="#9AA3A8"/></g>')
# rubber duck (debugging)
sprite(236, 115, ['..YYY...', '.YYKYYO.', '.YYYYYOO', '..YYY...', 'YYYYYYY.', 'YYYYYYYY', '.YYYYYY.'],
       {'Y': JS, 'K': '#0B0D0E', 'O': ORANGE})
# desk lamp
r(298, 120, 14, 2, '#2A3136'); r(304, 100, 2, 20, '#3A4146'); r(290, 99, 16, 2, '#3A4146')
sprite(282, 100, ['..LLLLLLL..', '.LLLLLLLLL.', 'LLLLLLLLLLL', '.YYYYYYYYY.'], {'L': '#3A4146', 'Y': '#FFE9A8'})
# phone with notification
r(250, 120, 10, 3, '#0B0D0E'); r(251, 121, 8, 1, '#1C2733'); r(252, 121, 3, 1, GREEN, ' class="blink" style="animation-delay:-.7s"')

# ---------------------------------------------------------------- the coder (from behind)
out.append('<g class="breathe">')
r(169, 114, 42, 18, HOOD); r(171, 112, 38, 4, HOOD); r(176, 110, 28, 4, HOOD2)   # shoulders + hood
r(182, 108, 16, 4, HOOD3); r(170, 118, 2, 12, HOOD3); r(208, 118, 2, 12, HOOD3)
r(188, 112, 1, 6, '#A7F3D0'); r(192, 112, 1, 5, '#A7F3D0')                     # drawstrings
r(185, 103, 6, 6, SKIN2)                                                        # neck
out.append('<g class="nod">')
sprite(180, 85, ['....HHHHHHHH....', '..HHHHHHHHHHHH..', '.HHHHHHHHHHHHHH.', '.HHHHHHHHHHHHHH.',
                 'HHHHHHHHHHHHHHHH', 'HHHHHHHHHHHHHHHH', 'HHHHHHHHHHHHHHHH', 'HHHHHHHHHHHHHHHH',
                 'SHHHHHHHHHHHHHHS', 'SHHHHHHHHHHHHHHS', '.HHHHHHHHHHHHHH.', '.HHHHHHHHHHHHHH.',
                 '..HHHHHHHHHHHH..', '..HHHHHHHHHHHH..', '...HHHHHHHHHH...', '....sssssssss...',
                 '.....sssssss....', '.....sssssss....'],
       {'H': HAIR, 'S': SKIN, 's': SKIN2})
r(183, 88, 6, 1, '#2E231D'); r(185, 90, 7, 1, '#2E231D')                     # hair shine
r(179, 84, 18, 2, '#2A3136'); r(183, 83, 10, 1, '#2A3136')                       # headphone band
r(177, 92, 4, 9, '#2A3136'); r(195, 92, 4, 9, '#2A3136'); r(178, 86, 2, 6, '#2A3136'); r(196, 86, 2, 6, '#2A3136')                        # ear cups
r(177, 94, 1, 4, GREEN); r(198, 94, 1, 4, GREEN)
out.append('</g></g>')
out.append('<g class="type-l">'); r(150, 119, 22, 5, HOOD2); r(146, 121, 5, 3, SKIN); out.append('</g>')
out.append('<g class="type-r">'); r(156, 121, 16, 5, HOOD); r(152, 123, 5, 3, SKIN2); out.append('</g>')
# chair back over the coder
sprite(172, 126, ['....CCCCCCCCCCCCCCCCCCCCCCCCCCC....'[:36],
                  '..CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC..'[:36]] + ['.CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC.'[:36]] * 26 +
       ['..CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC..', '....CCCCCCCCCCCCCCCCCCCCCCCCCCC....'],
       {'C': CHAIR})
r(174, 130, 1, 26, CHAIR2); r(176, 128, 30, 1, CHAIR2)
for k in range(3): r(180, 136 + k * 6, 24, 1, '#191D21')


# ---------------------------------------------------------------- vignette + scanlines
out.append('<rect width="320" height="180" fill="url(#vig)"/>')

defs = f'''<defs>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="screenGlow" cx="148" cy="92" r="90" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{BLUE}" stop-opacity=".10"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<linearGradient id="lampCone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".22"/><stop offset="1" stop-color="#FFE9A8" stop-opacity=".02"/></linearGradient>
<radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>
</defs>'''

css = '''
.scroll{animation:scroll 14s steps(30) infinite}
@keyframes scroll{from{transform:translateY(0)}to{transform:translateY(-45px)}}
.scroll-fast{animation:scrollf 6s steps(12) infinite}
@keyframes scrollf{from{transform:translateY(0)}to{transform:translateY(-36px)}}
.cursor{animation:blink 1s steps(1) infinite}
.blink{animation:blink 1.6s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.lit{animation:lit 9s steps(1) infinite}
@keyframes lit{0%,60%{opacity:1}61%,100%{opacity:.15}}
.tw{animation:tw 3s steps(1) infinite}
.tw:nth-child(2n){animation-delay:-1.3s}
@keyframes tw{0%,70%{opacity:1}71%,85%{opacity:.25}}
.beacon{animation:blink 2s steps(1) infinite}
.cloud{animation:cloud 40s linear infinite}
@keyframes cloud{from{transform:translateX(-40px)}to{transform:translateX(80px)}}
.star{opacity:0;animation:star 11s linear infinite}
@keyframes star{0%,88%{opacity:0;transform:translate(0,0)}90%{opacity:1}96%{opacity:0;transform:translate(30px,10px)}100%{opacity:0}}
.neon{animation:neon 7s steps(1) infinite}
@keyframes neon{0%,90%,94%,100%{opacity:1}91%,93%{opacity:.35}92%{opacity:.8}}
.led{animation:led 3s ease-in-out infinite alternate}
@keyframes led{from{opacity:.35}to{opacity:1}}
.steam{animation:steam 2.2s steps(4) infinite}
@keyframes steam{0%{transform:translateY(2px);opacity:0}30%{opacity:.8}100%{transform:translateY(-6px);opacity:0}}
.type-l{animation:tl .5s steps(1) infinite}
.type-r{animation:tl .5s steps(1) infinite;animation-delay:-.25s}
@keyframes tl{50%{transform:translateY(1px)}}
.nod{animation:nod 4.8s steps(1) infinite}
@keyframes nod{0%,80%{transform:translateY(0)}81%,90%{transform:translateY(1px)}}
.breathe{animation:breathe 3.6s steps(1) infinite}
@keyframes breathe{50%{transform:translateY(-1px)}}
.tail{animation:tail 1.4s steps(1) infinite;transform-origin:23px 86px}
@keyframes tail{50%{transform:translateY(-1px) translateX(1px)}}
.zz{animation:zz 3s linear infinite}
@keyframes zz{0%{transform:translate(0,0);opacity:0}20%{opacity:1}100%{transform:translate(4px,-8px);opacity:0}}
.bob{animation:breathe 2s steps(1) infinite}
.float{animation:float 2.6s steps(2) infinite}
@keyframes float{50%{transform:translateY(-2px)}}
.swim{animation:breathe 3s steps(1) infinite;animation-delay:-1s}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
'''

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * S}" height="{H * S}" viewBox="0 0 {W} {H}" '
       f'shape-rendering="crispEdges" role="img"><title>Pixel art: Uday coding at night, JavaScript on screen, '
       f'servers humming, cat asleep on the rack</title><style>{css}</style>{defs}'
       f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="4"/></clipPath><g clip-path="url(#frame)">'
       + ''.join(x for x in out if x) + '</g></svg>')

if __name__ == '__main__':
    print(write('scene.svg', svg), len(svg) // 1024, 'KB')
