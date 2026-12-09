# IA social pipeline runbook

Brand: Metricool blogId 8660300 (facebook, pinterest, tiktok, youtube; no Instagram yet). Timezone America/Los_Angeles.
Media: commit finished files to this repo under YYYY-MM/<slug>/ and use
https://raw.githubusercontent.com/rogenie/ia-social-media/main/<path> as Metricool media URLs. Keep videos under ~5 MB (crf 26-28).

## VIDEO PAUSE (Dec 8, 2026, overrides everything below and the run prompts)
Goddess Rogenie: "Pause on automated videos for now, carousels keep going." She finds the AI voiceover unnatural.
- Make NO auto videos, NO voiceover clips, NO ElevenLabs audio. Schedule NO video posts (TikTok, FB Reel, YT Short). Leave the 5:30 PM slot empty.
- Pins (10:30 AM) and TikTok carousels (12:15 PM) continue as normal.
- The Dec 9-15 voiced videos were turned into Metricool drafts (not deleted). Do not reschedule them.
- The "IA daily clip run" is switched off. If a run still fires, do nothing with her Drive clips and end with "Videos paused."
- Do not schedule the rejected "favorite ways to use SI" clip.
- Lifted only when project memory (social-pipeline.md) or this file says so.
- ONE exception: the weekly Safety Kit promo video below.

## Safety Kit promo video (Dec 9, 2026, her OK)
Her mix: about 10% of videos are automated Safety Kit promos; the rest are her own raw clips with viral audio.
- Slot: every SUNDAY 5:30 PM PT. TikTok only for now (Metricool can add music only on TikTok). Add an Instagram Reel with audioConfiguration once Instagram is in the IA brand. FB Reel / YT Short only once a licensed music track is baked in (none yet).
- Media: https://raw.githubusercontent.com/rogenie/ia-social-media/main/2026-12/kit-promo/kit-promo-1.mp4 (silent file, no voiceover). Rotate if more kit-promo-N.mp4 files exist.
- tiktokData: autoAddMusic true (she wants audio on every video), commercialContentOwnBrand true, isAigc false, title "Your family needs a code word".
- Caption must OPEN with "#ad Intelligentia Antiqua makes this product." Never claim the kit prevents or stops scams. No price on slides or caption; point to "link in bio" (bio -> site, Safety Kit is in the header).
- Renderer: tools/kit_promo_render.js (Playwright; text inside the TikTok safe zone).

## Carousel copy style (Dec 9, 2026, her words: "the more layman's terms, genz vibe, quick and clear the better. People's attention span is literally 3 seconds")
- Slide 1: a hook of 8 words or fewer that lands in 3 seconds.
- Every slide: one idea, 15 words max, everyday words, no jargon. Fun Gen Z tone (1-2 slang words), see brand-voice-2026-12.md in memory.
- Still cite the fact source on the slide that uses it. Last slide: one clear action + "link in bio".

