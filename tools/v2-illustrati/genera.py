# =====================================================================
# Modelli illustrati (dicembre 2026): i prodotti hanno la loro illustrazione
# (engine/icons-food.js) e ogni locale dimostrativo ha un logo d'esempio, sostituibile.
#   mdc-105 Smash Club (rifatto) · mdc-107 Azdóra · mdc-108 Piada & Mare · mdc-109 Kapadokya
#   mdc-110 Yalla · mdc-111 Umi · mdc-112 Fiordaliso · mdc-113 Fermento · mdc-114 Villa Aurelia · mdc-115 Riva
# python3 tools/v2-illustrati/genera.py
#   → assets/v2/themes/i-<nome>.css, engine/themes-illustrati.js, assets/loghi/<codice>.svg
# =====================================================================
import os, re, json, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'v2', 'themes')
LOGHI = os.path.join(ROOT, 'assets', 'loghi')
os.makedirs(LOGHI, exist_ok=True)

def fontfaces(css):
    s = open(os.path.join(ROOT, 'assets', 'fonts', css), encoding='utf-8').read()
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    return re.sub(r'url\(([^)/]+\.woff2)\)', r'url(/assets/fonts/\1)', s).strip()
def v2font(name, file, weight='400', style='normal'):
    return f'@font-face{{font-family:"{name}";src:url(/assets/fonts/{file}) format("woff2");font-weight:{weight};font-style:{style};font-display:swap}}'
def first_latin(css, family):
    s = open(os.path.join(ROOT, 'assets', 'fonts', css), encoding='utf-8').read()
    for block in re.findall(r'/\* latin \*/\s*@font-face\s*{([^}]*)}', s):
        if f"'{family}'" in block:
            return '/assets/fonts/' + re.search(r'url\(([^)]+\.woff2)\)', block).group(1)
    return None

# le illustrazioni, lette dal motore (per i loghi e per i fondi a motivo)
SRC = open(os.path.join(ROOT, 'tools', 'v2-illustrati', 'icone-linea.js'), encoding='utf-8').read()
ICON = {m.group(1) or m.group(2): m.group(3) for m in re.finditer(r"\n  (?:'([a-z-]+)'|([a-z]+)): '(.*)',(?=\n)", SRC)}

def icon_svg(key, ink, fills, size=48, x=0, y=0, sw=2):
    """l'illustrazione con i colori scritti dentro (per i file SVG e i fondi CSS)"""
    body = ICON[key]
    style = (f'.f{{fill:{fills.get("f","none")}}}.k{{fill:{fills.get("k","none")}}}.r{{fill:{fills.get("r","none")}}}'
             f'.y{{fill:{fills.get("y","none")}}}.w{{fill:{fills.get("w","none")}}}.g{{fill:{fills.get("g","none")}}}.d{{stroke:{ink}}}')
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="{ink}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"><style>{style}</style>{body}</svg>')

def data_uri(svg):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=' =:/,;()-.') + '")'

def pattern(keys, ink, fills, cell=96, size=40, opacity=1):
    """fondo a motivo: illustrazioni sparse su una griglia sfalsata"""
    parts, pos = [], [(8, 8), (56, 52), (8, 96 - 48 + 4)]
    for i, k in enumerate(keys[:2]):
        x, y = pos[i]
        parts.append(icon_svg(k, ink, fills, size, x, y))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{cell}" height="{cell}" opacity="{opacity}">' + ''.join(parts) + '</svg>'
    return data_uri(svg)


def taps():
    """la fila di spine: maniglie colorate, colletto cromato, rubinetto"""
    cols = ['#f2b33d', '#9bbf5a', '#d08a4a', '#efe6d6', '#c4552b', '#f2b33d']
    g = []
    for i, c in enumerate(cols):
        x = i * 60
        g.append(f'<rect x="{x+20}" y="4" width="20" height="54" rx="7" fill="{c}"/><rect x="{x+24}" y="10" width="12" height="2" fill="#141a1a" opacity=".35"/>'
                 f'<rect x="{x+23}" y="58" width="14" height="8" rx="2" fill="#8d969b"/><rect x="{x+18}" y="66" width="24" height="22" rx="5" fill="#c9cdd0"/>'
                 f'<path d="M{x+30} 88v10" stroke="#c9cdd0" stroke-width="7" stroke-linecap="round"/>')
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="360" height="104">' + ''.join(g) + '</svg>'
    return data_uri(svg)
TAPS = taps()

# ---------- loghi d'esempio: un sigillo tondo con l'illustrazione e il nome in cerchio ----------
def logo(code, key, bg, ring, ink, fills, top, bottom='', text_ink=None, shape='circle'):
    text_ink = text_ink or ring
    top, bottom = top.replace('&', '&amp;'), bottom.replace('&', '&amp;')
    face = "Georgia,'Times New Roman',serif"
    if shape == 'circle':
        frame = f'<circle cx="60" cy="60" r="58" fill="{bg}"/><circle cx="60" cy="60" r="52" fill="none" stroke="{ring}" stroke-width="2"/><circle cx="60" cy="60" r="34" fill="none" stroke="{ring}" stroke-width="1.2"/>'
    else:  # scudo ad arco
        frame = f'<path d="M8 112V52a52 52 0 0 1 104 0v60z" fill="{bg}"/><path d="M14 106V52a46 46 0 0 1 92 0v54z" fill="none" stroke="{ring}" stroke-width="2"/>'
    arcs = ('<defs><path id="t" d="M60 60m-43 0a43 43 0 1 1 86 0"/><path id="b" d="M60 60m-43 0a43 43 0 0 0 86 0"/></defs>'
            f'<text font-family="{face}" font-size="11" font-weight="700" letter-spacing="2.2" fill="{text_ink}" text-anchor="middle"><textPath href="#t" startOffset="50%">{top}</textPath></text>')
    if bottom:
        arcs += f'<text font-family="{face}" font-size="9" font-weight="700" letter-spacing="2.5" fill="{text_ink}" text-anchor="middle" dy="8"><textPath href="#b" startOffset="50%">{bottom}</textPath></text>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">'
           f'<!-- logo d\'esempio di un locale di fantasia: il cliente lo sostituisce col suo -->{frame}{arcs}'
           + icon_svg(key, ink, fills, 44, 38, 38, 2.2) + '</svg>')
    open(os.path.join(LOGHI, f'{code}.svg'), 'w', encoding='utf-8').write(svg + '\n')

# ---------- base comune: la stessa dei modelli ridisegnati, più la colonna dell'illustrazione ----------
NUOVI = open(os.path.join(ROOT, 'tools', 'v2-nuovi', 'genera.py'), encoding='utf-8').read()
COMMON = re.search(r'COMMON = r"""(.*?)"""', NUOVI, re.S).group(1)
ICONS = r"""
/* illustrazione del piatto a sinistra, cuore a destra */
.dish-in{grid-template-columns:var(--ic-size) minmax(0,1fr) 44px;column-gap:var(--s-3)}
.dish-ic{grid-column:1;grid-row:1/span 3;width:var(--ic-size);height:var(--ic-size);position:relative}
.dish-head,.dish-d,.dish-meta{grid-column:2}
.dish-add{grid-column:3}
.mast-logo{width:var(--logo,72px);height:var(--logo,72px);border-radius:0;background:none;object-fit:contain}
.sd-ic{color:var(--ic-ink)}
.idx .n{opacity:1}
/* social sotto il menu: Instagram, Facebook, WhatsApp, ben visibili */
.foot-soc{gap:var(--s-2)}.foot-soc a{width:48px;height:48px;border:1.5px solid currentColor}
"""
# variante "ring": il cerchio sottile e interrotto attorno all'illustrazione (come nella tavola)
RING = r"""
.dish-ic{padding:calc(var(--ic-size) * .16)}
.dish-ic::before{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 20deg,var(--ic-ring) 0 64deg,transparent 64deg 92deg,var(--ic-ring) 92deg 238deg,transparent 238deg 262deg,var(--ic-ring) 262deg);
  -webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 1.6px),#000 calc(100% - 1.4px));mask:radial-gradient(farthest-side,transparent calc(100% - 1.6px),#000 calc(100% - 1.4px))}
"""

T = {}

