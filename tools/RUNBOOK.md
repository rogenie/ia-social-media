# IA social pipeline runbook

Brand: Metricool blogId 8660300 (facebook page 814295485106334, pinterest, tiktok, youtube; instagram is connected but NEVER automated, see below). Timezone America/Los_Angeles.
Media: commit finished files to this repo under YYYY-MM/<slug>/ and use
https://raw.githubusercontent.com/rogenie/ia-social-media/main/<path> as Metricool media URLs. Keep videos under ~5 MB (crf 26-28).

## CONTENT MIX: "They Said It" leads (Dec 22, 2026; her words: "redo our content strategy and do cited predictions by famous people like this", then "too much reading though, make it a little succinct, take screenshot from x if you need to")
Replaces the "50/50 Ancient or AI?" split below. Everything else (no Instagram, no approvals, video pause, affiliate lines, post times) still holds.
- Carousel (TikTok + Facebook 10 AM, YouTube Short 4 PM) by weekday: Mon, Wed, Thu, Sat = They Said It. Tue, Fri = newest site guide. Sun = Ancient or AI? (the Sunday 5:30 PM kit promo stays).
- Pin (10:30 AM): the day after a They Said It carousel, pin that pack's pin.png. Other days: guide or ancient pins.
- One prediction per post, 4 slides, nothing longer: (1) who + year + the claim in 8 words or fewer, (2) their real words + source, (3) a verdict stamp + one line of proof, (4) a question to vote on.
- Verdicts: CALLED IT, MISSED (deadline passed), DATE MOVED (they changed it), LATE, BUT RIGHT, TICKING (deadline still ahead). Judge the claim, never the person. No insults, no "liar" or "fraud", no guessing at motives.
- Receipts: trace every quote to the interview, post, paper or book, or to a major outlet quoting it word for word. Words inside quote marks are never paraphrased; mark cuts with "…". Fan-made prediction lists on TikTok or X are leads only. If the original can't be found, skip it. If a claim is years old, check whether the person has since updated it.
- X screenshots: only a real capture of the real post, with its link kept in `src`. Never draw or recreate a post, and no AI images of real people.
- Money predictions (coins, stocks, prices) are out: this series is about SI (AI), not investing.
- Files: tools/data_said.py (text, sources, guide link, caption) and tools/said.py (renders short/, ig/, pin.png). Then tools/short.py for the Short and `tools/fb.py <slug> "<caption>" <guide>` for Facebook. Pin link = Family Safety Book, board "SI (AI) Explained".
- Rendered and waiting: see log.json `said`. When fewer than 2 are waiting, research and add 2 more. Musk humanoid robots and Amodei 90% of code are done (Jan 1, 2027; recheck the Optimus sale status before Jan 13). Leads not yet verified: Dario Amodei (entry-level jobs in 1 to 5 years; Dec 28: the numbers are Axios’s paraphrase, not his quoted words, so find a direct quote first). Musk's work-optional quote is verified and covered by the will-work-be-optional pack. Skip Marvin Minsky 1970 (three to eight years): secondhand magazine quote; the 1967 book quote is used instead.
- From Dec 30, 2026 (goes live about 4:10 AM PT) link the site guide https://intelligentiaantiqua.com/articles/famous-ai-predictions/ from every They Said It post. Before that use the pack's own `guide`.

## NO INSTAGRAM (Dec 13, 2026; her words: "do not include that platform in any automation. I post there manually")
Overrides every other section and every run prompt.
- Never schedule, publish or draft anything to Instagram (no IG carousels, Reels, Stories, Trial Reels). No "instagram" provider in any Metricool post, including Lazy Girl and the Safety Kit promo.
- Don't render ig/ slides just for Instagram. The 4:5 ig/ slides are still used for the Facebook carousel posts.
- Automated daily platforms are: TikTok, Facebook, Pinterest, YouTube.
- Dec 13: all scheduled IG posts (Dec 13-19 carousels) were set to Metricool drafts and IG was removed from the Dec 13 Lazy Girl Day 5 post. Never reschedule those drafts.

