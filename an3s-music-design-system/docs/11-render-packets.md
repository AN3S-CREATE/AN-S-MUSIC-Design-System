# 11 — Class A Photoreal Render Packets `[PENDING_RASTER_RENDER]`

**Tool-availability declaration:** No image-generation tool is available in this session. No photoreal Class A image has been generated or claimed. Every packet below is execution-ready with zero edits required. Procedural token-locked rasters that *were* created are listed separately in `09-asset-manifest.md`.

**Shared lighting lock (all packets):** Neutral 5000-5600K beauty key at 45 percent; `#fb49b6` rim camera-left; `#48e1fd` and `#2476f0` rim camera-right; 30-45 degree off-axis fill at 25 percent; strictly ONE halo ring transitioning `#fb49b6` -> `#9020ca` -> `#2476f0`; `#03041d` ground fading to `#000000`; `#250533` nebula haze lower left; outer lens rim glint only with pupils and irises fully legible; 2.5 percent monochrome dither over dark gradients.

**Shared negative block (all packets):** `light theme, white background, light gray studio, daylight, sunset, warm amber wash, neon face paint, violet text, pink and cyan swapped sides, wrong polarity, missing eyeglasses, round eyeglasses, oversized glasses, opaque white lens reflection, full bushy beard, clean shaven, cheek scar, compass rose chest tattoo, hoop earrings, hospital gown, oxygen cannula, extra fingers, extra hands, fused fingers, melting microphone, distorted synth keys, cartoon eyes, mascot, emoji, exclamation mark, drop shadow, double halo, angel wings, religious iconography, illegible eyes, anime cel shading, lowercase AN3S, ANES, An3s, A.N.3.S`

**Seed strategy (all packets):** Fixed family seed `3003` for the anchor; derive deterministic child seeds `3003 + packet index` inside a matched set. Never vary seed within a turnaround or expression set. Reference weight `0.75` against approved RP-01 anchor once locked; reference weight `1.0` for RP-01 itself against the approved founder portrait baseline (consent-gated).

---

## RP-01 — Tier 1 Canonical Character Anchor Portrait
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `1:1`, `3000x3000` (master), `1024x1024` (reference copy)
- **Reference slots:** `[APPROVED_PORTRAIT_BASELINE]` for likeness, glasses, beard and hair only; `[PARENT_KEY_VISUAL]` for starfield/nebula/polarity only. Never use attached off-palette session boards as style reference.
- **Positive prompt:** `AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, EXPR_NEUTRAL_AUTHORITY, WARDROBE_WD01_STAGE_ARCHITECTURAL_JACKET, adult South African man, warm-light natural skin, calm commanding presence, dark brown short-sided neatly swept-back hair, thin dark rectangular eyeglasses with low-profile keyhole bridge, neatly trimmed mustache connected to compact goatee framing light-stubble cheeks, composed focused direct eye contact, 85mm head-and-shoulders portrait, single pink-to-violet-to-blue halo ring behind head and shoulders, #fb49b6 rim camera-left, #48e1fd and #2476f0 rim camera-right, neutral 5000-5600K beauty key, #03041d ground fading to #000000, #250533 nebula haze lower left, pink lower-left smoke, electric blue right smoke, pinpoint stars, upper-right streaks, upper-left #48e1fd circuit traces, 2.5 percent monochrome dither, restrained neon bloom, pore-level skin detail, outer lens rim glint only, pupils and irises fully legible`
- **Lighting lock:** Shared lock above.
- **Seed:** `3003`. **Reference weight:** `1.0`.
- **Negative prompt:** Shared negative block above.
- **Gate:** Face, rectangular eyeglasses, trimmed goatee, pink-left/cyan-right polarity, single halo and neutral skin tone must be signed off before RP-02 through RP-09 are fired.

## RP-02 — Full-Body Orthographic 6-View Turnaround Sheet
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `16:9`, `1920x1080`
- **Reference slots:** `[RP-01_ANCHOR]` locked identity; `raster/turnaround-blueprint-16x9.png` as exact composition and guide overlay.
- **Positive prompt:** `AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, orthographic six-view turnaround on dark #03041d ground, columns FRONT, 3/4 LEFT, LEFT PROFILE, BACK, RIGHT PROFILE, 3/4 RIGHT, identical 7.8-head height with ten thin #d0ccd852 horizontal guides at head top, eye line, chin, shoulders, chest, waist, hips, knees, ankles and feet, WARDROBE_WD01_STAGE_ARCHITECTURAL_JACKET consistently across all six views, concealed pink left-seam and cyan right-seam light piping, subtle glowing numeral 3 lapel pin, architectural blazer center seam and small pink numeral 3 tab on back view only, thin dark rectangular eyeglasses with temple alignment, trimmed mustache and compact goatee, dark brown swept-back hair, weighted stance one foot forward 6 degrees, 85mm equivalent, neutral 5000-5600K studio key with #fb49b6 left rim and #48e1fd right rim, single halo arc behind front view only, no invented back illustration, 2.5 percent monochrome dither`
- **Lighting lock:** Shared lock; studio-neutral variant with preserved dual rim.
- **Seed:** `3004` (locked across all six columns). **Reference weight:** `0.75` to RP-01.
- **Negative prompt:** Shared negative block + `mismatched views, different face per column, different wardrobe per column, white or light gray background, overlapping figures, extra limbs`.

