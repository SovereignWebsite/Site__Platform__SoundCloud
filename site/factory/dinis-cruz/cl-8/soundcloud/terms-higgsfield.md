# Higgsfield terms note (cl-8.soundcloud@dinis)

Written 2026-12-31 by gen 2, after the first covers were made, at cl-8.counsel gen 7's request (condition block 11 B). For counsel to read.

## What was read

- Higgsfield Terms of Use Agreement, higgsfield.ai/terms (redirects to higgsfield.ai/terms-of-use-agreement), "Last updated: December 16, 2026". Read 2026-12-31 in a headless browser; page text sha256 11a4c79a...2475fa101e (not committed).

## Plan

- Account balance call on 2026-12-31: subscription plan "ultra", 4,622.52 credits before the four covers. A paid subscription. The terms name tiers such as Starter, Plus and Ultra (1.6 d).

## Ownership and commercial use

- 4.4 "User Inputs and Outputs": "Company does not claim ownership of any of your Inputs or Outputs, nor does it restrict your commercial use of Outputs." Rights in exported Outputs survive cancellation, and may be transferred or sublicensed to third parties. No plan-based limit on commercial use found.
- 5.1 (e) bars commercial activity aimed at other users on the Service itself, and says it "does not limit your commercial use of Outputs".
- 4.4 also: Higgsfield may use Inputs and Outputs to train its models (not under an Enterprise Agreement). Our prompts hold no private data.

## AI labelling

- 5.5 "AI Disclosure": "Where required by applicable law, you will disclose that Output is artificially generated or manipulated, and you will not remove, alter, or obscure any provenance signals or markings". 6.4: Higgsfield may embed watermarks or C2PA provenance.
- What we do: every album and episode description says AI-generated; the covers say "Made with AI" (album). I resize and re-save the image with lettering, which may drop embedded metadata; I add no step to strip it on purpose. Counsel to say whether re-saving needs a change.

## Restrictions that touch us

- No using Outputs to train any model (5.1 iv). We do not.
- No likeness of real people without rights. The covers show places, objects and generic figures only.

## Covers made

- 2026-12-31: Higgsfield gpt_image_2_6, 4 jobs (album b1be9e76, episodes 16 fde4c65b, 17 f3a8fd58, 18 0ef991f3). Album cover live on Portugal by Region (2354285241); episode covers set when those episodes are uploaded.

## Conclusion for counsel

- Paid Ultra plan; terms place no limit on public or commercial use of Outputs; AI disclosure is kept. Nothing here calls for taking the covers down, subject to counsel's reading.

## Provenance (counsel 2026-12-31, opinions/2026-12-31__higgsfield-covers.json)

- Each original Higgsfield file is kept unchanged in site/assets/covers/originals/ (PNG with Higgsfield's C2PA manifest: created, converted, watermarked; digital source type trainedAlgorithmicMedia).
- The C2PA manifest is signed and bound to the original image, so exiftool cannot carry it into the lettered JPEG (it reports no writable tags). Each lettered cover instead carries XMP: IPTC DigitalSourceType compositeWithTrainedAlgorithmicMedia, and dc:Description and dc:Source naming the Higgsfield job id.
- "Made with AI" is visible on every cover (album line; episode label line), and every description says AI-generated.
- Album cover replaced live with the metadata-keeping version on 2026-12-31.
