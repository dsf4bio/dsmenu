# =====================================================================
# Modelli ridisegnati a dicembre 2026 (al posto dei rifacimenti più deboli):
#   mdc-004 Linea · mdc-014 Brace · mdc-016 Aura · mdc-017 Il Focolare
#   mdc-018 Vesuvio · mdc-019 La Piadaia · mdc-020 Zucchero Velo · mdc-021 The Copper Fox
#   mdc-006 Onda Blu · mdc-013 Bosforo Kebab · mdc-015 Sakura
# Ogni modello: una base comune (struttura, tutta a variabili) + il suo stile.
# python3 tools/v2-nuovi/genera.py  →  assets/v2/themes/n-<nome>.css
# =====================================================================
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'v2', 'themes')

def fontfaces(css):
    s = open(os.path.join(ROOT, 'assets', 'fonts', css), encoding='utf-8').read()
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    return re.sub(r'url\(([^)/]+\.woff2)\)', r'url(/assets/fonts/\1)', s).strip()
def v2font(name, file, weight='400', style='normal'):
    return f'@font-face{{font-family:"{name}";src:url(/assets/fonts/{file}) format("woff2");font-weight:{weight};font-style:{style};font-display:swap}}'

# ---------- base comune: solo struttura, colori e caratteri dalle variabili ----------
COMMON = r"""
body{font:400 1rem/1.55 var(--f-text)}
::selection{background:var(--accent);color:var(--on-accent)}
.mast{position:relative;max-width:var(--wrap);margin:0 auto;padding:var(--s-4) var(--gutter) var(--s-6)}
.mast-top{display:flex;align-items:center;justify-content:space-between;gap:var(--s-3)}
.mast-kicker{display:flex;align-items:center;gap:var(--s-2);min-width:0;font:600 .74rem/1.3 var(--f-ui);letter-spacing:.14em;text-transform:uppercase}
.mast-logo{width:40px;height:40px;border-radius:50%;object-fit:cover;flex:none;background:#fff}
.langs{display:flex;align-items:center;gap:4px;font:600 .76rem/1 var(--f-ui)}
.langs>svg{width:16px;height:16px;opacity:.7}
.langs ul{display:flex;gap:2px;list-style:none}
.langs a{display:grid;place-items:center;min-width:36px;min-height:36px;border-radius:var(--r-pill);text-decoration:none;color:inherit}
.langs a[aria-current]{background:var(--ink);color:var(--bg)}
.mast-name{text-wrap:balance}
.mast-name .w{display:inline-block}
.mast-tag{max-width:36ch;margin-top:var(--s-3);text-wrap:balance}
.mast-meta{margin-top:var(--s-3);font:600 .72rem/1.5 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-2)}
.bar{background:var(--bar-bg);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.idx ol{gap:6px;padding-block:8px}
.idx a{min-height:40px;padding:0 var(--s-3);font:600 .86rem/1 var(--f-ui);color:var(--ink-2);text-decoration:none}
.idx .n{font:600 .7rem/1 var(--f-num);opacity:.7}
.tool{color:var(--ink)}
.note{max-width:var(--wrap);margin:var(--s-6) auto 0;padding:0 var(--gutter)}
.note p{max-width:60ch;font:400 .98rem/1.5 var(--f-text)}
.sec{max-width:var(--wrap);margin:clamp(48px,10vw,96px) auto 0;padding:0 var(--gutter)}
.sec-h{margin-bottom:var(--s-4)}
.sec-sub{margin-top:var(--s-1);color:var(--ink-2)}
.sec-meta{display:flex;flex-wrap:wrap;gap:var(--s-2) var(--s-3);margin-top:var(--s-2);font:600 .7rem/1 var(--f-ui);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-2)}
.sec-hours{display:inline-flex;align-items:center;gap:5px}.sec-hours svg{width:13px;height:13px}
.sec-now{color:var(--accent)}
.dish-in{display:grid;grid-template-columns:1fr 44px;column-gap:var(--s-2)}
.dish-head,.dish-d,.dish-meta{grid-column:1}
.dish-add{grid-column:2;grid-row:1/span 3;align-self:start;margin:-8px -6px 0 0}
.dish-head{grid-template-columns:minmax(0,1fr) auto;align-items:baseline}
.dish-lead{display:none}
.dish-p{font-variant-numeric:tabular-nums;white-space:nowrap}
.dish-d{margin-top:4px;color:var(--ink-2)}
.dish-meta{margin-top:var(--s-2)}
.dish-open{text-decoration:none}
.al{color:var(--ink-2)}
.flag,.tag{font:700 .64rem/1 var(--f-ui);letter-spacing:.07em;text-transform:uppercase;padding:5px 8px}
.tag{padding-inline:2px}
.f-consigliato{background:var(--accent);color:var(--on-accent)}
.flag:not(.f-consigliato){background:var(--bg-2);color:var(--ink)}
.tag-veg{color:var(--veg)}.tag-hot{color:var(--hot)}.tag-lb{color:var(--ink-2)}
.is-so .dish-p{text-decoration:line-through}
.is-picked .dish-n{color:var(--accent)}
.tasting{max-width:560px;margin:clamp(48px,10vw,96px) auto 0;padding:var(--s-6) var(--s-5);text-align:center;background:var(--card)}
.tasting-k{font:700 .7rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.tasting h2{margin-top:var(--s-2);font:400 2rem/1.1 var(--f-display)}
.tasting li{padding:var(--s-2) 0}
.tasting-p{margin-top:var(--s-3);font:700 1.3rem/1 var(--f-num)}
.tasting-n{margin-top:var(--s-2);color:var(--ink-2)}
.hidden-note{text-align:center}
.empty{text-align:center}
.foot{margin-top:clamp(64px,12vw,120px);background:var(--foot-bg);color:var(--foot-ink);padding:clamp(48px,9vw,88px) 0 calc(96px + env(safe-area-inset-bottom))}
.foot-in{max-width:var(--wrap);margin:0 auto;padding:0 var(--gutter)}
.foot-info{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:var(--s-4);margin-top:var(--s-5)}
.foot-info dt{display:flex;align-items:center;gap:6px;font:700 .68rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;margin-bottom:6px;opacity:.8}
.foot-info dt svg{width:14px;height:14px}
.foot-info dd{font:400 1rem/1.5 var(--f-text)}
.foot-info a{color:inherit;text-underline-offset:3px}
.foot-act{margin-top:var(--s-5)}
.act{padding:0 var(--s-4);border:1px solid currentColor;border-radius:var(--r-pill);color:inherit;font:600 .84rem/1 var(--f-ui)}
.foot-soc{margin-top:var(--s-3)}.foot-soc a{color:inherit;border-radius:50%}
.foot-al{max-width:64ch;margin-top:var(--s-6);font:400 .86rem/1.55 var(--f-text);opacity:.85}
.foot-by{margin-top:var(--s-4);font:400 .76rem/1.5 var(--f-ui);opacity:.75}.foot-by a{color:inherit}
.foot :focus-visible{outline-color:currentColor}
.sheet{background:var(--sheet-bg);border-radius:var(--r-sheet) var(--r-sheet) 0 0}
@media (min-width:700px){.sheet{border-radius:var(--r-sheet)}}
.sheet-h h2{font:400 1.9rem/1 var(--f-display)}
.sheet legend{font:700 .7rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-2)}
.sheet label span{border-radius:var(--r-2);background:var(--bg-2);font:500 .95rem/1.2 var(--f-ui)}
.sheet label input:checked+span{background:var(--ink);color:var(--bg)}
.sheet label input:focus-visible+span{outline:2px solid var(--accent);outline-offset:2px}
.sheet-f{background:var(--sheet-bg);border-top:1px solid var(--line)}
.btn,.btn-ghost{font:700 .9rem/1 var(--f-ui)}
.btn{background:var(--accent);color:var(--on-accent)}
.btn-ghost{border-color:var(--line-2);color:var(--ink)}
.sd-k0{font:700 .7rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-2)}
.picks-bar{background:var(--ink);color:var(--bg);font:700 .86rem/1 var(--f-ui)}
"""

