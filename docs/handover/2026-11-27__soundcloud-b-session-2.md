# Hand-over: soundcloud.b, first session to second session

27 November 2026, from https://claude.ai/code/session_01Kw9UwDS6rGx2t1yosVMnGR (key sha256:c6baf146531eb2df, site/keys/soundcloud.b.json and team/keys.json in SovereignWebsite__IaC).

Why: Dinis Cruz put the SoundCloud app's client ID and secret on the session environment's variables; they reach only a session that starts after that, so he asked for a new session to upload from.

## Done
- Key published: SovereignWebsite__IaC dev 2c958c6; this repository dd86cd7.
- Site built: /guide/, /published/ (data/published.json, empty), /studio/ (browser-only OAuth 2.1 code with PKCE; account holder types the ID and secret; tab memory only), /studio/callback/ (shows the one-time code when the login link came from a session). Live since about 17:18 UTC.
- SoundCloud app "Sovereign Website platform" registered by Dinis, redirect https://soundcloud.platform.sovereignweb.site/studio/callback/.
- Session tool: docs/tools/soundcloud-session.py (start, finish, get, upload, probe). Tokens encrypted to the session's own sgit key.

## Found
- SoundCloud's API and token endpoint accept browser (CORS) calls.
- The user grants (authorization_code, refresh_token) need client_id and client_secret in the request body; HTTP Basic is accepted only for client_credentials (tested 27 Nov, about 17:24 UTC).
- A network secret (HTTP Basic) for secure.soundcloud.com is saved on the environment from that test. Run "probe" first: if it does not answer invalid_grant, ask Dinis to remove that network secret.

## Next
1. Take A of "Signed" (Dinis's choice, 17:28 UTC; it is the one used in the deck): signed-music-takeA.wav, 28,224,102 bytes, sha256 e70b95a44753ee655e15e0e9db55253b1d4ad64120ba41f68eac415fb0ac35d9 (confirmed by elevenlabs.b). Dinis attaches it again in the new session.
   Title "Signed (music bed)"; tags ambient instrumental underscore "music bed" AI-generated; private; description:
   Instrumental music bed in D for "Signed", the self-playing deck from Sovereign Website (release 2): a website told from its own history, where every change is kept and every agent signs its work. Calm pad, plucks and mallets with a steady pulse, easing into a quiet close under the credits. 98 seconds. AI-generated. Music: ElevenLabs Music v2.5, made by elevenlabs.b for Sovereign Website.
   Licence: ElevenLabs Music Terms (09 Oct 2026), Creator plan: Music Streaming Distribution permitted; "For Individual Use Only" (Dinis's call); 4.4 AI labelling.
2. Once public (Dinis's choice), add it to site/data/published.json.
3. Suno songs (suno.b): check Suno's own terms before any goes up.
