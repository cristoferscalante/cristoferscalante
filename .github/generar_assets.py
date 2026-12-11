# Genera los SVG del README de perfil de GitHub de cristoferscalante (estilo V1TRO)
import re, os, sys, html

OUT = sys.argv[1]
ICONS = sys.argv[2]
LOGO = sys.argv[3]
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)

BG = "#030707"; CARD = "#061010"; LINE = "#0B302D"; PET = "#025159"
NEON = "#26FFDF"; WHITE = "#EEF7F6"; MUTED = "#B9C9C8"; DIM = "#5D6B6C"
MONO = "'Courier New',monospace"

def w(name, s):
    with open(os.path.join(OUT, "assets", name), "w", encoding="utf-8") as f:
        f.write(s)

def icon_path(slug):
    s = open(os.path.join(ICONS, slug + ".svg"), encoding="utf-8").read()
    return re.search(r'<path d="([^"]+)"', s).group(1)

def typing_steps(n, x0, cw):
    vals = ";".join(str(round(i * cw)) for i in range(n + 1))
    kt = ";".join(f"{i/n:.4f}" for i in range(n + 1))
    cur = ";".join(str(round(x0 + i * cw + 4)) for i in range(n + 1))
    return vals, kt, cur

# ---------------------------------------------------------------- header
name = "CRISTOFER BOLAÑOS SCALANTE"
cw = 20.4  # ancho aprox. de un caracter Courier 34px
vals, kt, cur = typing_steps(len(name), 60, cw)
full = round(len(name) * cw)

# red neuronal animada (derecha)
layers = [[-60, 0, 60], [-90, -30, 30, 90], [-60, 0, 60], [0]]
xs = [-120, -45, 30, 105]
nodes = [(xs[i], y) for i, L in enumerate(layers) for y in L]
edges = []
for i in range(len(layers) - 1):
    for a in layers[i]:
        for b in layers[i + 1]:
            edges.append(((xs[i], a), (xs[i + 1], b)))
net = []
for k, ((x1, y1), (x2, y2)) in enumerate(edges):
    net.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{PET}" stroke-width="1"/>')
pulses = []
for k, ((x1, y1), (x2, y2)) in enumerate(edges):
    if k % 3: continue
    d = 1.6 + (k % 5) * 0.25
    pulses.append(f'<circle r="2.4" fill="{NEON}"><animateMotion path="M{x1} {y1} L{x2} {y2}" dur="{d:.2f}s" begin="{(k*0.17)%2:.2f}s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values="0;1;1;0" dur="{d:.2f}s" begin="{(k*0.17)%2:.2f}s" repeatCount="indefinite"/></circle>')
nd = []
for k, (x, y) in enumerate(nodes):
    last = (x == xs[-1])
    r = 9 if last else 6
    nd.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BG}" stroke="{NEON}" stroke-width="1.5">'
              f'<animate attributeName="fill" values="{BG};{PET};{BG}" dur="2.4s" begin="{k*0.2:.1f}s" repeatCount="indefinite"/></circle>')
