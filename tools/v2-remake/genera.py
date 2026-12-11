# =====================================================================
# Rifacimento dei 21 modelli storici (mdc-001 … mdc-021) sul motore v2.
#   python3 tools/v2-remake/genera.py
# Scrive assets/v2/themes/r-<nome>.css: una base comune (struttura, filtri,
# fogli, piè di pagina) più le scelte di ogni modello: caratteri e colori
# dell'originale, tipo di testata, impaginazione dei piatti e i tratti che
# lo rendono riconoscibile (maioliche, lavagna, neon, tovaglia a quadri…).
# I caratteri sono quelli già usati dai modelli storici (assets/fonts/*.css).
# =====================================================================
import os, re
from string import Template

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'v2', 'themes')

def fontfaces(css):
    s = open(os.path.join(ROOT, 'assets', 'fonts', css), encoding='utf-8').read()
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    return re.sub(r'url\(([^)/]+\.woff2)\)', r'url(/assets/fonts/\1)', s).strip()

BASE = Template(r"""
:root{
  --bg:$bg;--bg-2:$bg2;--card:$card;--ink:$ink;--ink-2:$ink2;--line:$line;--line-2:$line2;
  --accent:$accent;--on-accent:$onaccent;--acc2:$acc2;--on-acc2:$onacc2;
  --mast-bg:$mastbg;--mast-ink:$mastink;--foot-bg:$footbg;--foot-ink:$footink;
  --f-display:$fdisplay;--f-text:$ftext;--f-ui:$fui;--f-num:$fnum;
  --r-1:$r1;--r-2:$r2;--r-pill:999px;--card-r:$cardr;--bar-h:58px;
  color-scheme:$scheme;
}
body{background:$page;font:400 1rem/1.55 var(--f-text)}
::selection{background:var(--accent);color:var(--on-accent)}

/* ---------- testata ---------- */
.mast{position:relative;overflow:clip;padding:var(--s-4) var(--gutter) clamp(36px,8vw,72px)}
.mast>*{position:relative;max-width:calc(var(--wrap) - 2 * var(--gutter));margin-inline:auto}
.mast-top{display:flex;align-items:center;justify-content:space-between;gap:var(--s-3)}
.mast-kicker{display:flex;align-items:center;gap:var(--s-3);min-width:0;font:$kickfont;letter-spacing:$kickls;text-transform:uppercase;color:$kickcolor}
.mast-logo{height:48px;width:auto;max-width:130px;object-fit:contain;border-radius:$logor;background:$logobg}
.langs{display:flex;align-items:center;gap:4px;font:600 .76rem/1 var(--f-ui);letter-spacing:.06em}
.langs>svg{width:16px;height:16px;opacity:.7}
.langs ul{display:flex;gap:2px;list-style:none}
.langs a{display:grid;place-items:center;min-width:38px;min-height:38px;border-radius:var(--r-pill);text-decoration:none;opacity:.8}
.langs a[aria-current]{opacity:1;background:$langbg;color:$langink}
.mast-name{margin-top:clamp(20px,6vw,44px);font:$namefont;letter-spacing:$namels;text-transform:$namett;color:$nameink;text-shadow:$nameshadow;text-wrap:balance}
.mast-name .w{display:inline-block}
.mast-rule{$rule}
.mast-tag{max-width:36ch;margin-top:var(--s-4);font:$tagfont;color:$tagink;text-wrap:balance}
.mast-meta{margin-top:var(--s-3);font:600 .74rem/1.5 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;opacity:.85}
.mast-cover{margin-top:var(--s-5)}
.mast-cover img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:var(--card-r)}
@media (prefers-reduced-motion:no-preference){.mast-name .w{animation:r-in .8s var(--ease) both;animation-delay:calc(var(--i) * 90ms + 60ms)}}
@keyframes r-in{from{opacity:0;transform:translateY(.25em)}}

/* ---------- barra ---------- */
.bar{background:$barbg;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.idx ol{gap:6px;padding-block:8px}
.idx a{min-height:40px;padding:0 var(--s-4);border-radius:var(--r-pill);font:$idxfont;letter-spacing:$idxls;text-transform:$idxtt;color:var(--ink-2);transition:background .25s,color .25s}
.idx .n{font:700 .66rem/1 var(--f-ui);color:var(--accent);margin-right:4px}
.idx a[aria-current]{background:var(--accent);color:var(--on-accent)}
.idx a[aria-current] .n{color:inherit;opacity:.8}
.idx a.is-now::after{content:"";width:7px;height:7px;margin-left:6px;border-radius:50%;background:$nowdot}
.tool{color:var(--ink)}.tool:hover,.tool[aria-expanded=true]{background:var(--bg-2)}
.tool-badge{background:var(--accent);color:var(--on-accent)}
.q{border-top:1px solid var(--line)}
.q input{font:500 1.05rem/1 var(--f-text)}
.q input::placeholder{color:var(--ink-2)}

/* ---------- nota ---------- */
.note{max-width:var(--wrap);margin:var(--s-6) auto 0;padding:0 var(--gutter)}
.note p{max-width:62ch;padding:var(--s-3) var(--s-4);border-radius:var(--r-2);background:var(--bg-2);border-left:4px solid var(--accent);font:400 .98rem/1.5 var(--f-text)}

/* ---------- sezioni ---------- */
.sec{max-width:var(--wrap);margin:clamp(48px,9vw,96px) auto 0;padding:0 var(--gutter)}
.sec-h{margin-bottom:var(--s-5)}
.sec-no{font:$nofont;color:var(--accent)}
.sec-h h2{font:$h2font;letter-spacing:$h2ls;text-transform:$h2tt;color:$h2ink}
.sec-sub{margin-top:var(--s-2);font:$subfont;color:var(--ink-2)}
.sec-meta{display:flex;flex-wrap:wrap;gap:var(--s-2) var(--s-3);margin-top:var(--s-3);font:600 .7rem/1 var(--f-ui);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-2)}
.sec-hours{display:inline-flex;align-items:center;gap:5px}.sec-hours svg{width:13px;height:13px}
.sec-now{color:var(--accent)}
.sec-now::before{content:"●";margin-right:5px}

/* ---------- piatti: base ---------- */
.dish-n{font:$dnfont;letter-spacing:$dnls;text-transform:$dntt}
.dish-p{font:$dpfont;color:$dpink;font-variant-numeric:tabular-nums;white-space:nowrap}
.dish-d{margin-top:5px;max-width:52ch;font:400 .95rem/1.45 var(--f-text);color:var(--ink-2)}
.dish-meta{margin-top:var(--s-3);gap:6px 8px}
.al{color:var(--ink-2)}
.flag,.tag{font:700 .64rem/1 var(--f-ui);letter-spacing:.08em;text-transform:uppercase;padding:5px 8px;border-radius:var(--r-1)}
.flag{background:var(--bg-2);color:var(--ink)}
.f-consigliato{background:var(--accent);color:var(--on-accent)}
.f-novita{background:var(--acc2);color:var(--on-acc2)}
.f-esaurito{background:var(--bg-2);color:var(--ink-2)}
.tag{padding-inline:2px}.tag-veg{color:$vegink}.tag-hot{color:$hotink}.tag-lb{color:var(--ink-2)}
.is-so .dish-in{opacity:1}.is-so .dish-n,.is-so .dish-p,.is-so .dish-d{color:var(--ink-2)}.is-so .dish-p{text-decoration:line-through}.is-so .dish-art,.is-so .dish-ph{opacity:.5;filter:grayscale(1)}
.dish-open{text-decoration:none}
.dish-add{color:var(--accent)}
.dish-add::before{content:"";position:absolute;inset:7px;border-radius:50%;border:1.5px solid currentColor;transition:background .2s,transform .25s var(--ease)}
.dish-add svg{position:relative;width:16px;height:16px;stroke-width:2.2}
.dish-add:hover::before{background:var(--bg-2)}
.dish-add[aria-pressed=true]{color:var(--on-accent)}
.dish-add[aria-pressed=true]::before{background:var(--accent);border-color:var(--accent)}
.is-picked .dish-n{color:var(--accent)}
@supports (animation-timeline:view()){@media (prefers-reduced-motion:no-preference){.dish{animation:r-up linear both;animation-timeline:view();animation-range:entry 0% entry 45%}}}
@keyframes r-up{from{opacity:0;transform:translateY(20px)}}

/* ---------- percorso ---------- */
.tasting{max-width:calc(var(--wrap) - 2 * var(--gutter));margin:clamp(48px,9vw,96px) var(--gutter) 0;padding:clamp(24px,6vw,48px);border-radius:var(--card-r);background:var(--accent);color:var(--on-accent)}
@media (min-width:1260px){.tasting{margin-inline:auto}}
.tasting-k{font:700 .7rem/1 var(--f-ui);letter-spacing:.16em;text-transform:uppercase;opacity:.85}
.tasting h2{margin-top:var(--s-2);font:$h2font;letter-spacing:$h2ls;text-transform:$h2tt}
.tasting ol{margin-top:var(--s-4)}.tasting li{padding:var(--s-2) 0;border-top:1px solid color-mix(in srgb,currentColor 25%,transparent);font:500 1.05rem/1.35 var(--f-text)}
.tasting-p{margin-top:var(--s-4);font:$dpfont;font-size:1.6rem}.tasting-p span{font:400 .95rem var(--f-text);opacity:.85}
.tasting-n{margin-top:var(--s-2);opacity:.9}
.hidden-note{font:600 .8rem/1.4 var(--f-ui)}.hidden-note button{color:var(--accent)}
.empty{font:500 1.1rem/1.5 var(--f-text)}

/* ---------- piè di pagina ---------- */
.foot{margin-top:clamp(64px,12vw,128px);background:var(--foot-bg);color:var(--foot-ink);padding:clamp(40px,8vw,80px) 0 calc(96px + env(safe-area-inset-bottom))}
.foot-in{max-width:var(--wrap);margin:0 auto;padding:0 var(--gutter)}
.foot-name{font:$namefont;font-size:clamp(2.4rem,10vw,5rem);letter-spacing:$namels;text-transform:$namett;line-height:1}
.foot-info{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:var(--s-4) var(--s-6);margin-top:var(--s-5)}
.foot-info dt{font:700 .68rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin-bottom:6px}
.foot-info dt svg{width:14px;height:14px}
.foot-info dd{font:400 1rem/1.45 var(--f-text)}
.foot-info a{color:inherit;text-underline-offset:3px}
.foot-act{margin-top:var(--s-5)}
.act{padding:0 var(--s-4);border-radius:var(--r-pill);border:1.5px solid currentColor;font:700 .8rem/1 var(--f-ui);letter-spacing:.04em;transition:background .2s,color .2s}
.act:hover{background:var(--foot-ink);color:var(--foot-bg)}
.foot-soc{margin-top:var(--s-3);margin-left:-10px}.foot-soc a{border-radius:50%;color:inherit}
.foot-al{max-width:70ch;margin-top:var(--s-6);padding-top:var(--s-4);border-top:1px solid color-mix(in srgb,currentColor 22%,transparent);font:400 .88rem/1.55 var(--f-text)}
.foot-by{margin-top:var(--s-4);font:500 .74rem/1.5 var(--f-ui)}.foot-by a{color:inherit}
.foot :focus-visible{outline-color:currentColor}

/* ---------- fogli ---------- */
.sheet{background:var(--card);color:var(--ink);border-radius:var(--card-r) var(--card-r) 0 0}
@media (min-width:700px){.sheet{border-radius:var(--card-r)}}
.sheet::backdrop{background:rgba(0,0,0,.55)}
@media (prefers-reduced-motion:no-preference){.sheet[open]{animation:r-sheet .4s var(--ease)}}
@keyframes r-sheet{from{transform:translateY(40px);opacity:0}}
.sheet-h h2{font:$h2font;font-size:1.9rem;letter-spacing:$h2ls;text-transform:$h2tt}
.sheet-hint{font:400 .93rem/1.5 var(--f-text);color:var(--ink-2)}
.sheet legend{font:700 .7rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-2)}
.sheet label span{border-radius:var(--r-2);border:1.5px solid var(--line-2);font:500 .95rem/1.2 var(--f-text)}
.sheet label input:checked+span{background:var(--accent);color:var(--on-accent);border-color:var(--accent)}
.sheet label input:focus-visible+span{outline:2px solid var(--accent);outline-offset:2px}
.sheet-f{background:var(--card);border-top:1px solid var(--line)}
.btn,.btn-ghost{font:700 .88rem/1 var(--f-ui);border-radius:var(--r-pill)}
.btn{background:var(--accent);color:var(--on-accent)}.btn:hover{filter:brightness(1.08)}
.btn-ghost{border-color:var(--line-2);color:var(--ink)}
.sd-k0{font:700 .7rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.sd-n{font:$dnfont;font-size:clamp(1.8rem,7vw,2.4rem);line-height:1.05;letter-spacing:$dnls;text-transform:$dntt}
.sd-p{margin-top:var(--s-2);font:$dpfont;font-size:1.3rem;color:$dpink}
.sd-d{margin-top:var(--s-3);font:400 1.02rem/1.5 var(--f-text);color:var(--ink-2)}
.sd-tags{display:flex;flex-wrap:wrap;gap:6px 10px;margin-top:var(--s-3)}
.sd-k{margin-top:var(--s-5);padding-top:var(--s-3);border-top:1px solid var(--line);font:700 .7rem/1 var(--f-ui);letter-spacing:.14em;text-transform:uppercase}
.sd-al{margin-top:var(--s-3)}.sd-al li{font:500 .98rem/1.3 var(--f-text)}.sd-none{margin-top:var(--s-3);color:var(--ink-2)}
.sd-ph img{border-radius:0}
.pk-n{font:$dnfont;font-size:1.05rem;text-transform:$dntt}
.pk-q button{border-color:var(--line-2);color:var(--ink)}
.picks li{border-color:var(--line)}
.picks-total{border-top:2px solid var(--ink);font:700 .76rem/1 var(--f-ui);letter-spacing:.1em;text-transform:uppercase}.picks-total strong{font:$dpfont;font-size:1.3rem;color:var(--accent)}
.picks-empty{color:var(--ink-2)}
.picks-bar{background:var(--accent);color:var(--on-accent);font:700 .88rem/1 var(--f-ui);box-shadow:0 14px 34px rgba(0,0,0,.35)}
.picks-bar-n{background:var(--on-accent);color:var(--accent)}
.lang-hint{background:var(--card);color:var(--ink);border-color:var(--line-2);font:600 .82rem/1 var(--f-ui)}
""")