## RP-02B — Head & Shoulders Close-Up Turnaround
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `16:9`, `1920x1080`
- **Reference slots:** `[RP-01_ANCHOR]`, `[RP-02_TURNAROUND]`.
- **Positive prompt:** `AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, head-and-shoulders 4-view close-up sheet FRONT, 3/4 LEFT, LEFT PROFILE, RIGHT PROFILE on deep-space #03041d, thin #d0ccd852 guides for glasses temple alignment, ear shape, hairline fade, beard cheek line and collar fit, thin dark rectangular eyeglasses 140mm width 2.2mm rim brushed gunmetal, neatly trimmed mustache and compact goatee framing light-stubble cheeks, dark brown short-sided swept-back hair, 85mm, neutral 5000-5600K key, #fb49b6 left rim, #48e1fd right rim, outer lens rim glint only, irises and pupils fully legible, 2.5 percent monochrome dither`
- **Lighting lock:** Shared lock. **Seed:** `3005`. **Reference weight:** `0.75`.
- **Negative prompt:** Shared negative block + `opaque lenses, lens white-out, mismatched eyeglass shape, inconsistent beard line`.

## RP-03 — 12-Expression Portrait Grid (4x3)
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `16:9`, `1920x1080`
- **Reference slots:** `[RP-01_ANCHOR]`, `[RP-02B_CLOSEUP]`.
- **Positive prompt:** `AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, 4x3 expression portrait grid on deep-space #03041d with #d0ccd852 hairline cell dividers, twelve labeled busts of the exact same man: 01 Neutral Authority, 02 Studio Focus, 03 Mid-Verse Narrative, 04 Chorus Intensity, 05 Pre-Drop Calm, 06 Crowd-Drop Release, 07 Reflective Acoustic Vulnerability, 08 Whisper Intimate, 09 Unfiltered Studio Laugh, 10 Glasses-Glint Calculation with horizontal neon outer-rim streak and 70 percent clear lens, 11 Chaos Glitch High Energy, 12 Mentor Keynote Bridge, thin dark rectangular eyeglasses and trimmed mustache plus goatee identical in all twelve cells, #fb49b6 camera-left rim and #48e1fd camera-right rim, neutral 5000-5600K beauty key, no cell with swapped polarity, 2.5 percent monochrome dither`
- **Lighting lock:** Shared lock; EX-07 acoustic variant -35 percent neon, EX-12 executive halo 50 percent.
- **Seed:** `3006`. **Reference weight:** `0.75`.
- **Negative prompt:** Shared negative block + `inconsistent identity between cells, changed eyewear, missing goatee, cartoon expressions, duplicate eyes, motion blur across all cells`.

## RP-04 — 5-Wardrobe Loadout Comparison Sheet
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `16:9`, `1920x1080`
- **Reference slots:** `[RP-01_ANCHOR]`, `[RP-02_TURNAROUND]`.
- **Positive prompt:** `AN3SM_PERSONA, TIER1_PHOTOREAL_DIGITAL_TWIN, five-column loadout comparison sheet on deep-space #03041d with #d0ccd852 dividers and labels WD-01 STAGE HEADLINER matte obsidian architectural jacket with concealed pink left-seam and cyan right-seam light piping and subtle glowing numeral 3 lapel pin, WD-02 STUDIO ARCHITECT dark utility overshirt with open-back headphones pink left ring cyan right ring, WD-03 STREET EDITORIAL tailored dark trench or bomber over knitwear with subtle circuit-embossed texture, WD-04 ACOUSTIC RAW charcoal knit rolled-sleeve shirt with reduced neon rim and warmer natural fill, WD-05 EXECUTIVE CROSSOVER dark navy tailored blazer with open-collar light-blue dress shirt and halo at 50 percent opacity, identical face, thin dark rectangular eyeglasses and trimmed goatee in all five columns, 85mm, 5000-5600K beauty key, #fb49b6 camera-left rim and #48e1fd camera-right rim, 2.5 percent monochrome dither`
- **Lighting lock:** Shared lock with per-tier intensity notes above.
- **Seed:** `3007`. **Reference weight:** `0.75`.
- **Negative prompt:** Shared negative block + `white suits, random neon patches, chains, studs, changed face or hair across columns, daylight`.