header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300">
  <defs>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{LINE}"/></pattern>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B302D"/><stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="#000"/></linearGradient>
    <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NEON}" stop-opacity="0"/><stop offset="1" stop-color="{NEON}" stop-opacity=".07"/></linearGradient>
    <clipPath id="reveal"><rect x="60" y="88" height="60" width="0"><animate attributeName="width" dur="2.4s" begin="0.4s" fill="freeze" calcMode="discrete" values="{vals}" keyTimes="{kt}"/></rect></clipPath>
  </defs>
  <rect width="1000" height="300" rx="14" fill="url(#bg)"/>
  <rect width="1000" height="300" rx="14" fill="url(#dots)"/>
  <rect x="0.5" y="0.5" width="999" height="299" rx="14" fill="none" stroke="{PET}"/>
  <g stroke="{NEON}" stroke-width="2" fill="none">
    <path d="M24 48 V24 H48"/><path d="M952 24 H976 V48"/><path d="M24 252 V276 H48"/><path d="M976 252 V276 H952"/>
  </g>
  <rect x="0" y="-60" width="1000" height="60" fill="url(#scan)"><animate attributeName="y" from="-60" to="300" dur="4.5s" repeatCount="indefinite"/></rect>
  <text x="60" y="66" font-family="{MONO}" font-size="13" fill="{NEON}" letter-spacing="3" opacity=".8">&gt; boot --user cristoferscalante --role CTO@V1TR0</text>
  <g clip-path="url(#reveal)">
    <text x="60" y="130" font-family="{MONO}" font-weight="700" font-size="34" fill="{WHITE}">{name}</text>
  </g>
  <rect x="64" y="104" width="16" height="32" fill="{NEON}">
    <animate attributeName="x" dur="2.4s" begin="0.4s" fill="freeze" calcMode="discrete" values="{cur}" keyTimes="{kt}"/>
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
  <line x1="60" y1="158" x2="60" y2="158" stroke="{NEON}" stroke-width="1"><animate attributeName="x2" from="60" to="{60+full}" dur="1.2s" begin="2.9s" fill="freeze"/></line>
  <g font-family="{MONO}" font-size="16" fill="{MUTED}" opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.8s" begin="3.2s" fill="freeze"/>
    <text x="60" y="194">Full Stack · Infraestructura &amp; DevOps · IA para empresas · CTO</text>
    <text x="60" y="224" font-size="13" fill="{NEON}" font-style="italic">Construyo sistemas completos: del código al servidor, con IA integrada.</text>
    <text x="60" y="258" font-size="11" fill="{DIM}" letter-spacing="3">COLOMBIA · V1TR0 · EST. CODE</text>
  </g>
  <g transform="translate(850,150)">
    {''.join(net)}
    {''.join(pulses)}
    {''.join(nd)}
    <text x="105" y="4" text-anchor="middle" font-family="{MONO}" font-size="8" font-weight="700" fill="{NEON}">AI</text>
  </g>
</svg>'''
w("header.svg", header)

# ---------------------------------------------------------------- divider
w("divider.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="24" viewBox="0 0 1000 24">
  <defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{NEON}" stop-opacity="0"/><stop offset=".5" stop-color="{NEON}" stop-opacity=".9"/><stop offset="1" stop-color="{NEON}" stop-opacity="0"/></linearGradient></defs>
  <line x1="0" y1="12" x2="1000" y2="12" stroke="{LINE}"/>
  <rect x="-300" y="11" width="300" height="2" fill="url(#g)"><animate attributeName="x" from="-300" to="1000" dur="3.5s" repeatCount="indefinite"/></rect>
  <rect x="492" y="4" width="11" height="11" transform="rotate(45 497.5 9.5) translate(0 2)" fill="{BG}" stroke="{NEON}"/>
</svg>''')

# ---------------------------------------------------------------- about (terminal TS)
def t(x): return html.escape(x, quote=False)
lines = [
    ('c', '$ npx tsx sobre_mi.ts'),
    None,
    ('raw', f'<tspan class="k">const</tspan> cristofer = {{'),
    ('raw', f'  rol:      [<tspan class="s">"Full Stack Developer"</tspan>, <tspan class="s">"DevOps"</tspan>, <tspan class="s">"CTO"</tspan>],'),
    ('raw', f'  infra:    [<tspan class="s">"VPS Linux"</tspan>, <tspan class="s">"Docker"</tspan>, <tspan class="s">"Nginx"</tspan>, <tspan class="s">"CI/CD"</tspan>],'),
    ('raw', f'  ia:       <tspan class="s">"agentes y automatización para empresas"</tspan>,'),
    ('raw', f'  empresa:  <tspan class="s">"V1TR0 — cofundador y CTO"</tspan>,'),
    ('raw', f'  construye: [<tspan class="s">"SaaS"</tspan>, <tspan class="s">"sistemas"</tspan>, <tspan class="s">"IoT"</tspan>],'),
    ('raw', f'  stack:    <tspan class="s">"TypeScript + Python"</tspan>,'),
    ('raw', f'  base:     <tspan class="s">"Colombia"</tspan>,'),
    ('raw', '};'),
    ('c', '// código → servidor → IA en producción → negocio que escala'),
]
rows = []; y = 76; delay = 0.2
for ln in lines:
    if ln is None: y += 8; continue
    kind, txt = ln
    body = f'<tspan class="c">{t(txt)}</tspan>' if kind == 'c' else txt
    rows.append(f'<text class="l" x="30" y="{y}" style="animation-delay:{delay:.1f}s">{body}</text>')
    y += 24; delay += 0.4