# ---------- testate ----------
MAST = {
  # fascia colorata a tutta larghezza
  'banner': """
.mast{background:var(--mast-bg);color:var(--mast-ink);border-radius:0 0 var(--mast-r,0) var(--mast-r,0);overflow:hidden}
.mast .langs a[aria-current]{background:var(--mast-ink);color:var(--mast-bg-solid,var(--accent))}
""",
  # centrata sullo sfondo della pagina
  'center': """
.mast{text-align:center;color:var(--ink)}
.mast-name,.mast-tag{margin-inline:auto}
.mast-rule{margin-inline:auto}
""",
  'left': """
.mast{color:var(--ink)}
""",
}
# ---------- sezioni ----------
SEC = {
  'line': """
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-3);align-items:baseline;padding-bottom:var(--s-3);border-bottom:2px solid var(--ink)}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3}
""",
  'center': """
.sec-h{text-align:center}
.sec-no{display:block;margin-bottom:var(--s-2)}
.sec-meta{justify-content:center}
.sec-h h2::after{content:"";display:block;width:56px;height:2px;margin:var(--s-3) auto 0;background:var(--accent)}
""",
  'pill': """
.sec-h{display:grid;grid-template-columns:auto 1fr;column-gap:var(--s-3);align-items:center}
.sec-h>:not(.sec-no){grid-column:2}
.sec-no{grid-row:1/span 3;display:grid;place-items:center;width:48px;height:48px;border-radius:var(--r-2);background:var(--accent);color:var(--on-accent)!important;font-size:1.1rem!important}
""",
}
# ---------- piatti ----------
DISH = {
  # elenco con filetti e puntini fino al prezzo
  'list': """
.dishes{border-top:1px solid var(--line-2)}
.dish{border-bottom:1px solid var(--line)}
.dish-in{display:grid;grid-template-columns:1fr 44px;column-gap:var(--s-2);padding:var(--s-4) 0}
.dish-head,.dish-d,.dish-meta{grid-column:1}
.dish-add{grid-column:2;grid-row:1/span 3;align-self:start;margin-top:-8px}
.has-ph .dish-in{grid-template-columns:clamp(68px,20vw,104px) 1fr 44px;column-gap:var(--s-3)}
.has-ph .dish-head,.has-ph .dish-d,.has-ph .dish-meta{grid-column:2}.has-ph .dish-add{grid-column:3}
.dish-ph{grid-column:1;grid-row:1/span 3;align-self:start;aspect-ratio:1;border-radius:var(--r-2);overflow:hidden}
.dish-lead{align-self:end;margin-bottom:.35em;border-bottom:1px dotted var(--line-2)}
@media (min-width:980px){.dishes{display:grid;grid-template-columns:1fr 1fr;column-gap:var(--s-7)}}
""",
  # schede in griglia, disegno o foto in alto
  'cards': """
.dishes{display:grid;gap:var(--s-4)}
@media (min-width:680px){.dishes{grid-template-columns:1fr 1fr}}
@media (min-width:1080px){.dishes{grid-template-columns:repeat(3,1fr)}}
.dish{background:var(--card);border-radius:var(--card-r);box-shadow:$cardshadow;overflow:hidden;transition:transform .25s var(--ease)}
@media (hover:hover){.dish:hover{transform:translateY(-3px)}}
.dish-in{display:grid;grid-template-columns:1fr 44px;column-gap:var(--s-2);padding:var(--s-4)}
.dish-head,.dish-d,.dish-meta{grid-column:1}
.dish-add{grid-column:2;grid-row:1/span 3;align-self:start;margin:-6px -6px 0 0}
.has-ph .dish-in{grid-template-columns:1fr 44px;padding-top:0}
.has-ph .dish-add{grid-row:2/span 3}
.dish-ph{grid-column:1/-1;margin:0 calc(-1 * var(--s-4)) var(--s-4);aspect-ratio:16/10;overflow:hidden;background:var(--bg-2)}
.dish-art{aspect-ratio:auto;height:clamp(120px,34vw,160px);padding:var(--s-3) 0;background:$artbg!important}
.dish-art svg,.dish-art img{width:auto;height:100%;max-width:70%}
.dish-head{grid-template-columns:1fr auto;align-items:baseline}
.dish-lead{display:none}
""",
  # riquadri orizzontali su pannelli (modelli scuri)
  'tiles': """
.dishes{display:grid;gap:var(--s-3)}
@media (min-width:860px){.dishes{grid-template-columns:1fr 1fr}}
.dish{background:var(--card);border-radius:var(--card-r);border:1px solid var(--line)}
.dish-in{display:grid;grid-template-columns:1fr 44px;column-gap:var(--s-3);padding:var(--s-4)}
.dish-head,.dish-d,.dish-meta{grid-column:1}
.dish-add{grid-column:2;grid-row:1/span 3;align-self:start;margin:-6px -6px 0 0}
.has-ph .dish-in{grid-template-columns:clamp(64px,19vw,92px) 1fr 44px}
.has-ph .dish-head,.has-ph .dish-d,.has-ph .dish-meta{grid-column:2}.has-ph .dish-add{grid-column:3}
.dish-ph{grid-column:1;grid-row:1/span 3;align-self:start;aspect-ratio:1;border-radius:calc(var(--card-r) - 4px);overflow:hidden;background:var(--bg-2)}
.dish-art{background:$artbg!important}
.dish-head{grid-template-columns:1fr auto;align-items:baseline}
.dish-lead{display:none}
""",
}