# ------------------------------------------------------------------ mdc-105 · Smash Club (hamburgeria anni '70)
T['i-smash-club'] = dict(code='mdc-105', label='Smash Club', family='hamburgeria · diner anni ’70', demo='burger', venue=('Smash Club', 'Bologna'),
  bg='#fff1dc', color='#fff1dc', index='num', allergens='icons', ring=False,
  fonts=[v2font('Shrikhand V2', 'v2-shrikhand.woff2'), fontfaces('fredoka-nunito.css')], preload=['/assets/fonts/v2-shrikhand.woff2'],
  logo=dict(key='burger', bg='#e2541b', ring='#fff1dc', ink='#3b1d0e', fills={'f': '#ffd9a0', 'k': '#7a3410', 'r': '#f2a81d', 'y': '#f2a81d', 'g': '#9aa82b', 'w': '#fff1dc'}, top='SMASH CLUB', bottom='BOLOGNA'),
  css=r"""
:root{--bg:#fff1dc;--bg-2:#fbe2bd;--card:#fffaf2;--ink:#3b1d0e;--ink-2:#6e4329;--line:rgba(59,29,14,.18);--line-2:rgba(59,29,14,.45);
  --accent:#c2410c;--on-accent:#fff;--veg:#4d6b12;--hot:#b42318;--mustard:#f2a81d;--brown:#7a3410;
  --f-display:"Shrikhand V2",Georgia,serif;--f-text:"Nunito",system-ui,sans-serif;--f-ui:"Fredoka",system-ui,sans-serif;--f-num:"Shrikhand V2",Georgia,serif;
  --bar-bg:rgba(255,241,220,.95);--foot-bg:#3b1d0e;--foot-ink:#fff1dc;--sheet-bg:#fff1dc;--r-2:16px;--r-sheet:26px;
  --ic-size:64px;--ic-ink:#3b1d0e;--ic-f:#ffd9a0;--ic-k:#a4441a;--ic-r:#e2541b;--ic-y:#f2a81d;--ic-g:#9aa82b;--ic-w:#fffaf2;--logo:76px}
/* testata: le strisce curve anni '70 che sorgono come un sole */
.mast{max-width:none;overflow:hidden;padding-bottom:clamp(56px,12vw,96px)}
.mast>*{position:relative;z-index:1;max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::before{content:"";position:absolute;z-index:0;left:50%;bottom:calc(-1 * clamp(300px,80vw,520px));width:clamp(600px,160vw,1040px);aspect-ratio:1;transform:translateX(-50%);border-radius:50%;
  background:radial-gradient(circle,#fff1dc 0 34%,#f2a81d 34% 44%,#fff1dc 44% 46%,#e2541b 46% 56%,#fff1dc 56% 58%,#a4441a 58% 68%,#fff1dc 68% 70%,#3b1d0e 70% 80%,transparent 80%)}
.mast-top{align-items:flex-start}
.mast-kicker{flex-direction:column;align-items:flex-start;gap:var(--s-2);font:600 .78rem/1.2 var(--f-ui);letter-spacing:.12em;color:var(--brown)}
.langs a[aria-current]{background:var(--ink);color:#fff1dc}
.mast-name{margin-top:var(--s-4);font:400 clamp(3.2rem,15vw,7.2rem)/.95 var(--f-display);color:var(--ink);text-shadow:3px 3px 0 var(--mustard),6px 6px 0 #e2541b;transform:rotate(-4deg)}
.mast-tag{width:fit-content;margin-top:var(--s-5);padding:var(--s-3) var(--s-4);border-radius:18px;background:var(--card);font:700 1.05rem/1.4 var(--f-text);box-shadow:0 0 0 2px var(--ink)}
.mast-meta{display:inline-block;margin-top:var(--s-4);padding:6px 12px;border-radius:999px;background:var(--ink);color:#fff1dc}
.idx a{font:600 1rem/1 var(--f-ui);color:var(--ink);border-radius:999px}
.idx .n{color:var(--accent);font-family:var(--f-ui)}
.idx a[aria-current]{background:var(--ink);color:#fff1dc}.idx a[aria-current] .n{color:var(--mustard)}
.bar{border-bottom:2px solid var(--ink)}
.note p{padding:var(--s-3) var(--s-4);border-radius:18px;background:var(--mustard);color:var(--ink);font:700 1rem/1.45 var(--f-text)}
.sec-h{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 var(--s-3)}
.sec-h>*{flex-basis:100%}.sec-no{flex-basis:auto;font:400 1.1rem/1 var(--f-num);color:var(--accent)}
.sec-h h2{flex-basis:auto;font:400 clamp(2.2rem,10vw,3.4rem)/1 var(--f-display);color:var(--ink)}
.dishes{display:grid;gap:var(--s-3)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4);border-radius:22px;background:var(--card);box-shadow:0 0 0 2px var(--ink),5px 6px 0 var(--ink)}
.dish-n{font:800 1.12rem/1.2 var(--f-ui);color:var(--ink)}
.dish-p{font:400 1.1rem/1 var(--f-num);color:var(--accent)}
.dish-d{font:500 .95rem/1.45 var(--f-text)}
.flag{border-radius:999px}
.f-consigliato{background:var(--ink);color:#fff1dc}
.foot-name{font:400 clamp(2.6rem,12vw,4.4rem)/1 var(--f-display);color:var(--mustard)}
.act{border-radius:999px}
""")

# ------------------------------------------------------------------ mdc-107 · Azdóra (piadina, tela stampata a ruggine)
T['i-azdora'] = dict(code='mdc-107', label='Azdóra', family='piadineria · tela romagnola', demo='piadina', venue=('Azdóra', 'Ravenna'),
  bg='#f6efe2', color='#f6efe2', index='none', allergens='text', ring=True,
  fonts=[fontfaces('alfaslabone-nunito.css')], preload=None, pre_family=('alfaslabone-nunito.css', 'Alfa Slab One'),
  logo=dict(key='piadina', bg='#f6efe2', ring='#a8431a', ink='#a8431a', fills={'f': '#f6efe2', 'g': '#2f6f6a', 'r': '#a8431a'}, top='AZDÓRA · PIADINA', bottom='RAVENNA'),
  css=r"""
:root{--bg:#f6efe2;--bg-2:#ecdfc8;--card:#fbf6ec;--ink:#2e2119;--ink-2:#5c4a3c;--line:rgba(168,67,26,.25);--line-2:rgba(168,67,26,.55);
  --accent:#a8431a;--on-accent:#fff;--veg:#2f6f6a;--hot:#a8431a;--rust:#a8431a;--teal:#2f6f6a;
  --f-display:"Alfa Slab One",Georgia,serif;--f-text:"Nunito",system-ui,sans-serif;--f-ui:"Nunito",system-ui,sans-serif;--f-num:"Alfa Slab One",Georgia,serif;
  --bar-bg:rgba(246,239,226,.96);--foot-bg:#7a2e10;--foot-ink:#fbf6ec;--sheet-bg:#f6efe2;--r-2:4px;--r-sheet:10px;
  --ic-size:68px;--ic-ink:#8f3815;--ic-f:#f3dcb5;--ic-k:#c46a2c;--ic-r:#c4552b;--ic-y:#e6b04a;--ic-g:#2f6f6a;--ic-gs:#1f4f4b;--ic-w:#fffaf0;--ic-ring:#a8431a;--logo:84px}
body{background:repeating-linear-gradient(0deg,rgba(46,33,25,.025) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(46,33,25,.025) 0 1px,transparent 1px 3px),var(--bg)}
/* testata: la tela stampata a ruggine, con la fascia di rombi e cerchi sopra e sotto */
.mast{max-width:none;text-align:center;padding:calc(var(--s-4) + 34px) var(--gutter) calc(var(--s-6) + 34px)}
.mast>*{max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::before,.mast::after{content:"";position:absolute;left:0;right:0;height:30px;
  background:radial-gradient(circle at 50% 50%,var(--rust) 0 4px,transparent 4.5px) 0 0/30px 30px,
    linear-gradient(45deg,transparent 40%,var(--rust) 40% 60%,transparent 60%) 15px 0/30px 30px,linear-gradient(-45deg,transparent 40%,var(--rust) 40% 60%,transparent 60%) 15px 0/30px 30px;
  border-block:3px solid var(--rust)}
.mast::before{top:0}.mast::after{bottom:0}
.mast-top{text-align:left}
.mast-kicker{flex-direction:column;gap:var(--s-2);color:var(--rust);font:800 .74rem/1.3 var(--f-ui);letter-spacing:.18em}
.mast-top{flex-direction:column;align-items:center}
.langs a[aria-current]{background:var(--rust);color:#fff}
.mast-name{margin-top:var(--s-4);font:400 clamp(3rem,14vw,6.8rem)/.95 var(--f-display);color:var(--rust);letter-spacing:.01em}
.mast-rule{display:block;width:200px;height:14px;margin:var(--s-4) auto 0;background:radial-gradient(circle,var(--teal) 4px,transparent 4.5px) 50% 50%/14px 14px no-repeat,linear-gradient(var(--rust),var(--rust)) 0 50%/84px 2px no-repeat,linear-gradient(var(--rust),var(--rust)) 100% 50%/84px 2px no-repeat}
.mast-tag{margin:var(--s-4) auto 0;font:600 1.12rem/1.45 var(--f-text)}
.mast-meta{color:var(--ink-2)}
.idx a{font:800 .9rem/1 var(--f-ui);color:var(--ink);text-transform:uppercase;letter-spacing:.06em}
.idx a[aria-current]{background:var(--rust);color:#fff;border-radius:2px}
.bar{border-bottom:3px double var(--rust)}
.note p{padding:var(--s-3) var(--s-4);border:2px dashed var(--rust);font:600 1rem/1.45 var(--f-text);margin-inline:auto;text-align:center}
.note{text-align:center}
.sec-h{text-align:center}
.sec-h h2{font:400 clamp(2rem,9vw,3rem)/1 var(--f-display);color:var(--rust)}
.sec-h h2::after{content:"";display:block;width:90px;height:10px;margin:var(--s-3) auto 0;background:radial-gradient(circle,var(--rust) 3px,transparent 3.5px) 0 50%/15px 10px repeat-x}
.sec-sub{font:italic 500 1rem/1.4 var(--f-text)}
.sec-meta{justify-content:center}
.dishes{max-width:820px;margin-inline:auto}
.dish{padding:var(--s-4) 0;border-bottom:2px dotted var(--line-2)}
.dish-head{grid-template-columns:minmax(0,auto) minmax(18px,1fr) auto}
.dish-lead{display:block;align-self:end;margin-bottom:.45em;border-bottom:2px dotted var(--line-2)}
.dish-n{font:800 1.12rem/1.25 var(--f-ui);color:var(--ink)}
.dish-p{font:400 1.05rem/1 var(--f-num);color:var(--rust)}
.flag{border-radius:2px}
.f-consigliato{background:var(--teal);color:#fff}
.foot-name{font:400 clamp(2.4rem,11vw,4rem)/1 var(--f-display)}
.foot{text-align:center}.foot-act,.foot-soc{justify-content:center}.foot-info dt{justify-content:center}
""")