THEMES = {}

# ------------------------------------------------------------------ mdc-004 · Linea (caffè, segnaletica della metropolitana)
THEMES['n-linea'] = dict(code='mdc-004', label='Linea', about='bar e caffetteria come la segnaletica della metropolitana di Milano',
fonts=[v2font('Archivo N', 'v2-archivo.woff2', '100 900'), v2font('Plex Mono N', 'v2-plexmono-500.woff2', '500')],
css=r"""
:root{--bg:#f6f5f0;--bg-2:#e9e7df;--card:#fff;--ink:#111;--ink-2:#4d4d4a;--line:rgba(0,0,0,.12);--line-2:rgba(0,0,0,.3);
  --accent:#d0021b;--on-accent:#fff;--veg:#1f6b3a;--hot:#b8001a;
  --f-display:"Archivo N",system-ui,sans-serif;--f-text:"Archivo N",system-ui,sans-serif;--f-ui:"Archivo N",system-ui,sans-serif;--f-num:"Plex Mono N",ui-monospace,monospace;
  --bar-bg:rgba(246,245,240,.94);--foot-bg:#111;--foot-ink:#f6f5f0;--sheet-bg:#f6f5f0;--r-2:4px;--r-sheet:14px;--r-pill:999px;--bar-h:58px}
body{font-stretch:100%}
/* testata: la linea rossa e il nome della «fermata» */
.mast{padding-top:0}
.mast::before{content:"";display:block;height:14px;margin:0 calc(-1 * var(--gutter)) var(--s-4);background:var(--accent)}
.mast-kicker{color:var(--ink)}
.mast-kicker::before{content:"M";display:grid;place-items:center;width:28px;height:28px;border-radius:4px;background:var(--accent);color:#fff;font:900 1rem/1 var(--f-display);letter-spacing:0}
.mast-name{margin-top:clamp(28px,8vw,64px);font:850 clamp(3.2rem,16vw,8.4rem)/.88 var(--f-display);letter-spacing:-.045em}
.mast-rule{position:relative;height:6px;margin-top:var(--s-5);background:var(--accent);border-radius:3px}
.mast-rule::before,.mast-rule::after{content:"";position:absolute;top:50%;width:18px;height:18px;margin-top:-9px;border-radius:50%;background:var(--bg);border:5px solid var(--accent)}
.mast-rule::before{left:0}.mast-rule::after{right:0}
.mast-tag{font:500 clamp(1.1rem,4vw,1.4rem)/1.35 var(--f-text);letter-spacing:-.01em}
.mast-meta{font-family:var(--f-num);letter-spacing:.04em}
/* barra: fermate */
.bar{box-shadow:0 1px 0 var(--line)}
.idx a{border-radius:4px;color:var(--ink);font-weight:700}
.idx .n{font-family:var(--f-num);opacity:1;color:var(--accent)}
.idx a[aria-current]{background:var(--ink);color:#fff}.idx a[aria-current] .n{color:#fff}
.note p{padding:var(--s-3) var(--s-4);background:#ffe14a;border-radius:4px;font:600 .95rem/1.45 var(--f-ui)}
/* sezione: il cartello della fermata */
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-3);align-items:center}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;display:grid;place-items:center;width:52px;height:52px;border-radius:6px;background:var(--accent);color:#fff;font:700 1.15rem/1 var(--f-num)}
.sec-h h2{font:850 clamp(1.9rem,8vw,2.8rem)/1 var(--f-display);letter-spacing:-.03em;text-transform:uppercase}
.sec-sub{font:500 .95rem/1.4 var(--f-text)}
.sec-meta,.sec-hours{font-family:var(--f-num);letter-spacing:.02em}
/* piatti: le fermate lungo la linea */
.dishes{position:relative;margin-left:13px;border-left:6px solid var(--accent);padding-left:var(--s-4)}
.dish{position:relative;padding:var(--s-3) 0}
.dish::before{content:"";position:absolute;left:calc(-1 * var(--s-4) - 15px);top:calc(var(--s-3) + 4px);width:12px;height:12px;border-radius:50%;background:var(--bg);border:4px solid var(--accent)}
.dish+.dish{border-top:1px solid var(--line)}
.dish-n{font:750 1.12rem/1.2 var(--f-display);letter-spacing:-.01em}
.dish-p{font:500 1rem/1 var(--f-num)}
.dish-d{font:400 .94rem/1.45 var(--f-text)}
.flag{border-radius:3px}
.al li{width:24px;height:24px}.al svg{width:17px;height:17px}
@media (min-width:900px){.dishes{display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s-7)}.dish+.dish{border-top:0}.dish{border-bottom:1px solid var(--line)}}
.tasting{border-radius:6px;border-top:10px solid var(--accent)}
.foot-name{font:850 clamp(2.4rem,11vw,4.4rem)/.9 var(--f-display);letter-spacing:-.04em}
.foot::before{content:"";display:block;height:6px;margin:calc(-1 * clamp(48px,9vw,88px)) 0 clamp(40px,8vw,72px);background:var(--accent)}
.act{border-radius:4px}
""")

