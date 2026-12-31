# AN3S-Music — Every AI Image & Video Prompt in One Document

**Use this file alone.** Every block below is self-contained: positive prompt, negative prompt, aspect ratio, resolution, seed, reference-image slots and lighting lock are repeated inline so you can copy one block straight into any image or video generator with zero edits and zero cross-referencing.

**Parent authority:** `an3s-design-system` @ `7d2a913`, Neon Night, 23 exact tokens. **Pink asks, cyan answers.** One dark theme. Parent wordmark is never generated inside an image model; reserve the `PARENT_ASSET_SLOT_LOCKED` top slot and composite `assets/brand/Logos/an3s-wordmark.svg` at export.

**Tool status:** Photoreal assets are `[PENDING_RASTER_RENDER]`. Nothing in this document claims an image was already rendered.

---

## 0. Before you paste anything

### Four unconfirmed inputs — fill these `[SLOT]` values once
| Slot | Fill with | Current default in canonical prompts |
| --- | --- | --- |
| `[RELEASE_TITLE]` | Approved release or track title | `SIGNAL, CHAOS, SYNTHESIS.` |
| `[CATALOG_ID]` | Next free catalog number | `AN3SM-001` |
| `[BPM]` / `[KEY]` | Master tempo and key | `124 BPM` / `D MINOR` |
| `[GENRE]` | Track A Cyberpunk Electronic, Track B Afro-Electronic SA Club, or Track C Hybrid Alt Acoustic Bilingual | Track A (`Cyberpunk Electronic`) |

Also confirm before firing: stage alias, English/Afrikaans lyric ratio, AI-disclosure policy, and written likeness/AI-training consent for the `[APPROVED_PORTRAIT_BASELINE]`.

### Shared lighting lock — copy into every generation settings panel
```text
Neutral 5000-5600K beauty key at 45 percent; #fb49b6 rim camera-left; #48e1fd and #2476f0 rim camera-right; 30-45 degree off-axis fill at 25 percent; strictly ONE halo ring transitioning #fb49b6 -> #9020ca -> #2476f0 behind head and shoulders; #03041d ground fading to #000000; #250533 nebula haze lower left; outer lens rim glint only with pupils and irises fully legible; 2.5 percent monochrome dither over dark gradients; no drop shadows, neon glow blooms only.
```

### Shared negative prompt — paste verbatim into the negative field of every block
```text
light theme, white background, light gray studio, daylight, sunset, warm amber wash, neon face paint, violet text, pink and cyan swapped sides, wrong polarity, missing eyeglasses, round eyeglasses, oversized glasses, opaque white lens reflection, full bushy beard, clean shaven, cheek scar, compass rose chest tattoo, hoop earrings, hospital gown, oxygen cannula, extra fingers, extra hands, fused fingers, melting microphone, distorted synth keys, cartoon eyes, mascot, emoji, exclamation mark, drop shadow, double halo, angel wings, religious iconography, illegible eyes, anime cel shading, lowercase AN3S, ANES, An3s, A.N.3.S
```

### Seed & reference strategy
| Order | Packet | Seed | Reference image to upload | Reference weight | Gate |
| --- | --- | --- | --- | --- | --- |
| 1 | RP-01 | `3003` | `[APPROVED_PORTRAIT_BASELINE]` + `[PARENT_KEY_VISUAL]` | `1.0` | Anchor sign-off: glasses, goatee, pink-left / cyan-right, one halo, neutral skin |
| 2 | RP-02 | `3004` | RP-01 approved output + `raster/turnaround-blueprint-16x9.png` | `0.75` | Same face and wardrobe in all 6 columns |
| 3 | RP-03 | `3006` | RP-01 + RP-02B | `0.75` | Glasses and goatee identical in all 12 cells |
| 4 | RP-05 | `3008` | RP-01; composite official wordmark at export | `0.75` | 64x64 thumbnail legibility |
| 5 | RP-02B | `3005` | RP-01 + RP-02 | `0.75` | Lens glare control, temple alignment |
| 6 | RP-04 | `3007` | RP-01 + RP-02 | `0.75` | WD-01..WD-05 face parity |
| 7 | RP-06 | `3009` | RP-01 | `0.75` | Center 720x960 clear, loop seamless |
| 8 | RP-07A / RP-07B | `3010` / `3011` | RP-01 (A) / none (B) | `0.75` / n/a | Title legible at 320x180; B has zero baked-in text |
| 9 | RP-09 | `3012` | `svg/companion-entity-blueprint.svg` | n/a | Rigid prop geometry |

