"""Static profile art: header, typing line, terminal, avatar, creature strip, project cards, stack, buttons, footer."""
import math, os, re, urllib.request
from kit import *

STRIP_SRC = os.environ.get('STRIP_SRC', os.path.join(ROOT, 'art', 'creatures'))


# ---------------------------------------------------------------- spider web + spider
def web(cx, cy, w, h, ring, spoke, axis, step=30):
    n = 16
    out = [f'<g fill="none" stroke="{ring}" stroke-width="1.6">']
    for r in range(step, int(math.hypot(w, h)) + step, step):
        pts = ' '.join(f'{cx + r * math.cos(2 * math.pi * k / n):.1f},{cy + r * math.sin(2 * math.pi * k / n):.1f}' for k in range(n))
        out.append(f'<polygon points="{pts}"/>')
    out.append(f'</g><g stroke="{spoke}" stroke-width="1.2">')
    R = math.hypot(w, h)
    for k in range(n):
        a = 2 * math.pi * k / n
        col = f' stroke="{axis}" stroke-width="2"' if k % 4 == 0 else ''
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + R * math.cos(a):.0f}" y2="{cy + R * math.sin(a):.0f}"{col}/>')
    return ''.join(out) + '</g>'


def spider(cx, cy, s, ink, dot):
    legs = []
    for side in (-1, 1):
        for i, (a, bend) in enumerate([(-62, -28), (-24, -12), (14, 14), (48, 30)]):
            ra, rb = math.radians(a), math.radians(a + bend)
            hx, hy = cx + side * 18 * s, cy - 4 * s + (i - 1.5) * 9 * s
            kx, ky = hx + side * 78 * s * math.cos(ra), hy + 78 * s * math.sin(ra) - 22 * s
            fx, fy = kx + side * 92 * s * math.cos(rb), ky + 92 * s * math.sin(rb) + 26 * s
            d = f'M{hx:.1f},{hy:.1f} Q{(hx + kx) / 2:.1f},{(hy + ky) / 2 - 18 * s:.1f} {kx:.1f},{ky:.1f} Q{(kx + fx) / 2 + side * 6 * s:.1f},{(ky + fy) / 2 - 8 * s:.1f} {fx:.1f},{fy:.1f}'
            legs.append(f'<g class="leg l{i % 2}" style="transform-origin:{hx:.0f}px {hy:.0f}px"><path d="{d}" fill="none" stroke="{ink}" stroke-width="{7 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                        f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="{3.2 * s:.1f}" fill="{dot}"/><circle cx="{(kx + fx) / 2:.1f}" cy="{(ky + fy) / 2:.1f}" r="{2.4 * s:.1f}" fill="{dot}"/></g>')
    body = (f'<ellipse cx="{cx}" cy="{cy + 30 * s}" rx="{32 * s}" ry="{40 * s}" fill="{ink}"/>'
            f'<ellipse cx="{cx}" cy="{cy - 14 * s}" rx="{22 * s}" ry="{20 * s}" fill="{ink}"/>'
            f'<circle cx="{cx}" cy="{cy - 38 * s}" r="{14 * s}" fill="{ink}"/>'
            + ''.join(f'<circle cx="{cx + dx * s}" cy="{cy + dy * s}" r="{r * s}" fill="{dot}"/>' for dx, dy, r in
                      [(-6, -42, 3.6), (6, -42, 3.6), (-11, -36, 2), (11, -36, 2), (0, 18, 3), (-13, 32, 2.6), (13, 32, 2.6), (-7, 50, 2.2), (7, 50, 2.2)])
            + ''.join(f'<circle cx="{cx + dx * s}" cy="{cy - 42 * s}" r="{1.6 * s}" fill="{ink}"/>' for dx in (-5, 7)))
    return ''.join(legs) + body