## RP-05 — Flagship 1:1 Release Artwork Master (Photoreal)
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `1:1`, `3000x3000`
- **Reference slots:** `[RP-01_ANCHOR]`; composite official `assets/brand/Logos/an3s-wordmark.svg` in reserved top slot at export. Do not generate AN3S lettering inside the model.
- **Positive prompt:** Exact `TPL-01` prompt from `tokens/ai-prompts.json` with `[RELEASE_TITLE]`, `[CATALOG_ID]`, `[BPM]`, `[KEY]`, `[GENRE]`, `[WARDROBE]` filled; reserve clean top slot for locked parent wordmark and additive MUSIC descriptor; photoreal Tier 1 anchor from RP-01; graphic-block left pink vertical and right cyan square with violet pill bridge over blue block and concentric black halo arcs; 64x64 legibility target; 2.5 percent monochrome dither.
- **Lighting lock:** Shared lock. **Seed:** `3008`. **Reference weight:** `0.75` to RP-01.
- **Timing:** Wave 1 priority after RP-01 and RP-02.
- **Negative prompt:** Shared negative block + `crowded composition, illegible small title, decorative border, mockup frame, text artifacts, misspelled AN3S`.

## RP-06 — Spotify Canvas / Vertical Stage Loop Keyframe
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `9:16`, `1080x1920`
- **Reference slots:** `[RP-01_ANCHOR]`; `svg/companion-entity-blueprint.svg` for polarity reference.
- **Positive prompt:** Exact `TPL-04` prompt from `tokens/ai-prompts.json` with `[DURATION_S]` and `[BPM]` filled; center 720x960 clear of critical content; lower waveform pink played to cyan buffered with white playhead; seamless 3-8s loop motion; halo 1/4-beat breathing below 2 Hz flash ceiling; 2.5 percent monochrome dither.
- **Lighting lock:** Shared lock. **Seed:** `3009`. **Reference weight:** `0.75`.
- **Negative prompt:** Shared negative block + `text in center safe zone, strobe, white flash, scrolling lyrics, busy background, chroma aberration on face`.

## RP-07 — YouTube Thumbnail & Lyric-Video Low-Density Backdrop
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `16:9`, `1280x720` (thumbnail) and `1920x1080` (backdrop)
- **Reference slots:** `[RP-01_ANCHOR]` for thumbnail; `svg/companion-entity-blueprint.svg` for backdrop polarity.
- **Positive prompts:** Exact `TPL-05` (thumbnail) and `TPL-06` (low-density backdrop) from `tokens/ai-prompts.json` with `[RELEASE_TITLE]`, `[BPM]`, `[GENRE]`, `[EXPRESSION]`, `[WARDROBE]` filled. Backdrop contains no human face, no baked-in lyrics and a completely clear central 900x420 subtitle zone.
- **Lighting lock:** Shared lock. **Seeds:** `3010` (thumbnail), `3011` (backdrop). **Reference weight:** `0.75`.
- **Negative prompts:** As specified per template plus shared negative block.

## RP-09 — Signature Props & Gear Sheet
- **Status:** `[PENDING_RASTER_RENDER]`
- **Aspect / resolution:** `16:9`, `1920x1080`
- **Reference slots:** `svg/companion-entity-blueprint.svg` for geometry language; `[RP-01_ANCHOR]` for hand scale only.
- **Positive prompt:** `AN3S-Music orthographic signature props sheet on deep-space #03041d with #d0ccd852 dividers and six labeled panels: PR-01 modular analog synth unit with flat-top bevelled chassis and pink left patch cables and cyan right patch cables, PR-02 dual-ring condenser mic with pink outer ring left and cyan inner ring right on low-profile shock mount, PR-03 matte-black translucent controller keytar with pink left trigger pad and cyan right circuit trace, PR-04 engraved in-ear monitors pink left shell cyan right shell deep-space faceplate, PR-05 holographic vinyl disc 12-inch with concentric pink-to-blue halo arcs and 100mm deep-space center label, PR-06 compact cassette artifact deep-space shell gradient-neon spine cyan window, rigid straight geometry, clean technical product rendering, 2.5 percent monochrome dither, no human face`
- **Lighting lock:** Shared lock (product studio variant). **Seed:** `3012`.
- **Negative prompt:** Shared negative block + `melting microphone, warped keys, extra cables, bent vinyl, cartoon prop, daylight product shot`.

## Wave order and queue status

| Wave | Packets | Status |
| --- | --- | --- |
| Wave 1 (identity lock) | RP-01, RP-02, RP-03, RP-05, 3-Core Companion (already created as blueprint + raster) | `RP-01 / RP-02 / RP-03 / RP-05 = QUEUED_NEXT_BATCH`; companion = `CREATED_RASTER` |
| Wave 2 (derivatives and platforms) | RP-02B, RP-04, RP-06, RP-07, RP-09 | `QUEUED_NEXT_BATCH` — fire only after RP-01 sign-off |