Trigger token for every human-portrait prompt: `AN3SM_PERSONA`.
Never upload the three attached off-palette session ZIPs as style references.

---

## SECTION A — Canonical Render Packets (fire in this exact order)

### RP-01 — Tier 1 Canonical Character Anchor Portrait
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `1:1`, `3000x3000` (+ `1024x1024` reference copy) · **Seed:** `3003` · **Reference weight:** `1.0`
- **Reference slots:** `[APPROVED_PORTRAIT_BASELINE]` for likeness, glasses, beard and hair only; `[PARENT_KEY_VISUAL]` for starfield, nebula and polarity only.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, EXPR_NEUTRAL_AUTHORITY, WARDROBE_WD01_STAGE_ARCHITECTURAL_JACKET, adult South African man, warm-light natural skin, calm commanding presence, dark brown short-sided neatly swept-back hair, thin dark rectangular eyeglasses with low-profile keyhole bridge, neatly trimmed mustache connected to compact goatee framing light-stubble cheeks, composed focused direct eye contact, 85mm head-and-shoulders portrait, single pink-to-violet-to-blue halo ring behind head and shoulders, #fb49b6 rim camera-left, #48e1fd and #2476f0 rim camera-right, neutral 5000-5600K beauty key at 45 percent, 30-45 degree off-axis fill at 25 percent, #03041d ground fading to #000000, #250533 nebula haze lower left, pink lower-left smoke, electric blue right smoke, pinpoint stars, upper-right streaks, upper-left #48e1fd circuit traces, outer lens rim glint only with pupils and irises fully legible, 2.5 percent monochrome dither over dark gradients, restrained neon bloom, pore-level skin detail, no drop shadows, reserved clean top slot for locked parent wordmark and additive MUSIC descriptor
```
**NEGATIVE PROMPT:** Shared negative block above.
**GATE:** approving this image unlocks RP-02 through RP-09. Sign off glasses shape, goatee geometry, skin tone, pink-left / cyan-right polarity and single halo before proceeding.

---

### RP-02 — Full-Body Orthographic 6-View Turnaround Sheet
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1920x1080` · **Seed:** `3004` (locked all 6 columns) · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]` + `raster/turnaround-blueprint-16x9.png` as exact guide overlay.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, orthographic six-view turnaround sheet on dark #03041d ground, columns labeled FRONT, 3/4 LEFT, LEFT PROFILE, BACK, RIGHT PROFILE, 3/4 RIGHT, identical 7.8-head height with ten thin #d0ccd852 horizontal guides at head top, eye line, chin, shoulders, chest, waist, hips, knees, ankles and feet, WARDROBE_WD01_STAGE_ARCHITECTURAL_JACKET identically across all six views, concealed pink left-seam and cyan right-seam light piping, subtle glowing numeral 3 lapel pin, architectural blazer center seam and small pink numeral 3 tab on back view only, thin dark rectangular eyeglasses with temple alignment visible, neatly trimmed mustache and compact goatee, dark brown short-sided swept-back hair, weighted stance one foot forward 6 degrees, 85mm equivalent, neutral 5000-5600K studio key, #fb49b6 rim camera-left, #48e1fd rim camera-right, single halo arc behind the front view only, no invented back illustration, 2.5 percent monochrome dither, restrained neon bloom, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `mismatched views, different face per column, different wardrobe per column, white or light gray background, overlapping figures, extra limbs`.

---

### RP-02B — Head & Shoulders Close-Up Turnaround
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1920x1080` · **Seed:** `3005` · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]`, `[RP-02_TURNAROUND]`.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, head-and-shoulders four-view close-up sheet FRONT, 3/4 LEFT, LEFT PROFILE, RIGHT PROFILE on deep-space #03041d, thin #d0ccd852 guides for eyeglass temple alignment, ear shape, hairline fade, beard cheek line and collar fit, thin dark rectangular eyeglasses 140mm width 2.2mm rim brushed gunmetal low-profile keyhole bridge, neatly trimmed mustache connected to compact goatee framing light-stubble cheeks, dark brown short-sided swept-back hair, 85mm, neutral 5000-5600K beauty key at 45 percent, #fb49b6 rim camera-left, #48e1fd rim camera-right, 30-45 degree off-axis fill at 25 percent, outer lens rim glint only, irises and pupils fully legible, 2.5 percent monochrome dither, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `opaque lenses, lens white-out, mismatched eyeglass shape, inconsistent beard line`.

---

### RP-03 — 12-Expression Portrait Grid (4x3)
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1920x1080` · **Seed:** `3006` · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]`, `[RP-02B_CLOSEUP]`.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, 4x3 expression portrait grid on deep-space #03041d with #d0ccd852 hairline cell dividers, twelve labeled bust portraits of the exact same man: 01 Neutral Authority, 02 Studio Focus, 03 Mid-Verse Narrative, 04 Chorus Intensity, 05 Pre-Drop Calm, 06 Crowd-Drop Release, 07 Reflective Acoustic Vulnerability, 08 Whisper Intimate, 09 Unfiltered Studio Laugh, 10 Glasses-Glint Calculation with horizontal neon outer-rim streak and 70 percent clear lens, 11 Chaos Glitch High Energy, 12 Mentor Keynote Bridge, thin dark rectangular eyeglasses and trimmed mustache plus compact goatee identical in all twelve cells, #fb49b6 rim camera-left, #48e1fd rim camera-right, neutral 5000-5600K beauty key preserving natural skin tone, no cell with swapped polarity, 2.5 percent monochrome dither, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `inconsistent identity between cells, changed eyewear, missing goatee, cartoon expressions, duplicate eyes, motion blur across all cells`.

---

### RP-04 — 5-Wardrobe Loadout Comparison Sheet
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1920x1080` · **Seed:** `3007` · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]`, `[RP-02_TURNAROUND]`.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, five-column loadout comparison sheet on deep-space #03041d with #d0ccd852 dividers and labels, identical face hair eyeglasses and trimmed goatee in all five columns: WD-01 STAGE HEADLINER matte obsidian architectural jacket with concealed pink left-seam and cyan right-seam light piping and subtle glowing numeral 3 lapel pin, WD-02 STUDIO ARCHITECT dark utility overshirt with open-back headphones pink left ring cyan right ring, WD-03 STREET EDITORIAL tailored dark trench or bomber over knitwear with subtle circuit-embossed fabric texture, WD-04 ACOUSTIC RAW charcoal knit rolled-sleeve shirt with reduced neon rim intensity and warmer natural skin fill, WD-05 EXECUTIVE CROSSOVER dark navy tailored blazer with open-collar crisp light-blue dress shirt and single halo at 50 percent opacity, 85mm, neutral 5000-5600K beauty key, #fb49b6 rim camera-left, #48e1fd rim camera-right, 2.5 percent monochrome dither, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `white suits, random neon patches, chains, studs, changed face or hair across columns, daylight`.

---

### RP-05 — Flagship 1:1 Release Artwork Master (Photoreal)
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `1:1`, `3000x3000` · **Seed:** `3008` · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]`; composite `assets/brand/Logos/an3s-wordmark.svg` in the reserved top slot at export. Do **not** generate AN3S lettering inside the model.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, EXPR_NEUTRAL_AUTHORITY, WARDROBE_WD01_STAGE_ARCHITECTURAL_JACKET, thin dark rectangular eyeglasses, neatly trimmed mustache and compact goatee, dark brown short-sided swept-back hair, warm-light adult South African man, calm commanding presence, 85mm portrait, subject centered within a single pink-to-violet-to-blue neon halo ring, #fb49b6 rim camera-left, #48e1fd and #2476f0 rim camera-right, neutral 5000-5600K beauty key at 45 percent, 30-45 degree off-axis fill at 25 percent, #03041d ground fading to #000000 with #250533 nebula haze lower left, pink smoke lower left, electric blue smoke right, pinpoint stars, upper-right streaks, upper-left #48e1fd circuit traces, flat bold rounded graphic blocks pink vertical left and cyan square right with violet pill bridge over blue block and concentric black halo arcs, reserved clean top slot for locked parent AN3S wordmark and additive MUSIC descriptor, Chaos Gap title band reading SIGNAL, CHAOS, SYNTHESIS. with AN3SM-001, 124 BPM, D MINOR, Cyberpunk Electronic, 2.5 percent monochrome dither, outer lens rim glint only with pupils and irises legible, crisp recognition at 64x64, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `crowded composition, illegible small title, decorative border, mockup frame, text artifacts, misspelled AN3S`.

