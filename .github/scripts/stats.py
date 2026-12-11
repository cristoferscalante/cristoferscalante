"""Genera dist/stats.svg con las contribuciones del perfil (estilo V1TRO).

Lee el calendario público de GitHub (incluye las contribuciones privadas
anonimizadas cuando "Private contributions" está activo), así no depende
de servicios externos con caché.
Uso: python stats.py <usuario> <año_inicio> <archivo_salida>
"""
import datetime as dt
import re
import sys
import urllib.request

user, start_year, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
today = dt.date.today()

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def fetch(frm, to):
    url = f"https://github.com/users/{user}/contributions?from={frm}&to={to}"
    req = urllib.request.Request(url, headers={"User-Agent": "profile-stats"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")


days = {}
for year in range(start_year, today.year + 1):
    page = fetch(f"{year}-01-01", f"{year}-12-31")
    ids = dict(re.findall(r'data-date="(\d{4}-\d{2}-\d{2})" id="([^"]+)"', page))
    id2date = {v: k for k, v in ids.items()}
    for cid, text in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)', page):
        if cid not in id2date:
            continue
        m = re.match(r"\s*([\d,]+) contribution", text)
        days[id2date[cid]] = int(m.group(1).replace(",", "")) if m else 0

dates = sorted(d for d in days if dt.date.fromisoformat(d) <= today)
total = sum(days[d] for d in dates)
# misma ventana que el calendario de GitHub: hace un año, desde el domingo de esa semana
ya = today.replace(year=today.year - 1) if not (today.month == 2 and today.day == 29) else today - dt.timedelta(days=365)
ya -= dt.timedelta(days=(ya.weekday() + 1) % 7)
last_year = sum(days[d] for d in dates if d >= ya.isoformat())

# rachas
longest = (0, None, None)
run, run_start = 0, None
for d in dates:
    if days[d] > 0:
        if run == 0:
            run_start = d
        run += 1
        if run > longest[0]:
            longest = (run, run_start, d)
    else:
        run = 0
# racha actual: termina hoy, o ayer si hoy aún no hay contribuciones
cur, cur_start = 0, None
day = today if days.get(today.isoformat(), 0) > 0 else today - dt.timedelta(days=1)
while days.get(day.isoformat(), 0) > 0:
    cur += 1
    cur_start = day
    day -= dt.timedelta(days=1)


def fmt(d):
    d = dt.date.fromisoformat(d) if isinstance(d, str) else d
    return f"{d.day} {MESES[d.month - 1]} {d.year}"


def n(x):
    return f"{x:,}".replace(",", ".")


first = next((d for d in dates if days[d] > 0), dates[0])
cur_range = f"{fmt(cur_start)} – hoy" if cur else "sin racha activa"
long_range = f"{fmt(longest[1])} – {fmt(longest[2])}" if longest[0] else "—"

BG, CARD, LINE, PET = "#030707", "#061010", "#0B302D", "#025159"
NEON, WHITE, MUTED, DIM = "#26FFDF", "#EEF7F6", "#B9C9C8", "#5D6B6C"
MONO = "'Courier New',monospace"

panels = [
    ("TOTAL", n(total), f"desde {fmt(first)}"),
    ("ÚLTIMO AÑO", n(last_year), "contribuciones"),
    ("RACHA ACTUAL", f"{cur} días", cur_range),
    ("RACHA MÁS LARGA", f"{longest[0]} días", long_range),
]
W, PW = 1000, 235
g = []
for i, (lbl, val, sub) in enumerate(panels):
    x = 15 + i * (PW + 10)
    hl = i == 2
    g.append(f'''<g class="p" style="animation-delay:{i*0.15:.2f}s">
 <rect x="{x}" y="15" width="{PW}" height="150" rx="12" fill="{CARD}" stroke="{NEON if hl else LINE}"/>
 <text x="{x+PW/2}" y="50" text-anchor="middle" class="l">{lbl}</text>
 <text x="{x+PW/2}" y="105" text-anchor="middle" class="v" fill="{NEON if hl else WHITE}">{val}</text>
 <text x="{x+PW/2}" y="140" text-anchor="middle" class="s">{sub}</text>
</g>''')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="180" viewBox="0 0 {W} 180">
<style>
.l{{font-family:{MONO};font-size:12px;letter-spacing:3px;fill:{NEON}}}
.v{{font-family:{MONO};font-size:34px;font-weight:700}}
.s{{font-family:{MONO};font-size:11px;fill:{DIM}}}
.p{{opacity:0;animation:in .6s ease forwards}}@keyframes in{{to{{opacity:1}}}}
</style>
<rect x="0.5" y="0.5" width="{W-1}" height="179" rx="14" fill="{BG}" stroke="{PET}"/>
{''.join(g)}
</svg>'''
open(out, "w", encoding="utf-8").write(svg)
print(f"total={total} ultimo_ano={last_year} racha={cur} mas_larga={longest[0]}")
