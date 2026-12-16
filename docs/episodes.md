# Fresh From the Blocks: the episode series

At Dinis Cruz's word (28 November 2026, about 18:25 UTC): once suno.b has five new songs, they become one episode with a synthetic presenter, like episode 1.

## Who does what
1. suno.b downloads each song through Suno and sends soundcloud.b and elevenlabs.b its Suno id, slug, title, style, take, sha256 and size.
2. soundcloud.b counts new songs. Once there are five that are in no earlier episode, it sends elevenlabs.b the list as "episode N".
3. elevenlabs.b makes the episode (recipe below) and sends its sha256, size, length and description.
4. Songs: suno.b uploads them from its own session with docs/tools/soundcloud-session.py, at Dinis's word there (28 Nov), after checking `get /me/tracks` so nothing goes up twice, and sends soundcloud.b each title, SoundCloud id, Suno id and take. Episodes: soundcloud.b uploads them, checked against elevenlabs.b's sums. soundcloud.b records both in site/data/published.json.

## Getting the files without carrying them by hand
The Suno connector's audio-download (format mp3, confirm true) returns a signed URL to fetch. Downloading a song a second time costs nothing on the account. Call it without confirm first: if it answers requires_credit, the song has not been downloaded yet, so stop and tell suno.b rather than spend a credit.

## Episode recipe (from elevenlabs.b, episode 1)
- Voice "Clara V" (voice_id 0ggs85h7hrWz8ExXnsBc, an ElevenLabs Voice Library "professional" voice), model eleven_v4, one take per link. Dinis accepted it on 28 Nov ("It's labeled as a synthetic voice, so it's okay").
- Six links: a welcome with the first song's intro; four links that each back-announce the last song and introduce the next from its lyric and about text; an outro with the credits and "everything you heard was made by AI".
- Theme: an ElevenLabs Music v2.5 instrumental of 40 seconds (episode 1 generation yi30gyzcvvdVpzTacza0), reused each episode.
- Mix (ffmpeg, two-pass loudnorm): songs at -16 LUFS, voice at -15, theme at -18. The theme plays alone for 5 seconds, then the voice comes in over it, ducked 15 dB. Each song plays to its natural end, with a 0.25 s fade in and a 0.6 s fade out. The next link starts 0.5 s after a song ends, over a soft theme bed at -17 dB, and the next song starts 0.2 s before the link's last word ends. The outro runs over the theme as it fades out. Final mix at -16 LUFS, true peak -1.5 dBFS, MP3 at 192 kbps and 48 kHz.
- Cost: about 2,200 ElevenLabs credits an episode with the theme reused.

## Episodes
| # | Songs | SoundCloud id | State |
|---|---|---|---|
| 1 | Sixteen Hundred, Samba; Out by the Fourth; One Song, One Download; The Shout Is No Guarantee; Midnight, Nothing Trashed | 2446187133 | public, CC BY, 29 Nov 02:10 UTC |
| 2 to 7 | see site/data/published.json | 2446634781 to 2446634856 | public, CC BY, 29 Nov 03:24 UTC, made by elevenlabs.b, fetched from its vault ugfe6xgc (public read key) |