---

### RP-06 — Spotify Canvas / Vertical Stage Loop Keyframe
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `9:16`, `1080x1920`, 3-8s seamless loop · **Seed:** `3009` · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]`, `svg/companion-entity-blueprint.svg` for polarity reference.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER2_SEMI_REAL_NEON_GRAPHIC, seamless 5 second vertical music loop, 9:16, upper 180px clean slot for locked AN3S-Music lockup, center 720x960 zone kept visually clear of player chrome with only soft starfield and #250533 nebula haze, lower waveform strip with #fb49b6 played bars transitioning to #48e1fd buffered bars and #ffffff Chaos Gap playhead, single pink-to-violet-to-blue halo ring breathing at 1/4 beat of 124 BPM, slow 3 percent orbital camera arc, #fb49b6 rim camera-left, #48e1fd and #2476f0 rim camera-right, #03041d ground fading to #000000, upper-right star streaks, upper-left #48e1fd circuit pulse, thin dark rectangular eyeglasses and trimmed mustache plus compact goatee preserved, no flash above 2 Hz, 2.5 percent monochrome dither, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `text in center safe zone, strobe, white flash, scrolling lyrics, busy background, chroma aberration on face`.

---

### RP-07A — YouTube Thumbnail (16:9)
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1280x720` · **Seed:** `3010` · **Reference weight:** `0.75`
- **Reference slots:** `[RP-01_ANCHOR]`.

