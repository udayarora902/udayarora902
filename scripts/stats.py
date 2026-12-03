"""Streak card + 31-day activity graph from GitHub's contribution calendar, in the profile palette."""
import datetime as dt, json, os, urllib.request
from kit import *

USER = os.environ.get('GH_USER', 'udayarora902')
TOKEN = os.environ['GITHUB_TOKEN']


def gql(q, **v):
    req = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': q, 'variables': v}).encode(),
                                 {'Authorization': f'bearer {TOKEN}', 'User-Agent': 'profile-stats'})
    out = json.load(urllib.request.urlopen(req))
    if 'errors' in out: raise SystemExit(out['errors'])
    return out['data']


def calendar():
    created = gql('query($u:String!){user(login:$u){createdAt}}', u=USER)['user']['createdAt'][:4]
    days, now = {}, dt.datetime.now(dt.timezone.utc)
    for year in range(int(created), now.year + 1):
        f, t = f'{year}-01-01T00:00:00Z', (now.isoformat() if year == now.year else f'{year}-12-31T23:59:59Z')
        cal = gql('query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){'
                  'contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}', u=USER, f=f, t=t)
        for w in cal['user']['contributionsCollection']['contributionCalendar']['weeks']:
            for d in w['contributionDays']: days[d['date']] = d['contributionCount']
    return created, sorted(days.items())


def streaks(days):
    counts = [c for _, c in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0; longest = max(longest, run)
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0: i -= 1  # today not counted until it has a contribution
    cur = 0
    while i >= 0 and counts[i]: cur += 1; i -= 1
    return sum(counts), cur, longest


def streak_card(created, total, cur, longest):
    W, H = 1600, 340
    cols = [(f'{total:,}', f'contributions since {created}'), (str(cur), 'current streak (days)'), (str(longest), 'longest streak (days)')]
    lines = ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, H, 40))
    out = [f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="30" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>'
           f'<g stroke="{LINE}" stroke-width="1" opacity=".6">{lines}</g>']
    for i, (n, lab) in enumerate(cols):
        x = W / 6 + i * W / 3
        if i == 1:
            out.append(f'<circle cx="{x}" cy="150" r="92" fill="{PAPER}" stroke="{PINK}" stroke-width="14"/>'
                       f'<path d="M{x},38 C{x + 26},62 {x + 18},84 {x},92 C{x - 18},84 {x - 26},62 {x},38 Z" fill="{PINK}" stroke="{CREAM}" stroke-width="6"/>')
        out.append(f'<text x="{x}" y="178" text-anchor="middle" class="n">{n}</text><text x="{x}" y="296" text-anchor="middle" class="l">{esc(lab)}</text>')
        if i: out.append(f'<line x1="{i * W / 3}" y1="70" x2="{i * W / 3}" y2="270" stroke="{INK}" stroke-width="3" stroke-dasharray="6 10"/>')
    css = f'.n{{font-family:OS;font-size:78px;fill:{INK}}}.l{{font-family:OL;font-size:28px;fill:#3A3833}}'
    text = ''.join(n + l for n, l in cols)
    return svg(W, H, ''.join(out), [('OS', 'sans', 600, text), ('OL', 'sans', 400, text)], css, f'{total} contributions, {cur} day streak', rx=30)


def activity(days):
    last = days[-31:]
    W, H, l, r, t, b = 1600, 520, 110, 50, 110, 80
    mx = max([c for _, c in last] + [4])
    step = (W - l - r) / (len(last) - 1)
    pts = [(l + i * step, H - b - (H - t - b) * c / mx) for i, (_, c) in enumerate(last)]
    line = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    area = f'M{l},{H - b} L' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f' L{pts[-1][0]:.1f},{H - b} Z'
    grid = ''.join(f'<line x1="{l}" y1="{H - b - (H - t - b) * k / 4:.1f}" x2="{W - r}" y2="{H - b - (H - t - b) * k / 4:.1f}"/>'
                   f'<text x="{l - 20}" y="{H - b - (H - t - b) * k / 4 + 9:.1f}" text-anchor="end" class="ax">{round(mx * k / 4)}</text>' for k in range(5))
    xl = ''.join(f'<text x="{l + i * step:.1f}" y="{H - b + 44}" text-anchor="middle" class="ax">{d[8:]}</text>' for i, (d, _) in enumerate(last) if i % 3 == 0)
    title = 'contributions · last 31 days'
    body = (f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="30" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>'
            f'<text x="{l}" y="74" class="t">{title}</text>'
            f'<g stroke="{INK}" stroke-opacity=".18" stroke-width="2">{grid}</g>{xl}'
            f'<path d="{area}" fill="{PINK}" opacity=".28"/><polyline points="{line}" fill="none" stroke="{PINK}" stroke-width="6" stroke-linejoin="round"/>'
            + ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{INK}"/>' for x, y in pts))
    css = f'.t{{font-family:OS;font-size:40px;fill:{INK}}}.ax{{font-family:JM;font-size:24px;fill:#3A3833}}'
    return svg(W, H, body, [('OS', 'sans', 600, title), ('JM', 'mono', 400, '0123456789')], css, title, rx=30)


if __name__ == '__main__':
    created, days = calendar()
    total, cur, longest = streaks(days)
    write('stats/streak.svg', streak_card(created, total, cur, longest))
    write('stats/activity.svg', activity(days))
    print(f'stats: {total} contributions, streak {cur}, longest {longest}')