chip_traces = []
for i, (dx, dy, ex, ey) in enumerate([(-40,-20,-95,-20),(-40,0,-110,0),(-40,20,-95,20),(40,-20,95,-20),(40,0,110,0),(40,20,95,20),(-20,-40,-20,-95),(0,-40,0,-105),(20,-40,20,-95),(-20,40,-20,95),(0,40,0,105),(20,40,20,95)]):
    chip_traces.append(f'<path d="M{dx} {dy} L{ex} {ey}" stroke="{PET}" stroke-width="2"/><circle cx="{ex}" cy="{ey}" r="3.5" fill="{BG}" stroke="{NEON}"/>'
                       f'<circle r="2.5" fill="{NEON}"><animateMotion path="M{ex} {ey} L{dx} {dy}" dur="1.8s" begin="{i*0.15:.2f}s" repeatCount="indefinite"/></circle>')
about = f'''<svg xml:space="preserve" xmlns="http://www.w3.org/2000/svg" width="1000" height="344" viewBox="0 0 1000 344">
  <style>
    .l{{white-space:pre;font-family:{MONO};font-size:15px;fill:{MUTED};opacity:0;animation:in .4s ease forwards}}
    .k{{fill:{NEON};font-weight:700}}.c{{fill:{DIM}}}.s{{fill:{WHITE}}}
    @keyframes in{{to{{opacity:1}}}}
    .cur{{opacity:0;animation:in .1s 4.4s forwards, blink 1s 4.5s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
  </style>
  <rect x="0.5" y="0.5" width="999" height="343" rx="12" fill="{BG}" stroke="{PET}"/>
  <path d="M0.5 40 H999.5" stroke="{LINE}"/>
  <g fill="none" stroke="{NEON}" opacity=".7"><circle cx="24" cy="20" r="6"/><circle cx="44" cy="20" r="6"/><circle cx="64" cy="20" r="6"/></g>
  <text x="500" y="25" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{DIM}">cristofer@v1tr0 — ~/sobre_mi.ts</text>
  {''.join(rows)}
  <rect class="cur" x="30" y="{y-14}" width="10" height="18" fill="{NEON}"/>
  <g transform="translate(845,192)">
    {''.join(chip_traces)}
    <rect x="-42" y="-42" width="84" height="84" rx="10" fill="{CARD}" stroke="{NEON}" stroke-width="2"/>
    <rect x="-30" y="-30" width="60" height="60" rx="6" fill="none" stroke="{PET}"/>
    <text x="0" y="9" text-anchor="middle" font-family="{MONO}" font-size="24" font-weight="700" fill="{NEON}">AI<animate attributeName="opacity" values="1;.35;1" dur="2s" repeatCount="indefinite"/></text>
  </g>
</svg>'''
w("about.svg", about)

# ---------------------------------------------------------------- stack
cats = [
    ("IA Y AUTOMATIZACIÓN", [("openai","OpenAI"),("anthropic","Claude"),("googlegemini","Gemini"),("langchain","LangChain"),("n8n","n8n"),("python","Python"),("telegram","Bots")]),
    ("FRONTEND", [("nextdotjs","Next.js"),("react","React"),("typescript","TypeScript"),("tailwindcss","Tailwind"),("threedotjs","Three.js"),("framer","Motion"),("gsap","GSAP"),("astro","Astro")]),
    ("BACKEND Y DATOS", [("fastapi","FastAPI"),("nodedotjs","Node.js"),("postgresql","Postgres"),("mongodb","MongoDB"),("redis","Redis"),("drizzle","Drizzle"),("springboot","Spring"),("php","PHP")]),
    ("DEVOPS E INFRAESTRUCTURA", [("docker","Docker"),("nginx","Nginx"),("ubuntu","Linux VPS"),("githubactions","Actions"),("vercel","Vercel"),("playwright","Playwright"),("git","Git"),("pwa","PWA")]),
    ("SEO, CMS Y E-COMMERCE", [("googlesearchconsole","Search C."),("googleanalytics","Analytics"),("wordpress","WordPress"),("woocommerce","WooComm."),("mdx","MDX Blog")]),
]
TS, GAP, X0 = 104, 14, 35
parts = []; y = 0; n = 0
for label, items in cats:
    parts.append(f'<text x="{X0}" y="{y+24}" class="lbl">{t(label)}</text><line x1="{X0}" y1="{y+34}" x2="965" y2="{y+34}" stroke="{LINE}"/>')
    ty = y + 48
    for i, (slug, nm) in enumerate(items):
        x = X0 + i * (TS + GAP)
        d = icon_path(slug)
        sc = 1.6; ox = x + (TS - 24*sc)/2; oy = ty + 18
        parts.append(f'''<g class="tile" style="animation-delay:{n*0.05:.2f}s">
 <rect x="{x}" y="{ty}" width="{TS}" height="{TS}" rx="12" fill="{CARD}" stroke="{LINE}"/>
 <rect x="{x}" y="{ty}" width="{TS}" height="{TS}" rx="12" fill="none" stroke="{NEON}" class="edge" style="animation-delay:{(n*0.37)%4.2:.2f}s"/>
 <path transform="translate({ox:.1f},{oy:.1f}) scale({sc})" d="{d}" fill="{NEON}"/>
 <text x="{x+TS/2}" y="{ty+TS-14}" text-anchor="middle" class="nm">{t(nm)}</text>
</g>''')
        n += 1
    y = ty + TS + 22
