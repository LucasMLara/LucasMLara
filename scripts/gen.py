"""Gerador do README de perfil do GitHub — identidade visual lucaslara.dev (ByLara).

Uso (na raiz do repo):  pip install fonttools brotli && python scripts/gen.py
Gera assets/*.svg (fontes Syne + DM Mono embutidas como WOFF2 subset) e README.md.
Para editar textos/projetos, mexa só no bloco CONTEÚDO abaixo e rode de novo.
"""
import base64, io, os, sys
from html import escape
from fontTools.ttLib import TTFont
from fontTools import subset

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.environ.get("FONT_DIR", os.path.join(HERE, "fonts"))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)  # raiz do repo
USER = "LucasMLara"

# ───────────────────────── IDENTIDADE (lucaslara.dev) ─────────────────────────
C = dict(
    bg="#06080F", surface="#0A0E19", surface2="#0E1424", chip="#111A2E",
    border="#1A2236", text="#F0F4FF", soft="#C9D3EA", muted="#8899BB",
    accent="#1E5FCC", accent2="#3575E8", green="#28C864",
)
LIGHT = dict(text="#0A0F1F", muted="#55627F", accent="#1E5FCC")

FONTS = {
    "display": "syne-latin-800-normal.woff2",
    "mono": "dm-mono-latin-400-normal.woff2",
    "monob": "dm-mono-latin-500-normal.woff2",
}

# ───────────────────────── CONTEÚDO ─────────────────────────
SITE = "https://lucaslara.dev"
LINKEDIN = "https://www.linkedin.com/in/lucasmlara"
EMAIL = "bylaradev@gmail.com"

STACK = [
    ("FRONT", ["React", "Next.js", "TypeScript", "Tailwind", "GSAP", "shadcn/ui", "Redux"]),
    ("IA & AUTOMAÇÃO", ["n8n", "Claude API", "OpenAI API", "Evolution API", "Agentes de IA"]),
    ("BACK & DADOS", ["Node.js", "Hono", "Drizzle ORM", "PostgreSQL", "Supabase", "Redis", "MongoDB"]),
    ("FERRAMENTAS", ["Git", "Claude Code", "Vercel", "Netlify", "Jest"]),
]

PROJECTS = [
    dict(slug="beaufy", name="BEAUFY", tag="SAAS · PRODUTO PRÓPRIO", art="calendar",
         url="https://www.beaufy.com.br/", cta="Ver produto",
         desc="SaaS multi-tenant para salões de beleza: agenda, comissões, fila por QR code e atendente virtual no WhatsApp com IA.",
         chips=["Next.js", "Hono", "Supabase", "n8n"]),
    dict(slug="teuller", name="TEULLER MORAES ADV", tag="SITE + BLOG · CLIENTE", art="browser",
         url="https://teuller.com.br", cta="Ver ao vivo",
         desc="Advogado que dependia só de indicação ganhou presença digital: site institucional e blog que ele mesmo publica.",
         chips=["HTML/CSS/JS", "SEO", "WhatsApp"]),
    dict(slug="mariana", name="INSTITUTO MARIANA MENEGARDO", tag="LANDING PAGE · CLIENTE", art="waitlist",
         url="https://institutomarianamenegardo.com.br", cta="Ver ao vivo",
         desc="Pré-lançamento de clínica de estética com lista VIP e WhatsApp. Fila de espera formada antes da inauguração.",
         chips=["GSAP", "HTML/CSS/JS", "Netlify"]),
    dict(slug="jazz", name="JAZZ LOURENÇO", tag="PORTFÓLIO · CLIENTE", art="theme",
         url="https://jazzlo.netlify.app/", cta="Ver ao vivo",
         desc="Landing com design system próprio, modo claro/escuro, PT/EN e um modal de case para cada cliente atendido.",
         chips=["Design System", "i18n", "Dark mode"]),
]

TITLES = {
    "sobre": ("SOBRE", "CÓDIGO QUE", "VIRA NEGÓCIO."),
    "stack": ("STACK", "COM O QUE", "EU CONSTRUO."),
    "projetos": ("PROJETOS", "COISAS QUE", "ESTÃO NO AR."),
    "atividade": ("ATIVIDADE", "COMMIT A", "COMMIT."),
    "contato": ("CONTATO", "BORA", "CONVERSAR?"),
}