## NO MANUAL APPROVAL (Dec 13, 2026; her words: "Make sure none of the automations requires manual approval from me")
Every run finishes on its own. Nothing waits for her.
- Posts: always `autoPublish: true` and `draft: false`. Never use notify mode (autoPublish false), Metricool drafts, createScheduledPostForReview / sendScheduledPostForReview, or "awaiting approval" statuses in sheets or docs.
- No audio path is not a reason to wait for her: if Metricool can't add sound (TikTok VIDEOS reject autoAddMusic), publish anyway (silent or with the clip's own audio). She can still add a sound in the app if she wants; nothing depends on it.
- This repo: each run pushes ONE branch and opens ONE PR to main, then squash-merges it itself before ending (gh api -X PUT repos/rogenie/ia-social-media/pulls/<n>/merge -f merge_method=squash). The repo has no CI checks; if any appear later, merge once they pass. Start from the latest main. If an earlier run left a PR open, merge it first (oldest first; on conflicts keep both sides of RUNBOOK.md and the newer side of log.json / data files). Never leave a PR for her.
- Do not ask her to review captions, renders or schedules. Report what was scheduled in one short summary.
- Not approvals, still hard limits: never spend money or buy credits, never sign up for services, never touch Stripe or change the Safety Kit offer, never share/delete in Drive. Keep the citation rule and the #ad / Amazon Associates disclosures. A standing pause she chose (VIDEO PAUSE below) is her decision, not an approval step: keep it until she lifts it.

## VIDEO PAUSE (Dec 8, 2026, overrides everything below and the run prompts)
Goddess Rogenie: "Pause on automated videos for now, carousels keep going." She finds the AI voiceover unnatural.
- Make NO auto videos, NO voiceover clips, NO ElevenLabs audio. Schedule NO video posts (TikTok, FB Reel, YT Short). Leave the 5:30 PM slot empty.
- Pins (10:30 AM) and TikTok carousels (12:15 PM) continue as normal.
- The Dec 9-15 voiced videos were turned into Metricool drafts (not deleted). Do not reschedule them.
- The "IA daily clip run" is switched off. If a run still fires, do nothing with her Drive clips and end with "Videos paused."
- Do not schedule the rejected "favorite ways to use SI" clip.
- Lifted only when project memory (social-pipeline.md) or this file says so.
- Exceptions: the weekly Safety Kit promo video below, and the silent carousel YouTube Shorts (section "YouTube" at the end; no voice, no AI audio).

## Safety Kit promo video (Dec 9, 2026, her OK)
Her mix: about 10% of videos are automated Safety Kit promos; the rest are her own raw clips with viral audio.
- Slot: every SUNDAY 5:30 PM PT. TikTok only for now. No Instagram (NO INSTAGRAM rule). FB Reel / YT Short only once a licensed music track is baked in (none yet).
- Media: https://raw.githubusercontent.com/rogenie/ia-social-media/main/2026-12/kit-promo/kit-promo-1.mp4 (silent file, no voiceover). Rotate if more kit-promo-N.mp4 files exist.
- Schedule with autoPublish TRUE (changed Dec 13 per NO MANUAL APPROVAL; before that it used notify mode so she could add a trending sound). Metricool refuses autoAddMusic on TikTok VIDEOS (images/carousels only), so it posts without added music unless a licensed track is baked into the file. tiktokData: commercialContentOwnBrand true, isAigc false, autoAddMusic false, title "Your family needs a code word". First one: Dec 13 (Metricool uuid -6253461104986534293).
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

## "Ancient or AI?" (now Sundays only, see CONTENT MIX at the top; was a 50/50 mix) (added Dec 9, 2026; her words: "50% controversial with hook around is it real artificial or is it ancient?")
- Half of all image posts are the "Ancient or AI?" series (hook: "Real, artificial or ancient?"). Videos stay paused.
- Daily split: carousels alternate days (series, article, series...), pins alternate the opposite way, so every day has one series post and one article post. If a day's slot is already filled, keep the mix over the week instead.
- Packs live in tools/data_ancient.py; render with `python3 tools/gen_ancient.py [slug]` (7 JPEG slides + PNG pin under 2026-12/<slug>/). Log each in log.json `ancient` (slug -> date used).
- Exception to "facts come from the IA article": series facts may come from outside sources, but EVERY fact slide names its source, and the source must be in the research doc https://claude.ai/artifact/8DSUkAFcmAnfywv3tSykU1 or a reputable outlet you checked this run (museum, university, peer-reviewed paper, fact-checker, major newsroom). Never invent counts.
- Framing: claim vs evidence. Never say aliens or a "lost race" built anything; credit the real builders. Never call a named person a fraud or liar; quote experts. Don't repost fake clips; describe them. Label any AI imagery; prefer text-only slides.
- Site guide for the series: https://intelligentiaantiqua.com/articles/ancient-or-ai-fake-history-videos/ (live Wed Dec 16, 2026, ~4:10 AM PT; 404 before). From Dec 16 on, fake-content series posts link it.
- Each series post links to a live IA guide (deepfake/fake-content -> ai-scams-voice-clones-and-deepfakes; claim-checking -> why-ai-makes-things-up; real ancient tech/myths -> what-is-ai or what-alignment-means). Once the site guide "Ancient or AI? How to spot fake history videos" is live, link that for fake-content posts.
- Next topic ideas (all in the research doc): Talos the bronze robot, Pandora "a kind of AI agent" (Adrienne Mayor), Antikythera mechanism + the "jammed like a printer" preprint with its caveats, AI reading the Herculaneum scroll PHerc. 1667, Gunung Padang retraction, Göbekli Tepe (real, ~12,000 years old; lost-civilization claims lack evidence).