H = y
stack = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{H}" viewBox="0 0 1000 {H}">
<style>
.lbl{{font-family:{MONO};font-size:12px;letter-spacing:3px;fill:{NEON}}}
.nm{{font-family:{MONO};font-size:12px;font-weight:700;fill:{WHITE}}}
.tile{{opacity:0;animation:in .6s ease forwards}}@keyframes in{{from{{opacity:0}}to{{opacity:1}}}}
.edge{{opacity:0;animation:edge 4.2s ease-in-out infinite}}@keyframes edge{{0%,100%{{opacity:0}}12%{{opacity:.95}}30%{{opacity:0}}}}
</style>
{''.join(parts)}
</svg>'''
w("stack.svg", stack)

# ---------------------------------------------------------------- productos
prods = [
    ("01", "V1TR0 POS", "SaaS de punto de venta móvil", ["Facturación electrónica DIAN", "PWA offline · lector QR", "Multi-negocio"], "pos.v1tr0.com", ["React", "FastAPI", "Postgres"]),
    ("02", "TecnoCrypter", "Ciberseguridad con IA", ["67 herramientas gratuitas", "Auditoría web con IA", "Guía antifraude certificada"], "tecnocrypter.com", ["Next.js", "Claude", "Gemini"]),
    ("03", "v1tr0.com", "Agencia de software e IA", ["Web 3D y animaciones", "Panel de clientes", "Blog SEO automatizado"], "v1tr0.com", ["Next.js", "Three.js", "Drizzle"]),
    ("04", "Agentes IA", "Bots y asistentes", ["Bot de Telegram con IA", "Transcripciones con LLM", "RAG con LangChain"], "t.me/V1tr0", ["Node.js", "OpenAI", "Mongo"]),
    ("05", "Automatización", "Flujos que trabajan solos", ["Orquestación con n8n", "Contenido SEO diario", "Integraciones y webhooks"], "n8n · v1tr0", ["n8n", "Docker", "Python"]),
    ("06", "Hardware e IoT", "Sensores de largo alcance", ["Redes LoRa", "Telemetría en tiempo real", "Equipos bajo pedido"], "v1tr0.com", ["LoRa", "IoT", "Dashboards"]),
]
cards = []
CW, CH = 310, 196
for i, (num, title, sub, feats, url, chips) in enumerate(prods):
    x = 15 + (i % 3) * (CW + 15); y = 10 + (i // 3) * (CH + 18)
    fl = "".join(f'<text x="{x+22}" y="{y+96+j*20}" class="ft"><tspan fill="{NEON}">▸</tspan> {t(f)}</text>' for j, f in enumerate(feats))
    cx = x + 22; ch = []
    for c in chips:
        cwid = len(c) * 7.2 + 16
        ch.append(f'<rect x="{cx}" y="{y+CH-38}" width="{cwid:.0f}" height="20" rx="10" fill="none" stroke="{PET}"/><text x="{cx+cwid/2:.0f}" y="{y+CH-24}" text-anchor="middle" class="chip">{t(c)}</text>')
        cx += cwid + 6
    cards.append(f'''<g class="card" style="animation-delay:{i*0.15:.2f}s">
 <rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="12" fill="{CARD}" stroke="{LINE}"/>
 <rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="12" fill="none" stroke="{NEON}" class="edge" style="animation-delay:{i*0.7:.1f}s"/>
 <text x="{x+22}" y="{y+34}" class="num">{num}</text>
 <text x="{x+54}" y="{y+34}" class="tt">{t(title)}</text>
 <text x="{x+22}" y="{y+60}" class="sb">{t(sub)}</text>
 <line x1="{x+22}" y1="{y+72}" x2="{x+CW-22}" y2="{y+72}" stroke="{LINE}"/>
 {fl}
 {''.join(ch)}
 <text x="{x+CW-22}" y="{y+34}" text-anchor="end" class="url">{t(url)}</text>
