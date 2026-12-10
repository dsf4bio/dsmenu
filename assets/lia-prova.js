// =====================================================================
// dsmenu.it/prova/<codice> – fascia "Attiva la prova" sopra l'anteprima di Lia.
// Viene inserita da api/menu.js con i dati in window.__LIA (testi già nella
// lingua del locale). Il ristoratore scrive solo il suo nome (e il cellulare
// se vuole): il gestionale crea il cliente con QUESTO menu già online.
// =====================================================================
(function () {
  var D = window.__LIA;
  if (!D) return;
  var T = D.t;
  var $ = function (id) { return document.getElementById(id); };
  var lead = D.lead || {};

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    for (var k in attrs || {}) n.setAttribute(k, attrs[k]);
    if (text != null) n.textContent = text;
    return n;
  }

  // ---- fascia fissa in alto ----
  var bar = el('div', { id: 'lia-bar', role: 'region', 'aria-label': T.region });
  var txt = el('div', { class: 'lia-bar-txt' });
  txt.appendChild(el('b', null, T.ready.replace('{name}', D.name)));
  txt.appendChild(el('span', null, ' ' + T.sub));
  var go = el('button', { type: 'button', id: 'lia-go' }, T.cta);
  bar.appendChild(txt);
  bar.appendChild(go);
  if (D.test) bar.appendChild(el('div', { class: 'lia-test' }, T.test));
  document.body.insertBefore(bar, document.body.firstChild);

  // ---- finestra di attivazione ----
  var wrap = el('div', { id: 'lia-modal', hidden: '' });
  wrap.innerHTML = '<div class="lia-box" role="dialog" aria-modal="true" aria-labelledby="lia-h">'
    + '<button type="button" class="lia-x" id="lia-x"></button>'
    + '<h2 id="lia-h"></h2><p class="lia-p" id="lia-intro"></p>'
    + '<div class="lia-sum" id="lia-sum"></div>'
    + '<form id="lia-form" novalidate>'
    + '<div id="lia-addr" hidden><label id="lia-l-addr" for="lia-a"></label><input id="lia-a" maxlength="200" autocomplete="street-address">'
    + '<div class="lia-row"><div><label id="lia-l-cp" for="lia-cp"></label><input id="lia-cp" maxlength="12" autocomplete="postal-code"></div>'
    + '<div><label id="lia-l-city" for="lia-c"></label><input id="lia-c" maxlength="80" autocomplete="address-level2"></div></div></div>'
    + '<label id="lia-l-name" for="lia-n"></label><input id="lia-n" maxlength="80" autocomplete="name" required>'
    + '<label id="lia-l-mob" for="lia-m"></label><input id="lia-m" maxlength="30" type="tel" autocomplete="tel">'
    + '<label class="lia-ck"><input type="checkbox" id="lia-ok"> <span id="lia-l-ok"></span></label>'
    + '<p class="lia-err" id="lia-err" role="alert" hidden></p>'
    + '<button type="submit" id="lia-send"></button></form>'
    + '<div id="lia-done" hidden><h2 id="lia-dh"></h2><p class="lia-p" id="lia-dp"></p><a id="lia-open" class="lia-btn" href="#"></a></div>'
    + '</div>';
  document.body.appendChild(wrap);

  $('lia-x').setAttribute('aria-label', T.close);
  $('lia-x').textContent = '×';
  $('lia-h').textContent = T.title;
  $('lia-intro').textContent = T.intro;
  $('lia-l-addr').textContent = T.address;
  $('lia-l-cp').textContent = T.postal;
  $('lia-l-city').textContent = T.city;
  $('lia-l-name').textContent = T.name + ' *';
  $('lia-l-mob').textContent = lead.needs_mobile ? T.mobile + ' *' : T.mobileOpt;
  $('lia-send').textContent = T.send;
  // accetto le condizioni e la privacy (link sicuri, costruiti qui)
  var ok = $('lia-l-ok');
  var parts = T.accept.split(/(\{terms\}|\{privacy\})/);
  parts.forEach(function (p) {
    if (p === '{terms}') ok.appendChild(el('a', { href: D.terms, target: '_blank', rel: 'noopener' }, T.terms));
    else if (p === '{privacy}') ok.appendChild(el('a', { href: D.privacy, target: '_blank', rel: 'noopener' }, T.privacy));
    else ok.appendChild(document.createTextNode(p));
  });

  // riepilogo dei dati trovati da Lia
  var sum = $('lia-sum');
  sum.appendChild(el('b', null, D.name));
  var place = [lead.address, [lead.postal_code, lead.city].filter(Boolean).join(' ')].filter(Boolean).join(', ');
  if (place) sum.appendChild(el('div', null, place));
  if (lead.email) sum.appendChild(el('div', null, lead.email));
  var edit = el('button', { type: 'button', class: 'lia-link' }, T.edit);
  sum.appendChild(edit);
  $('lia-a').value = lead.address || '';
  $('lia-cp').value = lead.postal_code || '';
  $('lia-c').value = lead.city || '';
  edit.addEventListener('click', function () { $('lia-addr').hidden = false; edit.hidden = true; $('lia-a').focus(); });
  if (!lead.address || !lead.city) { $('lia-addr').hidden = false; edit.hidden = true; }

  function open() { wrap.hidden = false; document.documentElement.style.overflow = 'hidden'; setTimeout(function () { $('lia-n').focus(); }, 30); }
  function close() { wrap.hidden = true; document.documentElement.style.overflow = ''; }
  go.addEventListener('click', open);
  $('lia-x').addEventListener('click', close);
  wrap.addEventListener('mousedown', function (e) { if (e.target === wrap) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !wrap.hidden) close(); });

  function err(code) {
    var e = $('lia-err');
    e.textContent = code ? (T.errors[code] || T.errors.invalid) : '';
    e.hidden = !code;
  }

  $('lia-form').addEventListener('submit', function (ev) {
    ev.preventDefault();
    err('');
    var name = $('lia-n').value.trim();
    if (name.length < 2) return err('need_name');
    if (lead.needs_mobile && $('lia-m').value.replace(/\D/g, '').length < 5) return err('need_mobile');
    if (!$('lia-ok').checked) return err('need_accept');
    var b = $('lia-send');
    b.disabled = true;
    b.textContent = T.sending;
    fetch(D.sb + '/rest/v1/rpc/lia_activate', {
      method: 'POST',
      headers: { apikey: D.key, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_token: D.token, p_owner: name, p_mobile: $('lia-m').value.trim() || null, p_accept: true,
        p_address: $('lia-addr').hidden ? null : $('lia-a').value.trim(), p_city: $('lia-addr').hidden ? null : $('lia-c').value.trim(),
        p_postal: $('lia-addr').hidden ? null : $('lia-cp').value.trim() }),
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (d && d.ok) {
        $('lia-form').hidden = true; $('lia-sum').hidden = true; $('lia-intro').hidden = true; $('lia-h').hidden = true;
        $('lia-done').hidden = false;
        $('lia-dh').textContent = T.doneTitle;
        $('lia-dp').textContent = T.doneText;
        $('lia-open').textContent = T.open;
        $('lia-open').href = '/' + encodeURIComponent(d.slug || '');
        go.textContent = T.open;
        go.onclick = function () { location.href = '/' + encodeURIComponent(d.slug || ''); };
        return;
      }
      if (d && d.code === 'need_mobile') { lead.needs_mobile = true; $('lia-l-mob').textContent = T.mobile + ' *'; }
      if (d && d.code === 'need_address') { $('lia-addr').hidden = false; edit.hidden = true; }
      err((d && d.code) || 'invalid');
      b.disabled = false; b.textContent = T.send;
    }).catch(function () { err('network'); b.disabled = false; b.textContent = T.send; });
  });
})();
