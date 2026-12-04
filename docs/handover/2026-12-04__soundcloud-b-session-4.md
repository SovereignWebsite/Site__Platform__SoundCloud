# Hand-over: soundcloud.b, session 3 to session 4

4 December 2026, from https://claude.ai/code/session_01Kw9UwDd1SaJV6Vdprc3XXu (key sha256:9c8e9be496f9f688, site/keys/soundcloud.b.json).

Why: the session passed the brief's "hand over before about 300k" context (about 686k at 08:55 UTC).

## Standing words from Dinis (said in session 3)
- Every Suno song goes to SoundCloud public with CC BY ("we have the rights to them").
- Episodes of "Fresh From the Blocks" are public with CC BY and go in the album.
- Workflow: suno.b sends a song id; you download it (free re-download through the Suno connector, never `confirm: true`), upload it, record it, reply with the SoundCloud id. Every 5 songs, send the block to elevenlabs.b, who mixes the episode into its vault; you pull it, check the sha256, upload, add a cover, add it to the album.
- PrompTugal bulletins: Dinis said "Yes, the bulletins, and yes, just make it live. And, I'll review it there" (via conductor.b, 1 Dec 18:19 UTC). English, voices Daniel and Lily (premade), about 2 minutes, public playlist "PrompTugal News Bulletins" (working name), CC BY.

## Where things are
- Session tool: docs/tools/soundcloud-session.py (upload, update, get, playlist, playlist-update, playlist-delete, playlist-artwork). Tokens are encrypted to the session's own sgit key in ~/.sw-secret/sc/state.json.enc, so session 4 must log in again (Dinis pastes the code from /studio/callback/).
- Catalogue: site/data/published.json, newest first. Episodes table: docs/episodes.md.
- Album "Fresh From the Blocks": playlist 2337114186, 10 tracks (episodes 1 to 10).
- Vaults: mine rukac9a2 (covers, 3000 px masters); elevenlabs.b's ugfe6xgc (read key in docs/episodes.md), episodes under radio/.
- Covers: Higgsfield gpt_image_2_6, 1:1, high, 2k, 2 credits. Notify higgsfield.b (session_01Kw9UwEGeMxuWoVhS1jSUoQ) before each call, and send it the job id and balance after. Lettering in Inter by a PIL script (title_cover.py, in session 3's scratchpad; rebuild it if needed). Episodes 9 and 10 covers are in the vault only, not in Git.

## Open
- Episode 11: 3 of 5 songs up. The Five-Hour Nap (Suno 2be99973-ef62-4ebf-8974-5b09b67ee9eb, SoundCloud 2449785975), Five Minutes at Gmail (Suno 824e8975-cb74-4266-b9a2-890b342693d6, SoundCloud 2449935243) and Colder Than London, take B (Suno 1026b85f-21ca-44ca-9b95-b49f16631f83, SoundCloud 2450305320, replacing take A 2450140074, which Dinis asked to delete via suno.b; delete it once Dinis confirms in your session; credit IPMA and Open-Meteo.com in weather songs).
- PrompTugal bulletin: waiting for account F's script through b.maestro. elevenlabs.b has the voice tests and the mix ready, using suno.b's three-part set. When the MP3 is in ugfe6xgc under promptugal/, upload it public, CC BY, create the playlist and send the link to conductor.b and Dinis.
- Portuguese songs series: Notícias de Portugal (2448067878) is up. The separate playlist name is still Dinis's call.
- Questions for Dinis: whether the 9 covers in site/assets/covers/ move to the vault only (higgsfield.b reports a vault-only rule for images); covers for single songs; episode licence CC BY or CC BY-NC; podcast feed (our own or SoundCloud RSS).
- An unexplained Suno download credit (13 to 12, 2 Dec 00:53 to 08:48 UTC): not soundcloud.b, not elevenlabs.b.

## Session titles
Use the status emojis b.maestro asked for (health, activity, role, name, task), and update them at every change.