</g>''')
PH = 10 + 2 * CH + 18 + 10
prod = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{PH}" viewBox="0 0 1000 {PH}">
<style>
.num{{font-family:{MONO};font-size:14px;font-weight:700;fill:{NEON}}}
.tt{{font-family:{MONO};font-size:17px;font-weight:700;fill:{WHITE}}}
.sb{{font-family:{MONO};font-size:12px;fill:{MUTED};letter-spacing:1px}}
.ft{{font-family:{MONO};font-size:12.5px;fill:{MUTED}}}
.chip{{font-family:{MONO};font-size:11px;fill:{NEON}}}
.url{{font-family:{MONO};font-size:10px;fill:{DIM}}}
.card{{opacity:0;animation:in .7s ease forwards}}@keyframes in{{from{{opacity:0}}to{{opacity:1}}}}
.edge{{opacity:0;animation:edge 4.2s ease-in-out infinite}}@keyframes edge{{0%,100%{{opacity:0}}15%{{opacity:.9}}35%{{opacity:0}}}}
</style>
{''.join(cards)}
</svg>'''
w("productos.svg", prod)

# ---------------------------------------------------------------- flujo de trabajo
steps = [("IDEA", "descubrimiento"), ("DISEÑO", "UX · arquitectura"), ("CÓDIGO", "full-stack"), ("IA", "agentes · LLM"), ("SEO", "Google · contenido"), ("ESCALA", "VPS · Docker")]
sx = [80 + i * 168 for i in range(6)]
nodesf = []
for i, (a, b) in enumerate(steps):
    x = sx[i]
    nodesf.append(f'''<g><circle cx="{x}" cy="70" r="30" fill="{CARD}" stroke="{PET}" stroke-width="2"/>
<circle cx="{x}" cy="70" r="30" fill="none" stroke="{NEON}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="4.8s" begin="{i*0.8:.1f}s" repeatCount="indefinite"/></circle>
<text x="{x}" y="75" text-anchor="middle" class="n">{i+1:02d}</text>
<text x="{x}" y="126" text-anchor="middle" class="a">{t(a)}</text>
<text x="{x}" y="146" text-anchor="middle" class="b">{t(b)}</text></g>''')
flow = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170">
<style>.n{{font-family:{MONO};font-size:15px;font-weight:700;fill:{NEON}}}.a{{font-family:{MONO};font-size:14px;font-weight:700;fill:{WHITE};letter-spacing:2px}}.b{{font-family:{MONO};font-size:11px;fill:{DIM}}}</style>
<rect x="0.5" y="0.5" width="999" height="169" rx="12" fill="{BG}" stroke="{LINE}"/>
<line x1="{sx[0]}" y1="70" x2="{sx[-1]}" y2="70" stroke="{PET}" stroke-width="2" stroke-dasharray="4 6"/>
<circle r="5" fill="{NEON}"><animateMotion path="M{sx[0]} 70 L{sx[-1]} 70" dur="4.8s" repeatCount="indefinite"/></circle>
{''.join(nodesf)}
</svg>'''
w("flujo.svg", flow)

# ---------------------------------------------------------------- footer con logo
logo = open(LOGO, encoding="utf-8").read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', logo, re.S).group(1)
inner = re.sub(r'<title>.*?</title>', '', inner)
footer = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="150" viewBox="0 0 1000 150">
  <defs><linearGradient id="fb" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".5" stop-color="#0B302D"/><stop offset="1" stop-color="#000"/></linearGradient></defs>
  <rect x="0.5" y="0.5" width="999" height="149" rx="14" fill="url(#fb)" stroke="{PET}"/>
  <g transform="translate(60,22) scale(0.29)">{inner}</g>
  <text x="940" y="62" text-anchor="end" font-family="{MONO}" font-size="15" font-weight="700" fill="{WHITE}">¿Tienes un proyecto en mente?</text>
  <text x="940" y="88" text-anchor="end" font-family="{MONO}" font-size="13" fill="{NEON}">t.me/V1tr0  ·  v1tr0.com</text>
  <text x="940" y="114" text-anchor="end" font-family="{MONO}" font-size="10" fill="{DIM}" letter-spacing="3">SOFTWARE · INTELIGENCIA ARTIFICIAL · SEO · IOT</text>
</svg>'''
w("footer.svg", footer)
print("ok", H, PH)
