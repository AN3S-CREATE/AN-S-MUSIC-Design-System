# 05 — Full Character Design System (Persona & Visual Continuity Bible)

Canonical machine-readable source: `tokens/character-bible.an3s-music.json`.
Trigger token for LoRA / image / video models: `AN3SM_PERSONA`.
No real-person identification, biographical facts or biometric claims. The persona is a fictionalised artist avatar anchored to an approved portrait baseline.

## 1. Baseline visual identity & canonical anchor

| Anchor | Locked specification |
| --- | --- |
| Subject | Adult South African man, calm commanding presence, warm-light skin tone |
| Hair | Dark brown, short on sides, neatly swept back or side-parted with slight natural volume on top; clean tapered fade; no curls, no wet tousled locks |
| Eyewear | Signature dark thin-framed rectangular eyeglasses, 140mm frame width, 2.2mm rim, low-profile keyhole bridge, brushed gunmetal, clear anti-reflective lenses; **critical recognition anchor** |
| Facial hair | Neatly trimmed mustache connected to compact goatee/chin beard framing light-stubble cheeks; **critical recognition anchor**; never full bushy beard or clean-shaven except labelled Era Variant |
| Baseline expression | Composed, focused, direct eye contact, subtle knowing intensity, no exaggerated grin |
| Signature lighting | `#fb49b6` rim camera-left, `#48e1fd` / `#2476f0` rim camera-right, neutral 5000-5600K beauty key, one pink-to-blue halo ring behind head and shoulders |
| Hard exclusions | Cheek scar, compass rose chest tattoo, hoop earrings, hospital gown, oxygen cannula, daylight washout, neon face paint, violet text, light studio ground |

**Anchor-first order:** Tier 1 Hero Portrait (`RP-01`) must be approved before turnaround, expressions, wardrobe, props, covers or video frames are generated. Every downstream render cites `RP-01` as identity reference and `AN3SM_PERSONA` as trigger token.

### Three stylization tiers

| Tier | Name | Head-to-body | Use | Shading | Line weight |
| --- | --- | --- | --- | --- | --- |
| 1 | Photoreal / Digital Twin | 7.5-8 heads | Flagship covers, press kits, keynote-to-concert crossovers, realism videos | Physically plausible SSS, pore detail, restrained bloom, 85mm equivalent | None; photographic edges |
| 2 | Stylized Semi-Real / Neon-Graphic | 7-7.5 heads | Lyric videos, storyboards, merch, YouTube thumbnails, Canvas loops | Clean planes, restrained rim bloom | Selective 2px two-tone accents only |
| 3 | Low-Detail Silhouette / Iconic Avatar | Bust only | Favicons, 48-64px DSP thumbnails, enamel pins, LED backdrops | Flat deep-space silhouette with pink-left / cyan-right rim cuts | Eyeglasses negative-space cut |

Created Tier 3 assets: `svg/tier3-character-silhouette.svg`, `raster/tier3-silhouette-1x1.png`.

### Optional companion — Harmonic Drone / "3"-Core Familiar

Minimal floating geometric neon companion for instrumental and AI-experimental tracks where a human face should not appear. Derived from the flat-top bevelled numeral `3` and cyan circuit nodes inside an octahedral core with a single halo arc. No cartoon eyes, no mascot clichés, no second halo.

Created assets: `svg/companion-entity-blueprint.svg`, `raster/companion-entity-1x1.png`.

## 2. Anatomy, proportions and silhouette engineering

- Tier 1: 7.8 heads total (range 7.5-8). Tier 2: 7.2 heads (range 7-7.5), heroic posture.
- Camera: 85mm equivalent for all character portraits and turnarounds; avoids nose distortion.
- Landmarks (fraction from feet): head top `1.000`, eye line `0.945`, chin `0.872`, shoulders `0.818`, chest `0.735`, waist `0.615`, hips `0.530`, knees `0.285`, ankles `0.055`, feet `0.000`.
- Silhouette landmarks: swept hair contour, square shoulder line with blazer collar pop, rectangular glasses bridge and temple, trimmed mustache and compact goatee chin geometry, single halo framing, weighted stance with one foot forward by 6 degrees.

**3-second / 48px silhouette test:** Flatten to solid black and to neon-rim outline. Five features must remain legible at 64x64: rectangular eyeglasses, compact goatee, swept hair contour, blazer collar, single halo arc. If any disappear, increase rim cut contrast before shipping.

**Posture rules:** Weighted stance, neutral spine, shoulders level or 4-8 degrees angled. Hands limited to conductor precision, mixing-board focus, controlled mic grip or contemplative chin rest. Never hunched, clumsy or generic stock pop-star pose.

## 3. Orthographic turnaround & reference sheet specs

