// Studio: our SoundCloud account, straight from this browser tab.
// Login is SoundCloud's OAuth 2.1 authorisation code with PKCE, in a pop-up window that hands the code back to this
// tab (assets/callback.js). SoundCloud's token step also needs the app's client secret, so the account holder types
// the client ID and secret here. They, and the tokens, live only in this script's memory: nothing goes to
// localStorage, sessionStorage or cookies, and nothing is sent anywhere but SoundCloud. Closing the tab forgets it all.
(function () {
  'use strict';
  var AUTH = 'https://secure.soundcloud.com';
  var API = 'https://api.soundcloud.com';
  var REDIRECT = location.origin + '/studio/callback/';
  var S = { clientId: '', clientSecret: '', token: '', refresh: '', expires: 0, verifier: '', state: '', popup: null };
  var $ = function (id) { return document.getElementById(id); };
  $('redirect-uri').textContent = REDIRECT;

  function status(text, isError) { var s = $('status'); s.textContent = text || ''; s.className = isError ? 'error' : ''; }
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
  function b64url(bytes) { var s = ''; bytes.forEach(function (b) { s += String.fromCharCode(b); }); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function random(n) { var a = new Uint8Array(n); crypto.getRandomValues(a); return b64url(a); }
  async function challenge(v) { var h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(v)); return b64url(new Uint8Array(h)); }

  // 1. Log in
  $('login-form').addEventListener('submit', async function (ev) {
    ev.preventDefault();
    S.clientId = $('client-id').value.trim();
    S.clientSecret = $('client-secret').value.trim();
    $('client-secret').value = ''; // not left in the form
    if (!S.clientId || !S.clientSecret) { status('Both the client ID and the client secret are needed.', true); return; }
    S.verifier = random(48); S.state = random(16);
    var url = AUTH + '/authorize?' + new URLSearchParams({
      client_id: S.clientId, redirect_uri: REDIRECT, response_type: 'code',
      code_challenge: await challenge(S.verifier), code_challenge_method: 'S256', state: S.state
    });
    S.popup = window.open(url, 'sc-login', 'width=520,height=720');
    if (!S.popup) { status('The browser blocked the login window. Allow pop-ups for this site and press the button again.', true); return; }
    status('Waiting for SoundCloud in the login window.');
  });

  window.addEventListener('message', async function (ev) {
    if (ev.origin !== location.origin || !ev.data || ev.data.type !== 'sc-oauth') return;
    if (!S.state || ev.data.state !== S.state) { status('The login reply did not match this tab, so it was ignored. Try again.', true); return; }
    S.state = '';
    if (ev.data.error) { status('SoundCloud said: ' + (ev.data.error_description || ev.data.error), true); return; }
    try {
      await tokenRequest({ grant_type: 'authorization_code', code: ev.data.code, redirect_uri: REDIRECT, code_verifier: S.verifier });
      S.verifier = '';
      status('');
      await loadAll();
    } catch (e) { status(String(e.message || e), true); }
  });

  async function tokenRequest(fields) {
    fields.client_id = S.clientId; fields.client_secret = S.clientSecret;
    var r = await fetch(AUTH + '/oauth/token', {
      method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded', Accept: 'application/json; charset=utf-8' },
      body: new URLSearchParams(fields)
    });
    var d = await r.json().catch(function () { return {}; });
    if (!r.ok || !d.access_token) throw new Error('SoundCloud refused the login (' + r.status + (d.error ? ': ' + (d.error_description || d.error) : '') + '). Check the client ID, secret and redirect address.');
    S.token = d.access_token; S.refresh = d.refresh_token || ''; S.expires = Date.now() + ((d.expires_in || 3600) - 60) * 1000;
  }

  async function ensureToken() {
    if (S.token && Date.now() < S.expires) return;
    if (!S.refresh) throw new Error('The login has run out. Log in again.');
    await tokenRequest({ grant_type: 'refresh_token', refresh_token: S.refresh }); // each refresh token is single-use
  }

  async function api(pathOrUrl) {
    await ensureToken();
    var url = /^https:\/\/api\.soundcloud\.com\//.test(pathOrUrl) ? pathOrUrl : API + pathOrUrl;
    var r = await fetch(url, { headers: { Authorization: 'OAuth ' + S.token, Accept: 'application/json; charset=utf-8' } });
    if (!r.ok) throw new Error('SoundCloud returned ' + r.status + ' for ' + url.replace(API, ''));
    return r.json();
  }

  async function all(path) {
    var out = [], next = path + (path.indexOf('?') < 0 ? '?' : '&') + 'limit=50&linked_partitioning=true';
    while (next) { var d = await api(next); out = out.concat(d.collection || (Array.isArray(d) ? d : [])); next = d.next_href || null; }
    return out;
  }

  // 2. Our content
  async function loadAll() {
    $('refresh').disabled = true;
    try {
      var me = await api('/me');
      $('login-form').hidden = true; $('session').hidden = false; $('content').hidden = false; $('upload').hidden = false;
      $('who').textContent = 'Logged in as ' + (me.username || 'the account') + (me.permalink_url ? ' (' + me.permalink_url + ')' : '') + '.';
      $('tracks').textContent = 'Loading tracks.'; $('playlists').textContent = 'Loading playlists.';
      var tracks = await all('/me/tracks');
      renderList($('tracks'), tracks, 'track', 'No tracks yet.');
      var lists = await all('/me/playlists?show_tracks=false');
      renderList($('playlists'), lists, 'playlist', 'No playlists yet.');
    } catch (e) { status(String(e.message || e), true); }
    $('refresh').disabled = false;
  }

  function idOf(x) { if (x.id) return x.id; var m = String(x.urn || '').match(/(\d+)$/); return m ? m[1] : ''; }
  function shareLink(x) { return x.sharing === 'private' && x.secret_token && x.permalink_url ? x.permalink_url.replace(/\/$/, '') + '/' + x.secret_token : x.permalink_url || ''; }
  function playerUrl(x, kind) {
    var u = x.uri || (API + '/' + kind + 's/' + idOf(x));
    if (x.sharing === 'private' && x.secret_token) u += '?secret_token=' + x.secret_token;
    return 'https://w.soundcloud.com/player/?url=' + encodeURIComponent(u);
  }
  function embedCode(x, kind) {
    return '<iframe width="100%" height="' + (kind === 'playlist' ? 450 : 166) + '" scrolling="no" frameborder="no" allow="autoplay" title="' +
      String(x.title || '').replace(/"/g, '&quot;') + '" src="' + playerUrl(x, kind) + '"></iframe>';
  }
  function mmss(ms) { var s = Math.round((ms || 0) / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }

  function copyButton(label, text) {
    var b = el('button', { type: 'button', class: 'small' }, label);
    b.addEventListener('click', function () {
      navigator.clipboard.writeText(text).then(function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = label; }, 1500); },
        function () { window.prompt('Copy this:', text); });
    });
    return b;
  }

  function renderItem(x, kind) {
    var it = el('article', { class: 'item' });
    it.appendChild(el('h4', {}, x.title || '(untitled)'));
    var meta = [x.sharing, kind === 'track' ? mmss(x.duration) : (x.track_count != null ? x.track_count + ' tracks' : ''),
      (x.created_at || '').slice(0, 10), x.playback_count != null ? x.playback_count + ' plays' : ''].filter(Boolean).join(' · ');
    it.appendChild(el('p', { class: 'meta' }, meta));
    var link = shareLink(x);
    if (link) { var p = el('p'); p.appendChild(el('a', { href: link, target: '_blank', rel: 'noopener' }, 'Open on SoundCloud')); it.appendChild(p); it.appendChild(copyButton('Copy share link', link)); }
    it.appendChild(copyButton('Copy embed code', embedCode(x, kind)));
    if (kind === 'track') it.appendChild(copyButton('Copy record entry', recordEntry(x)));
    var play = el('button', { type: 'button', class: 'small' }, 'Play here');
    play.addEventListener('click', function () {
      play.replaceWith(el('iframe', { title: 'Player: ' + (x.title || ''), allow: 'autoplay', src: playerUrl(x, kind) + '&visual=false', height: kind === 'playlist' ? '450' : '166' }));
    });
    it.appendChild(play);
    return it;
  }

  function renderList(box, items, kind, empty) {
    box.textContent = '';
    if (!items.length) { box.appendChild(el('p', {}, empty)); return; }
    items.forEach(function (x) { box.appendChild(renderItem(x, kind)); });
  }

  // An entry for data/published.json, to hand to soundcloud.b; "made_with", "credit" and "licence" come from the maker's note.
  function recordEntry(x) {
    return JSON.stringify({ title: x.title, date: (x.created_at || '').slice(0, 10), kind: 'track', url: x.sharing === 'public' ? x.permalink_url : '',
      sharing: x.sharing, description: x.description || '', made_with: '', credit: '', licence: '' }, null, 1);
  }

  $('refresh').addEventListener('click', function () { status(''); loadAll(); });
  $('logout').addEventListener('click', function () {
    S = { clientId: '', clientSecret: '', token: '', refresh: '', expires: 0, verifier: '', state: '', popup: null };
    ['tracks', 'playlists', 'u-result'].forEach(function (id) { $(id).textContent = ''; });
    $('who').textContent = ''; $('session').hidden = true; $('content').hidden = true; $('upload').hidden = true;
    $('login-form').hidden = false; $('client-id').value = '';
    status('Logged out of this tab. The app keeps its access on SoundCloud until you remove it at soundcloud.com/settings/connections.');
  });

  // 3. Upload: POST /tracks, multipart; only the title is required.
  $('upload-form').addEventListener('submit', async function (ev) {
    ev.preventDefault();
    var file = $('u-file').files[0]; if (!file) return;
    var btn = ev.submitter || this.querySelector('button'); btn.disabled = true;
    var bar = $('u-progress'); bar.hidden = false; bar.value = 0;
    var out = $('u-result'); out.textContent = '';
    try {
      await ensureToken();
      var f = new FormData();
      f.append('track[title]', $('u-title').value.trim());
      if ($('u-description').value.trim()) f.append('track[description]', $('u-description').value.trim());
      if ($('u-tags').value.trim()) f.append('track[tag_list]', $('u-tags').value.trim());
      f.append('track[sharing]', $('u-sharing').value);
      f.append('track[asset_data]', file, file.name);
      var art = $('u-artwork').files[0]; if (art) f.append('track[artwork_data]', art, art.name);
      var track = await new Promise(function (resolve, reject) {
        var x = new XMLHttpRequest();
        x.open('POST', API + '/tracks');
        x.setRequestHeader('Authorization', 'OAuth ' + S.token);
        x.setRequestHeader('Accept', 'application/json; charset=utf-8');
        x.upload.onprogress = function (e) { if (e.lengthComputable) { bar.value = Math.round(e.loaded / e.total * 100); bar.textContent = bar.value + '%'; } };
        x.onload = function () { if (x.status >= 200 && x.status < 300) { try { resolve(JSON.parse(x.responseText)); } catch (e) { resolve({}); } } else reject(new Error('Upload refused by SoundCloud (' + x.status + ').')); };
        x.onerror = function () { reject(new Error('The upload did not reach SoundCloud.')); };
        x.send(f);
      });
      out.appendChild(el('p', {}, 'Uploaded. SoundCloud is now encoding it; it plays once that finishes.'));
      out.appendChild(renderItem(track, 'track'));
      this.reset();
      all('/me/tracks').then(function (t) { renderList($('tracks'), t, 'track', 'No tracks yet.'); }).catch(function () {});
    } catch (e) { out.appendChild(el('p', { class: 'error' }, String(e.message || e))); }
    btn.disabled = false;
  });
})();