## Rules (from Goddess Rogenie)
- Every fact comes from the IA article it promotes (src/content/articles/*.mdx in rogenie/intelligentiaantiqua-site; use keyTakeaways + sources). Never invent stats.
- Terminology: "Super Intelligence (AI)" / "SI (AI)"; keep quotes and report titles as written.
- Voice: ElevenLabs voice vYcEaGsdNl4URUaHv1FH (Gabriella), model eleven_multilingual_v2, generations_count 1. Download content_url (elevenlabsusercontent.com is allowlisted). Word timings come back in creative_get_flow_run_status.
- Voiceover never reads the hook. Hook is on screen only.
- Her photos and very short clips become ONE still frame (no loop, no zoom). Real videos play normally; mute original audio.
- Book links (#ad #CommissionsEarned + "As an Amazon Associate I earn from qualifying purchases."):
  Family Safety Book https://www.amazon.com/dp/B0HV39LHVL?tag=intelligentiaantiqua82-20 (default)
  Password & Account Logbook https://www.amazon.com/dp/B0HV2WCNW9?tag=intelligentiaantiqua82-20 (password / chatbot-privacy topics)
  TikTok: "link in bio" (bio -> https://intelligentiaantiqua.com/books/). Facebook: clickable links in text. YouTube Shorts: links not clickable, still list site.
- Pinterest boards: "Super Intelligence (AI) Scam Safety" [scams], "Super Intelligence (AI) for Beginners" [how-to], "SI (AI) Explained" [explained].
- Flags: TikTok isAigc true on AI-voiced video, commercialContentOwnBrand true; YouTube type short, madeForKids false, isAiGeneratedContent true.
- Drive: daily drop folder 1qhvv6VabC0B1N49j7LA82rg7pp9dIXmT; move processed files to Done 1E49E9GFoj4A3PX-vo-N9mYyhOSxYPWxZ. Never share or delete anything in Drive.
- Scripts sheet: 1Vwrg4G8fuLeYfIBxQ-Na8pg9pPhaoqkY8nZF9r9AKB4 tab Scripts (B hook, C tag, D script, E ending line, F article, J book link). Voice her script exactly as edited.

## Image formats (Dec 8, 2026)
- TikTok carousel slides MUST be JPEG (slide1.jpg ... slide7.jpg). Metricool/TikTok rejects image/png ("use image/jpeg, image/jpg or image/webp"). render.slide() now writes .jpg.
- TikTok SAFE ZONE (Dec 9): on phones TikTok crops photo slides to about y 225-1695 of 1080x1920 and covers the top ~110 px of that (search bar), the right ~140 px (icons) and the bottom (dots + caption). All slide text/logo/page number stays inside x 96-900, y 400-1530 (render.SAFE). No edge border on carousel slides. render.slide() auto-shrinks text to fit; check a contact sheet before scheduling.
- Pinterest pins may stay PNG. Video covers: jpg/png only.
- Before scheduling any TikTok post, check every media URL ends in .jpg/.jpeg/.webp or .mp4.

## Tools
- fonts.sh: fetch fonts. render.py: pin + 7-slide carousel (edit SLIDES / pin text). overlay.py: hook bar + caption PNGs. daily_clip_example.py: still-frame clip + VO + timed captions.

## Scheduling window (added Dec 7, 2026; overrides the daily-run prompt)
- Dec 8-14 are already fully scheduled (pin 10:30 AM, TikTok carousel 12:15 PM, video 5:30 PM PT on TikTok/FB Reel/YT Short).
- `log.json` -> `scheduled_through` is the last filled date. NEVER schedule on or before it.
- Each daily run fills only the day 7 days after today (Dec 8 run fills Dec 15), same three slots, then sets `scheduled_through` to that date.
- Before scheduling, call Metricool getScheduledPosts for brand 8660300 on the target date and skip any slot that already has a post.
- Back-catalog pins: the daily 10:30 AM pin slot covers it; do not add extra pins on already-filled days.
- what-is-ai has no pack yet: give it one first.
- `pending_packs` in log.json: packs already rendered but not yet scheduled. Schedule these first (pin, carousel and video for that slug) before making new ones.
- `extra_pins`: the 2nd/3rd pins for each new article. Use them for the 10:30 AM pin slot on days with no new pack, then remove them from the list. Captions/titles live in tools/data_*.py.

## Queued articles (added Dec 8, 2026)
- The site now merges guides ahead of time. A guide with a future `publishDate` is in src/content/articles but NOT live until that date (Pacific); its URL 404s before then.
- You may render a pack for a queued guide early, but only schedule posts that link to it on or after its `publishDate`. Never schedule a post for a date before the guide's `publishDate`.
- Queue as of Dec 8: ai-toys-for-kids (Dec 9), what-is-an-ai-agent (Dec 11), when-will-agi-arrive (Dec 14). New guides keep arriving Mon/Wed/Fri; check publishDate every run.
