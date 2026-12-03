"""Static profile art: header, typing line, terminal, avatar, creature strip, project cards, stack, buttons, footer."""
import math, os, re, urllib.request
from kit import *



LOG = [('POST', '/v1/orders', 201, 38, ''), ('GET', '/v1/riders/nearby', 200, 21, 'geo'), ('POST', '/webhooks/razorpay', 200, 17, ''),
       ('POST', '/v1/support/refund', 202, 142, 'agent'), ('GET', '/v1/inventory/sku', 200, 9, 'cache'), ('POST', '/v1/sql/ask', 200, 388, 'llm'),
       ('GET', '/mcp/revenue_kpis', 200, 96, 'mcp'), ('PATCH', '/v1/orders/48213', 200, 27, ''), ('GET', '/v1/catalog', 304, 4, 'cache'),
       ('POST', '/v1/riders/assign', 200, 44, 'geo'), ('POST', '/webhooks/gokwik', 200, 15, ''), ('GET', '/mcp/funnel_conversion', 200, 112, 'mcp'),
       ('GET', '/v1/orders/48213/eta', 200, 12, 'cache'), ('POST', '/v1/support/escalate', 202, 61, 'agent')]


def header():
    W, H = 1600, 440
    OK = GREEN
    who, name, role = '$ whoami', 'Uday Arora', 'backend engineer. I build the systems behind 100K daily users.'
    chips = ['javascript', 'node.js', 'postgres', 'redis', 'aws', 'ai agents']
    status = 'open to backend & full stack roles · remote or Delhi NCR'
    # left
    cx, chip_out = 80, []
    for c in chips:
        cw = width(c, 20, 'mono', 500) + 30
        js = c == 'javascript'
        chip_out.append(f'<rect x="{cx}" y="300" width="{cw:.0f}" height="40" rx="6" fill="{JS if js else "none"}" stroke="{JS if js else EDGE}" stroke-width="2"/>'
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
        tagcol = {'agent': JS, 'llm': JS, 'mcp': BLUE, 'geo': BLUE, 'cache': DIM}.get(tag, DIM)
        rows.append(f'<text x="{px + 24}" y="{y}" class="lg"><tspan fill="{DIM}">{t}</tspan>  <tspan fill="{TXT}">{m:<5} {esc(path):<23}</tspan>'
                    f'<tspan fill="{OK if code < 300 else BLUE}">{code}</tspan> <tspan fill="{TXT}">{ms:>4}ms</tspan> <tspan fill="{tagcol}">{tag}</tspan></text>')
    period = len(LOG) * lh
    spark = [184, 171, 190, 162, 176, 188, 158, 169, 181, 166, 174, 187, 163, 172, 179, 168, 184]
    sx0, sw = px + 24, 200
    pts = ' '.join(f'{sx0 + i * sw / (len(spark) - 1):.1f},{py + ph - 26 - (v - 150) * 0.6:.1f}' for i, v in enumerate(spark))
    right = (f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL}" stroke="{EDGE}" stroke-width="2"/>'
             f'<line x1="{px}" y1="{py + 50}" x2="{px + pw}" y2="{py + 50}" stroke="{EDGE}" stroke-width="2"/>'
             f'<text x="{px + 24}" y="{py + 33}" class="lg"><tspan fill="{GREEN}">uday@prod</tspan><tspan fill="{TXT}">:~$ tail -f access.log</tspan></text>'
             f'<circle class="pulse" cx="{px + pw - 30}" cy="{py + 26}" r="6" fill="{OK}"/><text x="{px + pw - 44}" y="{py + 32}" text-anchor="end" class="lg" fill="{DIM}">live</text>'
             f'<clipPath id="logclip"><rect x="{px}" y="{top}" width="{pw}" height="{ph - 132}"/></clipPath>'
             f'<g clip-path="url(#logclip)"><g class="scroll">{"".join(rows)}</g></g>'
             f'<line x1="{px}" y1="{py + ph - 52}" x2="{px + pw}" y2="{py + ph - 52}" stroke="{EDGE}" stroke-width="2"/>'
             f'<polyline points="{pts}" fill="none" stroke="{OK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<text x="{px + 244}" y="{py + ph - 18}" class="lg"><tspan fill="{DIM}">p95</tspan> <tspan fill="{TXT}">&lt; 200ms</tspan>  <tspan fill="{DIM}">users/day</tspan> <tspan fill="{TXT}">100K</tspan></text>')
    css = ('.m,.ch,.lg{font-family:JM}.m{font-size:24px}.dim{fill:%s}.ch{font-size:20px;fill:%s}.lg{font-size:15.5px;white-space:pre}'
           '.nm{font-family:OS;font-size:128px;fill:%s;letter-spacing:-4px}.rl{font-family:OL;font-size:30px;fill:#B9C0C4}'
           '.scroll{animation:scroll %ds linear infinite}@keyframes scroll{to{transform:translateY(-%dpx)}}'
           '.pulse{animation:pulse 2s ease-in-out infinite}@keyframes pulse{50%%{opacity:.3}}') % (DIM, TXT, TXT, len(LOG) * 1.6, period)
    body = panel(W, H) + left + right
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
                   f'<rect y="18" width="{cw * .6:.1f}" height="38" fill="{GREEN}" x="{x:.1f}"><animate attributeName="x" dur="{T}s" repeatCount="indefinite" calcMode="discrete" values="{cur_x}" keyTimes="{kt}"/></rect></g>')
    css = f'text{{font-family:JM;font-size:{size}px;fill:{GREEN}}}'
    return svg(W, H, ''.join(out), [('JM', 'mono', 500, ''.join(lines))], css, 'backend engineer, AI agents, MCP servers')


