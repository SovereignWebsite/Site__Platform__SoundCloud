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
  } else {
    out.textContent = 'This window was not opened by the studio, so the login cannot be passed back. Open the studio and press "Log in with SoundCloud" there.';
  }
})();