LOG = [('POST', '/v1/orders', 201, 38, ''), ('GET', '/v1/riders/nearby', 200, 21, 'geo'), ('POST', '/webhooks/razorpay', 200, 17, ''),
       ('POST', '/v1/support/refund', 202, 142, 'agent'), ('GET', '/v1/inventory/sku', 200, 9, 'cache'), ('POST', '/v1/sql/ask', 200, 388, 'llm'),
       ('GET', '/mcp/revenue_kpis', 200, 96, 'mcp'), ('PATCH', '/v1/orders/48213', 200, 27, ''), ('GET', '/v1/catalog', 304, 4, 'cache'),
       ('POST', '/v1/riders/assign', 200, 44, 'geo'), ('POST', '/webhooks/gokwik', 200, 15, ''), ('GET', '/mcp/funnel_conversion', 200, 112, 'mcp'),
       ('GET', '/v1/orders/48213/eta', 200, 12, 'cache'), ('POST', '/v1/support/escalate', 202, 61, 'agent')]


def header():
    W, H = 1600, 440
    BG, PANEL, EDGE, DIM, TXT, OK = '#0B0D0E', '#121517', '#262B2F', '#6B7378', '#E9ECEE', '#4ADE80'
    who, name, role = '$ whoami', 'Uday Arora', 'backend engineer. I build the systems behind 100K daily users.'
    chips = ['javascript', 'node.js', 'postgres', 'redis', 'aws', 'ai agents']
    status = 'open to backend & full stack roles · remote or Delhi NCR'
    # left
    cx, chip_out = 80, []
    for c in chips:
        cw = width(c, 20, 'mono', 500) + 30
        js = c == 'javascript'
        chip_out.append(f'<rect x="{cx}" y="300" width="{cw:.0f}" height="40" rx="6" fill="{YELLOW if js else "none"}" stroke="{YELLOW if js else EDGE}" stroke-width="2"/>'
                        f'<text x="{cx + 15}" y="327" class="ch" style="fill:{INK if js else TXT}">{c}</text>')
        cx += cw + 10
    left = (f'<text x="80" y="104" class="m dim">{who}</text>'
            f'<text x="74" y="208" class="nm">{name}</text>'
            f'<text x="80" y="258" class="rl">{esc(role)}</text>' + ''.join(chip_out) +
            f'<circle class="pulse" cx="88" cy="384" r="7" fill="{OK}"/><text x="106" y="391" class="m dim" font-size="20">{esc(status)}</text>')
    # right: terminal tailing the access log
    px, py, pw, ph = 980, 44, 560, 352
    lh, top = 30, py + 70
    rows = []
    for k, (m, path, code, ms, tag) in enumerate(LOG + LOG):
        y = top + 22 + k * lh
        t = f'12:04:{(11 + k // 2) % 60:02d}'
        tagcol = {'agent': PINK, 'llm': PINK, 'mcp': LBLUE, 'geo': YELLOW, 'cache': DIM}.get(tag, DIM)
        rows.append(f'<text x="{px + 24}" y="{y}" class="lg"><tspan fill="{DIM}">{t}</tspan>  <tspan fill="{TXT}">{m:<5} {esc(path):<23}</tspan>'
                    f'<tspan fill="{OK if code < 300 else LBLUE}">{code}</tspan> <tspan fill="{TXT}">{ms:>4}ms</tspan> <tspan fill="{tagcol}">{tag}</tspan></text>')
    period = len(LOG) * lh
    spark = [184, 171, 190, 162, 176, 188, 158, 169, 181, 166, 174, 187, 163, 172, 179, 168, 184]
    sx0, sw = px + 24, 200
    pts = ' '.join(f'{sx0 + i * sw / (len(spark) - 1):.1f},{py + ph - 26 - (v - 150) * 0.6:.1f}' for i, v in enumerate(spark))
    right = (f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL}" stroke="{EDGE}" stroke-width="2"/>'
             f'<line x1="{px}" y1="{py + 50}" x2="{px + pw}" y2="{py + 50}" stroke="{EDGE}" stroke-width="2"/>'
             f'<text x="{px + 24}" y="{py + 33}" class="lg"><tspan fill="{PINK}">uday@prod</tspan><tspan fill="{TXT}">:~$ tail -f access.log</tspan></text>'
             f'<circle class="pulse" cx="{px + pw - 30}" cy="{py + 26}" r="6" fill="{OK}"/><text x="{px + pw - 44}" y="{py + 32}" text-anchor="end" class="lg" fill="{DIM}">live</text>'
             f'<clipPath id="logclip"><rect x="{px}" y="{top}" width="{pw}" height="{ph - 132}"/></clipPath>'
             f'<g clip-path="url(#logclip)"><g class="scroll">{"".join(rows)}</g></g>'
             f'<line x1="{px}" y1="{py + ph - 52}" x2="{px + pw}" y2="{py + ph - 52}" stroke="{EDGE}" stroke-width="2"/>'
             f'<polyline points="{pts}" fill="none" stroke="{OK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<text x="{px + 244}" y="{py + ph - 18}" class="lg"><tspan fill="{DIM}">p95</tspan> <tspan fill="{TXT}">&lt; 200ms</tspan>  <tspan fill="{DIM}">users/day</tspan> <tspan fill="{TXT}">100K</tspan></text>')
    dots = f'<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#1E2326"/></pattern>'
    css = ('.m,.ch,.lg{font-family:JM}.m{font-size:24px}.dim{fill:%s}.ch{font-size:20px;fill:%s}.lg{font-size:15.5px;white-space:pre}'
           '.nm{font-family:OS;font-size:128px;fill:%s;letter-spacing:-4px}.rl{font-family:OL;font-size:30px;fill:#B9C0C4}'
           '.scroll{animation:scroll %ds linear infinite}@keyframes scroll{to{transform:translateY(-%dpx)}}'
           '.pulse{animation:pulse 2s ease-in-out infinite}@keyframes pulse{50%%{opacity:.3}}') % (DIM, TXT, TXT, len(LOG) * 1.6, period)
    body = f'<defs>{dots}</defs><rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>' + left + right
    logtext = ''.join(f'12:04:{i:02d}' for i in range(60)) + ''.join(f'{m} {p} {c} {ms}ms {t}' for m, p, c, ms, t in LOG)
    fonts = [('OS', 'sans', 600, name), ('OL', 'sans', 300, role), ('JM', 'mono', 500, who + ''.join(chips) + status + 'uday@prod:~$ tail -f access.log live p95 < 200ms users/day 100K' + logtext)]
    return svg(W, H, body, fonts, css, 'Uday Arora, backend engineer', rx=24)