# ------------------------------------------------------------------ mdc-108 · Piada & Mare (chiosco in spiaggia)
T['i-piada-mare'] = dict(code='mdc-108', label='Piada & Mare', family='piadineria · chiosco al mare', demo='piadina', venue=('Piada & Mare', 'Riccione'),
  bg='#eef8fb', color='#eef8fb', index='num', allergens='icons', ring=False,
  fonts=[fontfaces('fredoka-nunito.css')], preload=None, pre_family=('fredoka-nunito.css', 'Fredoka'),
  logo=dict(key='wrap', bg='#0f5f8c', ring='#ffffff', ink='#0b3550', fills={'f': '#ffe1a8', 'g': '#7bc043', 'r': '#ff6b4a'}, top='PIADA & MARE', bottom='RICCIONE', text_ink='#ffffff'),
  css=r"""
:root{--bg:#eef8fb;--bg-2:#d7eef5;--card:#fff;--ink:#0b3550;--ink-2:#36596f;--line:rgba(11,53,80,.14);--line-2:rgba(11,53,80,.35);
  --accent:#0f5f8c;--on-accent:#fff;--veg:#2f7a2a;--hot:#c2371d;--sand:#f3e3c3;--coral:#ff6b4a;--sea:#1688c4;
  --f-display:"Fredoka",system-ui,sans-serif;--f-text:"Nunito",system-ui,sans-serif;--f-ui:"Fredoka",system-ui,sans-serif;--f-num:"Fredoka",system-ui,sans-serif;
  --bar-bg:rgba(238,248,251,.95);--foot-bg:#0b3550;--foot-ink:#eef8fb;--sheet-bg:#fff;--r-2:14px;--r-sheet:24px;
  --ic-size:60px;--ic-ink:#0b3550;--ic-f:#ffe1a8;--ic-k:#d9823b;--ic-r:#ff6b4a;--ic-y:#ffc845;--ic-g:#7bc043;--ic-w:#fff;--logo:76px}
/* testata: l'ombrellone a spicchi bianchi e blu, sotto il nome; in fondo il mare */
.mast{max-width:none;overflow:hidden;padding-bottom:calc(var(--s-6) + 40px);background:linear-gradient(#8fd0e8,#d3eef7 55%,#eef8fb)}
.mast>*{position:relative;z-index:1;max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast-name::before{content:"";display:block;width:clamp(220px,64vw,400px);aspect-ratio:2/1;margin:0 auto var(--s-4);border-radius:999px 999px 0 0;
  background:radial-gradient(circle at 50% 100%,#7a5a3a 0 7px,transparent 7.5px),repeating-conic-gradient(from -90deg at 50% 100%,#0f5f8c 0 22.5deg,#fffaf0 22.5deg 45deg);
  -webkit-mask:radial-gradient(circle at 50% 100%,transparent 98%,#000 100%) 0 100%/12.5% 9% repeat-x,linear-gradient(#000 0 0) 0 0/100% 91.5% no-repeat;
  mask:radial-gradient(circle at 50% 100%,transparent 98%,#000 100%) 0 100%/12.5% 9% repeat-x,linear-gradient(#000 0 0) 0 0/100% 91.5% no-repeat;
  filter:drop-shadow(0 0 1px #0b3550) drop-shadow(0 0 .5px #0b3550) drop-shadow(0 5px 0 rgba(11,53,80,.15))}
.mast::after{content:"";position:absolute;z-index:0;left:0;right:0;bottom:0;height:40px;background:radial-gradient(28px 16px at 28px 0,var(--sea) 98%,transparent) 0 0/56px 40px repeat-x,linear-gradient(transparent 14px,var(--sea) 14px)}
.mast::before{content:"";position:absolute;z-index:0;top:18%;right:-30px;width:120px;height:120px;border-radius:50%;background:#ffd36b;box-shadow:0 0 0 14px rgba(255,211,107,.35)}
.mast-kicker{flex-direction:column;align-items:flex-start;gap:var(--s-2);font:600 .76rem/1.2 var(--f-ui);letter-spacing:.12em;color:var(--ink)}
.langs{background:#fff;border-radius:999px;padding:2px}
.langs a[aria-current]{background:var(--accent);color:#fff}
.mast-name{margin-top:var(--s-5);text-align:center;font:700 clamp(3rem,14vw,6.6rem)/.95 var(--f-display);color:var(--ink);letter-spacing:-.01em}
.mast-name .w:nth-child(2){color:var(--coral)}
.mast-tag{margin:var(--s-3) auto 0;text-align:center;font:600 1.1rem/1.45 var(--f-text)}
.mast-meta{text-align:center;color:var(--ink-2)}
.idx a{font:600 1rem/1 var(--f-ui);color:var(--ink);border-radius:999px}
.idx .n{color:var(--accent)}
.idx a[aria-current]{background:var(--accent);color:#fff}.idx a[aria-current] .n{color:#ffc845}
.note p{padding:var(--s-3) var(--s-4);border-radius:18px;background:var(--sand);font:600 1rem/1.45 var(--f-text)}
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-3);align-items:center}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:var(--coral);color:#0b3550;font:700 1.15rem/1 var(--f-num)}
.sec-h h2{font:700 clamp(2rem,8.5vw,3rem)/1 var(--f-display);color:var(--ink)}
.dishes{display:grid;gap:var(--s-3)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4);border-radius:22px;background:var(--card);box-shadow:0 10px 24px -18px rgba(11,53,80,.6)}
.dish-n{font:600 1.15rem/1.2 var(--f-ui);color:var(--ink)}
.dish-p{font:700 1.05rem/1 var(--f-num);color:var(--accent)}
.dish-ic{border-radius:50%;background:var(--sand);padding:8px}
.flag{border-radius:999px}
.f-consigliato{background:var(--coral);color:#0b3550}
.foot-name{font:700 clamp(2.4rem,11vw,4rem)/1 var(--f-display)}
.act{border-radius:999px}
""")