# ------------------------------------------------------------------ mdc-014 · Brace (griglia, cartellini della macelleria)
THEMES['n-brace'] = dict(code='mdc-014', label='Fuoco & Brace', about='carne alla brace con i cartellini della macelleria',
fonts=[fontfaces('alfaslabone-nunito.css')],
css=r"""
:root{--bg:#171311;--bg-2:#2a2320;--card:#efe3cc;--ink:#f3eadb;--ink-2:#c9b9a3;--line:rgba(243,234,219,.14);--line-2:rgba(243,234,219,.3);
  --accent:#e2552a;--on-accent:#1a0f0a;--veg:#9ccc7a;--hot:#ff8a5c;--paper-ink:#2b1d16;--paper-ink-2:#5a4436;--stamp:#a8261c;
  --f-display:"Alfa Slab One",Georgia,serif;--f-text:"Nunito",system-ui,sans-serif;--f-ui:"Nunito",system-ui,sans-serif;--f-num:"Alfa Slab One",Georgia,serif;
  --bar-bg:rgba(23,19,17,.94);--foot-bg:#0f0c0a;--foot-ink:#f3eadb;--sheet-bg:#211b18;--r-2:6px;--r-sheet:16px;color-scheme:dark}
body{background:radial-gradient(120% 60% at 50% 0,#3a1d12 0,transparent 60%),var(--bg)}
/* testata: le braci */
.mast{padding-bottom:var(--s-7)}
.mast::after{content:"";position:absolute;left:0;right:0;bottom:0;height:48px;background:radial-gradient(circle at 10% 100%,rgba(255,110,40,.55),transparent 40%),radial-gradient(circle at 40% 100%,rgba(255,150,60,.45),transparent 35%),radial-gradient(circle at 75% 100%,rgba(255,90,30,.5),transparent 40%);filter:blur(6px);pointer-events:none}
.mast-kicker{display:inline-flex;padding:6px 10px;border:2px solid var(--accent);color:var(--accent);transform:rotate(-2deg)}
.mast-name{margin-top:clamp(36px,9vw,72px);font:400 clamp(3rem,15vw,7.6rem)/.92 var(--f-display);color:var(--ink);text-shadow:0 0 30px rgba(226,85,42,.35)}
.mast-name .w:nth-child(2){color:var(--accent)}
.mast-tag{font:500 clamp(1.05rem,3.8vw,1.3rem)/1.45 var(--f-text);color:var(--ink-2)}
.mast-rule{display:none}
.idx a[aria-current]{background:var(--accent);color:var(--on-accent);border-radius:4px}
.idx a{border-radius:4px}
.note p{padding:var(--s-3) var(--s-4);border-left:4px solid var(--accent);background:var(--bg-2);color:var(--ink)}
/* sezione: il timbro */
.sec-h{text-align:left}
.sec-no{display:inline-grid;place-items:center;width:54px;height:54px;margin-bottom:var(--s-3);border:3px double var(--accent);border-radius:50%;color:var(--accent);font:400 1.1rem/1 var(--f-num);transform:rotate(-8deg)}
.sec-h h2{font:400 clamp(2rem,9vw,3rem)/1 var(--f-display)}
.sec-sub{font:600 .95rem/1.4 var(--f-text)}
/* piatti: i cartellini di carta da macelleria */
.dishes{display:grid;gap:var(--s-4)}
@media (min-width:760px){.dishes{grid-template-columns:1fr 1fr}}
.dish{position:relative;background:var(--card);color:var(--paper-ink);border-radius:4px 18px 18px 4px;padding:var(--s-4) var(--s-4) var(--s-4) calc(var(--s-4) + 22px);box-shadow:0 14px 26px -16px rgba(0,0,0,.8)}
.dish:nth-child(odd){transform:rotate(-.6deg)}.dish:nth-child(even){transform:rotate(.5deg)}
.dish::before{content:"";position:absolute;left:12px;top:50%;width:14px;height:14px;margin-top:-7px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 2px #b9a789}
.dish::after{content:"";position:absolute;left:34px;top:10px;bottom:10px;border-left:2px dashed rgba(43,29,22,.25)}
.dish-in{padding-left:var(--s-3)}
.dish-n{font:400 1.25rem/1.15 var(--f-display);color:var(--paper-ink)}
.dish-p{font:400 1.25rem/1 var(--f-num);color:var(--stamp)}
.dish-d{font:600 .93rem/1.45 var(--f-text);color:var(--paper-ink-2)}
.dish .al,.dish .tag-lb{color:var(--paper-ink-2)}
.dish .tag-veg{color:#2f6b25}.dish .tag-hot{color:var(--stamp)}
.dish .flag:not(.f-consigliato){background:rgba(43,29,22,.1);color:var(--paper-ink)}
.dish .f-consigliato{background:var(--stamp);color:#fff;transform:rotate(-3deg)}
.dish .dish-add.dish-add.dish-add{color:var(--paper-ink-2)}
.dish .dish-add.dish-add.dish-add[aria-pressed=true]{color:#c4122f}
.tasting{background:var(--card);color:var(--paper-ink);border-radius:6px}
.foot-name{font:400 clamp(2.2rem,10vw,4rem)/1 var(--f-display);color:var(--accent)}
""")

# ------------------------------------------------------------------ mdc-016 · Aura (cucina contemporanea a blocchi di colore)
THEMES['n-aura'] = dict(code='mdc-016', label='Aura', about='cucina contemporanea a blocchi di colore',
fonts=[fontfaces('syne-manrope.css')],
css=r"""
:root{--bg:#f4f1ea;--bg-2:#e7e2d6;--card:#fbf9f4;--ink:#1c1c1a;--ink-2:#4f4d47;--line:rgba(28,28,26,.14);--line-2:rgba(28,28,26,.35);
  --accent:#3f5a3a;--on-accent:#fff;--veg:#3f5a3a;--hot:#a3361f;
  --f-display:"Syne",system-ui,sans-serif;--f-text:"Manrope",system-ui,sans-serif;--f-ui:"Manrope",system-ui,sans-serif;--f-num:"Manrope",system-ui,sans-serif;
  --bar-bg:rgba(244,241,234,.94);--foot-bg:#1c1c1a;--foot-ink:#f4f1ea;--sheet-bg:#f4f1ea;--r-2:0;--r-sheet:0;--r-pill:0}
/* testata: il nome enorme in minuscolo, un quadrato pieno accanto */
.mast-kicker{color:var(--ink-2)}
.mast-name{margin-top:clamp(40px,10vw,96px);font:800 clamp(3.6rem,19vw,10rem)/.85 var(--f-display);letter-spacing:-.05em;text-transform:lowercase}
.mast-name::after{content:"";display:inline-block;width:.22em;height:.22em;margin-left:.06em;background:var(--accent);vertical-align:baseline}
.mast-rule{display:none}
.mast-tag{font:500 clamp(1.1rem,4vw,1.45rem)/1.4 var(--f-text)}
.idx a[aria-current]{color:var(--ink);box-shadow:inset 0 -3px 0 var(--accent)}
.idx .n{opacity:1;color:var(--ink-2)}
.note p{font:600 1rem/1.5 var(--f-text);border-top:2px solid var(--ink);padding-top:var(--s-3)}
/* sezioni: ogni sezione è un blocco di colore a tutta larghezza */
.sec{max-width:none;margin-top:0;padding:clamp(48px,10vw,88px) var(--gutter);background:var(--block,#dfe5d2)}
.sec:nth-of-type(3n+2){--block:#ecc9b2}.sec:nth-of-type(3n){--block:#e8dcc0}
.sec>*{max-width:var(--wrap);margin-inline:auto}
main>.sec:first-of-type{margin-top:clamp(40px,8vw,72px)}
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-4);align-items:end;margin-bottom:var(--s-5)}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;font:800 clamp(4rem,20vw,7rem)/.8 var(--f-display);color:transparent;-webkit-text-stroke:2px var(--ink);letter-spacing:-.04em}
.sec-h h2{font:800 clamp(2rem,9vw,3.2rem)/.95 var(--f-display);letter-spacing:-.03em;text-transform:lowercase}
.sec-sub{font:600 .95rem/1.4 var(--f-text);color:var(--ink)}
.sec-meta{color:var(--ink)}
.dishes{border-top:2px solid var(--ink)}
.dish{border-bottom:1px solid var(--line-2);padding:var(--s-4) 0}
.dish-n{font:700 1.15rem/1.25 var(--f-text)}
.dish-p{font:700 1.05rem/1 var(--f-num)}
.dish-d{font:500 .95rem/1.5 var(--f-text);color:#3a3934}
.al,.tag-lb{color:#3a3934}
.flag:not(.f-consigliato){background:rgba(28,28,26,.1)}
@media (min-width:900px){.dishes{display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s-7)}}
.tasting{background:var(--ink);color:var(--bg)}.tasting .tasting-k{color:#c9d6b4}.tasting-n{color:#d8d3c7}
.foot{margin-top:0}
.foot-name{font:800 clamp(2.6rem,12vw,5rem)/.9 var(--f-display);letter-spacing:-.04em;text-transform:lowercase}
""")