# ───────────────────────── MOTOR ─────────────────────────
class Font:
    def __init__(self, path):
        self.path = path
        tt = TTFont(path)
        self.cmap, self.hmtx, self.upm = tt.getBestCmap(), tt["hmtx"], tt["head"].unitsPerEm

    def w(self, text, size, ls=0.0):
        adv = 0
        for ch in text:
            g = self.cmap.get(ord(ch))
            adv += self.hmtx[g][0] if g else self.upm * 0.6
        return adv / self.upm * size + ls * len(text)

F = {k: Font(os.path.join(FONT_DIR, v)) for k, v in FONTS.items()}
_cache = {}

def font_b64(key, chars):
    k = (key, "".join(sorted(chars)))
    if k not in _cache:
        tt = TTFont(F[key].path)
        opt = subset.Options(); opt.flavor = "woff2"; opt.layout_features = ["kern", "liga"]
        s = subset.Subsetter(opt); s.populate(text="".join(chars) + " "); s.subset(tt)
        tt.flavor = "woff2"; buf = io.BytesIO(); tt.save(buf)
        _cache[k] = base64.b64encode(buf.getvalue()).decode()
    return _cache[k]

KEYFRAMES = """
.a{transform-box:fill-box}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes twinkle{0%,100%{opacity:.15}50%{opacity:1}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.3)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes glow{0%,100%{opacity:.7}50%{opacity:1}}
@keyframes linegrow{0%{transform:scaleX(0)}35%,100%{transform:scaleX(1)}}
@keyframes fadein{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
@keyframes draw{0%{stroke-dashoffset:var(--l)}45%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:var(--l)}}
@keyframes swap0{0%{opacity:1}50%,100%{opacity:0}}
@keyframes swap1{0%{opacity:0}50%,100%{opacity:1}}
@keyframes seq{0%,6%{opacity:0;transform:translateY(5px)}14%,86%{opacity:1;transform:translateY(0)}100%{opacity:0}}
@keyframes slide{0%,45%{transform:translateX(0)}50%,95%{transform:translateX(18px)}100%{transform:translateX(0)}}
@keyframes fill{0%{transform:scaleX(.08)}80%,100%{transform:scaleX(1)}}
@keyframes scan{0%{transform:translateY(0);opacity:0}10%,90%{opacity:.6}100%{transform:translateY(150px);opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""

def anim(a, origin="center"):
    return f' class="a" style="animation:{a};transform-origin:{origin};"'

class SVG:
    def __init__(self, w, h):
        self.w, self.h, self.parts = w, h, []
        self.used = {k: set() for k in F}

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, t, font, size, fill, anchor="start", ls=0, extra=""):
        self.used[font].update(t)
        cls = font
        if 'class="a"' in extra:
            cls, extra = font + " a", extra.replace(' class="a"', "")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" fill="{fill}" '
                 f'text-anchor="{anchor}" letter-spacing="{ls}"{extra}>{escape(t)}</text>')

    def render(self):
        faces = "".join(
            f"@font-face{{font-family:'{k}';src:url(data:font/woff2;base64,{font_b64(k, u)}) format('woff2')}}"
            f".{k}{{font-family:'{k}',monospace}}"
            for k, u in self.used.items() if u)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}"><style>{faces}{KEYFRAMES}</style>\n'
                + "\n".join(self.parts) + "\n</svg>\n")

def dot(svg, cx, cy, r, fill, a=None):
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"' + (anim(a) if a else "") + "/>")

def arrow_ne(svg, x, y, color, s=8):  # ↗ desenhado (a fonte não tem o glifo)
    svg.add(f'<path d="M{x},{y+s} L{x+s},{y} M{x+2},{y} H{x+s} V{y+s-2}" fill="none" stroke="{color}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')

def wrap(text, font, size, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if F[font].w(t, size) <= maxw: cur = t
        else: lines.append(cur); cur = word
    return lines + [cur]

def fit(text, font, size, maxw, ls=0):
    w = F[font].w(text, size, ls)
    return size if w <= maxw else size * maxw / w

def save(name, svg):
    path = os.path.join(OUT, "assets", name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(svg.render())
    return path

def corners(svg, x0, y0, x1, y1, L=34, color=C["accent"]):
    svg.add(f'<path d="M{x0},{y0+L} V{y0} H{x0+L} M{x1},{y1-L} V{y1} H{x1-L}" fill="none" '
            f'stroke="{color}" stroke-width="2"' + anim("glow 3s ease-in-out infinite") + "/>")

# ───────────────────────── BANNER ─────────────────────────
def banner():
    W, H = 1000, 360
    s = SVG(W, H)
    s.add(f'''<defs>
<radialGradient id="g" cx="82%" cy="8%" r="70%"><stop offset="0" stop-color="{C['accent']}" stop-opacity=".42"/><stop offset=".5" stop-color="{C['accent']}" stop-opacity=".08"/><stop offset="1" stop-color="{C['bg']}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{C['text']}" stroke-opacity=".035"/></pattern>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['accent2']}" stop-opacity="0"/><stop offset=".5" stop-color="{C['accent2']}" stop-opacity=".5"/><stop offset="1" stop-color="{C['accent2']}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{C['bg']}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<rect width="{W}" height="{H}" fill="url(#g)"{anim("glow 5s ease-in-out infinite")}/>
<rect x="640" y="-150" width="1" height="150" fill="url(#beam)"{anim("scan 6s linear infinite")}/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{C['border']}"/>''')
    corners(s, 22, 22, W - 22, H - 22)
    for x, y, col, d in [(930, 120, C["accent2"], 0), (70, 322, C["accent2"], .4), (600, 46, C["text"], .8),
                         (960, 250, C["accent"], 1.2), (520, 330, C["accent2"], 1.6), (430, 74, C["text"], 2)]:
        s.add(f'<rect x="{x}" y="{y}" width="6" height="6" fill="{col}"' + anim(f"twinkle {2+d}s ease-in-out {d}s infinite") + "/>")

    # logo
    s.text(48, 64, "By", "display", 22, C["text"])
    s.text(48 + F["display"].w("By", 22), 64, "Lara", "display", 22, C["accent"])
    s.text(952, 60, "SERRA, ES · REMOTO", "mono", 11, C["muted"], "end", 1.5)

    # eyebrow
    s.add(f'<rect x="48" y="126" width="28" height="1.5" fill="{C["accent"]}"' + anim("linegrow 3s ease-out infinite alternate", "left") + "/>")
    pre = "OI, EU SOU "
    s.text(88, 131, pre, "mono", 13, C["muted"], ls=2)
    x2 = 88 + F["mono"].w(pre, 13, 2)
    s.text(x2, 131, "LUCAS LARA", "monob", 13, C["accent2"], ls=2)
    xc = x2 + F["monob"].w("LUCAS LARA", 13, 2) + 2
    s.add(f'<rect x="{xc:.1f}" y="120" width="8" height="14" fill="{C["accent2"]}"' + anim("blink 1.1s steps(1) infinite") + "/>")

    # headline
    maxw = 540
    sz = min(fit("FRONTEND", "display", 80, maxw), fit("DEVELOPER", "display", 80, maxw), fit("+ AUTOMAÇÃO", "display", 80, maxw))
    s.text(44, 214, "FRONTEND", "display", round(sz, 1), C["text"], extra=anim("fadein .9s ease-out both"))
    for i, (t, col) in enumerate([("DEVELOPER", C["text"]), ("+ AUTOMAÇÃO", C["accent2"])]):
        s.used["display"].update(t)
        s.add(f'<text x="44" y="296" class="display a" font-size="{sz:.1f}" fill="none" stroke="{col}" stroke-width="1.6" '
              f'stroke-dasharray="3200" style="--l:3200;animation:draw 7s ease-in-out {i*7}s infinite, swap{i} 14s steps(1) infinite both">{escape(t)}</text>')

    # coluna direita
    s.text(952, 180, "// DO COMPONENTE AO AGENTE DE IA", "mono", 11, C["accent2"], "end", 1.2)
    for i, line in enumerate(["React, Next.js e TypeScript no front.", "n8n + LLMs automatizando o resto.", "5 anos colocando produto no ar."]):
        s.text(952, 210 + i * 24, line, "mono", 14, C["soft"], "end")

    # pill
    label = "ABERTO A OPORTUNIDADES"
    pw = F["mono"].w(label, 10.5, 1.2) + 38
    px = 952 - pw
    s.add(f'<rect x="{px:.1f}" y="288" width="{pw:.1f}" height="28" rx="14" fill="{C["bg"]}" stroke="{C["green"]}" stroke-opacity=".55"/>')
    dot(s, px + 16, 302, 4, C["green"], "twinkle 1.8s ease-in-out infinite")
    s.text(px + 28, 306, label, "mono", 10.5, C["green"], ls=1.2)
    return save("banner.svg", s)

# ───────────────────────── TÍTULOS ─────────────────────────
def title(key, theme):
    label, l1, l2 = TITLES[key]
    pal = C if theme == "dark" else {**C, **LIGHT}
    s = SVG(1000, 150)
    s.add(f'<rect x="4" y="27" width="34" height="1.5" fill="{pal["accent"]}"' + anim("linegrow 2.4s ease-out infinite alternate", "left") + "/>")
    s.text(50, 32, "// " + label, "mono", 12, pal["accent"], ls=2)
    s.text(0, 92, l1, "display", 48, pal["text"], extra=anim("fadein .7s ease-out both"))
    s.text(0, 142, l2, "display", 48, pal["accent"], extra=anim("fadein .7s ease-out .25s both"))
    return save(f"titulo-{key}-{theme}.svg", s)

# ───────────────────────── STACK ─────────────────────────
def stack():
    W, pad, rowh, chip_h, gap = 1000, 28, 64, 32, 10
    label_w = 190
    rows = []
    for label, items in STACK:  # quebra em linhas se não couber
        lines, cur, x = [], [], 0
        for it in items:
            w = F["mono"].w(it, 13) + 30
            if x + w > W - pad * 2 - label_w and cur: lines.append(cur); cur, x = [], 0
            cur.append((it, w)); x += w + gap
        lines.append(cur); rows.append((label, lines))
    H = pad * 2 + sum(len(l) * (chip_h + 12) for _, l in rows) + (len(rows) - 1) * 22
    s = SVG(W, H)
    s.add(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{C["surface"]}" stroke="{C["border"]}"/>')
    y, n = pad, 0
    for r, (label, lines) in enumerate(rows):
        dot(s, pad + 4, y + chip_h / 2, 3.5, C["accent2"] if r % 2 == 0 else C["accent"])
        s.text(pad + 18, y + chip_h / 2 + 4, label, "mono", 11, C["muted"], ls=1.6)
        for line in lines:
            x = pad + label_w
            for it, w in line:
                hi = n % 7 == 0
                s.add(f'<g{anim(f"fadein .5s ease-out {n*0.05:.2f}s both")}>'
                      f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{chip_h}" rx="7" fill="{C["chip"]}" '
                      f'stroke="{C["accent"] if hi else C["border"]}" stroke-opacity="{.8 if hi else 1}"/></g>')
                s.text(x + w / 2, y + 21, it, "mono", 13, C["text"], "middle")
                x += w + gap; n += 1
            y += chip_h + 12
        if r < len(rows) - 1:
            s.add(f'<rect x="{pad}" y="{y+4}" width="{W-pad*2}" height="1" fill="{C["border"]}"/>')
            y += 22
    return save("stack.svg", s)

# ───────────────────────── CARDS DE PROJETO ─────────────────────────
def art_calendar(s):
    days = ["SEG", "TER", "QUA", "QUI", "SEX"]
    for i, d in enumerate(days):
        x = 44 + i * 62
        s.text(x + 25, 48, d, "mono", 9, C["muted"], "middle", 1)
        for j in range(4):
            s.add(f'<rect x="{x}" y="{58+j*24}" width="50" height="20" rx="4" fill="{C["surface2"]}"/>')
    slots = [(0, 0, 1), (1, 1, 2), (2, 0, 1), (3, 2, 1), (0, 2, 2), (4, 1, 1), (2, 3, 1), (1, 3, 1)]
    for k, (i, j, h) in enumerate(slots):
        col = [C["accent"], C["accent2"], "#5B8DEF"][k % 3]
        s.add(f'<rect x="{44+i*62}" y="{58+j*24}" width="50" height="{20+(h-1)*24}" rx="4" fill="{col}" fill-opacity=".85"'
              + anim(f"seq 8s ease-out {k*0.6:.1f}s infinite") + "/>")
    s.add(f'<g{anim("bob 3s ease-in-out infinite")}><rect x="268" y="128" width="112" height="28" rx="14" fill="{C["bg"]}" stroke="{C["green"]}" stroke-opacity=".7"/>')
    s.add(f'<path d="M281,142 l4,4 l8,-8" fill="none" stroke="{C["green"]}" stroke-width="2" stroke-linecap="round"/>')
    s.text(300, 146, "confirmado", "mono", 10, C["green"]); s.add("</g>")

def art_browser(s):
    s.add(f'<rect x="20" y="34" width="340" height="132" rx="-12" fill="{C["surface2"]}" stroke="{C["border"]}"/>')
    for i, c in enumerate(["#3A4560", "#3A4560", "#3A4560"]): dot(s, 34 + i * 12, 48, 3.5, c)
    s.add(f'<rect x="76" y="40" width="200" height="16" rx="-12" fill="{C["bg"]}"/>')
    s.text(86, 52, "teuller.com.br", "mono", 9, C["muted"])
    s.add(f'<rect x="36" y="70" width="170" height="14" rx="-17" fill="{C["text"]}"' + anim("linegrow 4s ease-out infinite alternate", "left") + "/>")
    s.add(f'<rect x="36" y="90" width="110" height="8" rx="-17" fill="{C["muted"]}" fill-opacity=".5"/>')
    for k in range(3):
        y = 108 + k * 18
        s.add(f'<g{anim(f"seq 6s ease-out {k*0.5:.1f}s infinite")}><rect x="36" y="{y}" width="12" height="12" rx="-18" fill="{C["accent"]}"/>'
              f'<rect x="56" y="{y+2}" width="{150-k*24}" height="8" rx="-17" fill="{C["soft"]}" fill-opacity=".55"/></g>')
    s.add(f'<rect x="242" y="70" width="100" height="80" rx="-14" fill="{C["accent"]}" fill-opacity=".18" stroke="{C["accent"]}" stroke-opacity=".5"/>')
    s.text(292, 114, "BLOG", "display", 14, C["accent2"], "middle")

def art_waitlist(s):
    s.text(44, 48, "LISTA VIP", "mono", 10, C["muted"], ls=1.5)
    for k in range(4):
        y = 60 + k * 24
        s.add(f'<g{anim(f"seq 7s ease-out {k*0.7:.1f}s infinite")}>')
        dot(s, 54, y + 8, 7, [C["accent"], C["accent2"], "#5B8DEF", C["accent"]][k])
        s.add(f'<rect x="70" y="{y+4}" width="{120-k*14}" height="8" rx="3" fill="{C["soft"]}" fill-opacity=".55"/></g>')
    s.text(236, 48, "FILA DE ESPERA", "mono", 10, C["muted"], ls=1.5)
    s.add(f'<rect x="236" y="62" width="130" height="10" rx="5" fill="{C["surface2"]}"/>')
    s.add(f'<rect x="236" y="62" width="130" height="10" rx="5" fill="{C["green"]}"' + anim("fill 7s ease-out infinite", "left") + "/>")
    s.add(f'<g{anim("bob 3s ease-in-out infinite")}><rect x="236" y="96" width="130" height="44" rx="10" fill="{C["bg"]}" stroke="{C["green"]}" stroke-opacity=".6"/>')
    s.text(250, 116, "WHATSAPP", "mono", 9, C["green"], ls=1.2)
    s.text(250, 132, "pré-lançamento", "mono", 10, C["soft"]); s.add("</g>")

def art_theme(s):
    for i, (bg, fg, a) in enumerate([(C["bg"], C["text"], "swap0"), ("#EEF2FB", "#0A0F1F", "swap1")]):
        s.add(f'<g style="animation:{a} 8s steps(1) infinite both">'
              f'<rect x="40" y="34" width="230" height="132" rx="8" fill="{bg}" stroke="{C["border"]}"/>'
              f'<rect x="56" y="56" width="120" height="14" rx="3" fill="{fg}"/>'
              f'<rect x="56" y="78" width="160" height="8" rx="3" fill="{fg}" fill-opacity=".35"/>'
              f'<rect x="56" y="92" width="130" height="8" rx="3" fill="{fg}" fill-opacity=".35"/>'
              f'<rect x="56" y="116" width="64" height="30" rx="5" fill="{C["accent"]}"/>'
              f'<rect x="128" y="116" width="64" height="30" rx="5" fill="{fg}" fill-opacity=".12"/></g>')
    s.add(f'<rect x="292" y="52" width="40" height="22" rx="11" fill="{C["surface2"]}" stroke="{C["border"]}"/>')
    s.add(f'<circle cx="303" cy="63" r="7" fill="{C["accent2"]}"' + anim("slide 8s ease-in-out infinite") + "/>")
    for i, (t, a) in enumerate([("PT", "swap0"), ("EN", "swap1")]):
        s.used["monob"].update(t)
        s.add(f'<text x="312" y="112" class="monob" font-size="18" fill="{C["text"]}" text-anchor="middle" '
              f'style="animation:{a} 4s steps(1) infinite both">{t}</text>')
    s.text(312, 134, "i18n", "mono", 9, C["muted"], "middle", 1)

ARTS = dict(calendar=art_calendar, browser=art_browser, waitlist=art_waitlist, theme=art_theme)

def card(p):
    W, H = 420, 470
    s = SVG(W, H)
    s.add(f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="20" fill="{C["surface"]}" stroke="{C["border"]}" stroke-width="1.5"/>')
    s.add(f'<svg x="20" y="20" width="380" height="180" overflow="hidden"><rect width="380" height="180" rx="12" fill="{C["bg"]}"/>'
          f'<rect width="380" height="180" rx="12" fill="none" stroke="{C["border"]}"/>')
    inner = SVG(0, 0); inner.used = s.used; ARTS[p["art"]](inner)
    s.parts += inner.parts
    s.add("</svg>")
    # selo "no ar"
    s.add(f'<rect x="318" y="28" width="74" height="22" rx="11" fill="{C["bg"]}" stroke="{C["green"]}" stroke-opacity=".6"/>')
    dot(s, 332, 39, 3.5, C["green"], "twinkle 2s ease-in-out infinite")
    s.text(342, 43, "no ar", "mono", 10, C["green"])

    s.text(22, 232, p["tag"], "mono", 10, C["accent2"], ls=1.5)
    s.text(22, 266, p["name"], "display", round(fit(p["name"], "display", 28, 376), 1), C["text"])
    for i, line in enumerate(wrap(p["desc"], "mono", 12.5, 376)):
        s.text(22, 296 + i * 21, line, "mono", 12.5, C["muted"])
    x = 22
    for ch in p["chips"]:
        w = F["mono"].w(ch, 11) + 18
        s.add(f'<rect x="{x:.1f}" y="378" width="{w:.1f}" height="24" rx="5" fill="{C["chip"]}"/>')
        s.text(x + w / 2, 394, ch, "mono", 11, C["text"], "middle"); x += w + 8
    bw = F["monob"].w(p["cta"], 12.5) + 52
    s.add(f'<rect x="22" y="420" width="{bw:.1f}" height="32" rx="6" fill="{C["accent"]}"/>')
    s.text(40, 441, p["cta"], "monob", 12.5, C["text"])
    arrow_ne(s, 40 + F["monob"].w(p["cta"], 12.5) + 10, 431, C["text"])
    return save(f"projeto-{p['slug']}.svg", s)

# ───────────────────────── README ─────────────────────────
def pic(key, alt):
    base = "assets/titulo-" + key
    return (f'<picture>\n  <source media="(prefers-color-scheme: light)" srcset="{base}-light.svg" />\n'
            f'  <img src="{base}-dark.svg" width="100%" alt="{alt}" />\n</picture>')

def readme():
    cards = ""
    for i in range(0, len(PROJECTS), 2):
        pair = PROJECTS[i:i + 2]
        cards += '<p align="center">\n' + "\n".join(
            f'  <a href="{p["url"]}"><img src="assets/projeto-{p["slug"]}.svg" width="49%" alt="{p["name"].title()}" /></a>'
            for p in pair) + "\n</p>\n"
    snake = f"https://raw.githubusercontent.com/{USER}/{USER}/output"
    return f'''<div align="center">

<a href="{SITE}"><img src="assets/banner.svg" width="100%" alt="Lucas Lara · Frontend Developer + IA e automação" /></a>

</div>

<br/>

{pic("sobre", "Sobre")}

```typescript
const lucas = {{
  role: "Frontend / Full Stack Developer",
  stack: ["React", "Next.js", "TypeScript", "Tailwind", "GSAP"],
  automation: ["n8n", "LLMs", "agentes de IA no WhatsApp"],
  building: ["Beaufy", "ByLara"],
  studying: "Engenharia de IA: Python, RAG e agentes",
  basedIn: "Serra, ES · remoto",
  offline: ["pai", "gamer"],
  mindset: "Resolver problema de mercado, não só entregar código.",
}};
```

{pic("stack", "Stack")}

<img src="assets/stack.svg" width="100%" alt="React, Next.js, TypeScript, n8n, Supabase e mais" />

<br/><br/>

<a href="{SITE}/#projetos">{pic("projetos", "Projetos")}</a>

{cards}
<br/>

{pic("atividade", "Atividade")}

<picture>
  <source media="(prefers-color-scheme: light)" srcset="{snake}/github-snake.svg" />
  <img src="{snake}/github-snake-dark.svg" width="100%" alt="cobrinha comendo o gráfico de contribuições" />
</picture>

<br/>

{pic("contato", "Contato")}

<p align="center">
  <a href="{SITE}"><b>lucaslara.dev</b></a> &nbsp;·&nbsp;
  <a href="{LINKEDIN}"><b>linkedin</b></a> &nbsp;·&nbsp;
  <a href="mailto:{EMAIL}"><b>{EMAIL}</b></a>
</p>
'''

SNAKE_WF = f"""name: cobrinha