# ------------------------------------------------------------------ mdc-109 · Kapadokya (kebab, kilim anatolico)
T['i-kilim'] = dict(code='mdc-109', label='Kapadokya', family='kebab · grill anatolico', demo='kebab', venue=('Kapadokya', 'Torino'),
  bg='#f7eee3', color='#a3242b', index='none', allergens='icons', ring=True,
  fonts=[v2font('Yeseva V2', 'v2-yeseva.woff2'), v2font('Outfit V2', 'v2-outfit.woff2', '300 700')], preload=['/assets/fonts/v2-yeseva.woff2'],
  logo=dict(key='kebab', bg='#a3242b', ring='#f2c14e', ink='#2a1712', fills={'k': '#7a3a1d', 'f': '#f2c14e'}, top='KAPADOKYA', bottom='KEBAB · TORINO', text_ink='#f7eee3'),
  css=r"""
:root{--bg:#f7eee3;--bg-2:#efe0cc;--card:#fffaf2;--ink:#2a1712;--ink-2:#5e4337;--line:rgba(42,23,18,.14);--line-2:rgba(42,23,18,.35);
  --accent:#a3242b;--on-accent:#fff;--veg:#2e6b3a;--hot:#a3242b;--madder:#a3242b;--indigo:#23315c;--saffron:#d99a2b;
  --f-display:"Yeseva V2",Georgia,serif;--f-text:"Outfit V2",system-ui,sans-serif;--f-ui:"Outfit V2",system-ui,sans-serif;--f-num:"Outfit V2",system-ui,sans-serif;
  --bar-bg:rgba(247,238,227,.96);--foot-bg:#23315c;--foot-ink:#f7eee3;--sheet-bg:#f7eee3;--r-2:6px;--r-sheet:14px;
  --ic-size:64px;--ic-ink:#2a1712;--ic-f:#f2d29b;--ic-k:#9c4a22;--ic-r:#c23b2f;--ic-y:#e6a93a;--ic-g:#5d8a3a;--ic-w:#fffaf2;--ic-ring:#a3242b;--logo:80px}
/* testata: rosso robbia, con le fasce del kilim (rombi, gradini, ganci) */
.mast{max-width:none;background:var(--madder);color:#fff7ec;padding-bottom:calc(var(--s-6) + 46px);text-align:center}
.mast>*{max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::after{content:"";position:absolute;left:0;right:0;bottom:0;height:46px;
  background:
    linear-gradient(45deg,transparent 33%,var(--saffron) 33% 40%,transparent 40% 60%,var(--saffron) 60% 67%,transparent 67%) 0 8px/30px 30px repeat-x,
    linear-gradient(-45deg,transparent 33%,var(--saffron) 33% 40%,transparent 40% 60%,var(--saffron) 60% 67%,transparent 67%) 0 8px/30px 30px repeat-x,
    linear-gradient(var(--indigo),var(--indigo)) 0 0/100% 8px no-repeat,linear-gradient(var(--indigo),var(--indigo)) 0 100%/100% 8px no-repeat,var(--indigo)}
.mast::before{content:"";position:absolute;left:0;right:0;top:0;height:10px;background:repeating-linear-gradient(90deg,var(--saffron) 0 10px,var(--indigo) 10px 20px)}
.mast-top{text-align:left;padding-top:8px}
.mast-kicker{flex-direction:column;align-items:flex-start;gap:var(--s-2);color:#ffe2b0;letter-spacing:.2em}
.langs a{color:#fff7ec}.langs a[aria-current]{background:#fff7ec;color:var(--madder)}
.mast-name{margin-top:var(--s-4);font:400 clamp(3rem,14vw,6.6rem)/1 var(--f-display);color:#fff7ec}
.mast-rule{display:block;width:150px;height:18px;margin:var(--s-4) auto 0;background:linear-gradient(45deg,transparent 35%,var(--saffron) 35% 65%,transparent 65%) 50% 50%/18px 18px no-repeat,linear-gradient(-45deg,transparent 35%,var(--saffron) 35% 65%,transparent 65%) 50% 50%/18px 18px no-repeat,linear-gradient(var(--saffron),var(--saffron)) 0 50%/60px 2px no-repeat,linear-gradient(var(--saffron),var(--saffron)) 100% 50%/60px 2px no-repeat}
.mast-tag{margin:var(--s-4) auto 0;font:400 1.15rem/1.45 var(--f-text);color:#fff7ec}
.mast-meta{color:#ffe2b0}
.idx a{font:600 .95rem/1 var(--f-ui);color:var(--ink)}
.idx a[aria-current]{background:var(--indigo);color:#fff;border-radius:4px}
.bar{border-bottom:4px solid var(--saffron)}
.note p{padding:var(--s-3) var(--s-4);border-left:6px solid var(--saffron);background:var(--card);font:500 1rem/1.45 var(--f-text)}
.sec-h{text-align:center}
.sec-h h2{font:400 clamp(2rem,9vw,3.1rem)/1.05 var(--f-display);color:var(--madder)}
.sec-h h2::before{content:"";display:block;width:18px;height:18px;margin:0 auto var(--s-3);background:var(--saffron);transform:rotate(45deg);box-shadow:0 0 0 4px var(--bg),0 0 0 6px var(--indigo)}
.sec-meta{justify-content:center}
.dishes{display:grid;gap:0 var(--s-6)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4) 0;border-bottom:1px solid var(--line)}
.dish-n{font:600 1.12rem/1.25 var(--f-ui);color:var(--ink)}
.dish-p{font:700 1.05rem/1 var(--f-num);color:var(--madder)}
.f-consigliato{background:var(--indigo);color:#fff}
.foot-name{font:400 clamp(2.4rem,11vw,4rem)/1 var(--f-display)}
.foot::before{content:"";display:block;height:10px;margin:calc(-1 * clamp(48px,9vw,88px)) 0 clamp(40px,8vw,72px);background:repeating-linear-gradient(90deg,var(--saffron) 0 10px,var(--madder) 10px 20px)}
""")

