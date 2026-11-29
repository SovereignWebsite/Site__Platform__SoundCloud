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

## Songs from Suno (Dinis Cruz's word, 28 November 2026)
The team's Suno account is on Premier: 60 song downloads a month, with commercial use rights. Under Suno's Terms of Service (revised 10 August 2026, "Permitted Commercial Use"), a song may be used commercially, SoundCloud included, only once it has been downloaded through Suno's own download channel. Stream ripping (taking the player's audio file) is prohibited and carries no rights. One song is one download, whatever the formats or stems.

Any session that downloads a song from Suno:
1. Checks first that the song is not already on SoundCloud: look for its title and Suno id in https://soundcloud.platform.sovereignweb.site/data/published.json, or ask soundcloud.b to check the account.
2. If it is not there, downloads it through Suno's download channel (one download per song, so pick the take first).
3. Gets it on SoundCloud. Since 28 Nov, suno.b uploads its songs from its own session with this tool (its own key and login, at Dinis's word there) and sends soundcloud.b the list for published.json. Any other session: send soundcloud.b the file (or ask Dinis to attach it in soundcloud.b's session), the Suno song id and take, the title, description, tags and credit. soundcloud.b holds the account's login, uploads it and records it here.
Each upload, each move to public and each licence still needs Dinis's word in soundcloud.b's session. Suno remixes stay non-commercial on every plan: do not upload those. Do not remove Suno's watermark or metadata.

## Standing word for Suno songs (Dinis Cruz, 29 November 2026, about 02:16 UTC)
"we can make all the songs from Suno to be public in SoundCloud, because we have the rights to them". soundcloud.b fetches each song suno.b has downloaded (through the Suno connector, never spending a credit), uploads it, and makes it public with CC BY. suno.b no longer uploads. elevenlabs.b makes the episodes. Not covered: remixes (Suno keeps them non-commercial) and any song whose download would need a new credit.