# ---------------------------------------------------------------- typing line (SMIL, no external service)
def typing():
    lines = ['$ backend engineer', '> javascript, all the way down', '> ships AI agents to production', '> MCP servers · RAG · text to SQL',
             '> 100K daily users · p95 < 200ms', '> cut AWS costs by 30%']
    W, H, size, slot = 1000, 70, 34, 3.4
    cw = width('M', size, 'mono', 500)
    T = slot * len(lines)
    out = []
    for i, t in enumerate(lines):
        n, x = len(t), (W - len(t) * cw) / 2
        t0, ty, th, tdel = i * slot / T, (i * slot + 1.3) / T, (i * slot + 2.9) / T, (i * slot + 3.3) / T
        vals = ['0'] + [f'{k * cw:.1f}' for k in range(1, n + 1)]
        kts = [t0 + (ty - t0) * k / n for k in range(n + 1)]
        wv = ';'.join(['0'] + vals + [vals[-1], '0', '0'])
        kt = ';'.join(f'{v:.4f}' for v in [0] + kts + [th, tdel, 1])
        cur_x = ';'.join(f'{x + float(v):.1f}' for v in ['0'] + vals + [vals[-1], '0', '0'])
        vis = f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{t0:.4f};{tdel:.4f}"/>'
        out.append(f'<clipPath id="c{i}"><rect x="{x:.1f}" y="0" height="{H}" width="0"><animate attributeName="width" dur="{T}s" repeatCount="indefinite" calcMode="discrete" values="{wv}" keyTimes="{kt}"/></rect></clipPath>'
                   f'<g opacity="0">{vis}<text x="{x:.1f}" y="47" clip-path="url(#c{i})">{esc(t)}</text>'
                   f'<rect y="18" width="{cw * .6:.1f}" height="38" fill="{PINK}" x="{x:.1f}"><animate attributeName="x" dur="{T}s" repeatCount="indefinite" calcMode="discrete" values="{cur_x}" keyTimes="{kt}"/></rect></g>')
    css = f'text{{font-family:JM;font-size:{size}px;fill:{PINK}}}'
    return svg(W, H, ''.join(out), [('JM', 'mono', 500, ''.join(lines))], css, 'backend engineer, AI agents, MCP servers')


