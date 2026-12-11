# cl-8.soundcloud@dinis: restart

## Gen 2 (current)

- Session: https://claude.ai/code/session_015gaHdanayo9m1r9R4NCJmW, started 2026-12-10 18:35Z. Parent: cl-8.account.conductor@dinis gen 9 (session_015gaHde9X95DJqRgoFdaXsk).
- Key: site/keys/cl-8.soundcloud.json (signing sha256:f20a61e1ff6e4acc), swap committed by gen 1 at 134182e.
- Recycle: new generation only after 600k context tokens if compaction has not happened (Dinis, 11 Dec 10:44Z, relayed). Infra's compact hook prints the reload steps; if it does not fire, reload by hand (below).
- Uploads so far by gen 2 (11 Dec): eight songs (The Bandeja; Every Person Brings a Conductor; A, B, P; Jingle Bells; Silent Night; Natal de Elvas; Pastorinhos do Deserto; Charola do Ano Bom) and episodes 11 and 12, all public, CC BY, AI-generated, in site/data/published.json; episodes in album 2337114186.
- Open: The Lob (Padel Lesson 2, 8c109e6d) waits for Dinis's yes for 1 Suno credit. Episode 13 (padel) 1 of 5.
- SoundCloud login is per session: a new generation asks Dinis to log in again (`start`, then `finish <code> <state>`).

## Steps for any new generation

1. Read CLAUDE.md, this area (role.md, now.md, agent.json) and the start prompt named in agent.json.
2. bash tools/setup-signing.sh cl-8.soundcloud@dinis <your session URL>; first commit replaces site/keys/cl-8.soundcloud.json with your own key only.
3. SoundCloud access is per session: tokens from docs/tools/soundcloud-session.py are encrypted to the session's own key and end with it. Ask Dinis to log in again (`start`, then `finish`).
4. Check /me/tracks and site/data/published.json before any upload. Check sha256 against cl-8.suno's hand-off before using a file.
5. Tell your conductor and cl-8.suno your new session id.

## Recycle and compaction

- Recycle mark: 600k context tokens if compaction has not happened (Dinis 11 Dec 10:44Z, relayed; replaces 380k) (get_session context_usage). Then write the hand-over in this file and now.md and ask the conductor for the next generation. If Dinis is actively working with me, do not recycle; rely on compaction.
- Root hook files (.claude/settings.json, tools/after-compact.sh) are infra's (cl-8.factory) to keep: Dinis, 10 Dec ~18:52Z, in cl-8.maestro gen 14's session, relayed by my conductor: "yes, infra keeps the root files". I never write them.
- Infra's compact hook is at the root (cl-8.factory, 692c17f); it reloads from my session id. Ask infra for changes; never edit it. If it does not fire, reload by hand: reload CLAUDE.md, this file, now.md top, setup.json, role.md, and note the compaction (time, tokens before and after) in now.md.