# ------------------------------------------------------------------ mdc-110 · Yalla (kebab di notte, street poster)
YALLA_BG = pattern(['kebab', 'patatine'], '#ffcc00', {}, cell=120, size=44, opacity=.16)
T['i-yalla'] = dict(code='mdc-110', label='Yalla', family='kebab · street food di notte', demo='kebab', venue=('Yalla Kebab', 'Milano'),
  bg='#121212', color='#121212', index='num', allergens='icons', ring=False, scheme='dark',
  fonts=[fontfaces('bebasneue-inter.css')], preload=None, pre_family=('bebasneue-inter.css', 'Bebas Neue'),
  logo=dict(key='kebab', bg='#ffcc00', ring='#121212', ink='#121212', fills={'k': '#e63b2e', 'f': '#fff3c4'}, top='YALLA KEBAB', bottom='MILANO', text_ink='#121212'),
  css=r"""
:root{--bg:#121212;--bg-2:#242424;--card:#1c1c1c;--ink:#f5f1e6;--ink-2:#c9c2b3;--line:rgba(255,255,255,.1);--line-2:rgba(255,255,255,.3);
  --accent:#ffcc00;--on-accent:#121212;--veg:#8fd16a;--hot:#ff7a6b;--red:#c62a1f;
  --f-display:"Bebas Neue",Impact,sans-serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Bebas Neue",Impact,sans-serif;
  --bar-bg:rgba(18,18,18,.94);--foot-bg:#ffcc00;--foot-ink:#121212;--sheet-bg:#1c1c1c;--r-2:6px;--r-sheet:16px;
  --ic-size:58px;--ic-ink:#ffcc00;--ic-f:rgba(255,204,0,.16);--ic-k:#b5361f;--ic-r:#e63b2e;--ic-y:#ffcc00;--ic-g:#6fbf4a;--ic-gs:#ffcc00;--ic-w:#2a2a2a;--logo:72px;
  color-scheme:dark}
/* testata: il poster di strada, con le illustrazioni a tappeto e la fascia gialla */
.mast{max-width:none;padding-bottom:0;background:""" + YALLA_BG + r""" 0 0/120px 120px,#121212}
.mast>*{max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast-kicker{flex-direction:column;align-items:flex-start;gap:var(--s-2);color:var(--accent);letter-spacing:.2em}
.langs a{color:var(--ink)}.langs a[aria-current]{background:var(--accent);color:#121212}
.mast-name{margin-top:var(--s-5);font:400 clamp(4.4rem,26vw,12rem)/.82 var(--f-display);color:var(--accent);letter-spacing:.01em}
.mast-name .w:nth-child(2){color:#fff}
.mast-tag{margin-top:var(--s-4);font:500 1.1rem/1.45 var(--f-text);color:var(--ink)}
.mast-meta{margin:var(--s-5) calc(-1 * var(--gutter)) 0;max-width:none;padding:12px var(--gutter);background:var(--red);color:#fff;font:400 1.3rem/1 var(--f-display);letter-spacing:.08em;opacity:1}
@media (min-width:1000px){.mast-meta{margin-inline:0;border-radius:4px}}
.bar{border-bottom:2px solid var(--accent)}
.idx a{font:400 1.25rem/1 var(--f-display);letter-spacing:.06em;color:var(--ink)}
.idx .n{color:var(--accent);font-family:var(--f-display)}
.idx a[aria-current]{background:var(--accent);color:#121212}.idx a[aria-current] .n{color:#121212}
.tool{color:var(--ink)}
.note p{padding:var(--s-3) var(--s-4);background:var(--accent);color:#121212;font:600 1rem/1.45 var(--f-text)}
.sec-h{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 var(--s-3)}
.sec-h>*{flex-basis:100%}.sec-no{flex-basis:auto;font:400 2.6rem/1 var(--f-display);color:var(--red)}
.sec-h h2{flex-basis:auto;font:400 clamp(2.8rem,13vw,4.4rem)/.9 var(--f-display);color:var(--accent)}
.dishes{display:grid;gap:var(--s-2)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4);background:var(--card);border-left:4px solid var(--accent)}
.dish-n{font:700 1.08rem/1.25 var(--f-ui);color:#fff}
.dish-p{font:400 1.5rem/1 var(--f-num);color:var(--accent)}
.flag:not(.f-consigliato){background:#333;color:#fff}
.f-consigliato{background:var(--red);color:#fff}
.btn{background:var(--accent);color:#121212}
.foot-name{font:400 clamp(3.2rem,16vw,6rem)/.9 var(--f-display)}
.foot :focus-visible{outline-color:#121212}
""")

# ------------------------------------------------------------------ mdc-111 · Umi (sushi, la tenda noren)
T['i-noren'] = dict(code='mdc-111', label='Umi', family='sushi · tenda noren', demo='sushi', venue=('Umi', 'Firenze'),
  bg='#f4efe6', color='#23396b', index='num', allergens='text', ring=True,
  fonts=[v2font('Zen Mincho V2', 'v2-zenmincho-400.woff2', '400'), v2font('Zen Mincho V2', 'v2-zenmincho-700.woff2', '700'), v2font('Jost V2', 'v2-jost.woff2', '300 600')], preload=['/assets/fonts/v2-zenmincho-400.woff2'],
  logo=dict(key='maki', bg='#23396b', ring='#f4efe6', ink='#f4efe6', fills={'k': '#23396b', 'w': '#f4efe6', 'r': '#e06a4f'}, top='UMI · SUSHI', bottom='FIRENZE', text_ink='#f4efe6'),
  css=r"""
:root{--bg:#f4efe6;--bg-2:#e8e0d1;--card:#fbf8f2;--ink:#1b1f2a;--ink-2:#4a4f5c;--line:rgba(27,31,42,.14);--line-2:rgba(27,31,42,.35);
  --accent:#23396b;--on-accent:#fff;--veg:#3b6b3a;--hot:#c23b2a;--indigo:#23396b;--hanko:#c23b2a;--wood:#b98a5a;
  --f-display:"Zen Mincho V2",serif;--f-text:"Jost V2",system-ui,sans-serif;--f-ui:"Jost V2",system-ui,sans-serif;--f-num:"Jost V2",system-ui,sans-serif;
  --bar-bg:rgba(244,239,230,.96);--foot-bg:#23396b;--foot-ink:#f4efe6;--sheet-bg:#f4efe6;--r-2:2px;--r-sheet:8px;
  --ic-size:62px;--ic-ink:#23396b;--ic-f:#efe2c8;--ic-k:#23396b;--ic-r:#e06a4f;--ic-y:#e8b04a;--ic-g:#6f9a52;--ic-gs:#23396b;--ic-w:#fffdf8;--ic-ring:#23396b;--logo:76px}
/* testata: il nome stampato sul noren indaco, appeso alla trave di legno e diviso in teli */
.mast{max-width:none;text-align:center}
.mast>*{max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast-top{text-align:left}
.mast-kicker{flex-direction:column;align-items:flex-start;gap:var(--s-2);color:var(--indigo);letter-spacing:.24em}
.langs a[aria-current]{background:var(--indigo);color:#f4efe6}
.mast .mast-name{position:relative;width:min(100%,640px);margin-top:var(--s-5);padding:var(--s-4) var(--s-4) clamp(36px,9vw,56px);border-top:14px solid var(--wood);border-radius:2px 2px 6px 6px;
  background:linear-gradient(90deg,transparent calc(33.3% - 3px),var(--bg) calc(33.3% - 3px) calc(33.3% + 3px),transparent calc(33.3% + 3px) calc(66.6% - 3px),var(--bg) calc(66.6% - 3px) calc(66.6% + 3px),transparent calc(66.6% + 3px)) 0 100%/100% clamp(40px,10vw,62px) no-repeat,linear-gradient(180deg,#2c4580,var(--indigo) 60%,#1a2c55);
  box-shadow:0 18px 30px -20px rgba(27,31,42,.6);font:700 clamp(3rem,15vw,6.6rem)/1.05 var(--f-display);color:#f4efe6;letter-spacing:.12em}
.mast-name::before{content:"";display:block;width:40px;height:40px;margin:0 auto var(--s-3);border-radius:50%;background:radial-gradient(circle,var(--indigo) 0 9px,#f4efe6 9.5px 13px,var(--indigo) 13.5px 15px,#f4efe6 15.5px)}
.mast-rule{display:block;width:34px;height:34px;margin:var(--s-3) auto 0;border-radius:4px;background:var(--hanko);box-shadow:inset 0 0 0 3px var(--hanko),inset 0 0 0 5px #f4efe6}
.mast-tag{margin:var(--s-4) auto 0;font:400 1.1rem/1.6 var(--f-display)}
.mast-meta{letter-spacing:.2em}
.idx a{font:500 .92rem/1 var(--f-ui);letter-spacing:.08em;color:var(--ink)}
.idx .n{color:var(--hanko)}
.idx a[aria-current]{color:var(--indigo);box-shadow:inset 0 -2px 0 var(--indigo);border-radius:0}
.bar{border-bottom:1px solid var(--line)}
.note p{padding:var(--s-3) var(--s-4);border-left:3px solid var(--hanko);font:400 .98rem/1.5 var(--f-text)}
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-4);align-items:center}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;font:700 2.2rem/1 var(--f-display);color:var(--hanko)}
.sec-h h2{font:700 clamp(1.9rem,8vw,2.8rem)/1.1 var(--f-display);letter-spacing:.06em}
.dishes{display:grid;gap:0 var(--s-7)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4) 0;border-bottom:1px solid var(--line)}
.dish-n{font:700 1.1rem/1.3 var(--f-display)}
.dish-p{font:500 1rem/1 var(--f-num);color:var(--indigo)}
.f-consigliato{background:var(--hanko);color:#fff}
.foot-name{font:700 clamp(2.4rem,11vw,4rem)/1 var(--f-display);letter-spacing:.1em}
""")