# ------------------------------------------------------------------ mdc-017 · Il Focolare (il quaderno della nonna)
THEMES['n-quaderno'] = dict(code='mdc-017', label='Il Focolare', about='trattoria di famiglia, il quaderno delle ricette',
fonts=[fontfaces('caveat-lora.css')],
css=r"""
:root{--bg:#fdfaf0;--bg-2:#f1ebd8;--card:#fffdf6;--ink:#1f2a44;--ink-2:#46506a;--line:rgba(31,42,68,.16);--line-2:rgba(31,42,68,.35);
  --accent:#b3261e;--on-accent:#fff;--veg:#2e6b3a;--hot:#b3261e;--rule:rgba(76,120,190,.22);
  --f-display:"Caveat",cursive;--f-text:"Lora",Georgia,serif;--f-ui:"Lora",Georgia,serif;--f-num:"Caveat",cursive;
  --bar-bg:rgba(253,250,240,.95);--foot-bg:#1f2a44;--foot-ink:#fdfaf0;--sheet-bg:#fdfaf0;--r-2:4px;--r-sheet:12px}
/* la pagina a righe con il margine rosso */
body{background:linear-gradient(90deg,transparent 0 calc(var(--gutter) - 10px),rgba(179,38,30,.35) calc(var(--gutter) - 10px) calc(var(--gutter) - 8px),transparent calc(var(--gutter) - 8px)),repeating-linear-gradient(180deg,transparent 0 31px,var(--rule) 31px 32px),var(--bg)}
.mast-kicker{font:italic 500 .95rem/1.3 var(--f-text);letter-spacing:0;text-transform:none;color:var(--ink-2)}
.mast-name{position:relative;margin-top:clamp(40px,10vw,80px);font:700 clamp(3.6rem,17vw,8rem)/.9 var(--f-display);color:var(--ink);transform:rotate(-2deg)}
/* nastro adesivo sul nome */
.mast-name::before{content:"";position:absolute;left:-6px;top:-18px;width:120px;height:30px;background:rgba(240,200,90,.55);transform:rotate(-6deg);z-index:-1}
.mast-rule{display:none}
.mast-tag{font:italic 400 clamp(1.1rem,4vw,1.35rem)/1.5 var(--f-text)}
.mast-meta{font:italic 500 .9rem/1.5 var(--f-text);letter-spacing:0;text-transform:none}
.idx a{font:700 1.35rem/1 var(--f-display);color:var(--ink-2)}
.idx .n{display:none}
.idx a[aria-current]{color:var(--accent);text-decoration:underline wavy var(--accent) 1.5px;text-underline-offset:6px}
.note p{padding:var(--s-3) var(--s-4);background:#fff6c4;box-shadow:0 8px 18px -14px rgba(0,0,0,.4);transform:rotate(-1deg);font:italic 400 1rem/1.5 var(--f-text)}
.sec-h{margin-bottom:var(--s-3)}
.sec-no{display:none}
.sec-h h2{display:inline-block;font:700 clamp(2.6rem,11vw,3.8rem)/1 var(--f-display);color:var(--accent);text-decoration:underline wavy var(--accent) 2px;text-underline-offset:10px;text-decoration-skip-ink:none}
.sec-sub{margin-top:var(--s-3);font:italic 400 1.02rem/1.4 var(--f-text)}
.sec-meta{font:italic 500 .85rem/1 var(--f-text);letter-spacing:0;text-transform:none}
/* le righe del quaderno: ogni piatto scritto a mano */
.dish{padding:var(--s-3) 0}
.dish-n{font:700 1.75rem/1.05 var(--f-display);color:var(--ink)}
.dish-p{font:700 1.6rem/1 var(--f-num);color:var(--accent)}
.dish-d{font:400 .96rem/1.6 var(--f-text);color:var(--ink-2)}
.flag{border-radius:2px;font-family:var(--f-text)}
.f-consigliato{transform:rotate(-2deg)}
.tag,.flag{text-transform:none;letter-spacing:0;font:italic 600 .82rem/1 var(--f-text)}
@media (min-width:900px){.dishes{display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s-7)}}
.tasting{background:#fff6c4;transform:rotate(1deg)}
.foot-name{font:700 clamp(2.8rem,12vw,4.6rem)/1 var(--f-display)}
.foot-info dd,.foot-al{font-style:italic}
""")

# ------------------------------------------------------------------ mdc-018 · Vesuvio (cartolina e francobolli di Napoli)
THEMES['n-cartolina'] = dict(code='mdc-018', label='Vesuvio', about='pizza fritta, cartolina e francobolli di Napoli',
fonts=[fontfaces('bowlbyone-inter.css')],
css=r"""
:root{--bg:#f2ecdf;--bg-2:#e4dcc9;--card:#fffdf7;--ink:#1b2a5e;--ink-2:#47527a;--line:rgba(27,42,94,.16);--line-2:rgba(27,42,94,.35);
  --accent:#c8202f;--on-accent:#fff;--veg:#2b6a3a;--hot:#c8202f;--sun:#f2b441;
  --f-display:"Bowlby One",Impact,sans-serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Bowlby One",Impact,sans-serif;
  --bar-bg:rgba(242,236,223,.95);--foot-bg:#1b2a5e;--foot-ink:#f2ecdf;--sheet-bg:#fffdf7;--r-2:8px;--r-sheet:18px}
/* testata: la cartolina, con il francobollo e il timbro */
.mast{margin-top:var(--s-3);background:var(--card);border-radius:4px;box-shadow:0 18px 40px -24px rgba(27,42,94,.5);margin-inline:var(--gutter);padding:var(--s-4) var(--s-4) var(--s-6)}
@media (min-width:1280px){.mast{margin-inline:auto}}
.mast::before{content:"";position:absolute;right:18px;top:60px;width:58px;height:70px;background:radial-gradient(circle at 50% 120%,var(--sun) 0 30%,transparent 31%),linear-gradient(var(--accent),var(--accent));border:4px solid var(--card);outline:2px dashed var(--ink-2);transform:rotate(4deg)}
.mast::after{content:"NAPOLI";position:absolute;right:66px;top:78px;display:grid;place-items:center;width:64px;height:64px;border:2px solid rgba(27,42,94,.4);border-radius:50%;font:700 .52rem/1 var(--f-ui);letter-spacing:.2em;color:rgba(27,42,94,.55);transform:rotate(-14deg)}
.mast-kicker{color:var(--accent)}
.mast-name{position:relative;z-index:1;margin-top:clamp(96px,26vw,120px);font:400 clamp(3rem,15vw,7rem)/.92 var(--f-display);color:var(--ink)}
.mast-rule{height:10px;margin-top:var(--s-4);background:repeating-linear-gradient(90deg,var(--accent) 0 14px,var(--card) 14px 20px,var(--ink) 20px 34px,var(--card) 34px 40px)}
.mast-tag{font:600 1.05rem/1.45 var(--f-text);color:var(--ink-2)}
.idx a{border-radius:999px;color:var(--ink)}
.idx a[aria-current]{background:var(--ink);color:#fff}
.note p{padding:var(--s-3) var(--s-4);background:var(--sun);color:var(--ink);border-radius:8px;font-weight:600}
/* sezione: un francobollo */
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-3);align-items:center}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;display:grid;place-items:center;width:54px;height:62px;background:var(--accent);color:#fff;font:400 1.2rem/1 var(--f-display);outline:2px dashed var(--accent);outline-offset:3px;transform:rotate(-3deg)}
.sec-h h2{font:400 clamp(1.9rem,8vw,2.8rem)/1 var(--f-display);color:var(--ink)}
.sec-sub{font:600 .95rem/1.4 var(--f-text)}
/* piatti: il retro della cartolina, con le righe dell'indirizzo */
.dishes{background:var(--card);border-radius:6px;padding:var(--s-2) var(--s-4);box-shadow:0 14px 30px -22px rgba(27,42,94,.55)}
.dish{padding:var(--s-4) 0;border-bottom:1.5px dashed var(--line-2)}.dish:last-child{border-bottom:0}
.dish-n{font:400 1.2rem/1.15 var(--f-display);color:var(--ink)}
.dish-p{display:grid;place-items:center;min-width:62px;height:30px;padding:0 8px;border-radius:999px;background:var(--accent);color:#fff;font:400 .95rem/1 var(--f-num)}
.dish-d{font:500 .94rem/1.45 var(--f-text)}
@media (min-width:900px){.dishes{display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s-7)}.dish:nth-last-child(2){border-bottom:0}}
.flag{border-radius:999px}
.tasting{border-radius:6px}
.foot-name{font:400 clamp(2.4rem,11vw,4.2rem)/1 var(--f-display)}
.foot::before{content:"";display:block;height:12px;margin:calc(-1 * clamp(48px,9vw,88px)) 0 clamp(40px,8vw,72px);background:repeating-linear-gradient(90deg,var(--accent) 0 14px,var(--foot-bg) 14px 20px,#f2ecdf 20px 34px,var(--foot-bg) 34px 40px)}
""")