on:
  schedule:
    - cron: "0 6 * * *"   # todo dia, 03h de Brasília
  workflow_dispatch:
  push:
    branches: [main]

permissions:
  contents: write

jobs:
  generate:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: Platane/snk@v3
        with:
          github_user_name: ${{{{ github.repository_owner }}}}
          outputs: |
            dist/github-snake.svg?color_snake=#1E5FCC&color_dots=#EEF2FB,#B9CCF3,#7FA3EC,#3575E8,#1E5FCC
            dist/github-snake-dark.svg?palette=github-dark&color_snake=#3575E8&color_dots=#0E1424,#13306B,#1A4BA8,#1E5FCC,#5B8DEF

      - uses: crazy-max/ghaction-github-pages@v4
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{{{ secrets.GITHUB_TOKEN }}}}
"""

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner(); stack()
    for k in TITLES:
        title(k, "dark"); title(k, "light")
    for p in PROJECTS: card(p)
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f: f.write(readme())
    wf = os.path.join(OUT, ".github", "workflows", "snake.yml")
    os.makedirs(os.path.dirname(wf), exist_ok=True)
    with open(wf, "w", encoding="utf-8") as f: f.write(SNAKE_WF)
    for root, _, files in os.walk(OUT):
        for fn in sorted(files):
            p = os.path.join(root, fn); print(f"{os.path.getsize(p)/1024:7.1f} KB  {os.path.relpath(p, OUT)}")
