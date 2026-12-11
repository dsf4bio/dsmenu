# =====================================================================
# Modelli ridisegnati a dicembre 2026 (al posto dei rifacimenti più deboli):
#   mdc-004 Linea · mdc-006 Onda Blu · mdc-013 Bosforo Kebab · mdc-015 Sakura · mdc-017 Il Focolare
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

# ------------------------------------------------------------------ mdc-015 · Sakura (sushi elegante: prugna, oro e petali)
THEMES['n-sakura'] = dict(code='mdc-015', label='Sakura', about='sushi elegante, prugna e oro con i petali di ciliegio',
fonts=[fontfaces('cormorantgaramond-inter.css')],
css=r"""
:root{--bg:#f7eef0;--bg-2:#efdfe3;--card:#fffafb;--ink:#3b1f2b;--ink-2:#6a4a57;--line:rgba(59,31,43,.14);--line-2:rgba(59,31,43,.32);
  --accent:#9c3554;--on-accent:#fff;--gold:#b0894a;--veg:#3b6b44;--hot:#9c3554;
  --f-display:"Cormorant Garamond",Georgia,serif;--f-text:"Inter",system-ui,sans-serif;--f-ui:"Inter",system-ui,sans-serif;--f-num:"Inter",system-ui,sans-serif;
  --bar-bg:rgba(247,238,240,.95);--foot-bg:#3b1f2b;--foot-ink:#f7eef0;--sheet-bg:#fffafb;--r-2:2px;--r-sheet:4px}
/* petali che cadono, appena accennati */
body{background:radial-gradient(6px 4px at 12% 18%,rgba(214,120,150,.35),transparent 70%),radial-gradient(5px 3px at 78% 9%,rgba(214,120,150,.3),transparent 70%),radial-gradient(6px 4px at 64% 31%,rgba(214,120,150,.28),transparent 70%),radial-gradient(4px 3px at 30% 44%,rgba(214,120,150,.25),transparent 70%),var(--bg);background-size:100% 900px,100% 900px,100% 900px,100% 900px,auto}
/* testata: il nome in corsivo, il petalo sul filo d'oro, l'ideogramma del ciliegio */
.mast{text-align:center;padding-bottom:var(--s-7)}
.mast-top{text-align:left}
.mast-kicker{font:500 .76rem/1.3 var(--f-ui);letter-spacing:.3em;color:var(--accent)}
.mast::after{content:"桜";position:absolute;right:var(--gutter);top:64px;font:400 4.6rem/1 "Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif;color:rgba(156,53,84,.14);pointer-events:none}
.mast-name{position:relative;margin:clamp(56px,14vw,96px) auto 0;font:italic 500 clamp(3.6rem,17vw,8rem)/.95 var(--f-display);color:var(--ink);letter-spacing:-.01em}
.mast-rule{position:relative;width:min(280px,70%);height:1px;margin:var(--s-5) auto 0;background:var(--gold)}
.mast-rule::before{content:"";position:absolute;left:50%;top:-6px;width:12px;height:12px;margin-left:-6px;border-radius:50% 0;background:#d98aa1;transform:rotate(45deg)}
.mast-tag{margin:var(--s-4) auto 0;font:italic 400 clamp(1.2rem,4.4vw,1.55rem)/1.4 var(--f-display);color:var(--ink-2)}
.mast-meta{font:500 .7rem/1.6 var(--f-ui);letter-spacing:.24em}
.idx a{font:500 .78rem/1 var(--f-ui);letter-spacing:.2em;text-transform:uppercase;color:var(--ink-2)}
.idx .n{display:none}
.idx a[aria-current]{color:var(--ink);box-shadow:inset 0 -1px 0 var(--gold),inset 0 -3px 0 var(--bg),inset 0 -4px 0 var(--gold)}
.bar{box-shadow:0 1px 0 var(--line)}
.note{text-align:center}
.note p{display:inline-block;padding:var(--s-3) var(--s-5);border-block:1px solid var(--gold);font:italic 400 1.15rem/1.5 var(--f-display);color:var(--ink)}
/* sezioni: titolo in corsivo tra due fili d'oro */
.sec-h{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;column-gap:var(--s-4);text-align:center}
.sec-h>*{grid-column:2}
.sec-h::before,.sec-h::after{content:"";grid-row:2;height:1px;background:var(--gold)}
.sec-h::before{grid-column:1}.sec-h::after{grid-column:3}
.sec-no{grid-row:1;font:500 .72rem/1 var(--f-ui);letter-spacing:.3em;color:var(--accent);margin-bottom:var(--s-2)}
.sec-h h2{grid-row:2;font:italic 500 clamp(2.4rem,10vw,3.6rem)/1 var(--f-display);color:var(--ink)}
.sec-sub{font:italic 400 1.1rem/1.4 var(--f-display)}
.sec-meta{justify-content:center;letter-spacing:.2em}
/* piatti: elenco con il filo d'oro fino al prezzo */
.dishes{max-width:760px;margin-inline:auto}
.dish{padding:var(--s-4) 0}
.dish+.dish{border-top:1px solid var(--line)}
.dish-head{grid-template-columns:minmax(0,auto) minmax(18px,1fr) auto}
.dish-lead{display:block;align-self:end;margin-bottom:.5em;height:1px;background:var(--gold);opacity:.6}
.dish-n{font:600 1.42rem/1.15 var(--f-display);color:var(--ink)}
.dish-p{font:500 .98rem/1 var(--f-num);letter-spacing:.06em;color:var(--accent)}
.dish-d{font:400 .93rem/1.55 var(--f-text)}
.flag{border-radius:0;font-weight:600;letter-spacing:.16em}
.f-consigliato{background:var(--ink);color:var(--bg)}
.tasting{background:var(--card);border:1px solid var(--gold);outline:1px solid var(--gold);outline-offset:5px}
.tasting h2{font-style:italic}
.foot{text-align:center}
.foot-name{font:italic 500 clamp(2.6rem,12vw,4.6rem)/1 var(--f-display)}
.foot-act,.foot-soc{justify-content:center}.foot-info dt{justify-content:center}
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