# ---------------------------------------------------------------- terminal card
def terminal():
    rows = [('p', 'whoami'), ('o', 'backend engineer · 3 yrs in production · gurugram, india'),
            ('p', 'cat now.txt'), ('o', 'sole backend dev @ LaFetch · quick commerce · 100K daily users'),
            ('p', 'cat stack.txt'), ('s', 'javascript  node.js  typescript  postgresql  redis  aws'), ('s', 'claude api  rag  mcp  bullmq  docker  next.js'),
            ('p', 'uptime'), ('y', 'p95 < 200ms · aws costs −30% · ~40% tickets solved by AI')]
    W, size, lh = 1100, 26, 50
    y, out, text = 140, [], ''
    for kind, t in rows:
        if kind == 'p':
            y += 14
            out.append(f'<text x="70" y="{y}"><tspan fill="{PINK}">uday@gurugram</tspan><tspan fill="#FFFFFF"> ~ $ {esc(t)}</tspan></text>'); text += 'uday@gurugram ~ $ ' + t
        else:
            out.append(f'<text x="70" y="{y}" fill="{ {"o": "#FFFFFF", "s": LBLUE, "y": YELLOW}[kind] }">{esc(t)}</text>'); text += t
        y += lh
    y += 14
    out.append(f'<text x="70" y="{y}"><tspan fill="{PINK}">uday@gurugram</tspan><tspan fill="#FFFFFF"> ~ $ </tspan></text>')
    cx = 70 + width('uday@gurugram ~ $ ', size, 'mono', 400)
    out.append(f'<rect class="cur" x="{cx:.0f}" y="{y - 24}" width="15" height="30" fill="#FFFFFF"/>')
    H = y + 70
    css = f'text{{font-family:JM;font-size:{size}px;white-space:pre}}.cur{{animation:b 1.1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}'
    body = (f'<rect width="{W}" height="{H}" rx="30" fill="{YELLOW}"/><rect x="26" y="26" width="{W - 52}" height="{H - 52}" rx="22" fill="{INK}"/>'
            + ''.join(f'<circle cx="{70 + i * 34}" cy="74" r="11" fill="{c}"/>' for i, c in enumerate((PINK, ORANGE, TEAL))) + ''.join(out))
    return svg(W, H, body, [('JM', 'mono', 400, text)], css, 'whoami: backend engineer, 3 years in production')