def css(spec):
    v = dict(DEFAULTS); v.update(spec)
    head = f"""/* =====================================================================
   {v['code']} · "{v['label']}" (rifacimento v2) — {v['about']}
   Generato da tools/v2-remake/genera.py: modificare lì, non qui.
   ===================================================================== */
"""
    fonts = '\n'.join(fontfaces(f) for f in v['fonts'])
    body = BASE.substitute(v) + Template(MAST[v['mast']]).substitute(v) + Template(SEC[v['sec']]).substitute(v) + Template(DISH[v['dish']]).substitute(v)
    return head + fonts + '\n' + body + '\n/* ---------- tratti del modello ---------- */\n' + v['extra'].strip() + '\n'

DEFAULTS = dict(
  bg='#fff', bg2='#f2f2f2', card='#fff', ink='#111', ink2='#555', line='rgba(0,0,0,.12)', line2='rgba(0,0,0,.3)',
  accent='#b5381a', onaccent='#fff', acc2='#1f6b45', onacc2='#fff', mastbg='var(--accent)', mastink='#fff', footbg='var(--ink)', footink='var(--bg)',
  r1='4px', r2='10px', cardr='16px', scheme='light', page='var(--bg)',
  kickfont='700 .74rem/1.4 var(--f-ui)', kickls='.16em', kickcolor='var(--accent)', logor='10px', logobg='transparent',
  langbg='var(--accent)', langink='var(--on-accent)',
  namefont='700 clamp(3rem,13vw,7rem)/.95 var(--f-display)', namels='-.01em', namett='none', nameink='inherit', nameshadow='none',
  rule='display:none', tagfont='400 clamp(1.05rem,3.4vw,1.3rem)/1.45 var(--f-text)', tagink='inherit',
  barbg='color-mix(in srgb,var(--bg) 92%,transparent)', idxfont='600 .92rem/1 var(--f-ui)', idxls='0', idxtt='none', nowdot='#3cb371',
  nofont='700 1rem/1 var(--f-ui)', h2font='700 clamp(2rem,8vw,3.2rem)/1 var(--f-display)', h2ls='0', h2tt='none', h2ink='var(--ink)',
  subfont='400 1rem/1.45 var(--f-text)',
  dnfont='700 1.15rem/1.25 var(--f-display)', dnls='0', dntt='none', dpfont='700 1.05rem/1 var(--f-num)', dpink='var(--accent)',
  vegink='#2f7a3a', hotink='#c0392b', cardshadow='0 1px 0 var(--line),0 12px 28px -18px rgba(0,0,0,.45)', artbg='var(--bg-2)',
  mast='left', sec='line', dish='list', extra='',
)

