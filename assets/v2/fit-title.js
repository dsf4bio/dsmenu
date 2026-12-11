/* Nome del locale sempre dentro lo schermo, in tutti i modelli (vecchi e v2).
   Se la parola più lunga del titolo è più larga dello spazio, o il titolo occupa
   più di metà dello schermo, il carattere si riduce quanto basta (mai sotto 26 px).
   Usato anche dall'anteprima di dsfabio.com/attiva: window.dsmFitTitle(document). */
(function () {
  'use strict';
  function fit(doc) {
    doc = doc || document;
    var win = doc.defaultView || window;
    var h = doc.querySelector('h1.mast-name') || doc.querySelector('header h1') || doc.querySelector('h1');
    if (!h) return;
    // niente transizioni sul titolo: altrimenti la misura legge la grandezza vecchia
    [h].concat([].slice.call(h.querySelectorAll('*'))).forEach(function (e) { e.style.transition = 'none'; });
    h.style.fontSize = '';
    var vw = doc.documentElement.clientWidth;
    if (!vw || !h.getClientRects().length) return;
    for (var k = 0; k < 4; k++) {
      var r = h.getBoundingClientRect();
      var avail = Math.min(h.clientWidth || vw, vw - 2 * Math.max(8, r.left));
      var max = 0, tw = doc.createTreeWalker(h, 4 /* testo */), n;
      while ((n = tw.nextNode())) {
        var re = /\S+/g, m;
        while ((m = re.exec(n.data))) {
          var rg = doc.createRange(); rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
          // una parola spezzata su due righe conta per intero
          var rs = rg.getClientRects(), w = 0;
          for (var i = 0; i < rs.length; i++) w += rs[i].width;
          if (w > max) max = w;
        }
      }
      var fs = parseFloat(win.getComputedStyle(h).fontSize);
      var tall = r.height > win.innerHeight * 0.5;
      if ((max <= avail + 1 && !tall) || fs <= 26) break;
      var f = max > avail + 1 ? (avail / max) * 0.97 : 0.88;
      h.style.fontSize = Math.max(26, fs * f) + 'px';
    }
  }
  window.dsmFitTitle = fit;
  var again = function () { fit(document); };
  fit(document);
  // il carattere vero del titolo arriva dopo (ed è più largo): si rimisura quando è caricato davvero
  var h = document.querySelector('h1.mast-name') || document.querySelector('header h1') || document.querySelector('h1');
  if (h && document.fonts && document.fonts.load) {
    var cs = window.getComputedStyle(h);
    document.fonts.load(cs.fontStyle + ' ' + cs.fontWeight + ' 64px ' + cs.fontFamily, h.textContent).then(again, again);
    if (document.fonts.addEventListener) document.fonts.addEventListener('loadingdone', again);
  }
  window.addEventListener('load', again);
  var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(again, 150); });
})();