# ---------------------------------------------------------------- terminal card
def terminal():
    rows = [('p', 'whoami'), ('o', 'backend engineer · 3 yrs in production · gurugram, india'),
            ('p', 'cat now.txt'), ('o', 'sole backend dev @ LaFetch · quick commerce · 100K daily users'),
            ('p', 'cat stack.txt'), ('j', 'javascript  node.js  typescript  postgresql  redis  aws'), ('s', 'claude api  rag  mcp  bullmq  docker  next.js'),
            ('p', 'uptime'), ('g', 'p95 < 200ms · aws costs −30% · ~40% tickets solved by AI')]
    W, size, lh = 1600, 28, 50
    y, out, text = 130, [], ''
    for kind, t in rows:
        if kind == 'p':
            y += 14
            out.append(f'<text x="64" y="{y}"><tspan fill="{GREEN}">uday@gurugram</tspan><tspan fill="{TXT}"> ~ $ {esc(t)}</tspan></text>'); text += 'uday@gurugram ~ $ ' + t
        elif kind == 'j':
            js = 'javascript'
            out.append(f'<text x="64" y="{y}"><tspan fill="{JS}">{js}</tspan><tspan fill="{BLUE}">{esc(t[len(js):])}</tspan></text>'); text += t
        else:
            out.append(f'<text x="64" y="{y}" fill="{ {"o": TXT, "s": BLUE, "g": GREEN}[kind] }">{esc(t)}</text>'); text += t
        y += lh
    y += 14
    out.append(f'<text x="64" y="{y}"><tspan fill="{GREEN}">uday@gurugram</tspan><tspan fill="{TXT}"> ~ $ </tspan></text>')
    cx = 64 + width('uday@gurugram ~ $ ', size, 'mono', 400)
    out.append(f'<rect class="cur" x="{cx:.0f}" y="{y - 25}" width="16" height="32" fill="{GREEN}"/>')
    H = y + 60
    css = f'text{{font-family:JM;font-size:{size}px;white-space:pre}}.cur{{animation:b 1.1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}'
    body = (panel(W, H) + f'<line x1="0" y1="64" x2="{W}" y2="64" stroke="{EDGE}" stroke-width="2"/>'
            f'<text x="64" y="42" fill="{DIM}" style="font-size:22px">~/about · zsh</text>' + ''.join(out))
    return svg(W, H, body, [('JM', 'mono', 400, text + '~/about · zsh')], css, 'whoami: backend engineer, 3 years in production', rx=24)


