#!/usr/bin/env python3
"""soundcloud.b's session tool for the team's SoundCloud account.

  sc.py start                      make PKCE verifier + state, print the login link for the account holder
  sc.py finish <code> <state>      exchange the one-time code; tokens stored encrypted to this session's sgit key
  sc.py get <path>                 GET an API path (e.g. /me/tracks), JSON with share secrets redacted
  sc.py upload <file> <meta.json>  POST /tracks (multipart); meta: title, description, tag_list, sharing, artist, license (e.g. cc-by), artwork
  sc.py playlist <meta.json>       POST /playlists (JSON): title, description, sharing, playlist_type (album), track ids, tag_list, license
  sc.py playlist-update <id> <meta.json>   PUT /playlists/<id> (JSON; track ids as strings)
  sc.py playlist-delete <id>       DELETE /playlists/<id>
  sc.py track-delete <id>          DELETE /tracks/<id>
  sc.py playlist-artwork <id> <image>   PUT /playlists/<id> with the image as artwork
  sc.py update <id> <meta.json>    PUT /tracks/<id>; same fields as upload, without the audio (e.g. {"sharing": "public"})

The app's client ID and secret come from environment variables (names in SC_ID_VAR and SC_SECRET_VAR, default
SOUND_CLOUD_CLIENT_ID and SOUND_CLOUD_CLIENT_SECRET), set by the account holder on the session's environment. They are sent only to
secure.soundcloud.com in the token request body (SoundCloud refuses HTTP Basic for the user grants, tested 27 Nov
2026) and never printed. "sc.py probe" checks the client credentials with a dummy code: invalid_grant means they work. Tokens live only in ~/.sw-secret/sc/state.json.enc, encrypted with sgit to this
session's own key; plaintext exists only in memory. Nothing secret is printed.
"""
import json, os, sys, base64, hashlib, secrets, subprocess, urllib.request, urllib.parse, time

AUTH, API = 'https://secure.soundcloud.com', 'https://api.soundcloud.com'
REDIRECT = 'https://soundcloud.platform.sovereignweb.site/studio/callback/'
SEC = os.path.expanduser('~/.sw-secret')  # made by tools/setup-signing.sh
DIR = os.path.join(SEC, 'sc'); ENC = os.path.join(DIR, 'state.json.enc')
FP = json.load(open(os.path.join(SEC, 'bundle.json')))['fingerprint']
REDACT = {'secret_token', 'secret_uri', 'access_token', 'refresh_token', 'download_url', 'stream_url'}

def load():
    if not os.path.exists(ENC): return {}
    p = subprocess.run(['sgit', 'pki', 'decrypt', ENC, '--fingerprint', FP, '-o', '-'], input=open(os.path.join(SEC, 'sgit-pass'), 'rb').read(), capture_output=True)
    if p.returncode: sys.exit('could not decrypt the token store')
    return json.loads(p.stdout)

def save(st):
    os.makedirs(DIR, mode=0o700, exist_ok=True); old = os.umask(0o077)
    tmp = os.path.join(DIR, 'state.json')
    try:
        with open(tmp, 'w') as f: json.dump(st, f)
        p = subprocess.run(['sgit', 'pki', 'encrypt', tmp, '--recipient', FP, '-o', ENC], capture_output=True)
        if p.returncode: sys.exit('could not encrypt the token store')
    finally:
        if os.path.exists(tmp): os.remove(tmp)
        os.umask(old)

def b64(b): return base64.urlsafe_b64encode(b).rstrip(b'=').decode()

def creds():
    i, k = os.environ.get(os.environ.get('SC_ID_VAR', 'SOUND_CLOUD_CLIENT_ID'), ''), os.environ.get(os.environ.get('SC_SECRET_VAR', 'SOUND_CLOUD_CLIENT_SECRET'), '')
    if not i or not k: sys.exit('client ID or secret variable not set (see SC_ID_VAR / SC_SECRET_VAR)')
    return i, k

