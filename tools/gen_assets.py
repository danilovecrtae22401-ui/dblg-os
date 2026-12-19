#!/usr/bin/env python3
"""Gera todos os assets DBLG em SVG (sem imagens externas, sem fotos reais)."""
import random, os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "config/includes.chroot/usr/share/dblg"
os.makedirs(OUT, exist_ok=True)
BG, RED, AMB, CY = "#0a0c10", "#b30000", "#f5a623", "#00e5ff"
random.seed(1337)

def hat(cx, cy, s=1.0, col=BG, band=RED):
    # chapéu de detetive/mentalista estilizado (fedora)
    return f'''<g transform="translate({cx},{cy}) scale({s})">
 <ellipse cx="0" cy="22" rx="78" ry="12" fill="{col}" stroke="{AMB}" stroke-width="2"/>
 <path d="M-46 22 C-46 -34 -30 -48 0 -48 C30 -48 46 -34 46 22 Z" fill="{col}" stroke="{AMB}" stroke-width="2"/>
 <path d="M-46 8 L46 8 L46 22 L-46 22 Z" fill="{band}"/>
 <path d="M-20 -46 Q0 -34 20 -46" fill="none" stroke="{AMB}" stroke-width="1.5"/></g>'''

def beret(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})">
 <ellipse cx="0" cy="0" rx="46" ry="16" fill="#14181f" stroke="{CY}" stroke-width="1.5"/>
 <circle cx="0" cy="-17" r="3" fill="{CY}"/></g>'''

def logo(w=900, h=420):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs><filter id="g"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
{hat(w/2, 120, 1.6)}
<text x="{w/2}" y="290" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="120" fill="{RED}" filter="url(#g)" letter-spacing="18">DBLG</text>
<text x="{w/2}" y="340" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="34" fill="{AMB}" letter-spacing="14">SHERLOCKERS</text>
<text x="{w/2}" y="385" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="20" fill="{CY}" letter-spacing="6">VERITAS • DATA • SILENTIUM</text></svg>'''

def agent(letter, cx=0, base=0, s=1.0, standalone=False):
    """Silhueta estilizada (sem rosto/foto). Retorna grupo SVG."""
    body = '<path d="M-70 0 C-70 -90 -40 -120 0 -120 C40 -120 70 -90 70 0 Z" fill="#05070a" stroke="#1d2530" stroke-width="2"/>'
    head = '<circle cx="0" cy="-150" r="30" fill="#05070a" stroke="#1d2530" stroke-width="2"/>'
    extra = ""
    if letter == "D":   # mentalista: chapéu, óculos ciano, cabelo cacheado
        extra = hat(0, -178, 0.55) + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#05070a"/>' for x, y in [(-26,-160),(-30,-148),(26,-160),(30,-148),(-18,-172),(18,-172)]) \
              + f'<circle cx="-11" cy="-150" r="8" fill="none" stroke="{CY}" stroke-width="2"/><circle cx="11" cy="-150" r="8" fill="none" stroke="{CY}" stroke-width="2"/><line x1="-3" y1="-150" x2="3" y2="-150" stroke="{CY}" stroke-width="2"/>'
    elif letter == "B":  # kitsune: cabelo longo, boina, máscara de raposa
        extra = '<path d="M-30 -160 C-52 -140 -48 -60 -40 -20 L-26 -130 Z M30 -160 C52 -140 48 -60 40 -20 L26 -130 Z" fill="#05070a" stroke="#1d2530"/>' \
              + beret(-6, -178, 0.6) \
              + f'<path d="M-24 -152 L-30 -176 L-12 -162 L12 -162 L30 -176 L24 -152 C20 -132 -20 -132 -24 -152Z" fill="#e8e8e8" opacity=".9"/><path d="M-14 -150 l8 3 M14 -150 l-8 3" stroke="{RED}" stroke-width="3"/><path d="M-6 -140 L0 -134 L6 -140Z" fill="{RED}"/>'
    elif letter == "L":  # bravo: escudo, boina tática
        extra = beret(0, -176, 0.65) + f'<path d="M-62 -90 L-62 -30 C-62 -2 -40 10 -30 14 C-20 10 2 -2 2 -30 L2 -90 Z" transform="translate(-30,0)" fill="#10151c" stroke="{AMB}" stroke-width="3"/><circle cx="-58" cy="-58" r="6" fill="{AMB}"/>'
    elif letter == "G":  # vigia: alto, vigilante, visor ciano
        body = '<path d="M-58 0 C-58 -110 -36 -150 0 -150 C36 -150 58 -110 58 0 Z" fill="#05070a" stroke="#1d2530" stroke-width="2"/>'
        head = '<circle cx="0" cy="-180" r="28" fill="#05070a" stroke="#1d2530" stroke-width="2"/>'
        extra = beret(0, -204, 0.6) + f'<rect x="-22" y="-188" width="44" height="9" rx="4" fill="{CY}"/>'
    gl = f'<text x="0" y="40" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="34" fill="{RED}">{letter}</text>'
    g = f'<g transform="translate({cx},{base}) scale({s})">{body}{head}{extra}{gl}</g>'
    if standalone:
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-130 -260 260 330" width="520" height="660"><rect x="-130" y="-260" width="260" height="330" fill="{BG}"/>{g}</svg>'
    return g

