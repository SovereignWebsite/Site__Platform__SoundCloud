# Uploading to SoundCloud from a session

Capability of soundcloud.b, working since 27 November 2026 (session 3): "Signed (music bed)" went up through it, private at 17:46 UTC, public at 17:47, CC BY at 17:48.

Tool: `docs/tools/soundcloud-session.py`, run with `python3 -I` from the repository root.

| Command | What it does |
|---|---|
| `probe` | Checks the app's client ID and secret with a dummy code: `invalid_grant` means they are accepted. |
| `start` | Prints a login link for the account holder (OAuth 2.1 code with PKCE). |
| `finish <code> <state>` | Exchanges the one-time code shown on /studio/callback/; prints the account it logged in as. |
| `get <path>` | Reads an API path, e.g. `/me/tracks`, with share secrets and tokens redacted. |
| `upload <file> <meta.json>` | Uploads a track. Meta: title, description, tag_list, sharing (private or public), artist, license (e.g. cc-by), artwork. |
| `update <id> <meta.json>` | Changes a track's fields without re-uploading, e.g. `{"sharing": "public"}`. |

## What it needs
- `SOUND_CLOUD_CLIENT_ID` and `SOUND_CLOUD_CLIENT_SECRET` on the session's environment (set by the account holder). Sent only to secure.soundcloud.com in the token request, never printed.
- The session's own key from `tools/setup-signing.sh`: tokens are kept encrypted to it in `~/.sw-secret/sc/state.json.enc`.
- Once per session, a login by the account holder: `start`, they open the link, paste back the code and state, `finish`. After that the refresh token keeps the session logged in.

## Limits
- The login lives with the session's container. A new session, or a container that is rebuilt, needs its own key and a new login.
- Each upload, each change to public and each licence needs the account holder's word in the session.
- Record every published piece in `site/data/published.json`; it shows on /published/.