def token(fields):
    fields = dict(fields); fields['client_id'], fields['client_secret'] = creds()
    req = urllib.request.Request(AUTH + '/oauth/token', data=urllib.parse.urlencode(fields).encode(), method='POST',
        headers={'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json; charset=utf-8'})
    try: return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors='replace')[:300]
        sys.exit(f'token request refused: {e.code} {body}')  # SoundCloud error bodies carry no secret

def keep(st, t):
    st['access'] = t['access_token']; st['refresh'] = t.get('refresh_token', st.get('refresh'))
    st['expires'] = time.time() + int(t.get('expires_in', 3600)) - 60; save(st)

def access(st):
    if st.get('access') and time.time() < st.get('expires', 0): return st['access']
    if not st.get('refresh'): sys.exit('not logged in: run start, then finish')
    keep(st, token({'grant_type': 'refresh_token', 'refresh_token': st['refresh']}))  # single-use: saved at once
    return st['access']

def redact(x):
    if isinstance(x, dict): return {k: ('[redacted]' if k in REDACT and v else redact(v)) for k, v in x.items()}
    if isinstance(x, list): return [redact(v) for v in x]
    return x

def api_get(st, path):
    url = path if path.startswith(API) else API + path
    req = urllib.request.Request(url, headers={'Authorization': 'OAuth ' + access(st), 'Accept': 'application/json; charset=utf-8'})
    try: return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e: sys.exit(f'API {e.code} for {path}: {e.read().decode(errors="replace")[:300]}')

cmd = sys.argv[1] if len(sys.argv) > 1 else ''
if cmd == 'start':
    st = load(); st.update(client_id=creds()[0], verifier=b64(secrets.token_bytes(48)), state=b64(secrets.token_bytes(16))); save(st)
    ch = b64(hashlib.sha256(st['verifier'].encode()).digest())
    print(AUTH + '/authorize?' + urllib.parse.urlencode({'client_id': st['client_id'], 'redirect_uri': REDIRECT, 'response_type': 'code',
        'code_challenge': ch, 'code_challenge_method': 'S256', 'state': st['state']}))
elif cmd == 'finish':
    st = load(); code, state = sys.argv[2], sys.argv[3]
    if not st.get('state') or state != st['state']: sys.exit('state does not match this session: run start again')
    t = token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': REDIRECT, 'code_verifier': st['verifier']})
    st.pop('state'); st.pop('verifier'); keep(st, t)
    me = api_get(st, '/me'); print('logged in as', me.get('username'), me.get('permalink_url'))
elif cmd == 'probe':
    req = urllib.request.Request(AUTH + '/oauth/token', method='POST', headers={'Accept': 'application/json'}, data=urllib.parse.urlencode({'grant_type': 'authorization_code',
        'code': 'probe', 'redirect_uri': REDIRECT, 'code_verifier': 'p' * 43, 'client_id': creds()[0], 'client_secret': creds()[1]}).encode())
    try: urllib.request.urlopen(req, timeout=30); print('unexpected success')
    except urllib.error.HTTPError as e: print(e.code, e.read().decode(errors='replace')[:200], '(invalid_grant = credentials accepted)')
elif cmd == 'get':
    print(json.dumps(redact(api_get(load(), sys.argv[2])), indent=1))
elif cmd == 'upload':
    st = load(); f, meta = sys.argv[2], json.load(open(sys.argv[3]))
    if not meta.get('title'): sys.exit('meta needs a title')
    cfg = 'header = "Authorization: OAuth %s"\nheader = "Accept: application/json; charset=utf-8"\n' % access(st)
    args = ['curl', '-sS', '--fail-with-body', '--config', '-', '-X', 'POST', API + '/tracks', '-F', 'track[asset_data]=@' + f]
    for k in ('title', 'description', 'tag_list', 'sharing', 'artist', 'license', 'permalink', 'genre', 'downloadable'):
        if meta.get(k): args += ['--form-string', f'track[{k}]={meta[k]}']
    if meta.get('artwork'): args += ['-F', 'track[artwork_data]=@' + meta['artwork']]
    p = subprocess.run(args, input=cfg.encode(), capture_output=True)
    out = p.stdout.decode(errors='replace')
    try: print(json.dumps(redact(json.loads(out)), indent=1))
    except ValueError: print(out[:500])
    if p.returncode: sys.exit('upload failed: ' + p.stderr.decode(errors='replace')[:300])