# ------------------------------------------------------------------ mdc-019 · La Piadaia (chiosco in riviera, ombrelloni a righe)
THEMES['n-riviera'] = dict(code='mdc-019', label='La Piadaia', about='chiosco di piadine in riviera, ombrelloni a righe',
fonts=[fontfaces('fredoka-nunito.css')],
css=r"""
:root{--bg:#fbf3df;--bg-2:#f1e4c2;--card:#fff;--ink:#0f3550;--ink-2:#3d5a70;--line:rgba(15,53,80,.14);--line-2:rgba(15,53,80,.32);
  --accent:#1666a3;--on-accent:#fff;--veg:#2a7a43;--hot:#d1431f;--sun:#ffc93c;--coral:#d4492a;
  --f-display:"Fredoka",system-ui,sans-serif;--f-text:"Nunito",system-ui,sans-serif;--f-ui:"Nunito",system-ui,sans-serif;--f-num:"Fredoka",system-ui,sans-serif;
  --bar-bg:rgba(251,243,223,.95);--foot-bg:#0f3550;--foot-ink:#fbf3df;--sheet-bg:#fffdf7;--r-2:16px;--r-sheet:24px}
/* testata: la tenda a righe dell'ombrellone, con il bordo a festoni */
.mast{padding-top:0;text-align:center}
.mast::before{content:"";display:block;height:84px;margin:0 calc(-1 * var(--gutter)) var(--s-4);background:repeating-linear-gradient(90deg,var(--accent) 0 34px,#fff 34px 68px);-webkit-mask:radial-gradient(18px at 17px 100%,#0000 97%,#000) 0 0/34px 100%;mask:radial-gradient(18px at 17px 100%,#0000 97%,#000) 0 0/34px 100%}
.mast-top{text-align:left}
.mast-kicker{color:var(--accent)}
.mast-name{margin-top:clamp(24px,7vw,56px);font:600 clamp(3.2rem,15vw,7rem)/.95 var(--f-display);color:var(--ink)}
.mast-name .w:last-child{color:var(--coral)}.mast-name .w:only-child{color:var(--ink)}
.mast-rule{width:96px;height:12px;margin:var(--s-4) auto 0;background:radial-gradient(circle at 6px 6px,var(--sun) 5px,transparent 5.5px) 0 0/24px 12px repeat-x}
.mast-tag{margin-inline:auto;font:700 clamp(1.05rem,3.8vw,1.3rem)/1.45 var(--f-text);color:var(--ink-2)}
.idx a{border-radius:999px;background:#fff;color:var(--ink);box-shadow:inset 0 0 0 2px var(--line)}
.idx a[aria-current]{background:var(--accent);color:#fff;box-shadow:none}
.note p{margin-inline:auto;padding:var(--s-3) var(--s-4);border-radius:18px;background:var(--sun);color:var(--ink);font-weight:700;text-align:center}
/* sezione: il titolo sull'onda */
.sec-h{text-align:center}
.sec-no{display:inline-grid;place-items:center;width:48px;height:48px;margin-bottom:var(--s-2);border-radius:50%;background:var(--sun);color:var(--ink);font:600 1.1rem/1 var(--f-display)}
.sec-h h2{font:600 clamp(2.1rem,9vw,3.2rem)/1 var(--f-display);color:var(--accent)}
.sec-h h2::after{content:"";display:block;width:120px;height:10px;margin:var(--s-2) auto 0;background:radial-gradient(10px at 50% -2px,#0000 90%,var(--coral)) 0 0/20px 10px;-webkit-mask:radial-gradient(10px at 50% 12px,#000 90%,#0000) 10px 0/20px 10px;mask:radial-gradient(10px at 50% 12px,#000 90%,#0000) 10px 0/20px 10px}
.sec-sub{font:700 .95rem/1.4 var(--f-text)}
.sec-meta{justify-content:center}
/* piatti: schede bianche, prezzo sull'adesivo giallo */
.dishes{display:grid;gap:var(--s-4)}
@media (min-width:760px){.dishes{grid-template-columns:1fr 1fr}}
.dish{background:var(--card);border-radius:22px;padding:var(--s-4) var(--s-4) var(--s-4) var(--s-5);box-shadow:0 2px 0 var(--line),0 16px 28px -20px rgba(15,53,80,.5)}
.dish-n{font:600 1.3rem/1.1 var(--f-display);color:var(--ink)}
.dish-p{display:grid;place-items:center;width:62px;height:62px;margin:-28px -6px 0 0;border-radius:50%;background:var(--sun);color:var(--ink);font:600 1rem/1 var(--f-num);transform:rotate(-10deg);box-shadow:0 6px 12px -6px rgba(0,0,0,.3)}
.dish-head{align-items:start}
.dish-d{font:600 .95rem/1.45 var(--f-text)}
.flag{border-radius:999px}
.tasting{border-radius:24px}
.foot{border-radius:40px 40px 0 0}
.foot-name{font:600 clamp(2.4rem,11vw,4.2rem)/1 var(--f-display);color:var(--sun)}
.act{border-radius:999px}
""")