## Short carousels (added Dec 9, 2026; her words: "the more layman's terms in there, genz vibe quick and clear the better. People's attention span is literally 3 seconds", "Hook needs to be extremely controversial", "Remove pricing on last slide. Just link to buy it.")
- EVERY TikTok carousel (series and article) is 5 slides, rendered with `python3 tools/punch.py <slug>` from tools/data_punch.py into 2026-12/<slug>/short/slide1-5.jpg. The older 7-slide sets are retired.
- Slide 1: an extremely provocative hook, as a question or a true claim ("They found Noah's Ark??", "Your chatbot is NOT your bestie."). Never state something false as fact.
- Slides 2-4: a few plain words each, Gen Z tone ("the tea", "plot twist"), source in the small line under any fact.
- Slide 5: "Full guide + our book: link in bio." NO prices anywhere. Captions end with "link in bio" too.
- Audio: every TikTok carousel gets tiktokData.autoAddMusic true (Metricool's only API music option for TikTok photo posts).

## Instagram (RETIRED Dec 13, 2026: see NO INSTAGRAM; historical notes only) (connected Dec 9, 2026; Metricool brand 8660300 instagram "intelligentiaantiqua")
- Every TikTok carousel also goes to Instagram as a carousel POST, same day 12:15 PM PT, as a separate Metricool post (provider instagram, instagramData type POST).
- IG slides are 4:5 (1080x1350): `python3 tools/punch.py --ig <slug>` writes 2026-12/<slug>/ig/slide1-5.jpg. Never send the 9:16 TikTok slides to IG.
- Caption = the TikTok caption (ends "link in bio") + hashtags.
- Audio: Metricool's API only adds IG audio to Reels (audioConfiguration), not carousels. IG carousels go out silent unless she adds music in the IG app.
- Pins and paused videos are unchanged. Don't touch other threads' videos (e.g. Lazy Girl).

## Posting times (added Dec 9, 2026; her words: "Schedule it on the best times according to platform best for potential vitality")
- Before scheduling, call Metricool getBestTimeToPostByNetwork (brand 8660300, America/Los_Angeles) for tiktok and instagram for the target day, and post carousels at that day's top hour. As of Dec 9 the data peaks at 10:00 AM PT every day on both (TikTok's next best: 6 PM and 12 PM).
- Pinterest has no Metricool best-time data; pins stay 10:30 AM PT (inside Sprout Social's 10 AM-1 PM Pinterest window).
- Videos (other threads, e.g. Lazy Girl / kit videos) use other slots such as 5:30-6 PM; never put two posts on the same network in the same hour.

## Affiliate link on every post (added Dec 9, 2026; her words: "Make sure every post have affiliate link/s")
- Carousels (TikTok + IG): caption = data_punch.caption(slug, tags) -> "📚 <book> on Amazon + the full guide: link in bio. #ad #CommissionsEarned As an Amazon Associate I earn from qualifying purchases." Book map in data_punch.BOOK (password/chatbot-privacy -> Logbook, else Family Safety Book).
- Pins: pinLink = the Amazon book link with ?tag=intelligentiaantiqua82-20 (never just the article), text ends "Link: <book> on Amazon." + the disclosure.
- Videos are owned by the other thread but follow the same rule.
## Filmed drops: "Raw" tab + Lazy Girl AI Tips (added Dec 8, 2026)
- Scripts sheet has a "Raw" tab (Date, Hook = Drive file name, Script = her instruction, not a finished script).
- Download drops of any size: the Drop folder is shared Anyone-with-link (she set it), and drive.usercontent.google.com is allowlisted:
  `curl -sL -o clip.mp4 "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"`
  (The Drive connector refuses files over 10 MB; chat uploads also hit a size limit.)
- Series "Lazy Girl AI Tips": she films ~8 s in bed, SAME position every time, saying one tip. We write a ridiculous, relatable on-screen hook for each one.
  Edit: HER OWN VOICE, no AI voiceover. LAYOUT v2 (her feedback Dec 8): narrow hook box (x 150-930, clear of TikTok side UI) for the FULL first 3 s; spoken captions sit DIRECTLY UNDER the hook box, same narrow width, for the whole video; end with a 1.5 s hold "anyway. goodnight." in the same spot. Renderer: tools/lazy_girl.py <cfg.json> (examples: tools/lazy_girl_cfg_dayN.json). Hook from Day 3 on: "Day N exploiting AI so I can stay lazy 🛌" unless she gives one.
  Caption: the tip in one line + "Receipts: <official help page>" + "Comment the app you want a lazy SI (AI) tip for 🛌" + hashtags. Check the tip against the company's help page the day it posts.
  DESCRIPTION FIRST LINE (her ask Dec 8): "Day N of exploiting AI so I can stay lazy 🛌"; TikTok title the same without emoji.
  CAPTION TEMPLATE (she called pt. 1 "perfect", Dec 8) - copy this shape every time:
    too broke to DoorDash, rich in leftovers 🛌 snap your fridge, upload it to ChatGPT, and ask for dinner using only what's in there. it can misread stuff, so sniff-test before you cook 😭
    Receipts: OpenAI says image uploads work on Free and paid ChatGPT plans, and it can get descriptions wrong: help.openai.com/en/articles/8400551
    Comment the app you want a lazy SI (AI) tip for 🛌
    #lazygirl #AItips #SuperIntelligence #ChatGPT #dinnerideas #lifehacks #techtok
  CAPTIONS FROM TRANSCRIPT (she approved Dec 8): transcribe her clip with ElevenLabs creative_transcribe_audio (eleven_scribe_v1, one run). Lean: concat several clips' audio (ffmpeg, 1.5 s gaps) into one mp3, push it to this repo, creative_attach_reference_file with the raw URL, transcribe once, split words by offset. Use her exact words for on-screen captions and word timings; the post description must match exactly what she says in that clip.
  Hook (from Dec 8, Day 3 on): she may give the on-screen hook herself, e.g. "Day N exploiting AI so I can stay lazy" - use her words as given; keep building on it (Day N+1).
  Tips that involve AI buying for you: add the NY AG safety step (limit access, spending limits, approve before it pays) and never suggest pasting a card into a chat.
  Drive (her standing ask): save EVERY raw clip and edited cut to IA Daily Video Drop > Lazy Girl AI Tips > Raw (1bmVm3qPnPop-QGuthAv9_fbJkO0oVAKe) and Edited (1K8zT-PP2JC0Km_Y_1zQdf7WyHwtH-kl1). Never compress her raw; if one is too big to upload (~17 MB connector limit), tell her which.
  Instagram: RETIRED Dec 13 (NO INSTAGRAM; she posts there herself). Old rule was: also post each Lazy Girl video as an IG REEL (instagramData type REEL, showReelOnFeed true, autoPublish true, same text), same time as TikTok. Her own reels do well on IG.
  PLATFORMS + TIMES (her ask Dec 9): every Lazy Girl video goes to TikTok, Facebook Reel AND YouTube Short (no Instagram since Dec 13), autoPublish true, one per day. Time = each network's top hour from getBestTimeToPostByNetwork for that day (Dec 10-13 data: TikTok/IG/FB top 10 AM PT, YouTube 4 PM PT). Never stack two posts on the same network at the same time: carousels own 10 AM on TikTok/IG, so Lazy Girl TikTok+IG+FB go at the 2nd-best hour, 6:00 PM PT; YouTube Short 4:00 PM PT. Group networks sharing a time into one post. YouTube: youtubeData type short, title "Day N of exploiting AI so I can stay lazy 🛌 #shorts", category HOWTO_STYLE, madeForKids false. Facebook: facebookData type REEL, title "Day N of exploiting AI so I can stay lazy".
  AFFILIATE LINK ON EVERY POST (her ask Dec 9: "Make sure every post have affiliate link/s"): before the "Comment the app..." line add
    📚 <book pitch tied to the tip> (link in bio): https://www.amazon.com/dp/<ASIN>?tag=intelligentiaantiqua82-20
    #ad · As an Amazon Associate I earn from qualifying purchases.
  Book map: passwords/logins/chatbot privacy/work data -> Password & Account Logbook B0HV2WCNW9; everything else -> Family Safety Book B0HV39LHVL. Full URL stays in the text (clickable on FB; TikTok/IG/Shorts readers use "link in bio" -> intelligentiaantiqua.com/books/). If the tip names a product with a real Amazon listing, add that tagged link too (verify the ASIN; apps/services like Claude, Grok, Keepa have none). Never claim the book prevents scams.
  TikTok: autoPublish TRUE, no added sound, her own voice only (she chose this Dec 8; no phone ping). isAigc false (no AI voice). title is required.
- Dec 8 "favorite ways to use SI" clip: she rejected all cuts. Do not schedule it.

## Facebook (added Dec 13, 2026; her ask: "Backfill Facebook")
- Every carousel that goes to TikTok + IG ALSO goes to the IA Facebook Page as a separate Metricool post: provider facebook, facebookData type POST, same day, 10:00 AM PT (Metricool getBestTimeToPostByNetwork facebook peaks at 10 AM every day; 12 PM is next best).
- Media: the 4:5 IG slides (2026-12/<slug>/ig/slide1-5.jpg), commit-SHA raw URLs.
- Caption: Facebook links are clickable, so no "link in bio". Build it with `python3 tools/fb.py <slug> "<tiktok caption>" <guide_url> <YYYY-MM-DDTHH:MM:SS>` (prints the Metricool info JSON): hook text + "Full guide: <live IA guide URL>" + "📚 <book> on Amazon: <tagged link>" + the #ad #CommissionsEarned disclosure + tags. Same guide/book mapping as the carousel (data_ancient link for series packs; data_punch.BOOK for the book).
- Only link a guide that is live on the post date (Queued articles rule).
- No videos on FB from this pipeline while the VIDEO PAUSE stands (Lazy Girl FB Reels at 6 PM are the other thread's; never stack two FB posts in the same hour).
- Backfill done Dec 13: FB carousels Dec 13-19 at 10 AM mirror the TT/IG ones; catch-ups for already-posted carousels at 12 PM: what-not-to-tell-ai-chatbots Dec 13, noahs-ark Dec 14, pyramid-city Dec 15. The pre-Dec 10 7-slide sets are retired and were not backfilled.

## YouTube (added Dec 13, 2026; her ask: "All automatic: posting for 5 platforms")
Automated daily platforms are TikTok, Facebook, Pinterest and YouTube (she posts Instagram herself). YouTube only takes video, so every day's carousel ALSO goes out as a silent YouTube Short.
- Render: `python3 tools/short.py <slug>` -> 2026-12/<slug>/yt-short.mp4 (the 9:16 short/ slides, 3.2 s each with fades, ~16 s, silent track, no voiceover, no ElevenLabs). This is not an "automated voiced video", so the VIDEO PAUSE does not block it.
- Schedule: provider youtube, same day as the carousel, 4:00 PM PT (Metricool getBestTimeToPostByNetwork youtube peaks 4 PM, 3 PM next). If a Lazy Girl Short already owns 4 PM that day, use 3:00 PM. autoPublish true.
- youtubeData: type short, title = the TikTok title + " #shorts" (max 100 chars), privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent false (designed text slides, nothing realistic or synthetic), tags from the carousel hashtags.
- Text: the hook line + "Full guide: <live IA guide URL>" (or intelligentiaantiqua.com for series packs) + "📚 <book> on Amazon: <tagged link>" + "#ad #CommissionsEarned As an Amazon Associate I earn from qualifying purchases." + hashtags. Links in Shorts descriptions aren't clickable; keep them anyway. Only link a guide that is live on the post date.
- Media: commit-SHA raw URL of yt-short.mp4. Record it in log.json "youtube".
- Backfill done Dec 13: Shorts Dec 14-19 at 4 PM mirror the carousels (vending-machine, what-is-ai, fake-history-videos, ai-toys-for-kids, ai-gift-ideas, what-is-an-ai-agent).