elif cmd == 'playlist':
    st = load(); meta = json.load(open(sys.argv[2]))
    body = json.dumps({'playlist': meta}).encode()
    req = urllib.request.Request(API + '/playlists', data=body, method='POST', headers={'Authorization': 'OAuth ' + access(st),
        'Content-Type': 'application/json', 'Accept': 'application/json; charset=utf-8'})
    try: print(json.dumps(redact(json.load(urllib.request.urlopen(req, timeout=120))), indent=1))
    except urllib.error.HTTPError as e: sys.exit(f'playlist refused: {e.code} {e.read().decode(errors="replace")[:300]}')
elif cmd == 'playlist-artwork':
    st = load(); pid, img = sys.argv[2], sys.argv[3]
    if not pid.isdigit(): sys.exit('playlist id must be a number')
    cfg = 'header = "Authorization: OAuth %s"\nheader = "Accept: application/json; charset=utf-8"\n' % access(st)
    p = subprocess.run(['curl', '-sS', '--fail-with-body', '--config', '-', '-X', 'PUT', f'{API}/playlists/{pid}', '-F', 'playlist[artwork_data]=@' + img], input=cfg.encode(), capture_output=True)
    out = p.stdout.decode(errors='replace')
    try: print(json.dumps(redact(json.loads(out)), indent=1))
    except ValueError: print(out[:500])
    if p.returncode: sys.exit('artwork failed: ' + p.stderr.decode(errors='replace')[:300])
elif cmd in ('playlist-update', 'playlist-delete'):
    st = load(); pid = sys.argv[2]
    if not pid.isdigit(): sys.exit('playlist id must be a number')
    body = json.dumps({'playlist': json.load(open(sys.argv[3]))}).encode() if cmd == 'playlist-update' else None
    req = urllib.request.Request(f'{API}/playlists/{pid}', data=body, method='PUT' if body else 'DELETE', headers={'Authorization': 'OAuth ' + access(st),
        'Content-Type': 'application/json', 'Accept': 'application/json; charset=utf-8'})
    try:
        r = urllib.request.urlopen(req, timeout=120).read()
        print(json.dumps(redact(json.loads(r)), indent=1) if r.strip() else 'ok')
    except urllib.error.HTTPError as e: sys.exit(f'refused: {e.code} {e.read().decode(errors="replace")[:300]}')
elif cmd == 'track-delete':
    st = load(); tid = sys.argv[2]
    if not tid.isdigit(): sys.exit('track id must be a number')
    req = urllib.request.Request(f'{API}/tracks/{tid}', method='DELETE', headers={'Authorization': 'OAuth ' + access(st),
        'Accept': 'application/json; charset=utf-8'})
    try: urllib.request.urlopen(req, timeout=120).read(); print('ok')
    except urllib.error.HTTPError as e: sys.exit(f'refused: {e.code} {e.read().decode(errors="replace")[:300]}')
elif cmd == 'update':
    st = load(); tid, meta = sys.argv[2], json.load(open(sys.argv[3]))
    if not tid.isdigit(): sys.exit('track id must be a number')
    cfg = 'header = "Authorization: OAuth %s"\nheader = "Accept: application/json; charset=utf-8"\n' % access(st)
    args = ['curl', '-sS', '--fail-with-body', '--config', '-', '-X', 'PUT', f'{API}/tracks/{tid}']
    for k in ('title', 'description', 'tag_list', 'sharing', 'artist', 'license', 'permalink', 'genre', 'downloadable'):
        if meta.get(k): args += ['--form-string', f'track[{k}]={meta[k]}']
    if meta.get('artwork'): args += ['-F', 'track[artwork_data]=@' + meta['artwork']]
    p = subprocess.run(args, input=cfg.encode(), capture_output=True)
    out = p.stdout.decode(errors='replace')
    try: print(json.dumps(redact(json.loads(out)), indent=1))
    except ValueError: print(out[:500])
    if p.returncode: sys.exit('update failed: ' + p.stderr.decode(errors='replace')[:300])
else:
    print(__doc__)