# ------------------------------------------------------------------ mdc-112 · Fiordaliso (bar e pasticceria, la scatola dei pasticcini)
T['i-fiordaliso'] = dict(code='mdc-112', label='Fiordaliso', family='bar · pasticceria', demo='pasticceria', venue=('Pasticceria Fiordaliso', 'Torino'),
  bg='#fbf6ef', color='#bfe3d4', index='none', allergens='icons', ring=False,
  fonts=[v2font('Playfair V2', 'v2-playfair-400.woff2'), v2font('Playfair V2', 'v2-playfair-400i.woff2', '400', 'italic'), v2font('Outfit V2', 'v2-outfit.woff2', '300 700')], preload=['/assets/fonts/v2-playfair-400i.woff2'],
  logo=dict(key='cupcake', bg='#fbf6ef', ring='#4a2a1e', ink='#4a2a1e', fills={'f': '#bfe3d4', 'w': '#fff', 'r': '#e07b97'}, top='FIORDALISO', bottom='PASTICCERIA · TORINO'),
  css=r"""
:root{--bg:#fbf6ef;--bg-2:#f1e8dc;--card:#fff;--ink:#3a2118;--ink-2:#6b4d41;--line:rgba(58,33,24,.12);--line-2:rgba(58,33,24,.3);
  --accent:#8a3b54;--on-accent:#fff;--veg:#2f6b4a;--hot:#b3261e;--mint:#bfe3d4;--mint-2:#9fd1bd;--pink:#e9a3b5;--choco:#4a2a1e;
  --f-display:"Playfair V2",Georgia,serif;--f-text:"Outfit V2",system-ui,sans-serif;--f-ui:"Outfit V2",system-ui,sans-serif;--f-num:"Outfit V2",system-ui,sans-serif;
  --bar-bg:rgba(251,246,239,.96);--foot-bg:#4a2a1e;--foot-ink:#fbf6ef;--sheet-bg:#fbf6ef;--r-2:14px;--r-sheet:22px;
  --ic-size:62px;--ic-ink:#4a2a1e;--ic-f:#f6dcb4;--ic-k:#7a4a32;--ic-r:#e07b97;--ic-y:#f3c76a;--ic-g:#7fb59a;--ic-w:#fff;--logo:86px}
/* testata: il coperchio della scatola dei pasticcini, a righe menta, col nastro rosa e l'etichetta ovale */
.mast{max-width:none;text-align:center;padding:var(--s-4) var(--gutter) var(--s-7);
  background:linear-gradient(90deg,transparent calc(50% - 14px),var(--pink) calc(50% - 14px) calc(50% + 14px),transparent calc(50% + 14px)),repeating-linear-gradient(90deg,var(--mint) 0 26px,#eaf6f0 26px 52px)}
.mast>*{position:relative;z-index:1;max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::after{content:"";position:absolute;left:0;right:0;bottom:0;height:16px;background:radial-gradient(10px 10px at 10px 0,var(--bg) 98%,transparent) 0 0/20px 16px repeat-x}
.mast-top{background:rgba(255,255,255,.86);border-radius:999px;padding:6px 6px 6px 8px;max-width:640px}
.mast-kicker{color:var(--choco);font:600 .74rem/1.2 var(--f-ui);letter-spacing:.14em}
.mast-logo{border-radius:50%;--logo:44px}
.langs a[aria-current]{background:var(--choco);color:#fff}
/* l'etichetta: ovale bianco con il fiocco sopra */
.mast-name{position:relative;display:inline-block;margin-top:clamp(56px,14vw,80px);padding:.42em .8em .5em;border-radius:50%;background:#fff;box-shadow:0 0 0 3px var(--choco),0 0 0 8px #fff,0 0 0 10px var(--choco);
  font:italic 400 clamp(2.4rem,11vw,5rem)/1 var(--f-display);color:var(--choco)}
.mast-name::before,.mast-name::after{content:"";position:absolute;top:-46px;width:54px;height:36px;border:5px solid var(--accent);border-radius:50%;background:var(--pink)}
.mast-name::before{left:calc(50% - 56px);transform:rotate(-18deg)}.mast-name::after{right:calc(50% - 56px);transform:rotate(18deg)}
.mast-tag{display:block;width:fit-content;margin:var(--s-5) auto 0;padding:var(--s-2) var(--s-4);border-radius:999px;background:#fff;font:500 1.02rem/1.45 var(--f-text);color:var(--ink)}
.mast-meta{display:block;margin-top:var(--s-3);color:var(--choco);opacity:1}
.mast-meta{background:rgba(255,255,255,.86);display:block;width:fit-content;margin-inline:auto;padding:4px 12px;border-radius:999px}
.idx a{font:500 .98rem/1 var(--f-ui);color:var(--ink);border-radius:999px}
.idx a[aria-current]{background:var(--choco);color:#fff}
.bar{border-bottom:1px solid var(--line)}
.note p{padding:var(--s-3) var(--s-4);border-radius:16px;background:var(--mint);font:500 1rem/1.45 var(--f-text)}
.sec-h{text-align:center}
.sec-h h2{font:italic 400 clamp(2.2rem,10vw,3.4rem)/1 var(--f-display);color:var(--choco)}
.sec-sub{font:400 1rem/1.4 var(--f-text)}
.sec-meta{justify-content:center}
.dishes{display:grid;gap:var(--s-3)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4);border-radius:22px;background:var(--card);box-shadow:inset 0 0 0 1px var(--line)}
.dish-ic{border-radius:50%;background:var(--mint);padding:9px}
.dish-n{font:400 1.25rem/1.2 var(--f-display);color:var(--choco)}
.dish-p{font:600 1rem/1 var(--f-num);color:var(--accent)}
.flag{border-radius:999px}
.f-consigliato{background:var(--accent);color:#fff}
.foot-name{font:italic 400 clamp(2.4rem,11vw,4rem)/1 var(--f-display)}
.act{border-radius:999px}
""")

# ------------------------------------------------------------------ mdc-113 · Fermento (birreria artigianale alla spina)
T['i-fermento'] = dict(code='mdc-113', label='Fermento', family='birreria artigianale · tap room', demo='pub', venue=('Fermento Tap Room', 'Brescia'),
  bg='#141a1a', color='#141a1a', index='num', allergens='icons', ring=True, scheme='dark',
  fonts=[fontfaces('bigshouldersdisplay-inter.css')], preload=None, pre_family=('bigshouldersdisplay-inter.css', 'Big Shoulders Display'),
  logo=dict(key='luppolo', bg='#141a1a', ring='#d08a4a', ink='#d08a4a', fills={'g': '#9bbf5a'}, top='FERMENTO · TAP ROOM', bottom='BRESCIA'),
  css=r"""
:root{--bg:#141a1a;--bg-2:#222a2a;--card:#1b2222;--ink:#efe6d6;--ink-2:#bdb3a2;--line:rgba(239,230,214,.12);--line-2:rgba(239,230,214,.3);
  --accent:#e2a15c;--on-accent:#141a1a;--veg:#a6cf6a;--hot:#ff8c6b;--copper:#d08a4a;--amber:#f2b33d;--hop:#9bbf5a;
  --f-display:"Big Shoulders Display",Impact,sans-serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Big Shoulders Display",Impact,sans-serif;
  --bar-bg:rgba(20,26,26,.94);--foot-bg:#0d1111;--foot-ink:#efe6d6;--sheet-bg:#1b2222;--r-2:6px;--r-sheet:14px;
  --ic-size:60px;--ic-ink:#e2a15c;--ic-f:rgba(242,179,61,.14);--ic-k:#8a4f24;--ic-r:#c4552b;--ic-y:#f2b33d;--ic-g:#9bbf5a;--ic-gs:#e2a15c;--ic-w:rgba(239,230,214,.92);--ic-ring:#d08a4a;--logo:80px;
  color-scheme:dark}
/* testata: la fila di spine sul bancone di rame */
.mast{max-width:none;padding-top:168px;background:radial-gradient(80% 60% at 50% 0,rgba(208,138,74,.22),transparent 70%),var(--bg)}
.mast>*{max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::before{content:"";position:absolute;top:20px;left:0;right:0;height:122px;
  background:""" + TAPS + r""" 50% 0/360px 104px repeat-x,linear-gradient(#e0a060,var(--copper) 40%,#8a4f24) 0 104px/100% 18px no-repeat;
  -webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.mast-top{position:absolute;top:var(--s-3);left:var(--gutter);right:var(--gutter);max-width:none;z-index:1}
.mast-kicker{display:none}
.langs{margin-left:auto;background:rgba(13,17,17,.85);border-radius:999px;padding:2px}
.langs a{color:var(--ink)}.langs a[aria-current]{background:var(--accent);color:#141a1a}
.mast-name{margin-top:var(--s-4);font:800 clamp(3.6rem,19vw,9rem)/.86 var(--f-display);text-transform:uppercase;color:var(--ink);letter-spacing:.01em}
.mast-name .w:nth-child(2n){color:var(--accent)}
.mast-rule{display:block;height:4px;margin-top:var(--s-4);background:repeating-linear-gradient(90deg,var(--copper) 0 26px,transparent 26px 34px)}
.mast-tag{margin-top:var(--s-4);font:400 1.1rem/1.45 var(--f-text);color:var(--ink-2)}
.mast-meta{color:var(--accent)}
.idx a{font:700 1.15rem/1 var(--f-display);text-transform:uppercase;letter-spacing:.04em;color:var(--ink)}
.idx .n{color:var(--copper);font-family:var(--f-display)}
.idx a[aria-current]{background:var(--accent);color:#141a1a}.idx a[aria-current] .n{color:#141a1a}
.tool{color:var(--ink)}
.bar{border-bottom:1px solid var(--line-2)}
.note p{padding:var(--s-3) var(--s-4);border:1px dashed var(--copper);font:500 .98rem/1.45 var(--f-text);color:var(--ink)}
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-3);align-items:center}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;display:grid;place-items:center;width:54px;height:54px;border:2px solid var(--copper);border-radius:50%;font:800 1.4rem/1 var(--f-display);color:var(--copper)}
.sec-h h2{font:800 clamp(2.4rem,11vw,3.8rem)/.9 var(--f-display);text-transform:uppercase}
/* la lavagna delle spine: righe numerate, stile e gradi in evidenza */
.dishes{display:grid;gap:0 var(--s-6);counter-reset:tap}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-4) 0;border-bottom:1px solid var(--line)}
.dish-n{font:800 1.45rem/1.05 var(--f-display);text-transform:uppercase;letter-spacing:.02em;color:var(--ink)}
.dish-p{font:800 1.45rem/1 var(--f-num);color:var(--amber)}
.tag-lb{padding:4px 8px;border:1px solid var(--copper);border-radius:999px;color:var(--accent)}
.flag:not(.f-consigliato){background:#2b3434;color:var(--ink)}
.f-consigliato{background:var(--hop);color:#141a1a}
.btn{background:var(--accent);color:#141a1a}
.foot-name{font:800 clamp(3rem,15vw,5.4rem)/.9 var(--f-display);text-transform:uppercase}
""")