# ---------------------------------------------------------------- avatar: boy with glasses
def avatar():
    W = H = 520
    face = f'M120,190 Q120,120 190,112 L330,112 Q400,120 400,190 L400,330 Q400,445 260,450 Q120,445 120,330 Z'
    spikes = 'M120,150 L140,70 L172,128 L196,52 L228,118 L260,40 L292,118 L324,52 L348,128 L380,70 L400,150 Z'
    def eye(x):
        return (f'<path d="M{x - 52},262 Q{x},214 {x + 52},262 Q{x},300 {x - 52},262 Z" fill="{HOT}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
                f'<clipPath id="e{x}"><path d="M{x - 52},262 Q{x},214 {x + 52},262 Q{x},300 {x - 52},262 Z"/></clipPath>'
                f'<g clip-path="url(#e{x})"><circle class="look" cx="{x}" cy="262" r="20" fill="{INK}"/></g>'
                f'<path class="lid" style="transform-origin:{x}px 238px" d="M{x - 56},236 H{x + 56} V262 H{x - 56} Z" fill="{HOT}"/>'
                f'<path d="M{x - 50},228 Q{x},206 {x + 50},226" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
    css = ('.look{animation:look 7s ease-in-out infinite}@keyframes look{0%,15%{transform:translate(0,0)}25%,45%{transform:translate(16px,2px)}55%,75%{transform:translate(-16px,4px)}85%,100%{transform:translate(0,0)}}'
           '.lid{transform:scaleY(0);animation:lid 5s infinite}@keyframes lid{0%,92%,100%{transform:scaleY(0)}95%{transform:scaleY(1)}}'
           '.gl{animation:gl 6s ease-in-out infinite}@keyframes gl{0%,70%,100%{transform:translateY(0)}78%{transform:translateY(-10px)}86%{transform:translateY(0)}}')
    body = (f'<rect width="{W}" height="{H}" rx="40" fill="{INK}"/>'
            f'<path d="{spikes}" fill="{HOT}"/><path d="{face}" fill="{HOT}"/>'
            f'<path d="M120,250 Q92,250 92,282 Q92,316 124,316" fill="{HOT}"/><path d="M400,250 Q428,250 428,282 Q428,316 396,316" fill="{HOT}"/>'
            + eye(182) + eye(338) +
            f'<g class="gl"><rect x="104" y="204" width="156" height="118" rx="36" fill="none" stroke="{INK}" stroke-width="20"/>'
            f'<rect x="260" y="204" width="156" height="118" rx="36" fill="none" stroke="{INK}" stroke-width="20"/>'
            f''
            f'<rect x="62" y="232" width="44" height="16" rx="8" fill="{YELLOW}"/><rect x="414" y="232" width="44" height="16" rx="8" fill="{YELLOW}"/>'
            f'<path d="M128,226 L156,226" stroke="{YELLOW}" stroke-width="8" stroke-linecap="round"/><path d="M284,226 L312,226" stroke="{YELLOW}" stroke-width="8" stroke-linecap="round"/></g>'
            f'<circle cx="250" cy="352" r="6" fill="{INK}"/><circle cx="270" cy="352" r="6" fill="{INK}"/>'
            f'<path d="M220,392 Q260,418 300,392" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    return svg(W, H, body, (), css, 'cartoon avatar with glasses')


# ---------------------------------------------------------------- creature strip (our own animated creatures)
CREATURES = ['backend-systems', 'ai-agents', 'mcp-servers', 'rag-text-to-sql', 'queues-workers',
             'redis-caching', 'payments-webhooks', 'real-time-logistics', 'aws-docker', 'system-design']


def scoped(src, p):
    m = re.match(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>\s*$', src, re.S)
    vb, inner = m.group(1), m.group(2)
    names = set(re.findall(r'\.([A-Za-z_][\w-]*)\s*[{,:\s.]', ''.join(re.findall(r'<style>(.*?)</style>', inner, re.S))))
    names |= set(re.findall(r'@keyframes\s+([\w-]+)', inner))
    ids = set(re.findall(r'\bid="([^"]+)"', inner))
    def css(st):
        st = re.sub(r'@keyframes\s+([\w-]+)', lambda m: f'@keyframes {p}{m.group(1)}', st)
        st = re.sub(r'animation(-name)?\s*:\s*([\w-]+)', lambda m: f'animation{m.group(1) or ""}:{p}{m.group(2)}' if m.group(2) in names else m.group(0), st)
        st = re.sub(r'\.([A-Za-z_][\w-]*)', lambda m: f'.{p}{m.group(1)}' if m.group(1) in names else m.group(0), st)
        return st.replace('svg *', f'.{p}root *')
    inner = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + css(m.group(1)) + '</style>', inner, flags=re.S)
    inner = re.sub(r'class="([^"]+)"', lambda m: 'class="' + ' '.join(p + c if c in names else c for c in m.group(1).split()) + '"', inner)
    for i in ids:
        inner = inner.replace(f'id="{i}"', f'id="{p}{i}"').replace(f'#{i})', f'#{p}{i})').replace(f'"#{i}"', f'"#{p}{i}"')
    return vb, inner


def strip():
    cols, cw, ch, pad, top = 5, 300, 330, 40, 120
    W, H = cols * cw + 2 * pad, top + 2 * (ch + 50) + 30
    label_text, out = '', []
    for i, name in enumerate(CREATURES):
        vb, inner = scoped(open(os.path.join(STRIP_SRC, f'{name}.svg')).read(), f'c{i}')
        x, y = pad + (i % cols) * cw, top + (i // cols) * (ch + 50)
        lab = name.replace('-', ' ').replace('rag text to sql', 'rag & text to sql').replace('aws docker', 'aws & docker').replace('payments webhooks', 'payments & webhooks').replace('queues workers', 'queues & workers')
        label_text += lab
        out.append(f'<svg class="c{i}root" x="{x + 20}" y="{y}" width="{cw - 40}" height="{ch - 40}" viewBox="{vb}">{inner}</svg>'
                   f'<text x="{x + cw / 2}" y="{y + ch + 4}" text-anchor="middle" class="lab">{esc(lab)}</text>')
    title = 'things I build (they are alive, apparently)'
    lines = ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, H, 40))
    body = (f'<rect width="{W}" height="{H}" rx="30" fill="{CREAM}"/><g stroke="{LINE}" stroke-width="1" opacity=".6">{lines}</g>'
            f'<text x="{W / 2}" y="78" text-anchor="middle" class="t">{esc(title)}</text>' + ''.join(out))
    css = f'svg *{{transform-box:view-box}}.lab{{font-family:OS;font-size:26px;fill:{INK}}}.t{{font-family:OS;font-size:40px;fill:{INK}}}'
    return svg(W, H, body, [('OS', 'sans', 600, label_text + title)], css, 'ten animated creatures, one per thing I build', rx=30)


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ('lafetch', 'ch.01 · lafetch', 'Quick Commerce Backend', 'Sole backend developer for a fashion marketplace with quick commerce: orders, inventory, riders, real time delivery.',
     '100K daily users', 'p95 < 200ms · AWS costs −30%', ['Node.js', 'TypeScript', 'PostgreSQL', 'Redis', 'AWS'], YELLOW),
    ('ai-support-agent', 'ch.02 · lafetch', 'AI Support Agent', 'Claude-powered agent that checks orders, starts refunds and escalates the tricky ones. Plus plain English to SQL for ops.',
     '~40% of tickets', 'resolved with no human', ['Claude API', 'BullMQ', 'Redis', 'PostgreSQL'], PINK),
    ('analytics-mcp', 'ch.03 · lafetch', 'Analytics MCP Server', 'Read only MCP server so the marketing team can ask Claude about revenue, funnels, carts and payment health.',
     '14 read-only tools', 'same numbers as the dashboard', ['MCP SDK', 'Node.js', 'PostgreSQL', 'Zod'], LBLUE),
    ('rider-allocation', 'ch.04 · lafetch', 'Rider Allocation Engine', 'Scores every rider for every order: Haversine distance, warehouse proximity and operational constraints.',
     '−45%', 'average assignment time', ['Node.js', 'TypeScript', 'PostgreSQL', 'Redis'], GREEN),
    ('tutcart', 'ch.05 · tutcart', 'AI Tutor on RAG', 'Answers student questions from course content with citations and prompt injection guardrails, plus LLM moderation.',
     '−60%', 'manual review work', ['React', 'Node.js', 'pgvector', 'OpenAI'], ORANGE),
    ('rag-engine', 'ch.06 · personal', 'RAG Engine', 'Structure aware chunking, hybrid search with rank fusion, reranking and cited answers, measured on every change.',
     'recall@k', 'faithfulness · latency evals', ['TypeScript', 'pgvector', 'BullMQ', 'Claude API'], TEAL),
]