def rain(w, h, n=260):
    return "".join(f'<line x1="{(x:=random.randint(0,w))}" y1="{(y:=random.randint(0,h))}" x2="{x-8}" y2="{y+28}" stroke="{CY}" stroke-opacity="{random.uniform(.08,.35):.2f}" stroke-width="1"/>' for _ in range(n))

def scanlines(w, h):
    return f'<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern><rect width="{w}" height="{h}" fill="url(#sl)"/>'

def city(w, h):
    s = ""; x = 0
    while x < w:
        bw = random.randint(70, 170); bh = random.randint(250, 620)
        s += f'<rect x="{x}" y="{h-bh-120}" width="{bw}" height="{bh+120}" fill="#0d1118" stroke="#161d27"/>'
        for wy in range(h-bh-100, h-140, 36):
            for wx in range(x+10, x+bw-14, 26):
                if random.random() < .28:
                    c = random.choice([AMB, CY, AMB]); s += f'<rect x="{wx}" y="{wy}" width="9" height="14" fill="{c}" opacity=".75"/>'
        x += bw + random.randint(0, 14)
    return s

def wallpaper_main(w=1920, h=1080):
    ag = "".join(agent(l, cx, h-90, 1.55) for l, cx in zip("DBLG", [w*.30, w*.43, w*.57, w*.70]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070a"/><stop offset="1" stop-color="#1a0508"/></linearGradient>
<radialGradient id="vg"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient></defs>
<rect width="{w}" height="{h}" fill="url(#sky)"/>{city(w,h)}
<rect y="{h-120}" width="{w}" height="120" fill="#06080b"/><rect y="{h-122}" width="{w}" height="3" fill="{RED}" opacity=".6"/>
{rain(w,h,420)}{ag}
<g transform="translate({w/2},150) scale(.9)"><g transform="translate(-450,-110)">{logo().split('>',1)[1].rsplit('</svg>',1)[0]}</g></g>
<rect width="{w}" height="{h}" fill="url(#vg)"/>{scanlines(w,h)}
<text x="{w-40}" y="{h-30}" text-anchor="end" font-family="DejaVu Sans Mono, monospace" font-size="16" fill="{AMB}" opacity=".8">A verdade é uma questão de dados. // DBLG OS — Sherlockers Edition</text></svg>'''

def wallpaper_osint(w=1920, h=1080):
    random.seed(7)
    nodes = [(random.randint(160, w-160), random.randint(180, h-200)) for _ in range(11)]
    lines = "".join(f'<line x1="{nodes[i][0]}" y1="{nodes[i][1]}" x2="{nodes[(i*3+1)%11][0]}" y2="{nodes[(i*3+1)%11][1]}" stroke="{RED}" stroke-width="2" opacity=".8"/>' for i in range(11))
    cards = "".join(f'<g transform="translate({x-60},{y-40}) rotate({random.randint(-6,6)})"><rect width="120" height="80" fill="#e9e2cf" opacity=".92"/><rect x="8" y="8" width="104" height="44" fill="#333"/><text x="60" y="70" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="11" fill="#222">EVID-{i:02d}</text><circle cx="60" cy="0" r="5" fill="{RED}"/></g>' for i, (x, y) in enumerate(nodes))
    term = "".join(f'<text x="70" y="{150+i*26}" font-family="DejaVu Sans Mono, monospace" font-size="18" fill="{CY if i%3 else AMB}" opacity=".85">{t}</text>' for i, t in enumerate([
        "[DBLG] $ whois alvo-lab.local", "[DBLG] $ dig +short alvo-lab.local", "[DBLG] $ exiftool evidencia_01.jpg",
        "[DBLG] $ strings dump.bin | grep -i flag", "[DBLG] > Escopo: VM / CTF / autorizado", "[DBLG] > Status: AGUARDANDO DADOS_"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<rect width="{w}" height="{h}" fill="{BG}"/><rect x="40" y="40" width="{w-80}" height="{h-80}" fill="none" stroke="#1d2530" stroke-width="2"/>
{lines}{cards}{term}
<text x="{w/2}" y="{h-150}" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="150" fill="{RED}" opacity=".9" letter-spacing="30">DBLG</text>
<text x="{w/2}" y="{h-95}" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="30" fill="{AMB}" letter-spacing="12">VERITAS • DATA • SILENTIUM</text>
{scanlines(w,h)}</svg>'''

def grub_bg(w=1920, h=1080):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<rect width="{w}" height="{h}" fill="{BG}"/>{rain(w,h,180)}
<rect x="0" y="0" width="{w}" height="6" fill="{RED}"/><rect x="0" y="{h-6}" width="{w}" height="6" fill="{CY}"/>
<g transform="translate({w/2-450},40)">{logo().split('>',1)[1].rsplit('</svg>',1)[0]}</g>{scanlines(w,h)}</svg>'''

def w(name, txt):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(txt)
w("logo-dblg.svg", logo())
for l in "DBLG": w(f"agente-{l}.svg", agent(l, standalone=True))
w("wallpaper-main.svg", wallpaper_main()); w("wallpaper-osint.svg", wallpaper_osint()); w("grub-bg.svg", grub_bg())
w("scanline.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="6"><rect width="1920" height="2" fill="{CY}" opacity=".7"/><rect y="2" width="1920" height="4" fill="{CY}" opacity=".12"/></svg>')
print("assets ok ->", OUT)