# =====================================================================
# I 21 modelli: stessi codici, nomi, colori e caratteri dell'originale
# =====================================================================
F = lambda a, b: f"'{a}',{b}"
SERIF, SANS, MONO = 'Georgia,serif', 'system-ui,-apple-system,"Segoe UI",sans-serif', 'ui-monospace,monospace'
SPECS = [
 dict(code='mdc-001', label='Gusto 360°', slug='gusto', about='ristorante elegante', demo='ristorante', venue=('Gusto 360°', 'Milano'),
  fonts=['cormorantgaramond-inter.css'], fdisplay=F('Cormorant Garamond', SERIF), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Cormorant Garamond', SERIF),
  bg='#f6f1e7', bg2='#ede5d5', card='#fffdf8', ink='#1d1a16', ink2='#665e53', line='#e4dccd', line2='#c9bda7', accent='#7a5d33', acc2='#1d1a16', onacc2='#f6f1e7',
  mast='center', sec='center', dish='list', cardr='4px', r2='4px',
  namefont='500 clamp(3.2rem,14vw,7.4rem)/.92 var(--f-display)', namels='.01em', kickls='.32em',
  rule='width:180px;height:9px;margin-top:var(--s-4);background:radial-gradient(circle,var(--accent) 3px,transparent 3.5px) 50% 50%/9px 9px no-repeat,linear-gradient(var(--accent),var(--accent)) 0 50%/72px 1px no-repeat,linear-gradient(var(--accent),var(--accent)) 100% 50%/72px 1px no-repeat',
  tagfont='italic 400 clamp(1.2rem,4vw,1.55rem)/1.35 var(--f-display)',
  h2font='500 clamp(2.4rem,9vw,3.6rem)/1 var(--f-display)', nofont='italic 500 1.1rem/1 var(--f-display)', subfont='italic 400 1.15rem/1.4 var(--f-display)',
  dnfont='600 1.3rem/1.2 var(--f-display)', dpfont='600 1.2rem/1 var(--f-num)', idxfont='600 .78rem/1 var(--f-ui)', idxls='.14em', idxtt='uppercase',
  extra='.idx a[aria-current]{background:none;color:var(--ink);box-shadow:inset 0 -2px 0 var(--accent);border-radius:0}\n.dish-d{font-style:italic}'),

 dict(code='mdc-002', label='Bella Napoli', slug='bella-napoli', about='pizzeria con le maioliche', demo='pizzeria', venue=('Bella Napoli', 'Napoli'), art=True,
  fonts=['fredoka-nunito.css'], fdisplay=F('Fredoka', SANS), ftext=F('Nunito', SANS), fui=F('Nunito', SANS), fnum=F('Fredoka', SANS),
  bg='#fffaf0', bg2='#eef3fb', card='#fff', ink='#1b2a4a', ink2='#4f5f80', line='#d9e3f3', line2='#9fb3d6', accent='#1d4e9e', acc2='#c0381f', mastink='#fff',
  mastbg='radial-gradient(circle at 50% 50%,#f6c343 0 7%,transparent 7.5%),radial-gradient(circle at 0 0,#fff 0 19%,transparent 19.5%),radial-gradient(circle at 100% 0,#fff 0 19%,transparent 19.5%),radial-gradient(circle at 0 100%,#fff 0 19%,transparent 19.5%),radial-gradient(circle at 100% 100%,#fff 0 19%,transparent 19.5%),conic-gradient(from 45deg,#1d4e9e 0 25%,#2c63bd 0 50%,#1d4e9e 0 75%,#2c63bd 0) 0 0/56px 56px #1d4e9e',
  mast='banner', sec='pill', dish='cards', cardr='22px', r2='14px', kickcolor='#fff', logobg='#fff', logor='50%',
  namefont='700 clamp(3.2rem,15vw,7.4rem)/.92 var(--f-display)', nameshadow='0 4px 0 #143a7a', tagfont='700 clamp(1.05rem,3.6vw,1.3rem)/1.4 var(--f-text)',
  h2font='700 clamp(2rem,8vw,3rem)/1 var(--f-display)', dnfont='700 1.2rem/1.2 var(--f-display)', dpfont='700 1rem/1 var(--f-num)', dpink='#1b2a4a', artbg='#eef3fb',
  extra='.mast{--mast-r:34px}\n.mast>*{padding:14px 18px;border-radius:22px;background:rgba(20,58,122,.78)}\n.mast-top{padding:8px 12px!important}\n.mast-rule,.mast-cover{background:none!important;padding:0!important}\n.dish-p{padding:6px 10px;border-radius:999px;background:#f6c343}\n.f-consigliato{background:#c0381f;color:#fff}'),

 dict(code='mdc-003', label='Verde & Arancio', slug='verde-arancio', about='bistrot fresco', demo='bistrot', venue=('Verde & Arancio', 'Torino'),
  fonts=['dmserifdisplay-dmsans.css'], fdisplay=F('DM Serif Display', SERIF), ftext=F('DM Sans', SANS), fui=F('DM Sans', SANS), fnum=F('DM Sans', SANS),
  bg='#fbf7ef', bg2='#f1eadb', card='#fff', ink='#1e2a22', ink2='#55635a', line='#e7e0d1', line2='#c9bfaa', accent='#1f6b45', acc2='#f08a24', onacc2='#1e2a22',
  mast='left', sec='pill', dish='cards', cardr='20px', r2='12px',
  namefont='400 clamp(3.2rem,14vw,7rem)/.95 var(--f-display)', h2font='400 clamp(2.2rem,8.5vw,3.4rem)/1 var(--f-display)', dnfont='700 1.08rem/1.3 var(--f-text)', dpfont='700 1.05rem/1 var(--f-num)',
  extra='.mast-name .w:nth-child(2){color:#f08a24}\n.mast::after{content:"";position:absolute;right:-70px;top:56px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle,#f08a24 0 38%,#1f6b45 39% 62%,transparent 63%);opacity:.9}\n.mast>*{z-index:1}\n.dish{border:1px solid var(--line);box-shadow:none}\n.tag-veg{color:#1f6b45}'),

 dict(code='mdc-004', label='Bistrot Urbano', slug='bistrot-urbano', about='bar e caffetteria con gli orari', demo='bistrot', venue=('Bistrot Urbano', 'Torino'),
  fonts=['spacegrotesk-spacemono.css'], fdisplay=F('Space Grotesk', SANS), ftext=F('Space Grotesk', SANS), fui=F('Space Mono', MONO), fnum=F('Space Mono', MONO),
  bg='#16171b', bg2='#24252b', card='#1f2026', ink='#f1ede4', ink2='#a8a397', line='#33343c', line2='#4b4c56', accent='#f2b134', onaccent='#16171b', acc2='#e07a3f', onacc2='#16171b', footbg='#0f1013', footink='#f1ede4',
  scheme='dark', mast='left', sec='pill', dish='tiles', cardr='16px', r2='10px', barbg='rgba(22,23,27,.92)',
  namefont='700 clamp(3.2rem,15vw,7.6rem)/.88 var(--f-display)', namett='uppercase', namels='-.02em', h2font='700 clamp(2rem,8vw,3rem)/1 var(--f-display)', h2tt='uppercase',
  dnfont='700 1.08rem/1.25 var(--f-display)', dpfont='700 1rem/1 var(--f-num)', vegink='#7fd19a', hotink='#ff8a6a',
  extra='.mast-name .w:last-child{color:var(--accent)}\n.sec[data-from] .sec-hours{padding:6px 10px;border-radius:8px;background:var(--bg-2);color:var(--ink)}\n.sec.is-now .sec-h{box-shadow:inset 4px 0 0 var(--accent);padding-left:14px}'),

 dict(code='mdc-005', label='Osteria del Borgo', slug='osteria-borgo', about='trattoria rustica con la lavagna', demo='osteria', venue=('Osteria del Borgo', 'Brisighella'),
  fonts=['caveat-lora.css'], fdisplay=F('Caveat', 'cursive'), ftext=F('Lora', SERIF), fui=F('Lora', SERIF), fnum=F('Lora', SERIF),
  bg='#f7efe0', bg2='#efe3cc', card='#fffaf0', ink='#3a2a1d', ink2='#6e5a46', line='#dccbb0', line2='#bfa983', accent='#a8382a', acc2='#5b3a24', footbg='#3e2717', footink='#f7efe0',
  mastbg='repeating-linear-gradient(92deg,rgba(0,0,0,.08) 0 2px,transparent 2px 23px),repeating-linear-gradient(88deg,rgba(255,255,255,.05) 0 1px,transparent 1px 37px),linear-gradient(180deg,#5b3a24,#3e2717)', mastink='#f7efe0',
  mast='banner', sec='line', dish='list', cardr='10px', kickcolor='#e9c38d', logobg='#f7efe0',
  namefont='700 clamp(3.6rem,16vw,8rem)/.9 var(--f-display)', tagfont='italic 400 clamp(1.05rem,3.6vw,1.3rem)/1.45 var(--f-text)',
  h2font='700 clamp(2.6rem,10vw,3.8rem)/1 var(--f-display)', nofont='700 1.2rem/1 var(--f-display)', dnfont='600 1.12rem/1.3 var(--f-text)', dpfont='700 1.05rem/1 var(--f-num)',
  extra='.note p{background:#2b302b;color:#f0eee4;border:8px solid #5b3a24;border-radius:6px;font:700 1.45rem/1.3 var(--f-display)}\n.note b{color:#ffe08a}\n.sec-h{border-bottom-style:dashed}'),

 dict(code='mdc-006', label='Onda Blu', slug='onda-blu', about='cucina di mare', demo='pesce', venue=('Onda Blu', 'Cesenatico'),
  fonts=['josefinsans-librebaskerville.css'], fdisplay=F('Libre Baskerville', SERIF), ftext=F('Josefin Sans', SANS), fui=F('Josefin Sans', SANS), fnum=F('Josefin Sans', SANS),
  bg='#f6efe2', bg2='#eaf6fb', card='#fff', ink='#0e2433', ink2='#4b6577', line='#d6e7ef', line2='#9cc2d6', accent='#0b4f7c', acc2='#ff7b5c', onacc2='#0e2433', footbg='#07324f', footink='#eaf6fb',
  mastbg='radial-gradient(120% 90% at 50% 120%,#4fb3d9 0 30%,transparent 31%),linear-gradient(180deg,#0b4f7c,#07324f)', mastink='#fff',
  mast='banner', sec='center', dish='cards', cardr='18px', kickcolor='#9fdcf2', logobg='#fff', logor='50%',
  namefont='700 clamp(3rem,13vw,6.6rem)/1 var(--f-display)', h2font='700 clamp(2rem,8vw,3rem)/1.05 var(--f-display)', dnfont='700 1.05rem/1.3 var(--f-text)', dntt='uppercase', dnls='.04em', dpfont='700 1.05rem/1 var(--f-num)',
  extra='.mast{padding-bottom:clamp(64px,14vw,110px)}\n.mast::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:44px;background:radial-gradient(40px 26px at 40px 0,transparent 98%,var(--bg) 100%) 0 100%/80px 44px repeat-x}\n.dish{border-top:4px solid #4fb3d9}'),

 dict(code='mdc-007', label='Hop House', slug='hop-house', about='pub e birre artigianali', demo='pub', venue=('Hop House', 'Bergamo'),
  fonts=['bebasneue-inter.css'], fdisplay=F('Bebas Neue', 'Impact,sans-serif'), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Bebas Neue', 'Impact,sans-serif'),
  bg='#140d08', bg2='#2f1f13', card='#24170e', ink='#f6ead8', ink2='#bba78f', line='#3a2a1c', line2='#5a432c', accent='#f5a623', onaccent='#140d08', acc2='#fff4dc', onacc2='#140d08', footbg='#0c0805', footink='#f6ead8',
  scheme='dark', mast='left', sec='line', dish='tiles', cardr='12px', barbg='rgba(20,13,8,.92)',
  namefont='400 clamp(4.4rem,22vw,11rem)/.82 var(--f-display)', namels='.01em', h2font='400 clamp(2.8rem,12vw,4.6rem)/.9 var(--f-display)', h2ls='.02em',
  dnfont='400 1.6rem/1 var(--f-display)', dnls='.03em', dpfont='400 1.6rem/1 var(--f-num)', vegink='#9bd38a', hotink='#ff8a5c',
  extra='.mast::before{content:"";position:absolute;inset:auto -10% -40% auto;width:70vw;max-width:520px;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,rgba(245,166,35,.35),transparent 65%)}\n.sec-h{border-bottom-color:var(--accent)}\n.mast-name{color:var(--accent)}'),

 dict(code='mdc-008', label='Forno Rosso', slug='forno-rosso', about='pizzeria con forno a legna', demo='pizzeria', venue=('Forno Rosso', 'Napoli'),
  fonts=['archivoblack-inter.css'], fdisplay=F('Archivo Black', 'Impact,sans-serif'), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Archivo Black', 'Impact,sans-serif'),
  bg='#0c0706', bg2='#211514', card='#171010', ink='#fbeee6', ink2='#c4a99d', line='rgba(255,200,170,.12)', line2='rgba(255,200,170,.28)', accent='#ff8a1f', onaccent='#0c0706', acc2='#c92a15', onacc2='#fff', footbg='#080404', footink='#fbeee6',
  scheme='dark', mast='center', sec='center', dish='tiles', cardr='14px', barbg='rgba(12,7,6,.92)',
  page='radial-gradient(90% 50% at 50% 0,rgba(232,52,28,.28),transparent 70%) no-repeat,#0c0706',
  namefont='400 clamp(3.2rem,15vw,7.6rem)/.9 var(--f-display)', namett='uppercase', h2font='400 clamp(2rem,9vw,3.4rem)/1 var(--f-display)', h2tt='uppercase',
  dnfont='700 1.08rem/1.25 var(--f-text)', dpfont='400 1.2rem/1 var(--f-num)', vegink='#8fd18a', hotink='#ffb07a',
  extra='.mast-name .w:last-child{color:transparent;-webkit-text-stroke:2px var(--accent)}\n.mast-name{text-shadow:0 0 40px rgba(255,138,31,.25)}'),

 dict(code='mdc-009', label='Ice Lounge', slug='ice-lounge', about='cocktail bar elegante', demo='cocktail', venue=('Ice Lounge', 'Milano'), art=True,
  fonts=['cormorantgaramond-inter.css'], fdisplay=F('Cormorant Garamond', SERIF), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Inter', SANS),
  bg='#0b1020', bg2='#18213f', card='#121a33', ink='#eef2ff', ink2='#a3aecb', line='rgba(159,227,255,.14)', line2='rgba(159,227,255,.3)', accent='#d8b26e', onaccent='#0b1020', acc2='#9fe3ff', onacc2='#0b1020', footbg='#070b17', footink='#eef2ff',
  scheme='dark', mast='center', sec='center', dish='list', barbg='rgba(11,16,32,.9)',
  page='radial-gradient(80% 40% at 50% 0,rgba(159,227,255,.16),transparent 70%) no-repeat,#0b1020',
  namefont='italic 500 clamp(3.2rem,14vw,7rem)/.95 var(--f-display)', kickls='.36em', tagfont='400 .82rem/1.8 var(--f-ui)',
  h2font='italic 500 clamp(2.4rem,9vw,3.4rem)/1 var(--f-display)', dnfont='italic 600 1.35rem/1.15 var(--f-display)', dpfont='600 .95rem/1 var(--f-num)', idxfont='600 .74rem/1 var(--f-ui)', idxls='.18em', idxtt='uppercase', artbg='transparent',
  extra='.mast-tag{letter-spacing:.24em;text-transform:uppercase}\n.mast-rule{display:block;width:120px;height:1px;margin:var(--s-4) auto 0;background:linear-gradient(90deg,transparent,var(--accent),transparent)}\n.idx a[aria-current]{background:none;color:var(--accent);box-shadow:inset 0 -2px 0 var(--accent);border-radius:0}\n.dish-art{background:radial-gradient(circle,rgba(159,227,255,.12),transparent 70%)!important}'),

 dict(code='mdc-010', label='Smash Lab', slug='smash-lab', about='hamburgeria street food', demo='burger', venue=('Smash Lab', 'Bologna'), art=True,
  fonts=['bowlbyone-inter.css'], fdisplay=F('Bowlby One', 'Impact,sans-serif'), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Bowlby One', 'Impact,sans-serif'),
  bg='#fff8e7', bg2='#ffe9a8', card='#fff', ink='#111', ink2='#3f3f3f', line='#111', line2='#111', accent='#e0251b', acc2='#ffd23f', onacc2='#111',
  page='radial-gradient(rgba(17,17,17,.12) 1.5px,transparent 1.6px) 0 0/16px 16px,#ffd23f',
  mast='center', sec='pill', dish='cards', cardr='22px', r2='14px', kickcolor='#111',
  namefont='400 clamp(3.2rem,16vw,8rem)/.9 var(--f-display)', namett='uppercase', nameshadow='4px 4px 0 #fff,8px 8px 0 #e0251b',
  h2font='400 clamp(2rem,9vw,3.2rem)/1 var(--f-display)', h2tt='uppercase', dnfont='400 1.15rem/1.1 var(--f-display)', dntt='uppercase', dpfont='400 1.05rem/1 var(--f-num)', dpink='#fff',
  cardshadow='5px 5px 0 #111', artbg='#ffe9a8',
  extra='.dish{border:3px solid #111}\n.dish-p{padding:6px 10px;border-radius:12px;background:#e0251b;transform:rotate(-3deg)}\n.mast-tag{display:inline-block;padding:8px 16px;border-radius:999px;background:#111;color:#ffd23f}\n.bar{background:#fff;border-bottom:3px solid #111}\n.sec{background:none}\n.note p{background:#fff;border:3px solid #111;border-radius:16px}'),

 dict(code='mdc-011', label='Smoke & Steel', slug='smoke-steel', about='BBQ e smokehouse', demo='burger', venue=('Smoke & Steel', 'Verona'),
  fonts=['bigshouldersdisplay-inter.css'], fdisplay=F('Big Shoulders Display', 'Impact,sans-serif'), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Big Shoulders Display', 'Impact,sans-serif'),
  bg='#0e0e10', bg2='#26272c', card='#1b1c20', ink='#efeae4', ink2='#aaa29a', line='rgba(255,255,255,.09)', line2='rgba(255,255,255,.22)', accent='#e07a3c', onaccent='#0e0e10', acc2='#ff3d2e', onacc2='#111', footbg='#08080a', footink='#efeae4',
  scheme='dark', mast='left', sec='line', dish='tiles', cardr='8px', r2='6px', barbg='rgba(14,14,16,.92)',
  page='radial-gradient(70% 40% at 80% 0,rgba(224,122,60,.18),transparent 70%) no-repeat,#0e0e10',
  namefont='900 clamp(4rem,19vw,10rem)/.82 var(--f-display)', namett='uppercase', h2font='900 clamp(2.6rem,11vw,4.4rem)/.9 var(--f-display)', h2tt='uppercase',
  dnfont='800 1.5rem/1 var(--f-display)', dntt='uppercase', dpfont='800 1.6rem/1 var(--f-num)', vegink='#9bd38a', hotink='#ff7a6a',
  extra='.dish{background:linear-gradient(160deg,#26272c,#1b1c20 60%)}\n.mast-name .w:nth-child(2){color:var(--accent)}\n.sec-h{border-bottom:3px solid var(--accent)}'),

 dict(code='mdc-012', label='Al Testo', slug='al-testo', about='piadineria romagnola', demo='piadina', venue=('Al Testo', 'Rimini'),
  fonts=['alfaslabone-nunito.css'], fdisplay=F('Alfa Slab One', SERIF), ftext=F('Nunito', SANS), fui=F('Nunito', SANS), fnum=F('Alfa Slab One', SERIF),
  bg='#f6eedd', bg2='#efe3c9', card='#fffaf0', ink='#33221a', ink2='#6c5646', line='#e2d3b5', line2='#c3ab84', accent='#b4472a', acc2='#4f7a3a', footbg='#8c3119', footink='#f6eedd',
  mast='center', sec='pill', dish='list', cardr='12px',
  namefont='400 clamp(3rem,14vw,6.6rem)/1 var(--f-display)', h2font='400 clamp(2rem,8vw,3rem)/1 var(--f-display)', dnfont='800 1.1rem/1.25 var(--f-text)', dpfont='400 1.1rem/1 var(--f-num)',
  extra='.mast::before,.mast::after{content:"";position:absolute;left:0;right:0;height:26px;background:radial-gradient(circle at 50% 50%,#b4472a 0 5px,transparent 5.5px) 0 0/26px 26px,linear-gradient(45deg,transparent 42%,#b4472a 42% 58%,transparent 58%) 0 0/26px 26px;opacity:.85}\n.mast::before{top:0}.mast::after{bottom:0}\n.mast{padding-top:calc(var(--s-4) + 26px);padding-bottom:calc(var(--s-6) + 26px)}'),

 dict(code='mdc-013', label='Bosforo Kebab', slug='bosforo', about='kebab e street food', demo='kebab', venue=('Bosforo Kebab', 'Bologna'),
  fonts=['monoton-rubik.css'], fdisplay=F('Monoton', 'Impact,sans-serif'), ftext=F('Rubik', SANS), fui=F('Rubik', SANS), fnum=F('Rubik', SANS),
  bg='#0b1730', bg2='#12224a', card='#12224a', ink='#f3f5ff', ink2='#aab5d6', line='rgba(255,255,255,.12)', line2='rgba(255,255,255,.26)', accent='#f4b400', onaccent='#0b1730', acc2='#e63946', onacc2='#111', footbg='#071021', footink='#f3f5ff',
  scheme='dark', mast='center', sec='pill', dish='tiles', cardr='16px', barbg='rgba(11,23,48,.92)',
  namefont='400 clamp(2.8rem,13vw,6.4rem)/1.05 var(--f-display)', namett='uppercase', nameink='#ffe7ec', nameshadow='0 0 6px #e63946,0 0 18px #e63946,0 0 38px rgba(230,57,70,.7)',
  h2font='800 clamp(2rem,8vw,3rem)/1 var(--f-text)', h2tt='uppercase', dnfont='700 1.08rem/1.25 var(--f-text)', dpfont='800 1.1rem/1 var(--f-num)', vegink='#7fe0a0', hotink='#ff8a8a',
  extra='.mast{padding-bottom:calc(clamp(36px,8vw,72px) + 22px)}\n.mast::after{content:"";position:absolute;left:0;right:0;bottom:0;height:22px;background:linear-gradient(135deg,#1e6fb8 25%,transparent 25%) 0 0/22px 22px,linear-gradient(225deg,#1e6fb8 25%,transparent 25%) 0 0/22px 22px}\n.dish{border-color:rgba(46,196,196,.35)}'),

 dict(code='mdc-014', label='Fuoco & Brace', slug='fuoco-brace', about='pizzeria e griglia', demo='pizzeria', venue=('Fuoco & Brace', 'Firenze'),
  fonts=['fraunces-inter.css'], fdisplay=F('Fraunces', SERIF), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Fraunces', SERIF),
  bg='#120d0a', bg2='#2a1f17', card='#211812', ink='#f6ece2', ink2='#bfae9b', line='rgba(255,236,220,.1)', line2='rgba(255,236,220,.24)', accent='#ff6a2b', onaccent='#120d0a', acc2='#7bc96f', onacc2='#120d0a', footbg='#0a0705', footink='#f6ece2',
  scheme='dark', mast='left', sec='line', dish='tiles', cardr='18px', barbg='rgba(18,13,10,.92)',
  page='radial-gradient(60% 45% at 15% 0,rgba(255,106,43,.25),transparent 70%) no-repeat,radial-gradient(50% 40% at 100% 10%,rgba(255,179,71,.12),transparent 70%) no-repeat,#120d0a',
  namefont='700 clamp(3.4rem,15vw,7.6rem)/.92 var(--f-display)', h2font='700 clamp(2.2rem,9vw,3.4rem)/1 var(--f-display)', dnfont='600 1.15rem/1.2 var(--f-display)', dpfont='700 1.15rem/1 var(--f-num)', vegink='#9bd38a', hotink='#ffb347',
  extra='.mast-name .w:nth-child(2){color:var(--accent);font-style:italic}\n.sec-h{border-bottom-color:rgba(255,106,43,.6)}'),

 dict(code='mdc-015', label='Sakura Neon', slug='sakura-neon', about='sushi con le luci al neon', demo='sushi', venue=('Sakura Neon', 'Milano'),
  fonts=['syne-manrope.css'], fdisplay=F('Syne', SANS), ftext=F('Manrope', SANS), fui=F('Manrope', SANS), fnum=F('Syne', SANS),
  bg='#0d0a1f', bg2='#1f1840', card='#171233', ink='#f4f1ff', ink2='#b7b0d6', line='rgba(255,255,255,.1)', line2='rgba(255,255,255,.24)', accent='#ff3cac', onaccent='#0d0a1f', acc2='#22d3ee', onacc2='#0d0a1f', footbg='#07051a', footink='#f4f1ff',
  scheme='dark', mast='center', sec='center', dish='tiles', cardr='18px', barbg='rgba(13,10,31,.9)',
  page='radial-gradient(circle,rgba(255,60,172,.22) 1.5px,transparent 2px) 0 0/34px 34px,radial-gradient(70% 40% at 50% 0,rgba(123,92,255,.35),transparent 70%) no-repeat,#0d0a1f',
  namefont='800 clamp(3rem,14vw,7rem)/.95 var(--f-display)', namett='uppercase', nameink='#ffe1f3', nameshadow='0 0 8px #ff3cac,0 0 24px #ff3cac,0 0 48px rgba(255,60,172,.6)',
  h2font='800 clamp(2rem,8vw,3rem)/1 var(--f-display)', h2tt='uppercase', h2ink='#a5f3ff', dnfont='700 1.08rem/1.25 var(--f-text)', dpfont='800 1.05rem/1 var(--f-num)', vegink='#b4ff39', hotink='#ffcf3f',
  extra='.dish{box-shadow:0 0 0 1px rgba(34,211,238,.25),0 0 24px -8px rgba(34,211,238,.4)}\n.sec-h h2{text-shadow:0 0 14px rgba(34,211,238,.6)}\n.sec-h h2::after{background:var(--acc2)!important}'),

 dict(code='mdc-016', label='Aura', slug='aura', about='ristorante moderno con i piatti disegnati', demo='ristorante', venue=('Aura', 'Bologna'), art=True,
  fonts=['fraunces-inter.css'], fdisplay=F('Fraunces', SERIF), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Fraunces', SERIF),
  bg='#ecdfc8', bg2='#f7f0e2', card='#fffbf2', ink='#252c12', ink2='#4b5331', line='rgba(42,50,18,.16)', line2='rgba(42,50,18,.3)', accent='#5b6a2b', acc2='#e9d46f', onacc2='#252c12', footbg='#2a3212', footink='#f7f0e2',
  mastbg='radial-gradient(60% 70% at 85% 25%,rgba(248,235,169,.18),transparent 70%),linear-gradient(165deg,#647431,#424e1d 70%)', mastink='#fffbf2',
  mast='banner', sec='pill', dish='cards', cardr='26px', kickcolor='#f8eba9', logobg='#fffbf2', logor='50%',
  namefont='500 clamp(3.4rem,15vw,7.2rem)/.92 var(--f-display)', h2font='600 clamp(2.2rem,8.5vw,3.2rem)/1 var(--f-display)', dnfont='600 1.2rem/1.2 var(--f-display)', dpfont='600 1.05rem/1 var(--f-num)',
  artbg='radial-gradient(circle closest-side,#fcf3c4 0,#f8eba9 88%,#e9d46f 89%,#e9d46f 92%,transparent 93%)',
  extra='.mast{--mast-r:34px}\n.dish{box-shadow:0 1px 0 rgba(42,50,18,.08),0 14px 30px -20px rgba(42,50,18,.6)}'),

 dict(code='mdc-017', label='Il Focolare', slug='il-focolare', about='trattoria rustica con i piatti disegnati', demo='osteria', venue=('Il Focolare', 'Arezzo'), art=True,
  fonts=['caveat-lora.css'], fdisplay=F('Lora', SERIF), ftext=F('Lora', SERIF), fui=F('Lora', SERIF), fnum=F('Lora', SERIF),
  bg='#f6ecd6', bg2='#efe1c3', card='#fffaf0', ink='#3a2617', ink2='#6c5440', line='#d9c49c', line2='#bba179', accent='#a8322a', acc2='#4f6b3a', footbg='#5a3720', footink='#f6ecd6',
  mastbg='repeating-linear-gradient(91deg,rgba(0,0,0,.09) 0 2px,transparent 2px 19px),linear-gradient(180deg,#7a4c2c,#5a3720)', mastink='#f6ecd6',
  mast='banner', sec='line', dish='list', cardr='12px', kickcolor='#f0c98f', logobg='#f6ecd6',
  namefont='700 clamp(3rem,13vw,6.4rem)/1 var(--f-display)', tagfont="400 clamp(1.3rem,4.4vw,1.7rem)/1.3 'Caveat',cursive",
  h2font='700 clamp(2.2rem,8.5vw,3.2rem)/1 var(--f-display)', dnfont='700 1.12rem/1.25 var(--f-display)', dpfont='700 1.05rem/1 var(--f-num)', artbg='transparent',
  extra=".mast-name{display:inline-block;padding:.12em .45em .18em;border-radius:14px;background:#f6ecd6;color:#3a2617;box-shadow:0 6px 0 #3e2717,inset 0 0 0 3px #a8322a}\n.mast .mast-name{max-width:100%}\n.sec-meta{font-family:'Caveat',cursive;font-size:1rem;letter-spacing:0;text-transform:none}"),

 dict(code='mdc-018', label='Vesuvio', slug='vesuvio', about='pizzeria napoletana con i piatti disegnati', demo='pizzeria', venue=('Vesuvio', 'Napoli'), art=True,
  fonts=['bowlbyone-inter.css'], fdisplay=F('Bowlby One', 'Impact,sans-serif'), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Bowlby One', 'Impact,sans-serif'),
  bg='#fff4e0', bg2='#fbe6c2', card='#fffaf0', ink='#2a1610', ink2='#6c4e40', line='#ecd2a8', line2='#d2ad74', accent='#c8221a', acc2='#237523', footbg='#a91a14', footink='#fff4e0',
  mastbg='linear-gradient(45deg,rgba(255,255,255,.22) 25%,transparent 25% 75%,rgba(255,255,255,.22) 75%) 0 0/40px 40px,linear-gradient(45deg,rgba(255,255,255,.22) 25%,transparent 25% 75%,rgba(255,255,255,.22) 75%) 20px 20px/40px 40px,#c8221a', mastink='#fff',
  mast='banner', sec='pill', dish='cards', cardr='22px', kickcolor='#fff', logobg='#fff', logor='50%',
  namefont='400 clamp(3.2rem,15vw,7.4rem)/.92 var(--f-display)', namett='uppercase', nameshadow='0 5px 0 #7d120d', tagfont='700 clamp(1.05rem,3.6vw,1.25rem)/1.4 var(--f-text)',
  h2font='400 clamp(2rem,9vw,3.2rem)/1 var(--f-display)', h2tt='uppercase', dnfont='800 1.12rem/1.2 var(--f-text)', dpfont='400 1.05rem/1 var(--f-num)', artbg='radial-gradient(circle,#fbe6c2 0 55%,transparent 56%)',
  extra='.mast{--mast-r:28px}\n.dish{border:2px solid #ecd2a8}'),

 dict(code='mdc-019', label='La Piadaia', slug='la-piadaia', about='piadineria con i piatti disegnati', demo='piadina', venue=('La Piadaia', 'Cesena'), art=True,
  fonts=['fredoka-nunito.css'], fdisplay=F('Fredoka', SANS), ftext=F('Nunito', SANS), fui=F('Nunito', SANS), fnum=F('Fredoka', SANS),
  bg='#fbf3e3', bg2='#f3e5c8', card='#fff', ink='#3a2418', ink2='#6e5444', line='#e6d2ad', line2='#cdb184', accent='#b3471f', acc2='#1f6f6a', footbg='#9a3a1c', footink='#fbf3e3',
  mast='center', sec='pill', dish='cards', cardr='24px', r2='16px',
  namefont='700 clamp(3.2rem,15vw,7rem)/.92 var(--f-display)', nameink='#b3471f', h2font='700 clamp(2rem,8vw,3rem)/1 var(--f-display)', dnfont='700 1.15rem/1.2 var(--f-display)', dpfont='700 1.05rem/1 var(--f-num)',
  artbg='radial-gradient(circle,#f3e5c8 0 55%,transparent 56%)',
  extra='.mast::before{content:"";position:absolute;left:0;right:0;top:0;height:20px;background:linear-gradient(45deg,#e7a83a 25%,transparent 25% 75%,#e7a83a 75%) 0 0/20px 20px,linear-gradient(45deg,#e7a83a 25%,transparent 25% 75%,#e7a83a 75%) 10px 10px/20px 20px,#9a3a1c}\n.mast{padding-top:calc(var(--s-4) + 20px)}\n.sec-no{background:#1f6f6a!important;color:#fff!important}'),

 dict(code='mdc-020', label='Zucchero Velo', slug='zucchero-velo', about='bar pasticceria con i dolci disegnati', demo='pasticceria', venue=('Zucchero Velo', 'Torino'), art=True,
  fonts=['dmserifdisplay-dmsans.css'], fdisplay=F('DM Serif Display', SERIF), ftext=F('DM Sans', SANS), fui=F('DM Sans', SANS), fnum=F('DM Sans', SANS),
  bg='#fff8f0', bg2='#ffe3e8', card='#fff', ink='#4a2c2a', ink2='#7e5f5b', line='#f3d5da', line2='#e2b1ba', accent='#c43e5e', acc2='#9fd3ae', onacc2='#4a2c2a', footbg='#4a2c2a', footink='#fff8f0',
  page='radial-gradient(circle at 20% 10%,#ffe3e8 0 120px,transparent 121px) no-repeat,radial-gradient(circle at 95% 25%,#d6eedb 0 90px,transparent 91px) no-repeat,#fff8f0',
  mast='center', sec='center', dish='cards', cardr='28px', r2='18px',
  namefont='400 clamp(3.2rem,14vw,7rem)/.95 var(--f-display)', h2font='400 clamp(2.2rem,8.5vw,3.4rem)/1 var(--f-display)', dnfont='400 1.3rem/1.15 var(--f-display)', dpfont='700 1rem/1 var(--f-num)',
  artbg='radial-gradient(circle,#ffe3e8 0 56%,transparent 57%)', cardshadow='0 18px 36px -24px rgba(74,44,42,.5)',
  extra='.mast-name .w:last-child{font-style:italic;color:var(--accent)}\n.mast-name .w:only-child{font-style:normal;color:var(--ink)}\n.dish:nth-child(3n+2) .dish-art{background:radial-gradient(circle,#d6eedb 0 56%,transparent 57%)!important}\n.dish:nth-child(3n) .dish-art{background:radial-gradient(circle,#fff1c9 0 56%,transparent 57%)!important}'),

 dict(code='mdc-021', label='The Copper Fox', slug='copper-fox', about='pub con le birre disegnate', demo='pub', venue=('The Copper Fox', 'Milano'), art=True,
  fonts=['bigshouldersdisplay-inter.css'], fdisplay=F('Big Shoulders Display', 'Impact,sans-serif'), ftext=F('Inter', SANS), fui=F('Inter', SANS), fnum=F('Big Shoulders Display', 'Impact,sans-serif'),
  bg='#14100c', bg2='#2a2119', card='#1f1913', ink='#f3e7d6', ink2='#b6a28c', line='rgba(243,231,214,.1)', line2='rgba(243,231,214,.24)', accent='#f2a516', onaccent='#14100c', acc2='#3ff2e0', onacc2='#14100c', footbg='#0b0806', footink='#f3e7d6',
  scheme='dark', mast='center', sec='line', dish='tiles', cardr='14px', barbg='rgba(20,16,12,.92)',
  page='linear-gradient(rgba(20,16,12,.86),rgba(20,16,12,.86)),repeating-linear-gradient(0deg,#3a2a1f 0 2px,transparent 2px 28px),repeating-linear-gradient(90deg,#3a2a1f 0 2px,transparent 2px 56px),#14100c',
  namefont='800 clamp(3rem,14vw,6.8rem)/.95 var(--f-display)', namett='uppercase', nameink='#eafffc', nameshadow='0 0 8px #3ff2e0,0 0 22px rgba(63,242,224,.6)',
  h2font='800 clamp(2.4rem,10vw,4rem)/.95 var(--f-display)', h2tt='uppercase', h2ink='#f2a516', dnfont='800 1.45rem/1 var(--f-display)', dntt='uppercase', dpfont='800 1.5rem/1 var(--f-num)', vegink='#9bd38a', hotink='#ff8a5c', artbg='transparent',
  extra='.mast-name{display:inline-block;padding:.15em .35em;border:3px solid #3ff2e0;border-radius:16px;box-shadow:0 0 14px rgba(63,242,224,.55),inset 0 0 14px rgba(63,242,224,.35)}\n.sec-h{border-bottom-color:#c87533}'),
]