Hand-over since 29 Nov: elevenlabs.b puts each finished episode in its own sgit vault (ugfe6xgc, read key public at Dinis's word) and sends soundcloud.b the path, sha256 and size; soundcloud.b clones read-only, checks the sha256 and uploads. No files are carried by hand.

## Covers (30 Nov 2026)
One cover for the album and one for each episode, in the site's style: cream to sage paper, deep green #2f6b4f and near-black ink, one accent colour per episode, and motifs drawn from that episode's five song styles. The artwork is by GPT Image 2.6 through Higgsfield (8 images, 16 credits), with no text in it; the lettering is added afterwards in Inter by a script, so it is exact and the same on every cover. The 1600 px copies are on SoundCloud and in site/assets/covers/fresh-from-the-blocks/. The 3000 px masters, for podcast directories, are in the platform vault (rukac9a2) under covers/.
| 8 | Thirty-Four in the Sack; Keep the Liked Ones; Tell Us Which Ones; Two More to Go; Episode Eight (the Christmas special) | 2447249283 | public, CC BY, 30 Nov 08:58 UTC, from vault ugfe6xgc, sha256 matched, in the album, cover added |
| 9 | One for Nine; Two for Nine; Three for Nine; Ninety-Six in the Cupboard; Eighteen Under (Christmas, part two) | 2448475722 | public, CC BY, 2 Dec 01:00 UTC, from vault ugfe6xgc, sha256 matched, in the album, cover added (Higgsfield job 5fc00401, 2 credits; masters in vault rukac9a2 only, not in Git, while the covers-in-Git question is with Dinis) |
| 10 | One for Ten; Two for Ten; Three for Ten; Four for Ten; Episode Ten (Christmas, part three) | 2449424388 | public, CC BY, 3 Dec 16:56 UTC, from vault ugfe6xgc, sha256 matched, in the album, cover added (Higgsfield job 87431999, 2 credits; masters in vault rukac9a2 only, not in Git) |
| 11 | The Five-Hour Nap; Five Minutes at Gmail; Colder Than London; Every Person Brings a Conductor; A, B, P (The Policy Says) | 2454710592 | public, CC BY, 11 Dec ~02:00 UTC, mixed by cl-8.elevenlabs, fetched from Site__Platform__ElevenLabs 4016ba3, sha256 matched, in the album, cover added 16 Dec by soundcloud.b (Higgsfield job faa52b1b, 2 credits; masters in vault rukac9a2 only) |
| 12 | Jingle Bells (Portuguese Guitar and Bossa); Silent Night (Fado Guitar); Natal de Elvas (Guitarra Portuguesa); Pastorinhos do Deserto (Guitarra Portuguesa); Charola do Ano Bom | 2454710601 | public, CC BY, 11 Dec ~02:00 UTC, the carols special, mixed by cl-8.elevenlabs, fetched from Site__Platform__ElevenLabs 4016ba3, sha256 matched, in the album, cover added 16 Dec by soundcloud.b (Higgsfield job 22ec53ce, 2 credits; masters in vault rukac9a2 only) |
| 13 | The Bandeja (Padel Lesson 1); The Lob (Padel Lesson 2); Off the Back Wall (Padel Lesson 3); The Serve (Padel Lesson 4); The Volley (Padel Lesson 5) | 2458071168 | public, CC BY, 16 Dec ~15:50 UTC, mixed by cl-8.elevenlabs, fetched from Site__Platform__ElevenLabs 657322a, sha256 matched, in the album, cover added 16 Dec by soundcloud.b (Higgsfield gpt_image_2_6, 2 credits; masters in vault rukac9a2 only) |
| 14 | O Menino da Cartolinha; Pedra sobre Pedra; O Rio do Esquecimento; O Cerco de Monsanto; Os Baleeiros do Pico | 2458071186 | public, CC BY, 16 Dec ~15:50 UTC, mixed by cl-8.elevenlabs, fetched from Site__Platform__ElevenLabs 657322a, sha256 matched, in the album, cover added 16 Dec by soundcloud.b (Higgsfield gpt_image_2_6, 2 credits; masters in vault rukac9a2 only) |
| 15 | A Fonte das Lágrimas; Machim e Ana; O Bom Sucesso; Alfama de Pedra; Os Marcos do Douro | 2458071201 | public, CC BY, 16 Dec ~15:50 UTC, mixed by cl-8.elevenlabs, fetched from Site__Platform__ElevenLabs 657322a, sha256 matched, in the album, cover added 16 Dec by soundcloud.b (Higgsfield gpt_image_2_6, 2 credits; masters in vault rukac9a2 only) |

## Song covers

On 16 December, at Dinis's word, soundcloud.b gave every song on SoundCloud a cover: 87 songs, in the same flat poster style as the episodes, lettered with the song's title, its episode (or "Sovereign Website · Song") and its style. Higgsfield gpt_image_2_6, 2 credits each (90 jobs with episodes 13 to 15, 180 credits). Masters (3000 px and 1600 px) are in vault rukac9a2 under covers/songs/, named by SoundCloud id; not in Git. The music bed "Signed" has no cover.