**POSITIVE PROMPT**
```text
AN3SM_PERSONA, TIER2_SEMI_REAL_NEON_GRAPHIC, EXPR_CHORUS_INTENSITY, WARDROBE_WD01_STAGE_ARCHITECTURAL_JACKET, thin dark rectangular eyeglasses, neatly trimmed mustache and compact goatee, placed in the right third of a 16:9 composition, left third reserved deep-space #03041d negative space for SIGNAL, CHAOS, SYNTHESIS. in Montserrat 700 uppercase #ffffff with one #f589d7 emphasized word, 85mm, single pink-to-violet-to-blue halo ring behind head and shoulders, #fb49b6 rim camera-left, #48e1fd and #2476f0 rim camera-right, stage-wall blue glow right, deep-space starfield, #250533 nebula lower left, pink lower-left smoke, 2.5 percent monochrome dither, high contrast at 320x180, Cyberpunk Electronic, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `subject centered over title, unreadable title, clickbait arrows, red yellow boxes, emoji, exclamation mark, crowded composition`.

---

### RP-07B — Lyric Video Low-Density Visual Backdrop (16:9)
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1920x1080` · **Seed:** `3011` · **Reference weight:** none (no human face)

**POSITIVE PROMPT**
```text
Low-density AN3S-Music Neon Night lyric video backdrop on deep-space #03041d fading to #000000, central 900x420 zone completely clear of objects, figures and bright light for #ffffff Montserrat 700 subtitle text, subtle #250533 nebula haze lower left, soft #fb49b6 left smoke and #2476f0 right smoke at low opacity, sparse pinpoint stars, thin single pink-to-violet-to-blue halo arc in upper background well above subtitle zone, upper-left #48e1fd circuit traces pulsing on 124 BPM transients, sparse bottom waveform bars in #fb49b6 and #48e1fd, 2.5 percent monochrome dither to prevent H.264 banding, no flash above 2 Hz, no human face, no logos, no words in image, Tier 2 semi-real neon-graphic, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `busy center, bright center light, baked-in lyrics, watermark, stock photo, daylight, high frequency flicker above 2 Hz`.

---

### RP-09 — Signature Props & Gear Sheet
- **Status:** `[PENDING_RASTER_RENDER]` · **Aspect / resolution:** `16:9`, `1920x1080` · **Seed:** `3012` · **Reference weight:** n/a
- **Reference slots:** `svg/companion-entity-blueprint.svg` for geometry language.

**POSITIVE PROMPT**
```text
AN3S-Music orthographic signature props sheet on deep-space #03041d with #d0ccd852 dividers and six labeled panels: PR-01 modular analog synth unit with flat-top bevelled chassis and #fb49b6 left patch cables and #48e1fd right patch cables, PR-02 dual-ring condenser mic with #fb49b6 outer ring left and #48e1fd inner ring right on low-profile shock mount, PR-03 matte-black translucent controller keytar with #fb49b6 left trigger pad and #48e1fd right circuit trace, PR-04 engraved in-ear monitors #fb49b6 left shell #48e1fd right shell #03041d faceplate, PR-05 holographic vinyl disc 12-inch with concentric pink-to-blue halo arcs and 100mm #03041d center label, PR-06 compact cassette artifact #03041d shell gradient-neon spine #48e1fd window, rigid straight geometry, clean technical product rendering, 2.5 percent monochrome dither, no human face, no drop shadows
```
**NEGATIVE PROMPT:** Shared negative block + `melting microphone, warped keys, extra cables, bent vinyl, cartoon prop, daylight product shot`.

---

## SECTION B — Seven Reusable `[SLOT]` Templates

These are the same visual language with replaceable slots for later releases. Paste one block, replace `[SLOT]` values, and attach the same shared negative prompt.

### TPL-01 — Hero Album Cover (`1:1`, `3000x3000`)
```text
AN3SM_PERSONA, [WARDROBE], [EXPRESSION], thin dark rectangular eyeglasses, neatly trimmed mustache and compact goatee, dark brown swept-back short-sided hair, warm-light adult South African man, calm commanding presence, 85mm portrait, subject centered within a single pink-to-violet-to-blue neon halo ring, #fb49b6 rim camera-left and #48e1fd and #2476f0 rim camera-right, deep-space #03041d ground fading to #000000 with #250533 nebula haze lower left, pink smoke lower left, electric blue smoke right, pinpoint stars and upper-right streaks, upper-left #48e1fd circuit traces, flat bold rounded graphic blocks pink vertical left and cyan square right with violet pill bridge over blue block and concentric black halo arcs, reserved clean top slot for locked parent AN3S wordmark and additive MUSIC descriptor, Chaos Gap title band reading [RELEASE_TITLE] with [CATALOG_ID], [BPM] BPM, [KEY], [GENRE], 2.5 percent monochrome dither, crisp recognition at 64x64, photoreal Tier 1, no drop shadows
```

### TPL-02 — Orthographic Character Turnaround Sheet (`16:9`, `1920x1080`)
```text
AN3SM_PERSONA orthographic six-view turnaround sheet on deep-space #03041d, columns labeled FRONT, 3/4 LEFT, LEFT PROFILE, BACK, RIGHT PROFILE, 3/4 RIGHT, identical height with ten thin #d0ccd852 horizontal guides at head top, eye line, chin, shoulders, chest, waist, hips, knees, ankles and feet, 7.8 heads tall, [WARDROBE], thin dark rectangular eyeglasses with temple alignment visible, neatly trimmed mustache and compact goatee, dark brown swept-back hair, architectural blazer center seam and small pink numeral 3 tab on back view only, neutral 5000-5600K studio key with #fb49b6 left rim and #48e1fd right rim, single halo arc behind the front view only, camera 85mm equivalent, clean technical layout, no invented back illustration, Tier 1 photoreal
```

### TPL-03 — 12-Expression Portrait Grid (`16:9`, `1920x1080`)
```text
AN3SM_PERSONA 4x3 expression portrait grid on deep-space #03041d with #d0ccd852 hairline cell dividers, twelve labeled bust portraits of the exact same man: 01 Neutral Authority, 02 Studio Focus, 03 Mid-Verse Narrative, 04 Chorus Intensity, 05 Pre-Drop Calm, 06 Crowd-Drop Release, 07 Reflective Acoustic Vulnerability, 08 Whisper Intimate, 09 Unfiltered Studio Laugh, 10 Glasses-Glint Calculation with horizontal neon outer-rim streak and 70 percent clear lens, 11 Chaos Glitch High Energy, 12 Mentor Keynote Bridge, thin dark rectangular eyeglasses and trimmed mustache plus goatee identical in all twelve cells, [WARDROBE], #fb49b6 rim camera-left and #48e1fd rim camera-right, neutral 5000-5600K beauty key preserving natural skin tone, no cell shows swapped polarity, Tier 1 photoreal
```

### TPL-04 — Spotify Canvas Vertical Loop (`9:16`, `1080x1920`)
```text
AN3SM_PERSONA seamless [DURATION_S] second vertical music loop, 9:16, upper 180px clean slot for locked AN3S-Music lockup, center 720x960 zone kept visually clear of player chrome with only soft starfield and nebula haze, lower waveform strip with #fb49b6 played bars transitioning to #48e1fd buffered bars and #ffffff Chaos Gap playhead, single pink-to-violet-to-blue halo ring breathing at 1/4 beat of [BPM] BPM, slow 3 percent orbital camera arc, #fb49b6 rim camera-left and #48e1fd and #2476f0 rim camera-right, deep-space #03041d to #000000 ground, #250533 nebula lower left, upper-right star streaks, upper-left #48e1fd circuit pulse, no flash above 2 Hz, 2.5 percent monochrome dither, Tier 2 semi-real neon-graphic
```

### TPL-05 — YouTube Music-Video Keyframe / Thumbnail (`16:9`, `1280x720`)
```text
AN3SM_PERSONA [EXPRESSION], [WARDROBE], placed in the right third of a 16:9 composition, left third reserved deep-space #03041d negative space for [RELEASE_TITLE] in Montserrat 700 uppercase #ffffff with one #f589d7 emphasized word, thin dark rectangular eyeglasses, trimmed mustache and compact goatee, 85mm, single pink-to-violet-to-blue halo ring behind head and shoulders, #fb49b6 rim camera-left and #48e1fd and #2476f0 rim camera-right, stage-wall blue glow right, deep-space starfield, pink lower-left smoke, 2.5 percent monochrome dither, high contrast at 320x180, [GENRE], Tier 2 semi-real neon-graphic
```

### TPL-06 — Lyric Video Visual Backdrop (`16:9`, `1920x1080`)
```text
Low-density AN3S-Music Neon Night lyric video backdrop on deep-space #03041d fading to #000000, central 900x420 zone completely clear of objects, figures and bright light for white Montserrat 700 subtitle text, subtle #250533 nebula haze lower left, soft #fb49b6 left smoke and #2476f0 right smoke at low opacity, sparse pinpoint stars, thin single pink-to-violet-to-blue halo arc in upper background well above subtitle zone, upper-left #48e1fd circuit traces pulsing on [BPM] BPM transients, sparse bottom waveform bars in #fb49b6 and #48e1fd, 2.5 percent monochrome dither to prevent H.264 banding, no human face, no logos, no words in image, Tier 2
```

### TPL-07 — Acoustic / Companion-Entity Instrumental Cover (`1:1`, `3000x3000`)
```text
AN3S-Music 3-Core Companion Entity instrumental cover, 1:1, NO HUMAN FACE, minimal floating octahedral geometric core in #080a24 housing a flat-top bevelled numeral 3 neon outline derived from #fb49b6 left and #48e1fd right with #9020ca midpoint only, single pink-to-violet-to-blue halo ring behind core, six floating #48e1fd circuit nodes, sparse bottom equalizer bars transitioning #fb49b6 through #d395f0 to #48e1fd, deep-space #03041d ground fading to #000000, #250533 nebula lower left, pinpoint stars, upper-right streaks, reserved top slot for locked parent AN3S wordmark and additive MUSIC descriptor, Chaos Gap band with [RELEASE_TITLE] and [CATALOG_ID], [BPM] BPM, [KEY], [GENRE], 2.5 percent monochrome dither, crisp at 64x64, no cartoon eyes, no mascot
```

Every template uses the shared negative prompt from Section 0, the shared lighting lock, and the seed/reference row of its matching RP packet.

---

## 8. Browser control — direct answer

**Can I control browsers?** Yes, browser automation tools are available in this session (`browse` namespace): navigate, click, fill forms, upload local reference images, scroll, screenshot, run page JavaScript, and hand off a login or 2FA step to you.

**Is a browser connected right now?** No. Status check returned `connected: false`, `pairingState: paired-offline`, zero active tabs. So I cannot open or drive your image-generation site until you connect it.

**What to do next if you want me to generate the images through a web tool:**
1. Open the browser profile with the `browse` extension enabled and log into your image generator (for example the web UI you plan to use). If a login or 2FA wall appears, I will call `handoff` and you complete it.
2. Send me the URL (or just say "browser ready") and confirm which slots in Section 0 to use.
3. I will drive the UI: paste the RP-01 prompt, upload `[APPROVED_PORTRAIT_BASELINE]` and `[PARENT_KEY_VISUAL]`, set `1:1` / `3000x3000` / seed `3003`, generate, screenshot the result for your sign-off, then save the approved PNG into `an3s-music-design-system/raster/` and audit its colours before firing RP-02, RP-03, RP-05 and Wave 2.

If you prefer to run the generator yourself, this document is the complete prompt packet — copy one block at a time, with no other file needed. Machine-readable equivalents: `tokens/ai-prompts.json` and `docs/11-render-packets.md`.
