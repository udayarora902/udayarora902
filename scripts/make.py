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
    who, name, role = '$ whoami', 'Uday Arora', 'software engineer · backend & full stack'
    chips = ['javascript', 'node.js', 'postgres', 'redis', 'aws', 'ai agents']
    status = 'open to backend & full stack roles · remote or Delhi NCR'
    # left
    cx, chip_out = 80, []
    for c in chips:
        cw = width(c, 20, 'mono', 500) + 30
        js = False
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
        tagcol = DIM
        rows.append(f'<text x="{px + 24}" y="{y}" class="lg"><tspan fill="{DIM}">{t}</tspan>  <tspan fill="{DIM}">{m:<5} {esc(path):<23}</tspan>'
                    f'<tspan fill="{OK if code < 300 else BLUE}" fill-opacity=".7">{code}</tspan> <tspan fill="{DIM}">{ms:>4}ms</tspan> <tspan fill="{tagcol}">{tag}</tspan></text>')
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
    return svg(W, H, body, fonts, css, 'Uday Arora, software engineer', rx=24)



# ---------------------------------------------------------------- typing line (SMIL, no external service)
def typing():
    lines = ['$ software engineer', '> backend & full stack', '> javascript, all the way down', '> ships AI agents to production', '> MCP servers · RAG · text to SQL',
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
    return svg(W, H, ''.join(out), [('JM', 'mono', 500, ''.join(lines))], css, 'software engineer, backend and full stack, AI agents')


# ---------------------------------------------------------------- terminal card
def terminal():
    rows = [('p', 'whoami'), ('o', 'software engineer · backend & full stack · 3 yrs in production'),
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
    return svg(W, H, body, [('JM', 'mono', 400, text + '~/about · zsh')], css, 'whoami: software engineer, backend and full stack, 3 years in production', rx=24)


STRIP_SRC = os.path.join(ROOT, 'art', 'creatures')
CREATURES = ['backend-systems', 'ai-agents', 'mcp-servers', 'rag-text-to-sql', 'queues-workers',
             'redis-caching', 'payments-webhooks', 'real-time-logistics', 'aws-docker', 'system-design']


def scoped(src, p):
    m = re.match(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>\s*$', src, re.S)
    vb, inner = m.group(1), m.group(2)
    for a_, b_ in (('#141414', '#__INK__'), ('#fffaf0', PANEL), ('#FFFAF0', PANEL), ('#2c2c2c', SUB), ('#2C2C2C', SUB)): inner = inner.replace(a_, b_)
    inner = inner.replace('#__INK__', TXT)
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
    cols, cw, ch, pad, top = 5, 300, 330, 40, 60
    W, H = cols * cw + 2 * pad, top + 2 * (ch + 50) + 30
    label_text, out = '', []
    for i, name in enumerate(CREATURES):
        vb, inner = scoped(open(os.path.join(STRIP_SRC, f'{name}.svg')).read(), f'c{i}')
        x, y = pad + (i % cols) * cw, top + (i // cols) * (ch + 50)
        lab = name.replace('-', ' ').replace('rag text to sql', 'rag & text to sql').replace('aws docker', 'aws & docker').replace('payments webhooks', 'payments & webhooks').replace('queues workers', 'queues & workers')
        label_text += lab
        out.append(f'<svg class="c{i}root" x="{x + 20}" y="{y}" width="{cw - 40}" height="{ch - 40}" viewBox="{vb}">{inner}</svg>'
                   f'<text x="{x + cw / 2}" y="{y + ch + 4}" text-anchor="middle" class="lab">{esc(lab)}</text>')
    title = '// things I build (they are alive, apparently)'
    body = panel(W, H) + ''.join(out)
    css = f'svg *{{transform-box:view-box}}.lab{{font-family:JM;font-size:22px;fill:{SUB}}}.t{{font-family:JM;font-size:24px;fill:{DIM}}}'
    return svg(W, H, body, [('JM', 'mono', 400, label_text + title)], css, 'ten animated creatures, one per thing I build', rx=24)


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
        js = False
        tag_out.append(f'<rect x="{tx}" y="{H - 88}" width="{tw:.0f}" height="38" rx="6" fill="{JS if js else "none"}" stroke="{JS if js else EDGE}" stroke-width="2"/>'
                       f'<text x="{tx + 15}" y="{H - 63}" class="tg" style="fill:{INK if js else SUB}">{esc(t)}</text>')
        tx += tw + 10
    kicker = org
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
    W, pad, top = 1600, 64, 56
    H = int(top + ih * (W - 2 * pad) / iw + 56)
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', icons.strip())
    title, sub = '// stack', 'javascript first, everything I ship with'
    body = (panel(W, H) +
            f'<svg x="{pad}" y="{top}" width="{W - 2 * pad}" height="{ih * (W - 2 * pad) / iw:.0f}" viewBox="0 0 {iw} {ih}">{inner}</svg>')
    css = f'.t{{font-family:JM;font-size:24px;fill:{DIM}}}.s{{font-family:JM;font-size:22px;fill:{DIM}}}'
    return svg(W, H, body, [('JM', 'mono', 400, title + sub)], css, 'JavaScript, Node.js, TypeScript, Python and more', rx=24)


# ---------------------------------------------------------------- section labels
SECTIONS = [('work', '01', 'selected work', 'production systems, numbers from real traffic'),
            ('stack', '02', 'stack', 'javascript first, everything I ship with'),
            ('build', '03', 'things I build', 'they are alive, apparently'),
            ('activity', '04', 'activity', 'refreshed daily')]


def section(num, title, note):
    W, H = 1600, 120
    body = (f'<text x="8" y="76" class="n">{num}</text><text x="64" y="80" class="h">{esc(title)}</text>'
            f'<text x="{W - 8}" y="78" text-anchor="end" class="s">{esc(note)}</text>'
            f'<rect class="r" x="8" y="104" width="{W - 16}" height="2"/>')
    css = (f'.n{{font-family:JM;font-size:26px;fill:{GREEN}}}.h{{font-family:OS;font-size:52px;letter-spacing:-1px;fill:{TXT}}}'
           f'.s{{font-family:JM;font-size:22px;fill:{DIM}}}.r{{fill:{EDGE}}}'
           f'@media (prefers-color-scheme: light){{.h{{fill:#1F2328}}.r{{fill:#D0D7DE}}.n{{fill:#16A34A}}}}')
    return svg(W, H, body, [('JM', 'mono', 400, num + note), ('OS', 'sans', 600, title)], css, f'{num} {title}')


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
    write('header.svg', header())
    write('creatures.svg', strip()); write('stack.svg', stack()); write('footer.svg', footer())
    for i, p in enumerate(PROJECTS): write(f'card-{p[0]}.svg', card(p, i))
    for key, num, title, note in SECTIONS: write(f'section-{key}.svg', section(num, title, note))
    for name, label, primary in [('portfolio', 'udayarora.com', True), ('linkedin', 'linkedin', False), ('email', 'email', False)]:
        write(f'btn-{name}.svg', button(label, primary))
    print('art written')