def card(p):
    slug, kicker, title, desc, metric, sub, tags, color = p
    W, H = 800, 520
    dl = wrap(desc, 27, W - 120, 'sans', 400)[:3]
    tx, tag_out = 60, []
    for t in tags:
        tw = width(t, 20, 'mono', 500) + 36
        tag_out.append(f'<rect x="{tx}" y="{H - 92}" width="{tw:.0f}" height="42" rx="21" fill="{INK}"/><text x="{tx + 18}" y="{H - 64}" class="tg">{esc(t)}</text>')
        tx += tw + 12
    body = (f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="28" fill="{color}" stroke="{INK}" stroke-width="8"/>'
            f'<text x="60" y="84" class="k">{esc(kicker)}</text>'
            f'<circle cx="{W - 84}" cy="74" r="34" fill="{INK}"/><path d="M{W - 98},88 L{W - 70},60 M{W - 92},60 H{W - 70} V82" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="56" y="156" class="h">{esc(title)}</text>'
            + ''.join(f'<text x="60" y="{204 + i * 36}" class="d">{esc(l)}</text>' for i, l in enumerate(dl)) +
            f'<text x="56" y="{H - 150}" class="m">{esc(metric)}</text><text x="60" y="{H - 116}" class="s">{esc(sub)}</text>' + ''.join(tag_out))
    css = (f'.k,.tg{{font-family:JM}}.k{{font-size:22px;fill:{INK}}}.tg{{font-size:20px;fill:#FFFFFF}}'
           f'.h,.m{{font-family:OS;fill:{INK}}}.h{{font-size:54px;letter-spacing:-1px}}.m{{font-size:68px;letter-spacing:-1.5px}}'
           f'.d,.s{{font-family:OL;fill:{INK}}}.d{{font-size:27px}}.s{{font-size:26px}}')
    fonts = [('JM', 'mono', 500, kicker + ''.join(tags)), ('OS', 'sans', 600, title + metric), ('OL', 'sans', 400, desc + sub)]
    return svg(W, H, body, fonts, css, f'{title}: {metric} {sub}')


