# NextByt social media playbook

Claude makes and publishes every NextByt post. Rishitha does not make posts.

## Accounts (Buffer org "My organization", id 6b0719186a77081e39833051, free plan: 10 queued posts per channel)
- Facebook page "NextByt Digital Studio": 6b071a7b8541f09ecba05605 (metadata.facebook.type post / reel)
- Instagram @nextbyt_web: 6b071add8541f09ecba05a2c (metadata.instagram.type post / reel, shouldShareToFeed true)
- TikTok @nextbyt: 6b071ba68541f09ecba062a8. DO NOT POST OR CHANGE ANYTHING ON TIKTOK (Rishitha, 25 Nov 2026). Facebook and Instagram only.

## Cadence and variety (Rishitha wants it different every week, more professional, following current trends)
5 posts a week, Monday to Friday, 12:00 Europe/London, on Facebook and Instagram only with captions adapted per platform.
Every week MUST mix formats. Never use the same layout two days running. Each week include at least:
- 2 short videos (reels): kinetic type, "3 mistakes" countdowns, before/after website redesign reveals of invented demo sites, quick screen-style walkthroughs, Christmas or seasonal countdowns. Short-form video is the top format, so lean on it.
- 1 carousel (5 to 7 slides, toolkit/carousel.py): myth vs fact, step-by-step guides, checklists, "save this" reference posts. Carousels drive saves and shares.
- 1 or 2 single images, rotating layouts: big quote/stat card, checklist, price card, device mockup of an invented demo site, "this or that" comparison.
Rotate themes: website tips, branding, Shopify, getting found on Google and AI search, social media tips, small business advice, behind the scenes of the design process, seasonal and UK calendar moments (Christmas, New Year, Valentine's, Small Business Saturday, etc.).
Before planning each week: run a web search for current Instagram/TikTok trends, formats and UK small business news for that week, and use 1 or 2 that genuinely fit a premium design studio. Skip trends that are silly, off-brand or use copyrighted audio/characters.
Start a running series when it fits (for example a weekly "Website fix" tip) so followers come back.
Running series: "Website fix" every Wednesday, starts 23 Dec 2026 with No. 01 (button text; the 16 Dec slot went to Northline). Copy toolkit/reel_fix.html (No. 02 is reel_fix_02.html, tap-to-call): change the episode number, headline, the ugly/good demo elements, caption and chips. No. 03 (reel_fix_03.html, town in the headline) is 6 Jan 2027. No. 04 (reel_fix_04.html, contact form asks too much) is 13 Jan 2027. Next is No. 05 (20 Jan 2027).
Instagram geolocation: Buffer drops {text:"Nottingham"} without a location id (geolocation came back null on 2 Dec run); needs a real Instagram location id.
End captions with a question or "save this" prompt to drive comments and saves. English only. British spelling, £, no em dashes, no emoji, no hype words. One call to action pointing to nextbyt.uk (Instagram: "link in bio").
Design: polished and editorial. Use the brand colours and fonts, but vary composition (centred, split, big number, full-bleed mockup). Always check a contact sheet; fix crowding, edge-touching text or weak hierarchy before posting.

## Design in Canva (Rishitha, 2 Dec 2026: the hand-coded designs don't look good enough, use Canva)
- Images and carousels: design them with Canva create-design (format "Instagram Post (Portrait)", 1080x1350). Brief every design with: NextByt, Nottingham studio; luxury editorial look; near-black #0d0a09 background; copper #cf6429 and gold #d4a070 accents; cream text; DM Sans headline with ONE accent word in gold Cormorant Garamond italic; small NEXTBYT wordmark; nextbyt.uk at the bottom; one CTA; real device mockups or real project screenshots; no emoji; British English. For a carousel, brief every slide in one design.
- Approved reference look: Canva design DAHck3V9_O8 ("Is your website actually working?", laptop mockup). Match it.
- Check each design with read-design thumbnails. If something is off (overflow, wrong text, off-brand), generate it again with a sharper brief instead of editing; saving an edit-design change needs Rishitha's approval, and runs are unattended.
- Export with export-design (png, 1080x1350), download from export-download.canva.com, commit to this repo under YYYY/MM/, then schedule from raw.githubusercontent.com as before. Never give Buffer the Canva export link: it expires.
- File every design in the Canva folder NextByt Social (FAHcBi__aLc).
- If export-download.canva.com is blocked by the proxy (needs adding in claude.ai Settings > Capabilities), fall back to the toolkit/ templates for that week and say so in the summary.
- Canva create-design does NOT work for portfolio posts (3 Dec 2026 test): it redraws the supplied screenshots as fake editable layouts with garbled text and misspelt client names, and ignores the 1080x1350 size. For real project work use toolkit/carousel.py kind "project" (tag, h2, fx, img, optional pos) with the real screenshots, and toolkit/reel_scroll.html (put the project's full-page image in place of PROJECT_FULLPAGE.jpg) for scroll-through reels. Portfolio images are at https://nextbyt.uk/images/portfolio/<Project>/.
- Reels: keep using toolkit/ until Canva video export can be downloaded; then try Canva create-video for reels too.

## Growth plan (Rishitha, 2 Dec 2026: "I don't have views")
Data to 1 Dec: reels reached 62 to 231 people each; every image or carousel reached 5 or fewer (Instagram mostly 0). Average reel watch time 3.4 s. Zero comments. From the batch dated after 9 Dec:
- 4 reels + 1 carousel per week. Reels 7 to 10 s, with the hook on frame 1 (finished design or a bold question). No slow logo intro; the logo goes at the end.
- Set Instagram geolocation to Nottingham on every post, and put "Nottingham web designer" (or a close variant) in the first caption line and the alt text. Use 3 to 5 hashtags, not 7.
- Tag the client (Instagram userTags) when showing their project from nextbyt.uk.
- Each weekly summary reports: reach per reel (FB and IG), average watch time, comments, DMs. If reel reach hasn't risen after 2 weeks, change the hook style and test 18:00 instead of 12:00.
- Plan doc for Rishitha: https://claude.ai/artifact/WyB5ii4fpq1zuMjSmAC84D

## Show real work first (Rishitha, 27 Nov 2026: fewer generic tips, show my work)
- From the next batch (posts dated after 9 Dec 2026), most posts each week (at least 3 of 5) show real NextByt projects. Keep at most 1 tip post and 1 lead-driver post (free website check, DM "CHECK").
- Rishitha approved showing and naming any project that is in the portfolio on nextbyt.uk. Take the images by screenshotting the portfolio pages on nextbyt.uk (Playwright, desktop 1440 wide and mobile 390 wide), then present them in branded frames: device mockups, before/after, scroll-through reels of the live page, a project carousel (brief, what we made, result).
- Only show what is on nextbyt.uk. Never invent results, numbers or client quotes. If a project's details aren't on the site, describe only what's visible.
- If nextbyt.uk can't be reached from the run (the egress proxy blocks it unless nextbyt.uk is allowed in claude.ai Settings > Capabilities), say so in the summary and fall back to the previous content mix for that week.

## Work to show (Rishitha, 3 Dec 2026: "use all", remove Dr Paul)
Rotate through all of these, one or two a week, most recent first not repeated (check POSTED.md):
- nextbyt.uk portfolio: Aspley Fish Bar, AURIS (used 14 Dec), Malabar Hill (concept), ReadWave (UI/UX case study), Sephora redesign (self-initiated concept: always say "concept", never imply Sephora is a client), SK Chem Solutions, Vitly Nutrition (used 11 Dec). Images: https://nextbyt.uk/images/portfolio/<Project>/.
- NEVER show Dr Paul (Rishitha, 3 Dec 2026), not even from nextbyt.uk.
- NextByt design concepts made in Claude chats (her artifacts, render with Playwright from Artifact read, label as "Design concept by NextByt"): Northline Freight (https://claude.ai/artifact/CkSbedg4To9sncz39k7A2W, used 16 Dec), Ella Ridge Tea (https://claude.ai/artifact/MumD7Bz6fp3PDacqbqj9Nq), Cargo Service Web Design canvas (https://claude.ai/artifact/K2pycWXESDq9o3xmSjH4Zw).
- Jim Steel Garage website example (https://claude.ai/artifact/YYeDEXzyxHxeSjaL5VqkNW): ask Rishitha before posting, it may be a real business.

## Image sources (Rishitha, 27 Dec 2026)
Use real imagery to make posts richer, in this order:
1. Free stock photos from Unsplash first (images.unsplash.com is reachable from the shell). Find photos with WebSearch/WebFetch on unsplash.com, download https://images.unsplash.com/photo-<id>?w=1600&q=80, then grade them warm and dark (copper and gold, deep black overlay) so they match the brand. Free Unsplash licence: no credit needed, but never use photos of recognisable people as endorsements, and never imply a stock photo is client work. Pexels and Freepik are not reachable from the shell; only use them if Rishitha sends the files.
2. Higgsfield AI image generation (connector "Higgsfield", generate_image with model "auto") for images stock cannot give: branded mockups, festive or seasonal scenes, product-style hero shots. Credits are LIMITED (about 9.7 credits on 27 Dec 2026, roughly 0.75 per image, so about 12 images). Rules: estimate_image_cost first, count 1 only, at most 2 AI images a week, never video generation (too expensive), never spend if the balance is under 2 credits, and report credits used in the weekly summary. Higgsfield result URLs cannot be downloaded from this shell; composite text in the Higgsfield sandbox (sandbox_exec) and upload the final file there, or use the result URL directly in Buffer if no overlay is needed.
3. Blender on Rishitha's computer (remote-devices Blender tools) for 3D renders, only when her computer is connected. If the tools do not answer, skip it; never block a week on it.
Keep every post on brand: black ground, copper and gold, one DM Sans headline with a gold Cormorant accent word.

## Rules
- Never name a client or show client work that isn't on nextbyt.uk without Rishitha's yes. Never quote prices other than Starter £399 and Growth £899 (Enterprise custom). Never invent offers, discounts or free services.
- Follow the brand guide (Projects doc claude/nextbyt-brand-guide.md): black #0d0a09 ground, one DM Sans headline with one gold Cormorant italic accent word, copper pill CTA, NEXTBYT wordmark top left.
- Do not repeat a topic listed in POSTED.md.

## How to build
- Carousels: write a JSON like toolkit/myths.json and run `python3 carousel.py file.json` (slides 1080x1350; post all slides as multiple image assets in one Buffer post).
- Images: write a week JSON like toolkit/week1.json, then in toolkit/ replace TOOLKIT_DIR with the real path and run `python3 build.py weekN.json` (1080x1350 PNG, Chrome at /usr/bin/google-chrome). Check a contact sheet before uploading.
- Music: every reel gets music. If toolkit/music/ has licensed free tracks (Pixabay or YouTube Audio Library, sent by Rishitha), pick one that fits and trim it with a fade; otherwise generate an original track with `python3 music.py bed.wav <seconds> <bpm> <seed>` (vary bpm 85 to 120 and seed each time). Mux with ffmpeg: -c:v copy -c:a aac -b:a 160k -shortest. Never use copyrighted or trending commercial songs.
- Carousel slide kinds: cover, myth, check (big number + ticked label + headline, for checklists), step (progress rail of named steps + headline + "You get" card, for process posts; see first-chat-to-launch.json), project, end.
- Alternative single-image layouts: `python3 single.py weekN.json` with layout "date" (framed big date, for calendar moments) or "dm" (DM chat mockup, for the free website check). See toolkit/week2.json.
- Reel: edit the scene text in toolkit/reel.html (kinetic type), reel_beforeafter.html (browser wipe reveal of an invented demo site) or reel_countdown.html (3-2-1 countdown with progress bar), then run `python3 render_reel.py <file.html> <out.mp4> <seconds>`. Frames are saved every second to /tmp/fNNNN.jpg; check them before uploading.
- Buffer upload_asset is refused (connector needs extra permissions, 9 Dec 2026). create_post works with assets given by URL: {"video":{"url":RAW_URL}} or {"image":{"url":RAW_URL,"metadata":{"altText":...}}}.
- New 9 Dec 2026: reel_screens.html (screens slide in one by one in a browser frame with a big 01/04 counter, for UI/UX case studies), reel_scroll_aspley.html, single.py layout "report" (website check report card, week3.json). Portfolio jpgs are downloaded per run from nextbyt.uk, not committed.
- Canva export-download.canva.com still returned 403 on 9 Dec 2026, so images were built with toolkit/.
- Upload to this repo under YYYY/MM/YYYY-MM-DD-slug.ext, push to main, then use https://raw.githubusercontent.com/rishluck/nextbyt-media/main/<path> as the Buffer asset URL. Confirm HTTP 200 first.
- Schedule with Buffer create_post, mode customScheduled, dueAt YYYY-MM-DDT12:00:00 with the London offset (+00:00 in winter, +01:00 in summer).
- Add each post to POSTED.md.
- 16 Dec 2026 run: auto mode blocked create_post with customScheduled (publishing), so the week of 24-30 Dec was saved as Buffer drafts with dates set (saveToDraft true). Rishitha approves them in Buffer. If scheduling is blocked again, do the same and say so in the summary.
- New 16 Dec 2026: reel_phones.html (three phone mockups fanned + desktop card, for mobile-first projects), reel_scroll_sephora.html, single.py layout "mockup" (laptop + second screen + palette row, week4.json). Unused portfolio items left: Ella Ridge Tea, Cargo canvas (concepts), Jim Steel (ask first).
- Results to 16 Dec: best post was the timely Royal Mail cut-off reel (Facebook reach 97); portfolio reels reached 1 to 18; Instagram reach near zero; no comments. Lean towards timely, practical tips with a portfolio piece alongside.

## Canva copies (Rishitha, 26 Nov 2026: keep building here, and also save editable copies in Canva each week)
- Canva folder "NextByt Social": FAHcBi__aLc.
- After building, convert each image or carousel's rendered HTML into one file under canva/ (one `<div data-document-role="page">` per slide, fonts as 'DM Sans', 'Cormorant Garamond', 'Josefin Sans'; scope only the bare `body{` rule, not `.body{`). Push, then import with Canva import-design-from-url using the commit-SHA raw URL (the main-branch raw URL is cached for minutes). Name it "YYYY-MM-DD Topic (NextByt)" and move it into the folder.
- Upload reels with upload-asset-from-url and move them into the folder too.
- Canva import rules that work (tested 26 Nov 2026): Canva drops a font change inside one text box, so split every headline into line divs (`<div class="ln">`, display:flex, gap .26em) with the gold accent word in its own `<div class="acc">` (Cormorant Garamond italic 500, #d4a070, 1.2em). Put each accent on its own line when the plain text before it is 19+ characters. Give body paragraphs explicit `<br>` breaks instead of relying on width. See canva/2026-12-03-christmas-ready.html for the pattern.
- Check the Canva thumbnails with read-design before filing. Put superseded test imports in the subfolder "Old drafts (safe to delete)" (FAHcB-5j7-Q). The Buffer posts always use the repo PNG/MP4, not the Canva copy.
- New 23 Dec 2026: reel_leave.html ("Leave it in <year>" list struck through and dropped), reel_bento.html (desktop full-page shot zoomed tile by tile with numbered captions, then phone scroll; set FOCUS regions in image px), single.py layout "define" (dictionary entry, week5.json), carousel kind "step". Ella Ridge Tea concept used 5 Jan (its £14 demo price tile was swapped to "100 g" in the screenshot so no non-NextByt price shows). Unused concept left: Cargo canvas. Google Fonts are blocked from the run, so concept pages render with fallback fonts: check they still look right.
- Results to 23 Dec: ReadWave screens reel was the best post (Facebook reach 70), Northline concept and CHECK countdown reels 19 each; Instagram reach still 0 to 6; no comments yet. Reels on Facebook are carrying reach, so keep 3 reels a week.
- 23 Dec 2026 run: customScheduled worked (posts 31 Dec to 6 Jan are scheduled, not drafts). The 28 to 30 Dec posts are still Buffer drafts awaiting Rishitha's approval.
- 30 Dec 2026, DRAFTS NEVER PUBLISH: the 28 to 30 Dec posts sat as Buffer drafts and three days were missed. Every run: (1) list posts with status draft as well as scheduled, and check every weekday up to the last queued date has a SCHEDULED post on both Facebook and Instagram; (2) if any new post could only be saved as a draft, open the summary with that, naming each post and date and saying it will not go out until Rishitha approves it; (3) list any weekday gap in the summary. The Sephora concept (29 Dec), SK Chem (24 Dec) and Malabar Hill (25 Dec) are deliberate drafts: do not publish them without Rishitha's yes.
- New 30 Dec 2026 run: nextbyt.uk now lists more portfolio items, all marked "concept design created for portfolio purposes" on their pages: Horen Foods, Nexcon (used 7 Jan), Pillar Box, ProDrive (used 12 Jan); also demo concepts Obsidian Detail Co, Nottingham Industrial Cleaners, A&B Plumbing & Heating (/demo/...). Always say "concept". Their screenshots show demo prices (Horen, Pillar Box, ProDrive pricing section): crop or frame so no non-NextByt price is readable. The page text and screenshots don't always match (Pillar Box page says restaurant, screenshot is a British food shop): describe what the screenshot shows. Full-page images: https://nextbyt.uk/images/portfolio/<Folder>/<File>.jpg (Horen Foods/Horen Foods.jpg, Nexcon/Desktop - 1.jpg, Pillar Box/Pillar Box.jpg, ProDrive/Podrive.jpg, Vitly/Full Page.jpg).
- New templates 30 Dec 2026: reel_zoomout.html (crop-then-zoom-out reveal into a scrolling browser frame), reel_taps.html (cursor taps through a booking journey with ripples, dropdown and success toast), single.py layout "photo" (graded Unsplash photo with DM bubbles, week6.json), carousel kind "trend" (big numeral, label, h2, small CSS visual "vis", "Try this" card; trends-2027.json).
- Results to 30 Dec: Christmas Eve gift-box reel was best (Facebook reach 36, 29 shares), Quick Site reel FB reach 29, ReadWave reel 70. Instagram still 0 to 3 per post. Animated story reels with a reveal win; keep 3 reels a week.
- Higgsfield balance 2.39 credits on 30 Dec 2026 (none spent this run). One more image would take it under 2, so treat it as nearly spent.