# ------------------------------------------------------------------ mdc-114 · Villa Aurelia (ristorante di lusso, art déco nero e oro)
T['i-aurelia'] = dict(code='mdc-114', label='Villa Aurelia', family='ristorante di lusso · art déco', demo='ristorante', venue=('Villa Aurelia', 'Firenze'),
  bg='#0f1512', color='#0f1512', index='none', allergens='text', ring=True, scheme='dark',
  fonts=[v2font('Cormorant V2', 'v2-cormorant-roman.woff2', '300 700'), v2font('Cormorant V2', 'v2-cormorant-italic.woff2', '300 600', 'italic'), v2font('Jost V2', 'v2-jost.woff2', '300 600')], preload=['/assets/fonts/v2-cormorant-roman.woff2'],
  logo=dict(key='vino', bg='#0f1512', ring='#c9a45c', ink='#c9a45c', fills={}, top='VILLA AURELIA', bottom='FIRENZE'),
  css=r"""
:root{--bg:#0f1512;--bg-2:#1a221e;--card:#141b17;--ink:#efe8da;--ink-2:#bfb6a4;--line:rgba(201,164,92,.22);--line-2:rgba(201,164,92,.5);
  --accent:#d8b46a;--on-accent:#0f1512;--veg:#a9c98a;--hot:#e8a07a;--gold:#c9a45c;
  --f-display:"Cormorant V2",Georgia,serif;--f-text:"Cormorant V2",Georgia,serif;--f-ui:"Jost V2",system-ui,sans-serif;--f-num:"Jost V2",system-ui,sans-serif;
  --bar-bg:rgba(15,21,18,.94);--foot-bg:#0a0e0c;--foot-ink:#efe8da;--sheet-bg:#141b17;--r-2:0;--r-sheet:0;
  --ic-size:58px;--ic-ink:#d8b46a;--ic-f:transparent;--ic-k:transparent;--ic-r:transparent;--ic-y:transparent;--ic-g:transparent;--ic-gs:#d8b46a;--ic-w:transparent;--ic-ring:rgba(201,164,92,.7);--logo:96px;
  color-scheme:dark}
body{font-size:1.08rem}
/* testata: il ventaglio art déco d'oro dietro al sigillo, cornice a gradini */
.mast{max-width:none;text-align:center;padding:var(--s-4) var(--gutter) var(--s-7);overflow:hidden}
.mast>*{position:relative;z-index:1;max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::before{content:"";position:absolute;z-index:0;left:50%;top:-40px;width:min(160vw,980px);aspect-ratio:2/1;transform:translateX(-50%);
  background:repeating-conic-gradient(from -90deg at 50% 100%,rgba(201,164,92,.38) 0 .7deg,transparent .7deg 7.5deg);
  -webkit-mask:radial-gradient(farthest-side at 50% 100%,transparent 18%,#000 19% 99%,transparent 100%);mask:radial-gradient(farthest-side at 50% 100%,transparent 18%,#000 19% 99%,transparent 100%);opacity:.9}
.mast::after{content:"";position:absolute;inset:12px;border:1px solid var(--line-2);outline:1px solid var(--line);outline-offset:-7px;pointer-events:none}
.mast-top{flex-direction:column;align-items:center;gap:var(--s-3);padding-top:var(--s-3)}
.mast-kicker{flex-direction:column;gap:var(--s-3);color:var(--gold);font:400 .72rem/1.3 var(--f-ui);letter-spacing:.42em}
.langs a{color:var(--ink-2)}.langs a[aria-current]{background:none;color:var(--gold);box-shadow:inset 0 -1px 0 var(--gold);border-radius:0}
.mast-name{margin-top:var(--s-4);font:400 clamp(3.2rem,15vw,7.6rem)/.95 var(--f-display);letter-spacing:.08em;text-transform:uppercase;color:var(--ink)}
.mast-name .w:first-child:not(:only-child){display:block;font:italic 400 .42em/1.2 var(--f-display);letter-spacing:.2em;text-transform:none;color:var(--gold)}
.mast-rule{display:block;width:220px;height:14px;margin:var(--s-4) auto 0;background:linear-gradient(45deg,transparent 40%,var(--gold) 40% 60%,transparent 60%) 50% 50%/14px 14px no-repeat,linear-gradient(-45deg,transparent 40%,var(--gold) 40% 60%,transparent 60%) 50% 50%/14px 14px no-repeat,linear-gradient(var(--gold),var(--gold)) 0 50%/96px 1px no-repeat,linear-gradient(var(--gold),var(--gold)) 100% 50%/96px 1px no-repeat}
.mast-tag{margin:var(--s-4) auto 0;font:italic 400 1.35rem/1.4 var(--f-display);color:var(--ink-2)}
.mast-meta{color:var(--gold);letter-spacing:.3em}
.idx a{font:400 .78rem/1 var(--f-ui);letter-spacing:.24em;text-transform:uppercase;color:var(--ink-2)}
.idx a[aria-current]{color:var(--gold);box-shadow:inset 0 -1px 0 var(--gold);border-radius:0}
.tool{color:var(--ink)}
.bar{border-bottom:1px solid var(--line)}
.note{text-align:center}.note p{display:inline-block;padding:var(--s-3) var(--s-5);border-block:1px solid var(--line-2);font:italic 400 1.15rem/1.5 var(--f-display);color:var(--ink-2)}
.sec-h{text-align:center}
.sec-h h2{font:300 clamp(2.4rem,11vw,3.8rem)/1 var(--f-display);letter-spacing:.14em;text-transform:uppercase;color:var(--ink)}
.sec-h h2::after{content:"";display:block;width:60px;height:1px;margin:var(--s-3) auto 0;background:var(--gold)}
.sec-sub{font:italic 400 1.15rem/1.4 var(--f-display)}
.sec-meta{justify-content:center;color:var(--gold);letter-spacing:.24em}
.dishes{max-width:780px;margin-inline:auto}
.dish{padding:var(--s-5) 0;border-bottom:1px solid var(--line)}
.dish-n{font:500 1.45rem/1.15 var(--f-display);color:var(--ink)}
.dish-p{font:300 1.05rem/1 var(--f-num);letter-spacing:.08em;color:var(--gold)}
.dish-d{font:italic 400 1.08rem/1.45 var(--f-text)}
.flag{border:1px solid var(--line-2);background:none!important;color:var(--gold)!important;font-weight:500;letter-spacing:.2em}
.tasting{background:var(--card);border:1px solid var(--line-2);outline:1px solid var(--line);outline-offset:6px}
.tasting h2{font:300 2.2rem/1.1 var(--f-display);letter-spacing:.1em;text-transform:uppercase}
.btn{background:var(--gold);color:#0f1512}
.foot{text-align:center}.foot-act,.foot-soc{justify-content:center}.foot-info dt{justify-content:center}
.foot-name{font:300 clamp(2.4rem,11vw,4rem)/1 var(--f-display);letter-spacing:.14em;text-transform:uppercase}
.foot-soc a{border-color:var(--gold);color:var(--gold)}
""")