# ------------------------------------------------------------------ mdc-020 · Zucchero Velo (caffè storico liberty)
THEMES['n-liberty'] = dict(code='mdc-020', label='Zucchero Velo', about='caffè storico liberty, verde bottiglia e oro',
fonts=[fontfaces('josefinsans-librebaskerville.css')],
css=r"""
:root{--bg:#f3ead6;--bg-2:#e7dcc1;--card:#faf5e8;--ink:#173b30;--ink-2:#41594f;--line:rgba(23,59,48,.18);--line-2:rgba(23,59,48,.4);
  --accent:#7a5c14;--on-accent:#fff;--gold:#b8923d;--veg:#2f6b3f;--hot:#9c2f1f;
  --f-display:"Libre Baskerville",Georgia,serif;--f-text:"Libre Baskerville",Georgia,serif;--f-ui:"Josefin Sans",system-ui,sans-serif;--f-num:"Josefin Sans",system-ui,sans-serif;
  --bar-bg:rgba(243,234,214,.95);--foot-bg:#173b30;--foot-ink:#f3ead6;--sheet-bg:#faf5e8;--r-2:2px;--r-sheet:6px}
/* testata: la cornice dello specchio, con gli angoli */
.mast{text-align:center}
.mast-top{text-align:left}
.mast-kicker{font:600 .78rem/1.3 var(--f-ui);letter-spacing:.24em;color:var(--accent)}
.mast-name{position:relative;margin:clamp(40px,10vw,72px) auto 0;padding:var(--s-5) var(--s-4);max-width:560px;border:2px solid var(--gold);outline:1px solid var(--gold);outline-offset:6px;font:400 clamp(2.6rem,12vw,5.4rem)/1.02 var(--f-display);color:var(--ink)}
.mast-name .w:last-child{font-style:italic}.mast-name .w:only-child{font-style:normal}
.mast-name::before,.mast-name::after{content:"❧";position:absolute;font:400 1.3rem/1 var(--f-display);color:var(--gold);background:var(--bg);padding:0 8px}
.mast-name::before{top:-.75em;left:50%;transform:translateX(-50%)}
.mast-name::after{bottom:-.75em;left:50%;transform:translateX(-50%) rotate(180deg)}
.mast-rule{display:none}
.mast-tag{margin:var(--s-5) auto 0;font:italic 400 clamp(1.05rem,3.8vw,1.3rem)/1.5 var(--f-text);color:var(--ink-2)}
.mast-meta{font-family:var(--f-ui);letter-spacing:.2em}
.idx a{font:600 .82rem/1 var(--f-ui);letter-spacing:.16em;text-transform:uppercase;color:var(--ink-2)}
.idx .n{display:none}
.idx a[aria-current]{color:var(--ink);box-shadow:inset 0 -2px 0 var(--gold)}
.note p{margin-inline:auto;text-align:center;font:italic 400 1rem/1.6 var(--f-text);border-block:1px solid var(--gold);padding:var(--s-3) 0}
.note{text-align:center}
/* sezioni: titolo centrato con il fregio */
.sec-h{text-align:center}
.sec-no{display:none}
.sec-h h2{font:400 clamp(2rem,8.5vw,3rem)/1.05 var(--f-display);color:var(--ink)}
.sec-h h2::after{content:"✦";display:block;margin-top:var(--s-2);font-size:1rem;color:var(--gold)}
.sec-sub{font:italic 400 1rem/1.4 var(--f-text)}
.sec-meta{justify-content:center;font-family:var(--f-ui);letter-spacing:.18em}
/* piatti: la carta del caffè, con i puntini fino al prezzo */
.dishes{max-width:720px;margin-inline:auto}
.dish{padding:var(--s-4) 0;border-bottom:1px solid var(--line)}
.dish-head{grid-template-columns:minmax(0,auto) minmax(18px,1fr) auto}
.dish-lead{display:block;align-self:end;margin-bottom:.4em;border-bottom:2px dotted var(--line-2)}
.dish-n{font:400 1.18rem/1.3 var(--f-display);color:var(--ink)}
.dish-p{font:600 1.05rem/1 var(--f-num);color:var(--accent);letter-spacing:.04em}
.dish-d{font:italic 400 .93rem/1.55 var(--f-text)}
.flag{border-radius:0;font-family:var(--f-ui);letter-spacing:.14em}
.f-consigliato{background:var(--ink);color:var(--bg)}
.tasting{border:2px solid var(--gold);outline:1px solid var(--gold);outline-offset:5px;background:var(--card)}
.foot{text-align:center}
.foot-name{font:italic 400 clamp(2.2rem,10vw,3.8rem)/1.05 var(--f-display);color:#e5cf96}
.foot-act,.foot-soc{justify-content:center}
.foot-info dt{justify-content:center}
""")

# ------------------------------------------------------------------ mdc-021 · The Copper Fox (birrificio, etichette delle birre)
THEMES['n-etichetta'] = dict(code='mdc-021', label='The Copper Fox', about='birrificio artigianale, le etichette delle birre',
fonts=[fontfaces('bigshouldersdisplay-inter.css')],
css=r"""
:root{--bg:#11252a;--bg-2:#1b343a;--card:#f1e6d0;--ink:#f1e6d0;--ink-2:#b9c6c2;--line:rgba(241,230,208,.14);--line-2:rgba(241,230,208,.32);
  --accent:#d07a3a;--on-accent:#1b120b;--veg:#9fd08a;--hot:#ff9a6a;--label-ink:#1f2a2b;--label-ink-2:#4c5552;--copper:#b5622b;
  --f-display:"Big Shoulders Display",Impact,sans-serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Big Shoulders Display",Impact,sans-serif;
  --bar-bg:rgba(17,37,42,.94);--foot-bg:#0b191c;--foot-ink:#f1e6d0;--sheet-bg:#162e33;--r-2:2px;--r-sheet:12px;color-scheme:dark}
/* testata: lo stemma del birrificio */
.mast{text-align:center}
.mast-top{text-align:left}
.mast-kicker{color:var(--accent)}
.mast-name{margin:clamp(40px,10vw,72px) auto 0;padding:var(--s-5) var(--s-5) var(--s-4);max-width:640px;background:var(--accent);color:var(--on-accent);font:900 clamp(3rem,15vw,7.4rem)/.86 var(--f-display);text-transform:uppercase;letter-spacing:.01em;clip-path:polygon(18px 0,calc(100% - 18px) 0,100% 18px,100% calc(100% - 18px),calc(100% - 18px) 100%,18px 100%,0 calc(100% - 18px),0 18px)}
.mast-rule{width:min(640px,100%);height:14px;margin:0 auto;background:linear-gradient(90deg,transparent 0 18px,var(--copper) 18px calc(100% - 18px),transparent 0);clip-path:polygon(0 0,100% 0,calc(100% - 18px) 100%,18px 100%)}
.mast-tag{margin:var(--s-4) auto 0;font:500 clamp(1.05rem,3.8vw,1.25rem)/1.45 var(--f-text);color:var(--ink-2)}
.idx a{font:800 1.05rem/1 var(--f-display);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2)}
.idx a[aria-current]{background:var(--accent);color:var(--on-accent);clip-path:polygon(8px 0,100% 0,calc(100% - 8px) 100%,0 100%)}
.note p{padding:var(--s-3) var(--s-4);border:2px solid var(--accent);color:var(--ink)}
.sec-h{text-align:center}
.sec-no{display:inline-block;margin-bottom:var(--s-2);padding:4px 10px;border:2px solid var(--accent);color:var(--accent);font:800 .95rem/1 var(--f-display);letter-spacing:.14em}
.sec-h h2{font:900 clamp(2.4rem,11vw,3.8rem)/.9 var(--f-display);text-transform:uppercase;letter-spacing:.02em}
.sec-sub{font:500 .95rem/1.4 var(--f-text)}
.sec-meta{justify-content:center}
/* piatti: un'etichetta per birra, con gli angoli tagliati */
.dishes{display:grid;gap:var(--s-4)}
@media (min-width:760px){.dishes{grid-template-columns:1fr 1fr}}
.dish{background:var(--card);color:var(--label-ink);padding:var(--s-4) var(--s-4) var(--s-4) var(--s-5);clip-path:polygon(14px 0,calc(100% - 14px) 0,100% 14px,100% calc(100% - 14px),calc(100% - 14px) 100%,14px 100%,0 calc(100% - 14px),0 14px);box-shadow:inset 0 0 0 3px var(--card),inset 0 0 0 4px var(--copper)}
.dish-n{font:900 1.6rem/.95 var(--f-display);text-transform:uppercase;color:var(--label-ink);letter-spacing:.02em}
.dish-p{font:900 1.5rem/1 var(--f-num);color:var(--copper)}
.dish-d{font:600 .9rem/1.45 var(--f-text);color:var(--label-ink-2)}
.dish .al,.dish .tag-lb{color:var(--label-ink-2)}
.dish .tag-veg{color:#2c6b33}.dish .tag-hot{color:#a3381c}
.dish .flag:not(.f-consigliato){background:rgba(31,42,43,.1);color:var(--label-ink)}
.dish .f-consigliato{background:var(--label-ink);color:var(--card)}
.dish .dish-add.dish-add.dish-add{color:var(--label-ink-2)}
.dish .dish-add.dish-add.dish-add[aria-pressed=true]{color:#c4122f}
.tasting{background:var(--card);color:var(--label-ink)}
.foot{text-align:center}
.foot-name{font:900 clamp(2.6rem,12vw,4.8rem)/.9 var(--f-display);text-transform:uppercase;color:var(--accent)}
.foot-act,.foot-soc{justify-content:center}.foot-info dt{justify-content:center}
""")