| Sheet | Aspect / target | Grid | Camera / lighting | Status |
| --- | --- | --- | --- | --- |
| Full-body 6-view A-pose | 16:9 / 1920x1080 | Front, 3/4 Left, Left Profile, Back, Right Profile, 3/4 Right; 10 named horizontal guides | 85mm, neutral 5000-5600K studio key + dual pink/cyan rim | `raster/turnaround-blueprint-16x9.png` geometric lock `CREATED_RASTER`; photoreal `RP-02 [PENDING_RASTER_RENDER]` |
| Head & shoulders close-up | 16:9 / 1920x1080 | Glasses temple alignment, ear shape, hairline fade, beard cheek line, neck/collar fit | 85mm, controlled off-axis fill | `RP-02B [PENDING_RASTER_RENDER]` |
| Hands, eyewear and props | 16:9 / 1920x1080 | Orthographic hand gestures, glasses bridge, PR-01..PR-06 | 85mm neutral key | `RP-09 [PENDING_RASTER_RENDER]` |

Back detail: architectural blazer center seam with a small pink `3` seam tab only; no invented large back illustration, no wings, no hidden tattoo.

## 4. Twelve canonical expressions & viseme guide

| ID | Expression | Song context | Brow / eye / mouth geometry | Glasses glint & lighting shift | Do / Don't |
| --- | --- | --- | --- | --- | --- |
| EX-01 | Neutral Authority | Flagship baseline | Level brows, direct gaze, closed relaxed lips, square jaw | Balanced 1:1 pink-left / cyan-right rim | Hold stillness; no grin |
| EX-02 | Studio Focus | Console B-roll | Eyes slightly narrowed, head down 8-12°, lips neutral | Cyan rim +10%, lower rim glint | Eyes visible; no opaque lens |
| EX-03 | Mid-Verse Narrative | Verse lyric video | Relaxed parting lips, engaged eyes, brow lift 2mm | Pink leads 1.2:1 | Match viseme to phoneme; no over-articulation |
| EX-04 | Chorus Intensity | Peak melodic hook | Elevated brow tension, strong jaw, lips open 8-12mm | Both rims +15%, 1/4-beat halo pulse | Commanding; no distorted shout |
| EX-05 | Pre-Drop Calm | Chaos Gap silence | Complete stillness, deep stare, closed lips | Rims -20%, halo to hairline | Hold tension; no strobe |
| EX-06 | Crowd-Drop Release | Rare stage drop | Subtle asymmetric smirk, genuine eye lift | Pink-to-cyan stage-wall sweep | Maximum once per video; no wide teeth grin |
| EX-07 | Reflective / Acoustic Vulnerability | Stripped-back tier | Softened gaze 15° off-camera, relaxed lower lids | Neon rim -35%, 5000K key dominant | Keep glasses and goatee; no daylight |
| EX-08 | Whisper / Intimate | Tight close-up | Lips nearly closed, brows level, direct gaze | Muted fill, cyan outer lens rim only | Crisp iris; no fogged lenses |
| EX-09 | Unfiltered Studio Laugh | BTS / vlog only | Eyes crinkled, open laugh, head tilt 10° | Neutral key, rims 50% | Glasses seat straight; never on covers |
| EX-10 | Glasses-Glint Calculation | Teasers, max 10% frames | Steady eyes behind horizontal lens streak | Pink-to-cyan streak upper outer rim | At least 70% of lens clear; no mirror lenses |
| EX-11 | Chaos Glitch / High Energy | Drop peaks only | Sharp 6° head tilt, brow tension, strong jaw | Motion-blurred rim trails, <2 Hz | Geometry intact; no duplicate eyes |
| EX-12 | Mentor / Keynote Bridge | Parent AN3S crossover | Open attentive brows, composed half-smile, squared collar | Balanced rim, halo 50% opacity | WD-05 wardrobe; no club smoke |

4x3 Expression Grid render packet: `RP-03 [PENDING_RASTER_RENDER]`.

### Viseme / mouth-shape guide

| Viseme | Phonemes | Mouth shape |
| --- | --- | --- |
| A | a, ah, æ | Open 14-18mm, jaw dropped, lips relaxed |
| E | e, ɛ, eɪ | Open 8-10mm, corners slightly widened |
| I | i, ɪ | Open 5-7mm, corners wide, teeth visible |
| O | o, ɔ, oʊ | Rounded 12-15mm vertical, lips pursed forward |
| U | u, ʊ | Tight rounded 6-9mm, lips forward |
| F/V | f, v | Lower lip tucked under upper teeth |
| M/B/P | m, b, p | Lips fully closed, bilabial press |
| L | l, ɫ | Open 6-8mm, tongue tip at alveolar ridge |
| Th | θ, ð | Tongue between teeth, jaw drop 4-6mm |
| Rest | silence, breath | Closed relaxed, neutral jaw |

Machine-readable mapping: `tokens/character-bible.an3s-music.json → visemeMap`; blendshape targets listed under `rig3D.blendshapes`.

## 5. Five wardrobe loadouts, PBR materials and signature props

