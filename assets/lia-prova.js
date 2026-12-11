// =====================================================================
// dsmenu.it/prova/<codice> – fascia "Attiva gratis" sopra l'anteprima di Lia
// e finestra di attivazione. Inserita da api/menu.js con i dati in window.__LIA
// (testi già nella lingua del locale). Il ristoratore scrive solo il suo nome
// (e il cellulare se vuole): il gestionale crea il cliente con QUESTO menu
// già online e gli manda scheda cliente e QR code.
// Tutti i testi entrano con textContent (mai come HTML).
// =====================================================================
(function () {
  var D = window.__LIA;
  if (!D) return;
  var T = D.t;
  var lead = D.lead || {};
  var $ = function (id) { return document.getElementById(id); };

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    for (var k in attrs || {}) n.setAttribute(k, attrs[k]);
    if (text != null) n.textContent = text;
    return n;
  }
  function add(parent) { for (var i = 1; i < arguments.length; i++) if (arguments[i]) parent.appendChild(arguments[i]); return parent; }

  // ---- fascia in alto ----
  var bar = el('div', { id: 'lia-bar', role: 'region', 'aria-label': T.region });
  if (D.test) bar.appendChild(el('div', { class: 'lia-test' }, T.test));
  var go = el('button', { type: 'button', class: 'lia-cta' }, T.cta + ' →');
  add(bar, add(el('div', { class: 'lia-in' }),
    add(el('div', { class: 'lia-txt' }),
      el('span', { class: 'lia-pill' }, T.pill.replace('{name}', D.name)),
      el('b', { class: 'lia-h' }, T.ready),
      el('span', { class: 'lia-s' }, T.sub)),
    go));
  document.body.insertBefore(bar, document.body.firstChild);

  // ---- finestra di attivazione ----
  var wrap = el('div', { id: 'lia-modal', hidden: '' });
  var box = el('div', { class: 'lia-box', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'lia-h' });
  var x = el('button', { type: 'button', class: 'lia-x', 'aria-label': T.close }, '×');
  var top = add(el('div', { class: 'lia-top' }), el('h2', { id: 'lia-h' }, T.title), el('p', null, T.intro));
  var body = el('div', { class: 'lia-body' });

  // cosa ricevi oggi + offerta
  var get = el('ul', { class: 'lia-get' });
  T.get.forEach(function (g) { get.appendChild(el('li', null, g)); });
  var offer = add(el('div', { class: 'lia-offer' }), el('b', null, '🎁 ' + T.offerT), el('span', null, T.offer));

  // dati del locale trovati da Lia
  var sum = el('div', { class: 'lia-sum' });
  sum.appendChild(el('b', null, D.name));
  var place = [lead.address, [lead.postal_code, lead.city].filter(Boolean).join(' ')].filter(Boolean).join(', ');
  if (place) sum.appendChild(el('div', null, place));
  if (lead.email) sum.appendChild(el('div', null, lead.email));
  var edit = el('button', { type: 'button', class: 'lia-link' }, T.edit);
  sum.appendChild(edit);

  var form = el('form', { id: 'lia-form', novalidate: '' });
  var addr = el('div', { id: 'lia-addr', hidden: '' });
  var inA = el('input', { id: 'lia-a', maxlength: '200', autocomplete: 'street-address' });
  var inCp = el('input', { id: 'lia-cp', maxlength: '12', autocomplete: 'postal-code' });
  var inC = el('input', { id: 'lia-c', maxlength: '80', autocomplete: 'address-level2' });
  add(addr, el('label', { for: 'lia-a' }, T.address), inA,
    add(el('div', { class: 'lia-row' }), add(el('div'), el('label', { for: 'lia-cp' }, T.postal), inCp), add(el('div'), el('label', { for: 'lia-c' }, T.city), inC)));
  var inN = el('input', { id: 'lia-n', maxlength: '80', autocomplete: 'name', required: '' });
  var lMob = el('label', { for: 'lia-m' }, lead.needs_mobile ? T.mobile + ' *' : T.mobileOpt);
  var inM = el('input', { id: 'lia-m', maxlength: '30', type: 'tel', autocomplete: 'tel' });
  var ok = el('input', { type: 'checkbox', id: 'lia-ok' });
  var okText = el('span');
  T.accept.split(/(\{terms\}|\{privacy\})/).forEach(function (p) {
    if (p === '{terms}') okText.appendChild(el('a', { href: D.terms, target: '_blank', rel: 'noopener' }, T.terms));
    else if (p === '{privacy}') okText.appendChild(el('a', { href: D.privacy, target: '_blank', rel: 'noopener' }, T.privacy));
    else okText.appendChild(document.createTextNode(p));
  });
  var errBox = el('p', { class: 'lia-err', role: 'alert', hidden: '' });
  var send = el('button', { type: 'submit', id: 'lia-send' }, T.send);
  add(form, addr, el('label', { for: 'lia-n' }, T.name + ' *'), inN, lMob, inM,
    add(el('label', { class: 'lia-ck' }), ok, okText), errBox, send, el('p', { class: 'lia-trust' }, T.trust));

  var done = el('div', { class: 'lia-done', hidden: '' });
  var openBtn = el('a', { class: 'lia-btn', href: '#' }, T.open);
  add(done, el('h2', null, T.doneTitle), el('p', null, T.doneText), openBtn);

  add(body, el('div', { class: 'lia-k' }, T.getT), get, offer, sum, form, done);
  add(box, x, top, body);
  wrap.appendChild(box);
  document.body.appendChild(wrap);

  inA.value = lead.address || '';
  inCp.value = lead.postal_code || '';
  inC.value = lead.city || '';
  edit.addEventListener('click', function () { addr.hidden = false; edit.hidden = true; inA.focus(); });
  if (!lead.address || !lead.city) { addr.hidden = false; edit.hidden = true; }

  function open() { wrap.hidden = false; document.documentElement.style.overflow = 'hidden'; setTimeout(function () { inN.focus(); }, 30); }
  function close() { wrap.hidden = true; document.documentElement.style.overflow = ''; }
  go.addEventListener('click', open);
  x.addEventListener('click', close);
  wrap.addEventListener('mousedown', function (e) { if (e.target === wrap) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !wrap.hidden) close(); });

  function err(code) {
    errBox.textContent = code ? (T.errors[code] || T.errors.invalid) : '';
    errBox.hidden = !code;
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    err('');
    var name = inN.value.trim();
    if (name.length < 2) { inN.focus(); return err('need_name'); }
    if (lead.needs_mobile && inM.value.replace(/\D/g, '').length < 5) { inM.focus(); return err('need_mobile'); }
    if (!ok.checked) return err('need_accept');
    send.disabled = true;
    send.textContent = T.sending;
    fetch(D.sb + '/rest/v1/rpc/lia_activate', {
      method: 'POST',
      headers: { apikey: D.key, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_token: D.token, p_owner: name, p_mobile: inM.value.trim() || null, p_accept: true,
        p_address: addr.hidden ? null : inA.value.trim(), p_city: addr.hidden ? null : inC.value.trim(), p_postal: addr.hidden ? null : inCp.value.trim() }),
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (d && d.ok) {
        var url = '/' + encodeURIComponent(d.slug || '');
        get.hidden = true; offer.hidden = true; sum.hidden = true; form.hidden = true; top.hidden = true;
        body.querySelector('.lia-k').hidden = true;
        done.hidden = false;
        openBtn.href = url;
        go.textContent = T.open + ' →';
        go.onclick = function () { location.href = url; };
        return;
      }
      if (d && d.code === 'need_mobile') { lead.needs_mobile = true; lMob.textContent = T.mobile + ' *'; }
      if (d && d.code === 'need_address') { addr.hidden = false; edit.hidden = true; }
      err((d && d.code) || 'invalid');
      send.disabled = false; send.textContent = T.send;
    }).catch(function () { err('network'); send.disabled = false; send.textContent = T.send; });
  });
})();