# ------------------------------------------------------------------ mdc-006 · Onda Blu (pesce, la carta nautica)
THEMES['n-nautica'] = dict(code='mdc-006', label='Onda Blu', about='cucina di mare sulla carta nautica',
fonts=[fontfaces('dmserifdisplay-dmsans.css')],
css=r"""
:root{--bg:#e9f1f2;--bg-2:#d6e5e8;--card:#f7fbfb;--ink:#0d2f4f;--ink-2:#3c5a72;--line:rgba(13,47,79,.16);--line-2:rgba(13,47,79,.38);
  --accent:#c2412b;--on-accent:#fff;--veg:#2a6b45;--hot:#b3361f;--depth:rgba(13,47,79,.09);
  --f-display:"DM Serif Display",Georgia,serif;--f-text:"DM Sans",system-ui,sans-serif;--f-ui:"DM Sans",system-ui,sans-serif;--f-num:"DM Sans",system-ui,sans-serif;
  --bar-bg:rgba(233,241,242,.95);--foot-bg:#0d2f4f;--foot-ink:#e9f1f2;--sheet-bg:#f7fbfb;--r-2:2px;--r-sheet:10px}
/* la carta nautica: linee di profondità e reticolo */
body{background:radial-gradient(circle at 85% 12%,transparent 0 60px,var(--depth) 61px 62px,transparent 63px 110px,var(--depth) 111px 112px,transparent 113px 170px,var(--depth) 171px 172px,transparent 173px),linear-gradient(90deg,var(--line) 1px,transparent 1px) 0 0/80px 80px,linear-gradient(var(--line) 1px,transparent 1px) 0 0/80px 80px,var(--bg);background-attachment:scroll}
.mast{padding-bottom:var(--s-7)}
.mast-kicker{color:var(--accent)}
/* rosa dei venti */
.mast::after{content:"";position:absolute;right:var(--gutter);top:70px;width:76px;height:76px;border-radius:50%;border:1.5px solid var(--ink);background:conic-gradient(from 0deg,var(--ink) 0 2deg,transparent 2deg 88deg,var(--ink) 88deg 92deg,transparent 92deg 178deg,var(--ink) 178deg 182deg,transparent 182deg 268deg,var(--ink) 268deg 272deg,transparent 272deg),radial-gradient(circle,var(--accent) 0 5px,transparent 6px);opacity:.85}
.mast-name{margin-top:clamp(84px,22vw,120px);font:400 clamp(3.2rem,15vw,7.2rem)/.95 var(--f-display);color:var(--ink)}
.mast-name .w:last-child{font-style:normal;color:var(--accent)}.mast-name .w:only-child{color:var(--ink)}
.mast-rule{height:10px;margin-top:var(--s-4);background:linear-gradient(90deg,var(--ink) 0 50%,transparent 50%) 0 0/40px 3px repeat-x,linear-gradient(90deg,transparent 0 50%,var(--ink) 50%) 0 7px/40px 3px repeat-x}
.mast-tag{font:400 clamp(1.15rem,4vw,1.45rem)/1.4 var(--f-display);font-style:italic}
.mast-meta{font-variant-numeric:tabular-nums}
.idx a{border-radius:2px;color:var(--ink)}
.idx a[aria-current]{background:var(--ink);color:#fff}
.note p{padding:var(--s-3) var(--s-4);background:var(--card);border-left:4px solid var(--accent);box-shadow:0 1px 0 var(--line)}
/* sezione: l'etichetta della carta con le coordinate */
.sec-h{display:grid;grid-template-columns:1fr auto;align-items:end;column-gap:var(--s-3);padding-bottom:var(--s-3);border-bottom:2px solid var(--ink)}
.sec-h>*{grid-column:1}
.sec-no{grid-column:2;grid-row:1/span 3;align-self:start;font:700 .72rem/1.3 var(--f-num);letter-spacing:.12em;color:var(--ink-2);text-align:right}
.sec-no::before{content:"N 44°";display:block}
.sec-h h2{font:400 clamp(2.2rem,9vw,3.2rem)/1 var(--f-display)}
.sec-sub{font:italic 400 1.05rem/1.4 var(--f-display)}
/* piatti: segnati come le profondità, con la boa rossa */
.dish{padding:var(--s-4) 0;border-bottom:1px dashed var(--line-2)}
.dish-head{grid-template-columns:minmax(0,auto) minmax(18px,1fr) auto}
.dish-lead{display:block;align-self:end;margin-bottom:.45em;height:1px;background:repeating-linear-gradient(90deg,var(--line-2) 0 3px,transparent 3px 7px)}
.dish-n{font:400 1.3rem/1.15 var(--f-display)}
.dish-n::before{content:"";display:inline-block;width:9px;height:9px;margin-right:8px;border-radius:50%;background:var(--accent);vertical-align:.15em}
.dish-p{font:700 1.02rem/1 var(--f-num)}
.dish-d{font:400 .95rem/1.5 var(--f-text)}
.flag{border-radius:2px}
@media (min-width:900px){.dishes{display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s-7)}}
.tasting{border:2px solid var(--ink)}
.foot-name{font:400 clamp(2.4rem,11vw,4.4rem)/1 var(--f-display)}
""")

# ------------------------------------------------------------------ mdc-013 · Bosforo Kebab (le piastrelle di Iznik)
THEMES['n-iznik'] = dict(code='mdc-013', label='Bosforo Kebab', about='kebab e street food con le piastrelle di Iznik',
fonts=[fontfaces('unbounded-inter.css')],
css=r"""
:root{--bg:#fbf8f1;--bg-2:#efe8da;--card:#fff;--ink:#14244f;--ink-2:#44507a;--line:rgba(20,36,79,.14);--line-2:rgba(20,36,79,.32);
  --accent:#1c3f94;--on-accent:#fff;--tq:#138a83;--coral:#c8442f;--veg:#1d6b47;--hot:#c8442f;
  --tile:radial-gradient(circle at 50% 50%,var(--coral) 0 5px,transparent 5.5px),radial-gradient(circle at 0 0,var(--tq) 0 11px,transparent 11.5px),radial-gradient(circle at 100% 0,var(--tq) 0 11px,transparent 11.5px),radial-gradient(circle at 0 100%,var(--tq) 0 11px,transparent 11.5px),radial-gradient(circle at 100% 100%,var(--tq) 0 11px,transparent 11.5px),conic-gradient(from 45deg,#1c3f94 0 25%,#fff 0 50%,#1c3f94 0 75%,#fff 0) 0 0/36px 36px;
  --f-display:"Unbounded",system-ui,sans-serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Unbounded",system-ui,sans-serif;
  --bar-bg:rgba(251,248,241,.95);--foot-bg:#14244f;--foot-ink:#fbf8f1;--sheet-bg:#fff;--r-2:10px;--r-sheet:20px}
/* testata: il pannello di piastrelle con l'arco */
.mast{padding-top:0}
.mast::before{content:"";display:block;height:190px;margin:0 calc(-1 * var(--gutter)) 0;background:var(--tile);background-size:36px 36px}
.mast-top{position:absolute;left:var(--gutter);right:var(--gutter);top:14px;padding:6px 6px 6px 12px;border-radius:999px;background:var(--bg)}
.mast-kicker{color:var(--accent)}
.mast-name{position:relative;margin:-84px auto 0;max-width:min(620px,88%);padding:var(--s-5) var(--s-4) var(--s-4);border-radius:999px 999px 0 0;background:var(--bg);text-align:center;font:800 clamp(2.4rem,11vw,5.4rem)/1 var(--f-display);color:var(--ink);letter-spacing:-.02em}
.mast-name .w:last-child{color:var(--coral)}.mast-name .w:only-child{color:var(--ink)}
.mast-rule{width:140px;height:8px;margin:var(--s-2) auto 0;background:radial-gradient(circle,var(--tq) 3px,transparent 3.5px) 0 50%/14px 8px repeat-x}
.mast-tag{margin:var(--s-3) auto 0;text-align:center;font:500 clamp(1.05rem,3.8vw,1.3rem)/1.45 var(--f-text);color:var(--ink-2)}
.mast-meta{text-align:center}
.idx a{border-radius:999px;color:var(--ink);font-weight:700}
.idx a[aria-current]{background:var(--accent);color:#fff}
.note p{padding:var(--s-3) var(--s-4);border-radius:14px;background:#e3f1ef;color:var(--ink);font-weight:600}
/* sezione: titolo tra due piastrelle */
.sec-h{text-align:center}
.sec-no{display:block;width:44px;height:44px;margin:0 auto var(--s-3);border-radius:8px;background:var(--tile);background-size:44px 44px;color:transparent;font-size:0;transform:rotate(45deg)}
.sec-h h2{font:800 clamp(1.8rem,8vw,2.8rem)/1.05 var(--f-display);color:var(--accent);letter-spacing:-.01em}
.sec-sub{font:500 .98rem/1.4 var(--f-text)}
.sec-meta{justify-content:center}
/* piatti: schede con il bordo di piastrelle in alto */
.dishes{display:grid;gap:var(--s-4)}
@media (min-width:760px){.dishes{grid-template-columns:1fr 1fr}}
.dish{background:var(--card);border-radius:16px;overflow:hidden;box-shadow:0 1px 0 var(--line),0 14px 28px -20px rgba(20,36,79,.5)}
.dish::before{content:"";display:block;height:10px;background:var(--tile);background-size:20px 20px}
.dish-in{padding:var(--s-4)}
.dish-n{font:800 1.05rem/1.25 var(--f-display);letter-spacing:-.01em}
.dish-p{font:800 1rem/1 var(--f-num);color:var(--coral)}
.dish-d{font:400 .95rem/1.5 var(--f-text)}
.flag{border-radius:999px}
.tasting{border-radius:20px}
.foot::before{content:"";display:block;height:28px;margin:calc(-1 * clamp(48px,9vw,88px)) 0 clamp(40px,8vw,72px);background:var(--tile);background-size:28px 28px}
.foot-name{font:800 clamp(2rem,9vw,3.6rem)/1 var(--f-display)}
""")