# ---------------------------------------------------------------- stack (skill icons, stored locally)
STACK = 'js,nodejs,ts,py,nestjs,express,django,postgres,mongodb,redis,graphql,kafka,rabbitmq,aws,docker,githubactions,nginx,linux,react,nextjs,redux,angular,tailwind,prisma,jest,postman'


def stack():
    url = f'https://skillicons.dev/icons?i={STACK}&perline=13&theme=light'
    icons = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'profile-build'})).read().decode()
    iw, ih = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', icons).groups())
    W, pad, top = 1500, 60, 120
    scale = (W - 2 * pad) / iw
    H = int(top + ih * scale + 50)
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', icons.strip())
    title, sub = 'my stack', 'the things I reach for at 2am, all on my resume'
    lines = ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, H, 40))
    body = (f'<rect width="{W}" height="{H}" rx="30" fill="{CREAM}"/><g stroke="{LINE}" stroke-width="1" opacity=".6">{lines}</g>'
            f'<text x="{pad}" y="72" class="t">{title}</text><text x="{W - pad}" y="72" text-anchor="end" class="s">{esc(sub)}</text>'
            f'<svg x="{pad}" y="{top}" width="{W - 2 * pad}" height="{ih * scale:.0f}" viewBox="0 0 {iw} {ih}">{inner}</svg>')
    css = f'.t{{font-family:OS;font-size:40px;fill:{INK}}}.s{{font-family:OL;font-size:24px;fill:#3A3833}}'
    return svg(W, H, body, [('OS', 'sans', 600, title), ('OL', 'sans', 300, sub)], css, 'TypeScript, Node.js, PostgreSQL, Redis, AWS and more', rx=30)


# ---------------------------------------------------------------- buttons + footer
def button(label, color):
    size = 30
    w = int(width(label, size, 'sans', 600) + 110)
    body = (f'<rect x="3" y="3" width="{w - 6}" height="74" rx="37" fill="{color}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="36" y="51" class="b">{esc(label)}</text>'
            f'<path d="M{w - 58},52 L{w - 38},32 M{w - 54},32 H{w - 38} V48" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(w, 80, body, [('OS', 'sans', 600, label)], f'.b{{font-family:OS;font-size:{size}px;fill:{INK}}}', label)


def footer():
    W, H = 1600, 240
    a, b = 'see you in the next commit', 'uday@gurugram ~ $ git push origin main'
    body = (f'<rect width="{W}" height="{H}" rx="30" fill="{INK}"/>'
            f'<text x="{W / 2}" y="112" text-anchor="middle" class="a">{esc(a)}</text>'
            f'<text x="{W / 2}" y="170" text-anchor="middle" class="b">{esc(b)}</text>')
    css = f'.a{{font-family:OL;font-size:56px;fill:{PINK}}}.b{{font-family:JM;font-size:26px;fill:{LBLUE}}}'
    return svg(W, H, body, [('OL', 'sans', 300, a), ('JM', 'mono', 400, b)], css, a)


if __name__ == '__main__':
    write('header.svg', header())
    write('typing.svg', typing()); write('terminal.svg', terminal()); write('avatar.svg', avatar())
    write('creatures.svg', strip()); write('stack.svg', stack()); write('footer.svg', footer())
    for p in PROJECTS: write(f'card-{p[0]}.svg', card(p))
    for name, label, color in [('linkedin', 'linkedin', YELLOW), ('portfolio', 'udayarora.com', PINK), ('resume', 'resume', '#FFFFFF'), ('email', 'say hi', LBLUE)]:
        write(f'btn-{name}.svg', button(label, color))
    print('art written')