# ---------------------------------------------------------------- architecture diagram with pulses
NODES = {
    'clients': (70, 240, 'clients', 'web · app · admin'),
    'hooks': (70, 450, 'payment webhooks', 'razorpay · gokwik'),
    'api': (470, 345, 'API', 'javascript · node.js'),
    'redis': (870, 180, 'redis', 'cache · geo · locks'),
    'pg': (870, 345, 'postgres', 'orders · events'),
    'queue': (870, 510, 'bullmq', 'jobs · retries'),
    'rider': (1250, 140, 'rider allocation', 'haversine · scoring'),
    'agent': (1250, 280, 'support agent', 'claude api · tools'),
    'sql': (1250, 420, 'text → sql', 'read only · llm'),
    'mcp': (1250, 560, 'analytics mcp', '14 tools · claude'),
}
EDGES = [('clients', 'api'), ('hooks', 'api'), ('api', 'redis'), ('api', 'pg'), ('api', 'queue'),
         ('redis', 'rider'), ('queue', 'rider'), ('queue', 'agent'), ('pg', 'sql'), ('pg', 'mcp')]
AI = {'agent', 'sql', 'mcp'}


def diagram():
    W, H, bw, bh = 1600, 690, 290, 92
    out, text = [], ''
    for i, (a, b) in enumerate(EDGES):
        ax, ay = NODES[a][0] + bw, NODES[a][1] + bh / 2
        bx, by = NODES[b][0], NODES[b][1] + bh / 2
        mx = (ax + bx) / 2
        d = f'M{ax},{ay} C{mx},{ay} {mx},{by} {bx},{by}'
        out.append(f'<path id="e{i}" d="{d}" fill="none" stroke="{EDGE}" stroke-width="3"/>'
                   f'<circle r="6" fill="{JS if b in AI else GREEN}"><animateMotion dur="{2.4 + (i % 3) * 0.5}s" begin="{-i * 0.37:.2f}s" repeatCount="indefinite"><mpath href="#e{i}"/></animateMotion></circle>')
    for k, (x, y, t, sub) in NODES.items():
        hi = JS if k in AI else (GREEN if k == 'api' else EDGE)
        out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{PANEL}" stroke="{hi}" stroke-width="{3 if hi != EDGE else 2}"/>'
                   f'<text x="{x + 24}" y="{y + 42}" class="n">{esc(t)}</text><text x="{x + 24}" y="{y + 72}" class="s">{esc(sub)}</text>')
        text += t + sub
    title, legend = '// how the pieces fit', 'requests'
    body = (panel(W, H) + f'<text x="70" y="62" class="t">{esc(title)}</text>'
            f'<circle cx="{W - 330}" cy="54" r="7" fill="{GREEN}"/><text x="{W - 314}" y="62" class="s">data</text>'
            f'<circle cx="{W - 220}" cy="54" r="7" fill="{JS}"/><text x="{W - 204}" y="62" class="s">llm calls</text>' + ''.join(out))
    css = f'.n{{font-family:OS;font-size:28px;fill:{TXT}}}.s{{font-family:JM;font-size:19px;fill:{DIM}}}.t{{font-family:JM;font-size:24px;fill:{DIM}}}'
    return svg(W, H, body, [('OS', 'sans', 600, text), ('JM', 'mono', 400, text + title + 'data llm calls')], css,
               'architecture: clients and payment webhooks into a Node.js API, Redis, Postgres and BullMQ, feeding rider allocation, a Claude support agent, text to SQL and an analytics MCP server', rx=24)


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ('lafetch', 'lafetch', 'Quick Commerce Backend', 'Sole backend developer for a fashion marketplace with quick commerce: orders, inventory, riders, real time delivery.',
     '100K daily users', 'p95 < 200ms · AWS costs −30%', ['Node.js', 'JavaScript', 'PostgreSQL', 'Redis', 'AWS']),
    ('ai-support-agent', 'lafetch', 'AI Support Agent', 'Claude-powered agent that checks orders, starts refunds and escalates the tricky ones. Plus plain English to SQL for ops.',
     '~40% of tickets', 'resolved with no human', ['Claude API', 'BullMQ', 'Redis', 'PostgreSQL']),
    ('analytics-mcp', 'lafetch', 'Analytics MCP Server', 'Read only MCP server so the marketing team can ask Claude about revenue, funnels, carts and payment health.',
     '14 read-only tools', 'same numbers as the dashboard', ['MCP SDK', 'Node.js', 'PostgreSQL', 'Zod']),
    ('rider-allocation', 'lafetch', 'Rider Allocation Engine', 'Scores every rider for every order: Haversine distance, warehouse proximity and operational constraints.',
     '−45%', 'average assignment time', ['Node.js', 'JavaScript', 'PostgreSQL', 'Redis']),
    ('tutcart', 'tutcart', 'AI Tutor on RAG', 'Answers student questions from course content with citations and prompt injection guardrails, plus LLM moderation.',
     '−60%', 'manual review work', ['React', 'Node.js', 'pgvector', 'OpenAI']),
    ('rag-engine', 'personal', 'RAG Engine', 'Structure aware chunking, hybrid search with rank fusion, reranking and cited answers, measured on every change.',
     'recall@k', 'faithfulness · latency evals', ['TypeScript', 'pgvector', 'BullMQ', 'Claude API']),
]


