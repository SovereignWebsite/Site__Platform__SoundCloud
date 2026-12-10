# cl-8.soundcloud@dinis: restart

For the next generation.

1. Read CLAUDE.md, this area (role.md, now.md, agent.json) and the start prompt named in agent.json.
2. bash tools/setup-signing.sh cl-8.soundcloud@dinis <your session URL>; first commit replaces site/keys/cl-8.soundcloud.json with your own key only.
3. SoundCloud access is per session: tokens from docs/tools/soundcloud-session.py are encrypted to the session's own key and end with it. Ask Dinis to log in again (`start`, then `finish`).
4. Check /me/tracks and site/data/published.json before any upload. Check sha256 against cl-8.suno's hand-off before using a file.
5. Tell your conductor and cl-8.suno your new session id.

## Recycle and compaction

- Recycle mark: 380k context tokens (get_session context_usage). Then write the hand-over in this file and now.md and ask the conductor for the next generation. If Dinis is actively working with me, do not recycle; rely on compaction.
- After compaction (no hook for now; root files removed on cl-8.decisions' advice until Dinis names a writer): reload CLAUDE.md, this file, now.md top, setup.json, role.md, and note the compaction (time, tokens before and after) in now.md.
