// Render data/published.json. Players load only when asked, since SoundCloud's player may set its own cookies.
(function () {
  var box = document.getElementById('published');
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
  fetch('/data/published.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
    var list = (d.pieces || []).slice().sort(function (a, b) { return (b.date || '').localeCompare(a.date || ''); });
    box.textContent = '';
    if (!list.length) { box.appendChild(el('p', {}, 'Nothing published yet. The first pieces are waiting for the account holder to approve them.')); return; }
    list.forEach(function (p) {
      var it = el('article', { class: 'item' });
      it.appendChild(el('h2', {}, p.title));
      it.appendChild(el('p', { class: 'meta' }, [p.date, p.kind, p.made_with].filter(Boolean).join(' · ')));
      if (p.description) it.appendChild(el('p', {}, p.description));
      if (p.credit) it.appendChild(el('p', { class: 'meta' }, 'Credit: ' + p.credit));
      if (p.licence) it.appendChild(el('p', { class: 'meta' }, 'Licence: ' + p.licence));
      if (p.url) { var a = el('a', { href: p.url }, 'Listen on SoundCloud'); var pp = el('p'); pp.appendChild(a); it.appendChild(pp); }
      if (p.url) {
        var b = el('button', { type: 'button', class: 'small' }, 'Load player');
        b.addEventListener('click', function () {
          var f = el('iframe', { title: 'Player: ' + p.title, loading: 'lazy', allow: 'autoplay', src: 'https://w.soundcloud.com/player/?url=' + encodeURIComponent(p.url) + '&visual=false' });
          b.replaceWith(f);
        });
        it.appendChild(b);
      }
      box.appendChild(it);
    });
  }).catch(function () { box.textContent = 'The list could not be loaded.'; });
})();