def card(p, i):
    slug, org, title, desc, metric, sub, tags = p
    W, H = 800, 520
    dl = wrap(desc, 26, W - 120, 'sans', 400)[:3]
    tx, tag_out = 56, []
    for t in tags:
        tw = width(t, 19, 'mono', 500) + 30
        js = t == 'JavaScript'
        tag_out.append(f'<rect x="{tx}" y="{H - 88}" width="{tw:.0f}" height="38" rx="6" fill="{JS if js else "none"}" stroke="{JS if js else EDGE}" stroke-width="2"/>'
                       f'<text x="{tx + 15}" y="{H - 63}" class="tg" style="fill:{INK if js else SUB}">{esc(t)}</text>')
        tx += tw + 10
    kicker = f'{i + 1:02d} · {org}'
    body = (panel(W, H) +
            f'<text x="56" y="76" class="k">{esc(kicker)}</text>'
            f'<path d="M{W - 92},84 L{W - 60},52 M{W - 86},52 H{W - 60} V78" fill="none" stroke="{SUB}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="54" y="146" class="h">{esc(title)}</text>'
            + ''.join(f'<text x="56" y="{194 + k * 35}" class="d">{esc(l)}</text>' for k, l in enumerate(dl)) +
            f'<text x="54" y="{H - 146}" class="m">{esc(metric)}</text><text x="56" y="{H - 112}" class="s">{esc(sub)}</text>' + ''.join(tag_out))
    css = (f'.k,.tg{{font-family:JM}}.k{{font-size:21px;fill:{DIM}}}.tg{{font-size:19px}}'
           f'.h,.m{{font-family:OS}}.h{{font-size:50px;fill:{TXT};letter-spacing:-1px}}.m{{font-size:64px;fill:{GREEN};letter-spacing:-1.5px}}'
           f'.d,.s{{font-family:OL;fill:{SUB}}}.d{{font-size:26px}}.s{{font-size:25px}}')
    fonts = [('JM', 'mono', 500, kicker + ''.join(tags)), ('OS', 'sans', 600, title + metric), ('OL', 'sans', 400, desc + sub)]
    return svg(W, H, body, fonts, css, f'{title}: {metric} {sub}', rx=24)