# ------------------------------------------------------------------ mdc-115 · Riva (ristorante di lusso, mare)
T['i-riva'] = dict(code='mdc-115', label='Riva', family='ristorante di pesce di lusso · orizzonte', demo='pesce-fine', venue=('Riva', 'Portofino'),
  bg='#fbfaf6', color='#fbfaf6', index='none', allergens='text', ring=False,
  fonts=[v2font('Bodoni V2', 'v2-bodoni-400.woff2'), v2font('Bodoni V2', 'v2-bodoni-400i.woff2', '400', 'italic'), v2font('Jost V2', 'v2-jost.woff2', '300 600')], preload=['/assets/fonts/v2-bodoni-400.woff2'],
  logo=dict(key='pesce', bg='#0e2240', ring='#d9c9a8', ink='#d9c9a8', fills={}, top='RIVA', bottom='PORTOFINO', text_ink='#fbfaf6'),
  css=r"""
:root{--bg:#fbfaf6;--bg-2:#f0ece2;--card:#fff;--ink:#0e2240;--ink-2:#47566b;--line:rgba(14,34,64,.12);--line-2:rgba(14,34,64,.35);
  --accent:#0e2240;--on-accent:#fbfaf6;--veg:#2f6b4a;--hot:#a33a26;--sand:#d9c9a8;--coral:#b0563c;
  --f-display:"Bodoni V2",Didot,Georgia,serif;--f-text:"Jost V2",system-ui,sans-serif;--f-ui:"Jost V2",system-ui,sans-serif;--f-num:"Bodoni V2",Didot,Georgia,serif;
  --bar-bg:rgba(251,250,246,.96);--foot-bg:#0e2240;--foot-ink:#fbfaf6;--sheet-bg:#fbfaf6;--r-2:0;--r-sheet:0;
  --ic-size:54px;--ic-ink:#0e2240;--ic-f:#f0e6d2;--ic-k:#c9b48d;--ic-r:#e3a08a;--ic-y:#ecd7a4;--ic-g:#b9cbb0;--ic-gs:#0e2240;--ic-w:#fff;--logo:72px}
/* testata: l'orizzonte sul mare, il sole basso e le righe sottili dell'acqua */
.mast{--sea:clamp(70px,18vw,110px);--sun:clamp(150px,40vw,240px);max-width:none;text-align:center;padding:var(--s-4) var(--gutter) calc(var(--sea) + var(--sun) / 2 + var(--s-5));overflow:hidden}
.mast>*{position:relative;z-index:1;max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast::before{content:"";position:absolute;z-index:0;left:50%;bottom:calc(var(--sea) - var(--sun) / 2);width:var(--sun);aspect-ratio:1;transform:translateX(-50%);border-radius:50%;background:radial-gradient(circle,#f1d9b8,#e7b98f 70%)}
.mast::after{content:"";position:absolute;z-index:0;left:0;right:0;bottom:0;height:var(--sea);background:repeating-linear-gradient(180deg,rgba(14,34,64,.55) 0 1px,var(--bg) 1px 10px);border-top:1.5px solid var(--ink)}
.mast-top{text-align:left}
.mast-kicker{flex-direction:column;align-items:flex-start;gap:var(--s-2);color:var(--ink);font:400 .7rem/1.3 var(--f-ui);letter-spacing:.38em}
.mast-logo{border-radius:50%}
.langs a[aria-current]{background:var(--ink);color:var(--bg)}
.mast-name{margin-top:var(--s-5);font:400 clamp(4rem,22vw,10rem)/.9 var(--f-display);letter-spacing:.04em;color:var(--ink)}
.mast-tag{margin:var(--s-4) auto 0;font:italic 400 1.3rem/1.4 var(--f-display);color:var(--ink-2)}
.mast-meta{letter-spacing:.3em;color:var(--ink)}
.idx a{font:400 .78rem/1 var(--f-ui);letter-spacing:.24em;text-transform:uppercase;color:var(--ink)}
.idx a[aria-current]{box-shadow:inset 0 -1px 0 var(--ink);border-radius:0}
.bar{border-bottom:1px solid var(--line)}
.note{text-align:center}.note p{display:inline-block;font:italic 400 1.15rem/1.5 var(--f-display);color:var(--ink-2)}
.sec-h{text-align:center}
.sec-h h2{font:400 clamp(2.4rem,11vw,3.8rem)/1 var(--f-display);color:var(--ink)}
.sec-h h2::before{content:"";display:block;width:44px;height:8px;margin:0 auto var(--s-3);background:radial-gradient(6px 4px at 6px 0,transparent 98%,var(--ink) 100%,transparent 120%) 0 100%/11px 8px repeat-x}
.sec-sub{font:italic 400 1.1rem/1.4 var(--f-display)}
.sec-meta{justify-content:center;letter-spacing:.24em}
.dishes{display:grid;gap:0 var(--s-7)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{padding:var(--s-5) 0;border-bottom:1px solid var(--line)}
.dish-n{font:400 1.4rem/1.15 var(--f-display);color:var(--ink)}
.dish-p{font:400 1.15rem/1 var(--f-num);color:var(--ink)}
.dish-d{font:300 .98rem/1.5 var(--f-text)}
.flag{border:1px solid var(--ink);background:none!important;color:var(--ink)!important;letter-spacing:.2em}
.foot{text-align:center}.foot-act,.foot-soc{justify-content:center}.foot-info dt{justify-content:center}
.foot-name{font:400 clamp(3rem,15vw,5.4rem)/1 var(--f-display)}
""")

# ---------------------------------------------------------------------------------------------
entries = {}
for slug, t in T.items():
    head = f"""/* =====================================================================
   {t['code']} · "{t['label']}" — {t['family']}
   Generato da tools/v2-illustrati/genera.py: modificare lì, non qui.
   ===================================================================== */
"""
    css = head + '\n'.join(t['fonts']) + '\n' + COMMON.strip() + '\n' + ICONS.strip() + '\n' + (RING.strip() + '\n' if t['ring'] else '') + t['css'].strip() + '\n'
    open(os.path.join(OUT, f'{slug}.css'), 'w', encoding='utf-8').write(css)
    pre = t['preload'] if t.get('preload') else [first_latin(*t['pre_family'])]
    entries[t['code']] = {'bg': t['bg'], 'label': t['label'], 'family': t['family'], 'css': f'{slug}.css', 'fonts': [p for p in pre if p],
                          'color': t['color'], 'index': t['index'], 'allergens': t['allergens'], 'icons': 'ring' if t['ring'] else 'line',
                          'demo': t['demo'], 'venue': {'name': t['venue'][0], 'city': t['venue'][1]}, 'logo': f'/assets/loghi/{t["code"]}.svg'}
    L = t['logo']
    logo(t['code'], L['key'], L['bg'], L['ring'], L['ink'], L['fills'], L['top'], L.get('bottom', ''), L.get('text_ink'))

js = ('// Generato da tools/v2-illustrati/genera.py: i modelli con le illustrazioni dei prodotti\n'
      '// (icons: \'line\' o \'ring\') e un logo d\'esempio per le pagine dimostrative.\n'
      f'export const ILLUSTRATED_THEMES = {json.dumps(entries, ensure_ascii=False, indent=2)};\n')
open(os.path.join(ROOT, 'engine', 'themes-illustrati.js'), 'w', encoding='utf-8').write(js)
print('scritti', len(T), 'modelli')
