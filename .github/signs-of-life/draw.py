"""Signs of life: draws a GitHub contribution chart that turns into Conway's Game of Life.

Usage: python draw.py <github-username> <output-folder>
Uses only the Python standard library. Nothing is written unless the chart was read correctly.
"""
import datetime
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = json.load(open(os.path.join(HERE, 'glyphs.json'), encoding='utf-8'))
ROWS, COLS, ROW0, COL0 = 17, 57, 5, 2          # the year sits inside a larger field
HOLD, STEP, MAX_GENERATIONS = 5, .26, 110      # seconds, seconds, count
SHADE = {1: '#6E6E6E', 2: '#A6A6A6', 3: '#D0D0D0', 4: '#FFFFFF'}
WHITE, GRAY, EMPTY = '#FFFFFF', '#A6A6A6', '#212121'


def read_chart(user):
    request = urllib.request.Request(f'https://github.com/users/{user}/contributions', headers={'User-Agent': 'signs-of-life'})
    page = urllib.request.urlopen(request, timeout=30).read().decode('utf-8')
    days = []
    for cell in re.findall(r'<td[^>]*data-date[^>]*>', page):
        row, col = map(int, re.search(r'contribution-day-component-(\d+)-(\d+)', cell).groups())
        level = int(re.search(r'data-level="(\d)"', cell)[1])
        days.append((row, col, level, datetime.date.fromisoformat(re.search(r'data-date="([^"]+)"', cell)[1])))
    total = re.search(r'([\d,]+)\s+contributions?\s+in', page)
    if len(days) < 360 or not total or max(d[1] for d in days) > 53:
        raise SystemExit('The contribution chart could not be read, so the old picture is kept.')
    return days, int(total[1].replace(',', ''))


def text(s, x, y, size, fill, font='text', track=0.0, end=False):
    face = FONTS[font]
    k = size / face['upm']
    widths = [(face['glyphs'][ch][0] * k) + track * size for ch in s]
    if end:
        x -= sum(widths) - track * size
    out = []
    for ch, w in zip(s, widths):
        if face['glyphs'][ch][1]:
            out.append(f'<path transform="translate({x:.1f} {y}) scale({k:.5f} -{k:.5f})" d="{face["glyphs"][ch][1]}"/>')
        x += w
    return f'<g fill="{fill}">{"".join(out)}</g>'


def evolve(alive):
    """Every generation until the field repeats itself or the limit is reached."""
    seen, generations = set(), []
    while len(generations) < MAX_GENERATIONS and alive and frozenset(alive) not in seen:
        seen.add(frozenset(alive))
        counts = {}
        for r, c in alive:
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    if a or b:
                        key = ((r + a) % ROWS, (c + b) % COLS)
                        counts[key] = counts.get(key, 0) + 1
        alive = {p for p, n in counts.items() if n == 3 or (n == 2 and p in alive)}
        generations.append(sorted(alive))
    return generations