| Tier | Name | Context | Garments and details |
| --- | --- | --- | --- |
| WD-01 | Flagship Stage / Headliner | Headliner shows, key art | Matte obsidian architectural jacket, tonal collared shirt or mock-neck, concealed pink left-seam / cyan right-seam light piping, subtle glowing `3` lapel pin, minimal rings |
| WD-02 | Studio / Architect | Production sessions | Structured dark utility overshirt or fitted tee/hoodie layer, open-back headphones with pink left ring and cyan right ring, wristwatch, console silhouette |
| WD-03 | Street / Promo / Editorial | Editorial, street promo, tour posters | Tailored dark trench or bomber over knitwear, subtle circuit-embossed fabric texture, clean dark leather boots or sneakers |
| WD-04 | Acoustic / Raw / Intimate | Acoustic sessions, ballads | Stripped-back charcoal/obsidian knit or rolled-sleeve shirt, neon rim -35%, warmer natural skin fill, no light piping |
| WD-05 | Executive Crossover | Parent AN3S keynote / advisory | Classic tailored dark navy blazer, open-collar crisp light-blue dress shirt echoing original founder portrait; no glow piping, halo 50% |

**PBR values** (full list in JSON `pbrMaterials`): matte wool-blend roughness 0.82 metallic 0; satin shirt roughness 0.48; brushed gunmetal eyewear roughness 0.32 metallic 0.85; iridescent carbon weave roughness 0.40; optical anti-reflective glass roughness 0.04 transmission 0.96 IOR 1.52; skin SSS radius `1.0, 0.35, 0.2` scale 0.12 roughness 0.45.

**Signature props:** PR-01 modular analog synth, PR-02 dual-ring condenser mic, PR-03 matte-black controller/keytar, PR-04 engraved in-ear monitors (pink left / cyan right), PR-05 holographic vinyl disc, PR-06 compact cassette artifact. Full geometry and polarity in JSON `signatureProps`. Never melt, warp or add extra cables.

5-wardrobe comparison sheet: `RP-04`; props sheet: `RP-09`.

## 6. Lighting, 3D rig and anti-drift rules

Lighting rig exact angles, Kelvin, ratios and glare control: Section 6 of `docs/04-motion-and-lighting.md`, `svg/key-light-diagram.svg`, JSON `lightingRig`.

**3D / real-time rig:** Blender 4.x, Unreal Engine 5, MetaHuman and Live2D compatible. LOD0 120k triangles (hero close-up), LOD1 48k (stage), LOD2 12k (mobile/Canvas), LOD3 2.5k (64px/LED instancing). 22 blendshapes including 10 visemes. 30-bone hierarchy listed in JSON `rig3D.boneHierarchy`. Physics: subtle hair top sweep spring, jacket hem damping 0.15, no cloth clipping through eyeglass temples. Neon Night studio HDRI with ACES filmic LUT, no daylight sky.

**Anti-drift controls** (full table in JSON `antiDriftTable` and `tokens/lora-caption-schema.json`):

| Failure | Prevention |
| --- | --- |
| Age drift | Adult 38-46 neutral presentation, anchor seed lock, reference weight 0.75 |
| Beard morphing | Trimmed mustache plus compact goatee in every positive prompt and caption |
| Glasses loss or shape change | Thin dark rectangular frame anchor in every caption and negative prompt; 64px glasses test |
| Pink/cyan swapped sides | Polarity lock string in every prompt; left/right pixel luminance check on delivery |
| Extra hands/fingers | Negative clause; hands out of frame or one of four approved gestures |
| Neon face paint / violet text | Explicit negative clause; violet restricted to halo midpoint and gradient |
| Melting mic / instrument | PR-01..PR-06 only; rigid straight geometry in negative prompt |
| Daylight / white ground | `deep-space` ground in every prompt; negative clause for white, daylight, light gray |

Master negative-prompt block: `tokens/character-bible.an3s-music.json → negativePromptMaster`.

## 7. Character evolution and collaborator rules

| Era | Strata years | Visual treatment |
| --- | --- | --- |
| ERA-0 | 2000-2022 | Parent AN3S executive identity; cyan `Est. 2003` tick on Strata |
| ERA-1 | 2023-2024 | Tier 1 portrait locked, single halo, WD-01 and WD-05, first catalog IDs |
| ERA-2 | 2025-2026 | Audio-reactive halo, 3-Core companion for instrumental tracks, AI disclosure badges |
| ERA-3+ | 2027 onward | Same identity anchors; wardrobe and production technique evolve, face and eyewear do not |

**Featured-artist rule:** Split dual-lighting 50/50 pink-left and cyan-right across the pair. One halo total, centered on the AN3S-Music persona; guest receives rim light only. Written likeness consent and AI training opt-in required before any guest digital twin; default to live photography for guests. If guest wardrobe conflicts with the dark/neon law, place them in a separate notched panel or framed portrait rather than recolouring their likeness.

## 8. Pipeline artifacts

- `tokens/lora-caption-schema.json` — trigger token, angle/lighting/wardrobe tags, directory structure, resolution ratios, caption examples.
- `tokens/ai-prompts.json` — 7 copy-paste prompt templates with `[SLOT]` variables.
- `docs/11-render-packets.md` — 9 execution-ready `[PENDING_RASTER_RENDER]` packets for photoreal Class A assets.