# ------------------------------------------------------------------ mdc-015 · Sakura (sushi e izakaya, manifesto manga a retino)
THEMES['n-manga'] = dict(code='mdc-015', label='Sakura', about='sushi e izakaya, manifesto manga con il retino rosa',
fonts=[fontfaces('bebasneue-inter.css')],
css=r"""
:root{--bg:#fff7f9;--bg-2:#ffe3ec;--card:#fff;--ink:#121212;--ink-2:#404040;--line:rgba(0,0,0,.14);--line-2:rgba(0,0,0,.4);
  --accent:#e0245e;--on-accent:#fff;--veg:#1d6b3a;--hot:#c4121f;--dots:radial-gradient(circle,rgba(224,36,94,.35) 1.6px,transparent 2px) 0 0/9px 9px;
  --f-display:"Bebas Neue",Impact,sans-serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Bebas Neue",Impact,sans-serif;
  --bar-bg:rgba(255,247,249,.95);--foot-bg:#121212;--foot-ink:#fff7f9;--sheet-bg:#fff;--r-2:0;--r-sheet:0}
/* testata: la vignetta col retino e il sole rosso */
.mast{margin:var(--s-3) var(--gutter) 0;padding:var(--s-4);border:4px solid var(--ink);background:var(--dots),var(--bg);overflow:hidden}
@media (min-width:1280px){.mast{margin-inline:auto}}
.mast::before{content:"";position:absolute;right:-40px;top:40px;width:190px;height:190px;border-radius:50%;background:var(--accent)}
.mast::after{content:"寿司";position:absolute;right:14px;top:64px;writing-mode:vertical-rl;font:900 2.6rem/1 var(--f-text);color:#fff;letter-spacing:.1em}
.mast-top,.mast-name,.mast-rule,.mast-tag,.mast-meta{position:relative;z-index:1}
.mast-top{margin:calc(-1 * var(--s-4)) calc(-1 * var(--s-4)) 0;padding:6px 8px 6px 12px;background:var(--ink);color:#fff}
.mast-kicker{color:#fff}
.langs a[aria-current]{background:#fff;color:var(--ink)}
.mast-name{margin-top:clamp(72px,20vw,110px);max-width:7.5ch;font:400 clamp(4.4rem,22vw,10rem)/.82 var(--f-display);color:var(--ink);letter-spacing:.01em;text-shadow:4px 4px 0 #fff,6px 6px 0 var(--ink)}
.mast-rule{display:none}
.mast-tag{display:inline-block;max-width:28ch;margin-top:var(--s-4);padding:var(--s-2) var(--s-3);background:#fff;border:3px solid var(--ink);border-radius:18px 18px 18px 0;font:700 1rem/1.35 var(--f-text)}
.mast-meta{color:var(--ink)}
.idx a{font:400 1.25rem/1 var(--f-display);letter-spacing:.04em;color:var(--ink)}
.idx .n{display:none}
.idx a[aria-current]{background:var(--ink);color:#fff;transform:skewX(-8deg)}
.bar{box-shadow:0 3px 0 var(--ink)}
.note p{padding:var(--s-3) var(--s-4);border:3px solid var(--ink);background:#fff;font-weight:600;box-shadow:5px 5px 0 var(--accent)}
/* sezione: il titolo sulla striscia inclinata */
.sec-h{position:relative}
.sec-no{display:inline-block;padding:2px 10px;background:var(--accent);color:#fff;font:400 1.3rem/1.2 var(--f-display);transform:skewX(-10deg)}
.sec-h h2{margin-top:var(--s-1);font:400 clamp(3rem,15vw,5rem)/.85 var(--f-display);letter-spacing:.01em}
.sec-sub{font:600 .95rem/1.4 var(--f-text)}
/* piatti: vignette con il bordo nero, il prezzo nel fumetto */
.dishes{display:grid;gap:var(--s-4)}
@media (min-width:760px){.dishes{grid-template-columns:1fr 1fr}}
.dish{background:var(--card);border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink)}
.dish:nth-child(3n+2){box-shadow:6px 6px 0 var(--accent)}
.dish-in{padding:var(--s-4)}
.dish-n{font:400 1.7rem/.95 var(--f-display);letter-spacing:.02em}
.dish-p{position:relative;padding:5px 10px;background:var(--ink);color:#fff;border-radius:14px 14px 14px 0;font:400 1.2rem/1 var(--f-num);letter-spacing:.04em}
.dish-d{font:500 .93rem/1.45 var(--f-text)}
.flag{border-radius:0;transform:skewX(-8deg)}
.tasting{border:3px solid var(--ink);box-shadow:6px 6px 0 var(--accent)}
.foot{background:var(--dots),var(--foot-bg);background-size:9px 9px,auto}
.foot-name{font:400 clamp(3rem,15vw,5.4rem)/.85 var(--f-display);color:#fff}
.act{border-radius:0}
""")

for slug, t in THEMES.items():
    head = f"""/* =====================================================================
   {t['code']} · "{t['label']}" — {t['about']}
   Generato da tools/v2-nuovi/genera.py: modificare lì, non qui.
   ===================================================================== */
"""
    css = head + '\n'.join(t['fonts']) + '\n' + COMMON.strip() + '\n' + t['css'].strip() + '\n'
    open(os.path.join(OUT, f'{slug}.css'), 'w', encoding='utf-8').write(css)
print('scritti', len(THEMES), 'modelli')