def draw(days, total, mobile):
    def cell(r, c):
        return f'M{c}.1,{r}.1h.8v.8h-.8z'
    width, margin = (720, 44) if mobile else (1280, 60)
    left = margin if mobile else margin + 58
    k = (width - margin - left) / COLS
    top = 268 if mobile else 214
    height = int(top + ROWS * k + (98 if mobile else 84))
    size, right, radius = (26 if mobile else 20), width - margin, (34 if mobile else 28)
    last = max(d[3] for d in days)
    until = f'{last.day} {last:%B %Y}'
    b = (f'<rect width="{width}" height="{height}" rx="{radius}" fill="#000"/>'
         f'<rect x=".75" y=".75" width="{width-1.5}" height="{height-1.5}" rx="{radius-.75}" fill="none" stroke="#2A2A2A" stroke-width="1.5"/>')
    b += text('Signs of life', margin - 3, 104 if mobile else 108, 68 if mobile else 62, WHITE, 'bold', -.04)
    if mobile:
        b += text('My GitHub year, played as', margin, 152, 27, GRAY) + text('Conway’s Game of Life', margin, 188, 27, GRAY)
    else:
        b += text('My GitHub year, played as Conway’s Game of Life', margin, 148, 23, GRAY)
        b += text(f'{total:,}', right, 108, 62, WHITE, 'bold', -.04, True) + text('contributions', right, 148, 23, GRAY, end=True)
        for r, name in ((1, 'Mon'), (3, 'Wed'), (5, 'Fri')):
            b += text(name, margin, round(top + (ROW0 + r + .8) * k, 1), 18, GRAY)
    months = {}
    for _, c, _, d in days:
        if d.day <= 7:
            months[(d.year, d.month)] = min(months.get((d.year, d.month), 99), c)
    for i, ((y, m), c) in enumerate(sorted(months.items())):
        if c < 51 and not (mobile and i % 2):
            b += text(f'{datetime.date(y, m, 1):%b}', left + (COL0 + c) * k, top - 14, size, GRAY)
    base, sq = round(top + ROWS * k + (54 if mobile else 46), 1), (20 if mobile else 16)
    b += text('More', right, base, size, GRAY, end=True)
    x = right - (70 if mobile else 54)
    for fill in (*reversed(SHADE.values()), EMPTY):
        x -= sq + 5
        b += f'<rect x="{x}" y="{base-sq+2:.1f}" width="{sq}" height="{sq}" fill="{fill}"/>'
    b += text('Less', x - 10, base, size, GRAY, end=True)
    b += text(f'{total:,} contributions' if mobile else f'The year to {until}', left, base, size, WHITE if mobile else GRAY)

    field = ''.join(cell(r, c) for r in range(ROWS) for c in range(COLS))
    year = ''.join(cell(ROW0 + r, COL0 + c) for r, c, _, _ in days)
    seed = ''.join(f'<path d="{"".join(cell(ROW0+r, COL0+c) for r, c, l, _ in days if l == level)}" fill="{fill}"/>'
                   for level, fill in SHADE.items() if any(d[2] == level for d in days))
    generations = evolve({(ROW0 + r, COL0 + c) for r, c, l, _ in days if l})
    frames = ''.join(f'<path style="animation-delay:{HOLD+i*STEP:.2f}s" d="{"".join(cell(r, c) for r, c in g)}"/>' for i, g in enumerate(generations) if g)
    b += (f'<g transform="translate({left} {top}) scale({k:.4f})"><path d="{field}" fill="#0E0E0E"/><path d="{year}" fill="{EMPTY}"/>'
          f'<g class="s">{seed}</g><g class="g" fill="#fff">{frames}</g></g>')
    length = HOLD + max(len(generations), 1) * STEP
    p, h = 100 * STEP / length, 100 * HOLD / length
    fade = min(h + p * 4, 96)
    css = '' if not generations else (
        f'.g path{{opacity:0;animation:g {length:.2f}s linear infinite}}@keyframes g{{0%{{opacity:1}}{p:.2f}%{{opacity:.9}}{p*1.02:.2f}%{{opacity:.28}}{min(p*4, 99):.2f}%,100%{{opacity:0}}}}'
        f'.s{{animation:s {length:.2f}s linear infinite}}@keyframes s{{0%,{h:.2f}%{{opacity:1}}{fade:.2f}%,97%{{opacity:0}}100%{{opacity:1}}}}'
        '@media(prefers-reduced-motion:reduce){*{animation:none!important}}')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="t d">'
            f'<title id="t">Signs of life</title><desc id="d">The GitHub contribution chart, {total:,} contributions in the year to {until}, '
            f'which then evolves by the rules of Conway’s Game of Life.</desc><style>{css}</style>{b}</svg>')


if __name__ == '__main__':
    user, folder = sys.argv[1:3]
    days, total = read_chart(user)
    pictures = {name: draw(days, total, mobile) for name, mobile in (('desktop', False), ('mobile', True))}
    for name, picture in pictures.items():
        with open(os.path.join(folder, f'life-{name}.svg'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(picture)
    print(f'{total} contributions drawn')