def theme_entry(s):
    import json
    v = dict(DEFAULTS); v.update(s)
    # carattere del titolo da precaricare: il primo file latin della famiglia del titolo
    fam = re.match(r"'([^']+)'", v['fdisplay']).group(1)
    pre = []
    for f in v['fonts']:
        css_ = open(os.path.join(ROOT, 'assets', 'fonts', f), encoding='utf-8').read()
        for block in re.findall(r'/\* latin \*/\s*@font-face\s*{([^}]*)}', css_):
            if f"'{fam}'" in block:
                m = re.search(r'url\(([^)]+\.woff2)\)', block)
                if m and f'/assets/fonts/{m.group(1)}' not in pre: pre.append(f'/assets/fonts/{m.group(1)}')
    bgm = re.match(r'#[0-9a-fA-F]{6}', v['bg']).group(0)
    return {'label': v['label'], 'family': v['about'], 'css': f"r-{v['slug']}.css", 'fonts': pre[:1], 'color': bgm, 'bg': bgm,
            'index': 'num' if v['sec'] in ('line', 'pill') else 'none', 'allergens': 'icons' if v['dish'] in ('cards', 'tiles') else 'text',
            'art': bool(v.get('art')), 'demo': v['demo'], 'venue': {'name': v['venue'][0], 'city': v['venue'][1]}}

if __name__ == '__main__':
    import json
    entries = {}
    for s in SPECS:
        v = dict(DEFAULTS); v.update(s)
        open(os.path.join(OUT, f"r-{v['slug']}.css"), 'w', encoding='utf-8').write(css(s))
        entries[s['code']] = theme_entry(s)
    js = ('// Generato da tools/v2-remake/genera.py: i 21 modelli storici rifatti sul motore v2.\n'
          '// Stessi codici di sempre (mdc-001 … mdc-021): i menu esistenti cambiano solo d\'aspetto.\n'
          f'export const REMAKE_THEMES = {json.dumps(entries, ensure_ascii=False, indent=2)};\n')
    open(os.path.join(ROOT, 'engine', 'themes-remake.js'), 'w', encoding='utf-8').write(js)
    print('scritti', len(SPECS), 'modelli')
