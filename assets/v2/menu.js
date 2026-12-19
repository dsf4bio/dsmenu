/* Menu v2 · comportamento nel telefono (nessuna libreria).
   Il menu si legge anche senza questo script: qui ci sono solo gli aiuti
   (indice attivo, ricerca, esigenze, scheda del piatto, la mia scelta). */
(function () {
  'use strict';
  var C = window.__DSM || {};
  var T = C.t || {};
  var d = document;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var dishes = $$('.dish');
  var secs = $$('.sec');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* navigazione privata */ } }
  };
  var fold = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').trim(); };
  d.documentElement.classList.add('js');

  /* ---------- lingue a scomparsa: chiuso si vede solo la lingua in uso, toccandola si aprono le altre ---------- */
  (function () {
    var nav = $('.langs');
    var cur = nav && $('a[aria-current]', nav);
    if (!nav || !cur || $$('li', nav).length < 2) return;
    cur.parentNode.classList.add('is-cur');
    nav.classList.add('langs-dd');
    cur.setAttribute('aria-expanded', 'false');
    function set(open) { nav.classList.toggle('open', open); cur.setAttribute('aria-expanded', String(open)); }
    nav.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a') : null;
      if (a && a !== cur) return;                 // un'altra lingua: si cambia pagina
      e.preventDefault();                         // lingua in uso o mappamondo: apre o chiude
      set(!nav.classList.contains('open'));
    });
    d.addEventListener('click', function (e) { if (!nav.contains(e.target)) set(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); cur.focus(); } });
  })();

  /* ---------- dialoghi (con ripiego per i browser vecchi) ---------- */
  function openDlg(dl) {
    if (!dl) return;
    if (typeof dl.showModal === 'function') { if (!dl.open) dl.showModal(); } else dl.setAttribute('open', '');
    d.documentElement.classList.add('dlg-open');
  }
  function closeDlg(dl) {
    if (!dl) return;
    if (typeof dl.close === 'function') dl.close(); else dl.removeAttribute('open');
  }
  $$('dialog').forEach(function (dl) {
    dl.addEventListener('close', function () { if (!$('dialog[open]')) d.documentElement.classList.remove('dlg-open'); });
    // tocco fuori dal foglio = chiudi
    dl.addEventListener('click', function (e) { if (e.target === dl) closeDlg(dl); });
    $$('[data-close]', dl).forEach(function (b) { b.addEventListener('click', function () { closeDlg(dl); }); });
  });

  /* ---------- condivisione della pagina aperta ---------- */
  var shareOpen = $('[data-share-open]'), shareDlg = $('#share');
  if (shareOpen && shareDlg) {
    var shareUrl = new URL(C.sharePath || location.href, location.href);
    shareUrl.hash = '';
    var shareLink = shareUrl.href;
    var shareStatus = $('[data-share-status]', shareDlg), shareInput = $('[data-share-link]', shareDlg);
    $('[data-share-facebook]', shareDlg).href = 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(shareLink);
    $('[data-share-whatsapp]', shareDlg).href = 'https://wa.me/?text=' + encodeURIComponent(shareLink);
    shareInput.value = shareLink;
    shareOpen.hidden = false;
    // in linea con la testata: centrato in altezza sulle lingue quando sono sulla stessa riga del logo
    // (o non c'è logo, o il logo è al centro), altrimenti sul logo a sinistra
    // scritta sotto il logo (es. «MENU»): centrata sotto il cerchio; se è più larga del logo resta
    // allineata al margine della pagina. Accanto al logo (stessa riga) non si tocca.
    var alignKicker = function () {
      var kick = $('.mast-kicker'), logo = kick && $('img.mast-logo', kick);
      var txt = kick && [].filter.call(kick.children || [], function (c) { return c !== logo; })[0];
      if (!logo || !txt || typeof txt.getBoundingClientRect !== 'function') return;
      txt.style.marginLeft = ''; txt.style.marginTop = '';
      var lr = logo.getBoundingClientRect(), tr = txt.getBoundingClientRect();
      if (d.createRange) { var rg = d.createRange(); rg.selectNodeContents(txt); var rr = rg.getBoundingClientRect(); if (rr.width) tr = rr; }   // larghezza vera del testo
      if (!lr.width || !tr.width || tr.top < lr.bottom - 2) return;      // non è sotto il logo
      var ls = parseFloat(getComputedStyle(txt).letterSpacing) || 0;       // spazio dopo l'ultima lettera
      var shift = Math.round(lr.left + lr.width / 2 - (tr.width - ls) / 2 - tr.left);
      if (shift > 0) txt.style.marginLeft = shift + 'px';
      var gap = tr.top - lr.bottom;                                        // spazio tra logo e scritta: almeno 6 px
      if (gap < 6) txt.style.marginTop = Math.ceil(6 - gap) + 'px';
    };
    var placeShare = function () {
      var mast = shareOpen.parentNode, logo = $('img.mast-logo', mast), langs = $('.langs', mast);
      if (!mast || typeof mast.getBoundingClientRect !== 'function') return;
      alignKicker();
      var mr = mast.getBoundingClientRect(), sr = shareOpen.getBoundingClientRect();
      var lr = logo && logo.offsetParent ? logo.getBoundingClientRect() : null;
      var centered = lr && Math.abs(lr.left + lr.width / 2 - (mr.left + mr.width / 2)) < 6;
      var gr = langs && langs.offsetParent ? langs.getBoundingClientRect() : null;
      // lingue sulla stessa riga del logo: il pulsante sta accanto alle lingue e si allinea a loro;
      // lingue su una riga sotto il logo: si allinea al logo
      var sameRow = lr && gr && gr.top < lr.bottom && gr.bottom > lr.top;
      var target = lr && !centered && !sameRow ? lr : (gr || lr);
      if (!target || !sr.height) return;
      shareOpen.style.top = Math.round(target.top - mr.top + (target.height - sr.height) / 2) + 'px';
    };
    placeShare();
    // il logo può arrivare dopo (caricamento lento, o inserito dall'anteprima della pagina Attiva):
    // ogni volta che la testata cambia, il logo cambia o finisce di caricare, si riallinea
    var mastEl = shareOpen.parentNode;
    if (mastEl && mastEl.addEventListener) {
      mastEl.addEventListener('load', function (e) { if (e.target && e.target.tagName === 'IMG') placeShare(); }, true);
      if (window.ResizeObserver) { var mastTop = $('.mast-top', mastEl); if (mastTop) new ResizeObserver(placeShare).observe(mastTop); }
      if (window.MutationObserver) new MutationObserver(placeShare).observe(mastEl, { childList: true, subtree: true, attributes: true, attributeFilter: ['src', 'class'] });
    }
    addEventListener('resize', placeShare);
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(placeShare);
    shareOpen.addEventListener('click', function () {
      shareStatus.textContent = '';
      shareInput.hidden = true;
      openDlg(shareDlg);
    });
    $('[data-share-copy]', shareDlg).addEventListener('click', function () {
      function manualCopy() {
        shareStatus.textContent = T.copyFailed;
        shareInput.hidden = false;
        shareInput.focus();
        shareInput.select();
      }
      if (!navigator.clipboard || !navigator.clipboard.writeText) { manualCopy(); return; }
      navigator.clipboard.writeText(shareLink).then(function () {
        shareInput.hidden = true;
        shareStatus.textContent = T.linkCopied;
      }, manualCopy);
    });
  }

  /* ---------- indice: sezione attiva ---------- */
  var idxLinks = $$('.idx a');
  var idxNav = $('.idx');
  function setActive(id) {
    idxLinks.forEach(function (a) {
      var on = a.getAttribute('href') === '#' + id;
      if (on) {
        a.setAttribute('aria-current', 'true');
        if (idxNav) {
          var l = a.offsetLeft - (idxNav.clientWidth - a.offsetWidth) / 2;
          idxNav.scrollTo({ left: Math.max(0, l), behavior: reduce ? 'auto' : 'smooth' });
        }
      } else a.removeAttribute('aria-current');
    });
  }
  if ('IntersectionObserver' in window && secs.length) {
    var visible = {};
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
      for (var i = 0; i < secs.length; i++) if (visible[secs[i].id]) { setActive(secs[i].id); break; }
    }, { rootMargin: '-35% 0px -60% 0px' });
    secs.forEach(function (s) { io.observe(s); });
  }

  /* ---------- sezioni "ora in servizio" ---------- */
  var now = new Date(), h = now.getHours() + now.getMinutes() / 60;
  secs.forEach(function (s) {
    var f = parseFloat(s.getAttribute('data-from')), t = parseFloat(s.getAttribute('data-to'));
    if (!isNaN(f) && !isNaN(t) && h >= f && h < t) {
      s.classList.add('is-now');
      var b = $('.sec-now', s); if (b) b.hidden = false;
      var a = $('.idx a[href="#' + s.id + '"]'); if (a) a.classList.add('is-now');
    }
  });

  /* ---------- ricerca ed esigenze ---------- */
  var qBox = $('#q-box'), q = $('#q'), qToggle = $('[data-search-toggle]');
  var fDlg = $('#filters'), fCount = $('[data-filter-count]');
  var note = $('[data-hidden-note]'), noteText = $('[data-hidden-text]'), empty = $('[data-empty]');
  var FKEY = 'dsm2-needs';
  var needs = store.get(FKEY) || { al: [], diet: [] };
  var query = '';

  function fits(li) {
    var al = (li.getAttribute('data-al') || '').split(' ');
    for (var i = 0; i < needs.al.length; i++) if (al.indexOf(needs.al[i]) !== -1) return false;
    var diet = li.getAttribute('data-diet');
    if (needs.diet.indexOf('vegan') !== -1 && diet !== 'vegan') return false;
    if (needs.diet.indexOf('veg') !== -1 && !diet) return false;
    if (query && (li.getAttribute('data-q') || '').indexOf(query) === -1) return false;
    return true;
  }
  function apply() {
    var hidden = 0;
    dishes.forEach(function (li) { var ok = fits(li); li.hidden = !ok; if (!ok) hidden++; });
    secs.forEach(function (s) { s.hidden = !$$('.dish', s).some(function (li) { return !li.hidden; }); });
    var tast = $('.tasting'); if (tast) tast.hidden = !!(query || needs.al.length || needs.diet.length);
    var n = needs.al.length + needs.diet.length;
    if (fCount) { fCount.hidden = !n; fCount.textContent = n; }
    if (note) {
      note.hidden = !hidden || hidden === dishes.length;
      if (noteText) noteText.textContent = hidden === 1 ? T.hidden1 : String(T.hiddenN || '').replace('{n}', hidden);
    }
    if (empty) empty.hidden = !(dishes.length && hidden === dishes.length);
    idxLinks.forEach(function (a) {
      var s = d.getElementById(a.getAttribute('href').slice(1));
      a.parentNode.hidden = !!(s && s.hidden);
    });
  }
  function syncForm() {
    if (!fDlg) return;
    $$('input[name=al]', fDlg).forEach(function (i) { i.checked = needs.al.indexOf(i.value) !== -1; });
    $$('input[name=diet]', fDlg).forEach(function (i) { i.checked = needs.diet.indexOf(i.value) !== -1; });
  }
  function readForm() {
    needs = {
      al: $$('input[name=al]:checked', fDlg).map(function (i) { return i.value; }),
      diet: $$('input[name=diet]:checked', fDlg).map(function (i) { return i.value; })
    };
    store.set(FKEY, needs);
  }
  var fOpen = $('[data-filters-open]');
  if (fOpen && fDlg) {
    fOpen.addEventListener('click', function () { syncForm(); openDlg(fDlg); });
    fDlg.addEventListener('close', function () { if (fDlg.returnValue === 'apply') { readForm(); apply(); } syncForm(); });
    $('[data-filters-reset]', fDlg).addEventListener('click', function () {
      $$('input', fDlg).forEach(function (i) { i.checked = false; });
    });
    // vegano comprende vegetariano
    $$('input[name=diet]', fDlg).forEach(function (i) {
      i.addEventListener('change', function () {
        var veg = $('input[value=veg]', fDlg), vegan = $('input[value=vegan]', fDlg);
        if (i === vegan && vegan.checked) veg.checked = false;
        if (i === veg && veg.checked) vegan.checked = false;
      });
    });
  }
  var showAll = $('[data-show-all]');
  if (showAll) showAll.addEventListener('click', function () {
    needs = { al: [], diet: [] }; store.set(FKEY, needs); query = '';
    if (q) q.value = '';
    closeSearch(); apply();
  });

  function closeSearch() {
    if (!qBox) return;
    qBox.hidden = true; qToggle.setAttribute('aria-expanded', 'false');
    d.documentElement.classList.remove('q-open');
  }
  if (qToggle && qBox && q) {
    qToggle.addEventListener('click', function () {
      var open = qBox.hidden;
      if (open) {
        qBox.hidden = false; qToggle.setAttribute('aria-expanded', 'true');
        d.documentElement.classList.add('q-open'); q.focus();
      } else { query = ''; q.value = ''; closeSearch(); apply(); }
    });
    var timer;
    q.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        query = fold(q.value); apply();
        if (query) { var m = $('#menu'); var top = m.getBoundingClientRect().top + scrollY - ($('[data-bar]').offsetHeight || 0) - 8; if (scrollY > top) scrollTo({ top: top }); }
      }, 120);
    });
    q.addEventListener('keydown', function (e) { if (e.key === 'Escape') { query = ''; q.value = ''; closeSearch(); apply(); qToggle.focus(); } });
    $('[data-search-close]').addEventListener('click', function () { query = ''; q.value = ''; closeSearch(); apply(); qToggle.focus(); });
  }

  /* ---------- la mia scelta ---------- */
  var PKEY = 'dsm2-picks-' + (C.slug || '');
  var picks = store.get(PKEY) || {};
  var pDlg = $('#picks'), pBar = $('[data-picks-open]');
  function dishName(li) { var b = $('.dish-open', li); return b ? b.textContent.trim() : ''; }
  function renderPicks() {
    var ids = Object.keys(picks).filter(function (id) { return d.getElementById(id); });
    var count = 0;
    ids.forEach(function (id) { count += picks[id]; });
    dishes.forEach(function (li) {
      var b = $('.dish-add', li); if (!b) return;
      var on = !!picks[li.id];
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      li.classList.toggle('is-picked', on);
    });
    if (pBar) {
      pBar.hidden = !count;
      $('[data-picks-n]', pBar).textContent = count;
    }
    if (!pDlg) return;
    var list = $('[data-picks-list]', pDlg);
    list.innerHTML = '';
    ids.forEach(function (id) {
      var li = d.getElementById(id), n = picks[id];
      var row = d.createElement('li');
      var name = d.createElement('span'); name.className = 'pk-n'; name.textContent = dishName(li);
      var qty = d.createElement('span'); qty.className = 'pk-q';
      var minus = d.createElement('button'); minus.type = 'button'; minus.textContent = '−'; minus.setAttribute('aria-label', T.remove + ': ' + dishName(li));
      var val = d.createElement('output'); val.textContent = n;
      var plus = d.createElement('button'); plus.type = 'button'; plus.textContent = '+'; plus.setAttribute('aria-label', T.add + ': ' + dishName(li));
      minus.addEventListener('click', function () { if (--picks[id] <= 0) delete picks[id]; save(); });
      plus.addEventListener('click', function () { picks[id]++; save(); });
      qty.appendChild(minus); qty.appendChild(val); qty.appendChild(plus);
      row.appendChild(name); row.appendChild(qty);
      list.appendChild(row);
    });
    $('[data-picks-empty]', pDlg).hidden = !!ids.length;
  }
  function save() { store.set(PKEY, picks); renderPicks(); }
  function toggle(li) {
    if (picks[li.id]) delete picks[li.id]; else picks[li.id] = 1;
    save();
    if (pBar && !reduce) { pBar.classList.remove('bump'); void pBar.offsetWidth; pBar.classList.add('bump'); }
  }
  dishes.forEach(function (li) {
    var b = $('.dish-add', li);
    if (b) b.addEventListener('click', function () { toggle(li); });
  });
  if (pBar && pDlg) pBar.addEventListener('click', function () { renderPicks(); openDlg(pDlg); });
  var pClear = $('[data-picks-clear]');
  if (pClear) pClear.addEventListener('click', function () { picks = {}; save(); });
  // la lista vale per tutte le pagine dello stesso menu (lingue, schede, pagina «indietro» del browser):
  // si rilegge ogni volta che la pagina torna visibile, così una lista svuotata altrove non ricompare
  function reloadPicks() {
    var saved = store.get(PKEY) || {}, clean = {};
    Object.keys(saved).forEach(function (id) { if (d.getElementById(id) && saved[id] > 0) clean[id] = saved[id]; });
    picks = clean;
    renderPicks();
  }
  addEventListener('pageshow', reloadPicks);
  addEventListener('storage', function (e) { if (e.key === PKEY || e.key === null) reloadPicks(); });
  d.addEventListener('visibilitychange', function () { if (d.visibilityState === 'visible') reloadPicks(); });
  reloadPicks();
  if (JSON.stringify(picks) !== JSON.stringify(store.get(PKEY) || {})) store.set(PKEY, picks);   // via i piatti che non ci sono più

  /* ---------- scheda del piatto ---------- */
  var dDlg = $('#dish'), dBody = dDlg && $('[data-dish-body]', dDlg);
  var iconOf = function (a) { var s = fDlg && $('[data-al-icon="' + a + '"] svg', fDlg); return s ? s.outerHTML : ''; };
  function openDish(li) {
    if (!dDlg) return;
    var art = $('.dish-in', li);
    var name = $('.dish-open', art), price = $('.dish-p', art), desc = $('.dish-d', art);
    var tags = $$('.flag, .tag', art);
    var al = (li.getAttribute('data-al') || '').split(' ').filter(Boolean);
    var h = '';
    var ic = $('.dish-ic', art);
    if (ic) h += '<p class="sd-ic" aria-hidden="true">' + ic.innerHTML + '</p>';
    h += '<h2 id="dish-t" class="sd-n"' + (name.getAttribute('lang') ? ' lang="' + name.getAttribute('lang') + '"' : '') + '></h2>';
    if (price) h += '<p class="sd-p">' + price.innerHTML + '</p>';
    if (desc) h += '<p class="sd-d"' + (desc.getAttribute('lang') ? ' lang="' + desc.getAttribute('lang') + '"' : '') + '>' + desc.innerHTML + '</p>';
    if (tags.length) h += '<p class="sd-tags">' + tags.map(function (t) { return t.outerHTML; }).join('') + '</p>';
    h += '<h3 class="sd-k">' + T.allergens + '</h3>';
    h += al.length ? '<ul class="sd-al" role="list">' + al.map(function (a) { return '<li>' + iconOf(a) + '<span>' + (C.al[a] || a) + '</span></li>'; }).join('') + '</ul>'
      : '<p class="sd-none">' + T.noAllergens + '</p>';
    if (!li.classList.contains('is-so')) h += '<p class="sd-act"><button type="button" class="btn" data-sd-add></button></p>';
    dBody.innerHTML = h;
    var sec = li.closest('.sec'), sh = sec && $('h2', sec), k0 = $('[data-dish-sec]', dDlg);
    if (k0) k0.textContent = sh ? sh.textContent : '';
    $('.sd-n', dBody).textContent = name.textContent;
    var add = $('[data-sd-add]', dBody);
    var label = function () { add.textContent = picks[li.id] ? '✓ ' + T.added : '+ ' + T.add; add.setAttribute('aria-pressed', picks[li.id] ? 'true' : 'false'); };
    if (add) { label(); add.addEventListener('click', function () { toggle(li); label(); }); }
    openDlg(dDlg);
  }
  dishes.forEach(function (li) {
    var b = $('.dish-open', li);
    if (b) b.addEventListener('click', function () { openDish(li); });
  });

  /* ---------- suggerimento di lingua (mai un cambio automatico) ---------- */
  var hint = $('[data-lang-hint]');
  var url = new URL(location.href);
  // mai dentro un'anteprima (iframe del sito o ?anteprima): coprirebbe i pulsanti intorno
  var framed = false; try { framed = window.self !== window.top; } catch (e) { framed = true; }
  if (hint && !framed && !url.searchParams.has('anteprima') && !url.searchParams.has('lang') && !store.get('dsm2-lang-no')) {
    var prefs = (navigator.languages || [navigator.language || '']).map(function (l) { return String(l).slice(0, 2).toLowerCase(); });
    var want = null;
    for (var i = 0; i < prefs.length; i++) { if (C.langUrls && C.langUrls[prefs[i]]) { want = prefs[i]; break; } }
    if (want && want !== C.lang) {
      var a = d.createElement('a'); a.href = C.langUrls[want]; a.lang = want; a.hreflang = want; a.textContent = T.readIn[want];
      var x = d.createElement('button'); x.type = 'button'; x.setAttribute('aria-label', T.close); x.textContent = '×';
      x.addEventListener('click', function () { hint.hidden = true; store.set('dsm2-lang-no', 1); });
      hint.appendChild(a); hint.appendChild(x); hint.hidden = false;
    }
  }

  apply();
  if (needs.al.length || needs.diet.length) syncForm();
})();