# ---------------------------------------------------------------- stack (skill icons, stored locally)
STACK = 'js,nodejs,ts,py,nestjs,express,django,postgres,mongodb,redis,graphql,kafka,rabbitmq,aws,docker,githubactions,nginx,linux,react,nextjs,redux,angular,tailwind,prisma,jest,postman'


def stack():
    url = f'https://skillicons.dev/icons?i={STACK}&perline=13&theme=dark'
    icons = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'profile-build'})).read().decode()
    iw, ih = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', icons).groups())
    W, pad, top = 1600, 64, 120
    H = int(top + ih * (W - 2 * pad) / iw + 56)
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', icons.strip())
    title, sub = '// stack', 'javascript first, everything on my resume'
    body = (panel(W, H) + f'<text x="{pad}" y="70" class="t">{title}</text><text x="{W - pad}" y="70" text-anchor="end" class="s">{esc(sub)}</text>'
            f'<rect x="{pad - 8}" y="{top - 8}" width="{(W - 2 * pad) / 13 + 16:.0f}" height="{(W - 2 * pad) / 13 + 16:.0f}" rx="22" fill="none" stroke="{JS}" stroke-width="4"/>'
            f'<svg x="{pad}" y="{top}" width="{W - 2 * pad}" height="{ih * (W - 2 * pad) / iw:.0f}" viewBox="0 0 {iw} {ih}">{inner}</svg>')
    css = f'.t{{font-family:JM;font-size:24px;fill:{DIM}}}.s{{font-family:JM;font-size:22px;fill:{DIM}}}'
    return svg(W, H, body, [('JM', 'mono', 400, title + sub)], css, 'JavaScript, Node.js, TypeScript, Python and more', rx=24)


# ---------------------------------------------------------------- buttons + footer
def button(label, primary):
    size = 28
    w = int(width(label, size, 'mono', 500) + 96)
    fill, ink, edge = (GREEN, INK, GREEN) if primary else (PANEL, TXT, EDGE)
    body = (f'<rect x="2" y="2" width="{w - 4}" height="68" rx="10" fill="{fill}" stroke="{edge}" stroke-width="3"/>'
            f'<text x="28" y="46" class="b">{esc(label)}</text>'
            f'<path d="M{w - 52},46 L{w - 34},28 M{w - 48},28 H{w - 34} V42" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(w, 72, body, [('JM', 'mono', 500, label)], f'.b{{font-family:JM;font-size:{size}px;fill:{ink}}}', label)


def footer():
    W, H = 1600, 200
    a, b = 'see you in the next commit', '$ git push origin main'
    body = (panel(W, H) + f'<text x="{W / 2}" y="94" text-anchor="middle" class="a">{esc(a)}</text>'
            f'<text x="{W / 2}" y="146" text-anchor="middle" class="b">{esc(b)}</text>')
    css = f'.a{{font-family:OL;font-size:50px;fill:{TXT}}}.b{{font-family:JM;font-size:24px;fill:{GREEN}}}'
    return svg(W, H, body, [('OL', 'sans', 300, a), ('JM', 'mono', 400, b)], css, a, rx=24)


if __name__ == '__main__':
    write('header.svg', header()); write('typing.svg', typing()); write('terminal.svg', terminal())
    write('architecture.svg', diagram()); write('stack.svg', stack()); write('footer.svg', footer())
    for i, p in enumerate(PROJECTS): write(f'card-{p[0]}.svg', card(p, i))
    for name, label, primary in [('portfolio', 'udayarora.com', True), ('linkedin', 'linkedin', False), ('resume', 'resume', False), ('email', 'email', False)]:
        write(f'btn-{name}.svg', button(label, primary))
    print('art written')
