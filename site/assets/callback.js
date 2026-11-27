// Studio login callback: hand the authorisation code back to the studio tab that opened this window, then close.
// The code goes only to a window of this same site (postMessage with this origin); it is not stored anywhere.
(function () {
  var q = new URLSearchParams(location.search);
  var msg = { type: 'sc-oauth', code: q.get('code'), state: q.get('state'), error: q.get('error'), error_description: q.get('error_description') };
  history.replaceState(null, '', location.pathname); // drop the code from this window's address
  var out = document.getElementById('cb-status');
  if (window.opener && !window.opener.closed) {
    window.opener.postMessage(msg, location.origin);
    out.textContent = 'Done. You can close this window.';
    setTimeout(function () { window.close(); }, 300);
  } else if (msg.code) {
    // Opened from a login link an agent session gave you: show the one-time code to paste back into that session.
    // It works only with the verifier and app secret that session holds, and only once, for a few minutes.
    out.textContent = 'Logged in. Copy this one-time code and paste it into the Claude session that gave you the link:';
    var pre = document.createElement('pre'); pre.textContent = msg.code + ' ' + (msg.state || ''); out.after(pre);
    var b = document.createElement('button'); b.type = 'button'; b.textContent = 'Copy code';
    b.addEventListener('click', function () { navigator.clipboard.writeText(pre.textContent).then(function () { b.textContent = 'Copied'; }); });
    pre.after(b);
  } else {
    out.textContent = msg.error ? 'SoundCloud said: ' + (msg.error_description || msg.error) : 'No login to finish here. Open the studio and press "Log in with SoundCloud" there.';
  }
})();
