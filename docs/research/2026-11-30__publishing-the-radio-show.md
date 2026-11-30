# Publishing Fresh From the Blocks beyond SoundCloud

30 November 2026, soundcloud.b, for Dinis Cruz. This checks a Perplexity brief (29 Nov) against primary sources. Anything marked unconfirmed could not be read at the source.

## The deciding fact: Spotify does not take music-led podcasts
Spotify's policy page (https://support.spotify.com/us/creators/article/policy-on-submitting-music-via-spotify-for-creators) says: "Podcasts, including those submitted via Spotify for Creators, should not be used to distribute music tracks, DJ mixes, or similar musical content." It adds: "Spotify reserves the right to remove podcasts or episodes that violate this policy ... regardless of the licensing status of your music."
- Owning the rights does not help. Spotify sends music to music distribution instead.
- Its "Music + Talk" feature was shut down in 2024 (press reports).
- RSS.com reads the rule as covering every host: "If your show is mainly music, release it through a music distributor."
- Five full songs with short links is mainly music. Whichever host we choose, the episodes as they stand would be at high risk of removal from Spotify.

## Apple Podcasts: allowed, with AI disclosure
Apple's content guidelines (https://podcasters.apple.com/support/content-and-subscription-guidelines) have no rule against music-led shows. They do require rights: "only include content that they have the rights to use".

They also require AI disclosure: creators using "synthetic voices, AI-generated hosts" must "prominently disclose this to audiences in the content and metadata for each episode and show". Our episodes already say this aloud in the outro and in each description. The show description must say it too.

Amazon was not researched.

## DistroKid and other music distributors
- **DistroKid:** it does not distribute podcasts. Its agreement says it does "not accept or distribute ... spoken-word records", so the mixes with spoken links are a poor fit.
- **The individual Suno songs:** these look eligible, to go to Spotify as ordinary music. Since April 2026 DistroKid's upload form has an "AI Credits" disclosure. Its help centre blocked our fetches, so its AI rules are confirmed only by secondary sources.
- **Amuse:** it allows AI music, but says "radio-style content ... isn't considered music".
- **TuneCore:** in April 2026 it was reported to be blocking Suno tracks. Avoid it unless that changes.
- **CD Baby:** its policy is unconfirmed.

## Where the feed can live
- **SoundCloud's own RSS feed:**
  - We already pay for it. There is one feed per account, but each track has an "Include in RSS feed" switch, so only the episodes need be in it.
  - Spotify needs a real email address in the feed. With the email hidden, the feed shows feeds@soundcloud.com and may be rejected.
  - The help centre was read only through search snippets. Which plans include the feed, and the menu path, are unconfirmed.
- **Our own feed on this site:**
  - Apple allows self-hosted feeds, if the host supports HEAD and byte-range requests. GitHub Pages answered a range request with 206.
  - Seven episodes come to about 120 MB, well within Pages' 1 GB site limit, its 100 MB per-file limit and its 100 GB a month.
  - The feed needs artwork of 1400 to 3000 pixels square, JPEG or PNG, plus the required tags.
  - This keeps the show on the sovereign site, at no cost.
- **Pointing a feed at SoundCloud audio:** not workable. The API stream URLs need a token that expires after about an hour, and the API terms forbid downloads.
- **Paid hosts:** Transistor ($19 a month, a JSON:API with draft then publish, upload by URL) and Buzzsprout (REST API on every plan; the free plan keeps episodes only 90 days; Audio plan $15 a month billed yearly) both check out. They do not get round Spotify's rule. They are worth it only for analytics or an API.

## Recommendation
1. **Songs on Spotify as music:** distribute the individual Suno songs through DistroKid, with AI credits filled in, or Amuse if DistroKid refuses them. This puts the music on Spotify legitimately.
2. **The radio show as a podcast where it is allowed:** make an RSS feed for Apple Podcasts and other directories. Either:
   - tick "Include in RSS feed" on the seven episodes in SoundCloud (quickest), or
   - publish our own feed at soundcloud.platform.sovereignweb.site/podcast/ (sovereign, free).
   Add the AI disclosure to the show description. Do not submit the full-song episodes to Spotify.
3. **If Spotify must carry a show:** make a talk-led edition, with more presenter talk and 30 to 60 second excerpts of each song, and point listeners to the full songs on Spotify (step 1). Whether Spotify accepts a given talk-to-music ratio is unconfirmed.
