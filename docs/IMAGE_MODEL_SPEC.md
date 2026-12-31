# Image-Model Specification — AN3S-MUSIC Character System (Copy-Paste)

This document is self-contained. Feed its rules plus the read-only images in `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample` to any multimodal image model. Do not use images from any other folder. Do not identify a real person or invent biographical facts. Do not publish or modify the source folder.

**Source:** `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`
**Files read:** all 29 PNGs in that folder (listed verbatim in `docs/CHARACTER_DESIGN_SYSTEM.md` § Ingest); 0 unreadable.
**Sheets to match:** `assets/sheets/palette.png`, `assets/sheets/character-01.png`, `assets/sheets/character-02.png`.

---

## Copy-paste master prompt

> Recreate the AN3S-MUSIC character system from the 29 PNGs in `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample` with zero drift. Two distinct adult male figures only: Character 01 (taller, long wavy near-black hair, blue eyes, full beard/moustache, diagonal healed scar on the camera-facing cheek, black leather jacket) and Character 02 (shorter, tight corkscrew curls with faded sides, small silver hoop earring, moustache + pointed goatee, compass-rose tattoo on left upper chest, silver ball chain with rectangular `AN3S` dog tag, dark bead bracelets). Use ONLY the exact HEX groups below. State the rule, then the visible evidence, for line weight, shading, light, surface finish and edges: no drawn character outlines; continuous photorealistic shading with pores, stubble, hair strands and wet specular glints; high-contrast three-point cinematic light with warm amber key, neon magenta/pink and cyan/blue rim, scene-dependent direction per named frame; matte-to-satin skin, semi-glossy pebbled leather, matte cotton/linen, polished silver, matte hospital cotton and coarse wool; soft photographic edge falloff and shallow depth of field. Use no cel shading, hatching, halftone, invented detail, invented expressions, or invented views. Keep every horizontal guide at its named landmark. Where a view or landmark is missing, write GAP and do not design a replacement. Sheet background: plain white or light gray.

---

## Frozen palette (identical to `assets/sheets/palette.png`)

All 46 values are **EXACT** lossless pixel samples from the cited source file and region. No quantisation, no averaging, no APPROXIMATE values. A swatch is a representative sample of a photographic gradient, not a flat fill.

### Primary / Brand Neon (observed in reference covers)

| Label | HEX | Exactness | Source file | Region |
| --- | --- | --- | --- | --- |
| Neon Pink — Title / Wordmark 3 | `#FC01A4` | EXACT | `Let Your Guard Down.png` | title brush stroke, (1250,380)-(1500,480) |
| Neon Pink — ECG Core | `#F80AC6` | EXACT | `Let Your Guard Down.png` | pink ECG waveform, (1200,690)-(1500,740) |
| Neon Pink — Wordmark 3 Alternate | `#F701A6` | EXACT | `Let Your Guard Down.png` | AN3S-MUSIC pink 3, (1080,40)-(1180,90) |
| Neon Pink — Hot Underline | `#FD0479` | EXACT | `Before Silence Takes Me.png` | pink title lettering |
| Cover White — Type / Engraving | `#FFFFFF` | EXACT | `Let Your Guard Down.png` | AN3S-MUSIC white letters, (900,40)-(1070,90) |
| Neon Cyan — Title Arc | `#00FFFF` | EXACT | `Before Silence Takes Me.png` | cyan curved underline arc |
| Signature / Tattoo Ink | `#000000` | EXACT | `Andries Handtekening Handtekeneng Sonder BG.png` | black ink strokes, 500x500 transparent-background graphic |

### Skin

| Label | HEX | Exactness | Source file | Region |
| --- | --- | --- | --- | --- |
| Character 01 Skin — Lit | `#C76141` | EXACT | `Let Your Guard Down.png` | forehead, (450,60)-(530,130) |
| Character 01 Skin — Midtone | `#BA5238` | EXACT | `Let Your Guard Down.png` | cheek, (380,250)-(450,310) |
| Character 01 Skin — Shadow | `#622C1E` | EXACT | `Let Your Guard Down.png` | lower cheek shadow, (300,280)-(370,340) |
| Character 01 Scar — Heated Rim | `#E16648` | EXACT | `Let Your Guard Down.png` | diagonal cheek scar, (420,285)-(480,320) |
| Character 01 Skin — Blue Neon Shift | `#C16869` | EXACT | `The Last Goodbye_ Between Us P.png` | cheek under blue hospital light, (300,560)-(400,650) |
| Character 02 Skin — Lit | `#EF8462` | EXACT | `Let Your Guard Down.png` | cheek highlight, (720,500)-(800,560) |
| Character 02 Skin — Midtone | `#E26F51` | EXACT | `Let Your Guard Down.png` | cheek midtone, (720,500)-(800,560) |
| Character 02 Skin — Shadow | `#A5453B` | EXACT | `Let Your Guard Down.png` | cheek/neck shadow, (720,500)-(800,560) |
| Character 02 Skin — Deep Shadow | `#3D1607` | EXACT | `Let Your Guard Down.png` | neck shadow, (560,610)-(640,680) |

### Hair

| Label | HEX | Exactness | Source file | Region |
| --- | --- | --- | --- | --- |
| Character 01 Hair — Warm Dark Strand | `#2D1917` | EXACT | `Let Your Guard Down.png` | wavy dark hair, (250,20)-(400,120) |
| Character 01 Hair — Brown Strand | `#39292D` | EXACT | `Let Your Guard Down.png` | wavy dark hair, (250,20)-(400,120) |
| Character 01 Hair — Magenta Rim | `#DF0984` | EXACT | `Let Your Guard Down.png` | upper-left hair rim, (130,0)-(220,110) |
| Character 02 Hair — Warm Dark Strand | `#481412` | EXACT | `Let Your Guard Down.png` | tight curls, (650,295)-(820,345) |
| Character 02 Hair — Pink Rim | `#E47690` | EXACT | `Let Your Guard Down.png` | curl rim light, (650,295)-(820,345) |
| Character 01 Hair — Cyan Rim | `#21E8FC` | EXACT | `The Last Goodbye_ Between Us P.png` | Character 01 cyan-lit hair rim, (60,540)-(180,650) |

### Clothing

| Label | HEX | Exactness | Source file | Region |
| --- | --- | --- | --- | --- |
| Black Leather — Base | `#0C0E1A` | EXACT | `Let Your Guard Down.png` | leather jacket shoulder, (60,420)-(170,530) |
| Black Leather — Blue Specular | `#0966AA` | EXACT | `Let Your Guard Down.png` | wet leather cyan-blue reflection, (100,375)-(150,410) |
| Black Hood — Magenta Rim | `#E60587` | EXACT | `Let Your Guard Down.png` | hood magenta rim, (20,320)-(100,380) |
| Black Cotton Shirt / Jersey | `#271C2B` | EXACT | `Let Your Guard Down.png` | Character 02 open black shirt, (420,740)-(510,860) |
| Charcoal Hoodie | `#36140F` | EXACT | `The Last Goodbye_ Between Us P.png` | Character 02 hoodie, (700,800)-(780,880) |
| White Linen — Warm Light | `#F8F8F8` | EXACT | `A Room That’s Yours Alone.png` | Character 02 white shirt under lamp light |
| White Fabric — Rain / Cool Shift | `#B4C6F3` | EXACT | `Rainlit Window Romance.png` | Character 02 open white linen shirt, (660,430)-(730,520) |
| White Tank — Cool Shift | `#C8DEFF` | EXACT | `Rainlit Window Romance.png` | Character 02 ribbed white tank, (800,490)-(870,560) |
| Dark Indigo Denim | `#12253D` | EXACT | `Rainlit Window Romance.png` | Character 02 jeans, (780,820)-(870,920) |
| Hospital Gown — Cool Light | `#98A7D1` | EXACT | `Rainlit Window Romance.png` | Character 01 hospital gown, (60,1000)-(180,1100) |
| Hospital Gown — Print Motif | `#323351` | EXACT | `The Last Goodbye_ Between Us P.png` | dark-blue dotted motif on gown, (20,900)-(180,1040) |
| Ribbed Charcoal Beanie | `#1F111C` | EXACT | `Still Here for You.png` | knit beanie, (130,420)-(380,650) |
| Plaid Blanket — Burgundy | `#4C201A` | EXACT | `Still Here for You.png` | wool plaid blanket, (100,700)-(500,950) |

### Accessory

| Label | HEX | Exactness | Source file | Region |
| --- | --- | --- | --- | --- |
| Silver Metal — Dog Tag / Chain | `#CCC7DA` | EXACT | `Let Your Guard Down.png` | dog tag face, (700,875)-(745,930) |
| Bead Bracelet — Dark | `#3C1715` | EXACT | `The Last Goodbye_ Between Us P.png` | bead bracelets, (690,950)-(770,1020) |
| Nasal Cannula — Clear Tube | `#A79CA1` | EXACT | `Rainlit Window Romance.png` | transparent oxygen tube, (250,390)-(340,460) |
| Armor Plate — Silver Highlight | `#F6F6F6` | EXACT | `Neon Rain_ Let Your Guard Down.png` | cracked shoulder armour, metallic highlight |

### Environmental

| Label | HEX | Exactness | Source file | Region |
| --- | --- | --- | --- | --- |
| Window Cyan Bokeh | `#00D4FD` | EXACT | `Rainlit Window Romance.png` | rain-window cyan light, (860,150)-(920,210) |
| Character 02 Magenta Rim (Rain) | `#F32AD0` | EXACT | `Rainlit Window Romance.png` | left shoulder neon rim, (550,420)-(610,520) |
| Lantern / Campfire Amber | `#FEA762` | EXACT | `A Room That’s Yours Alone.png` | warm lantern glow |
| Fire Gold | `#FEBF4A` | EXACT | `Sunset Campfire Victory-2.png` | campfire flame |
| Monitor ECG Green | `#00BD89` | EXACT | `Neon Hospital_ The Burden Between Us.png` | hospital monitor ECG trace |
| Awareness Ribbon Violet | `#760589` | EXACT | `Your Happiness Is My Victory-1.png` | violet ribbon, (900,1070)-(1060,1260) |
| Acoustic Guitar Wood | `#923410` | EXACT | `Sunset Campfire Victory-2.png` | guitar body, (620,620)-(940,950) |

**Light-driven shifts (same material, different light):** warm key skin `#C76141` / `#EF8462`; blue hospital cheek `#C16869`; deep shadow `#622C1E` / `#3D1607`; white linen warm `#F8F8F8` vs rain-cool `#B4C6F3` / `#C8DEFF` vs magenta rim `#F32AD0`; black leather base `#0C0E1A` with blue specular `#0966AA` and magenta hood rim `#E60587`. Continuous gradients only; no flat fills on characters or clothing.

---

## Style lock (do not deviate)

1. **Line weight:** No drawn ink outlines or variable character line weight; contours are photographic value/rim transitions. Only the standalone signature graphic and the vector graphic overlays carry drawn lines. Evidence: all 28 character covers; `Andries Handtekening Handtekeneng Sonder BG.png` (tapered black ink stroke). GAP: no inked character line weight exists.
2. **Shading method:** Continuous photorealistic gradients with subsurface skin warmth, pores, stubble, individual hair strands, fabric weave, water droplets and wet specular micro-glints. No cel bands, hatching, halftone or painterly simplification. Evidence: `Let Your Guard Down.png`, `Rainlit Window Romance.png`, `The Last Goodbye_ Between Us P.png`.
3. **Light direction, intensity, softness:** High-contrast three-point cinematic rig, crushed blacks; broad moderately soft warm amber/orange key; hard neon magenta/pink and cyan/blue rim; low cool fill; small sharp speculars on wet skin, leather and metal, broad soft falloff on cloth. Direction is scene-dependent — copy the named winning frame's rig, never average. Evidence: `Let Your Guard Down.png` (sunset right-rear + magenta upper-left rim), `Rainlit Window Romance.png` (cyan right bokeh + magenta left-shoulder rim), `The Last Goodbye_ Between Us P.png` (blue cheek fill + pink hair rim). GAP: single world-space direction across all scenes.
4. **Surface finish per material:** matte-to-satin skin with pores/stubble/wet glints; long wavy wet near-black hair with magenta/cyan rim (Character 01); tight corkscrew curls with faded sides (Character 02); semi-glossy pebbled black leather with metallic snaps/zip and blue/magenta specular; matte black cotton/jersey/rib knit; semi-sheer matte white linen; polished/brushed silver metal; matte printed hospital cotton, clear oxygen tubing and white paper wristband; coarse matte wool/knit; flat matte black compass tattoo beneath skin. Evidence files as listed in the palette table.
5. **Edge treatment:** Soft photographic edge falloff, shallow depth of field, rim-lit separation from dark grounds; no painted border or cartoon outline on characters. Graphic overlays (wordmark, ECG, title script) stay vector-sharp with soft neon bloom. Evidence: `A Room That’s Yours Alone.png`, `Rainlit Window Romance.png`.

### Branding and type rules

- `AN3S-MUSIC` at top, slanted condensed sans, 45-60% of frame width, top 2-9% of frame height; `AN` and `S-MUSIC` in `#FFFFFF`, `3` in `#FC01A4` / `#F701A6`; pink ECG pulse `#F80AC6` to the right or below; cyan split rule `#00FFFF` / `#00D4FD` below on many covers. Numeric clear space: **GAP**.
- Official AN3S logo reproduction uses `assets/brand/Logos/` byte-for-byte from `an3s-design-system` commit `7d2a913` with `.an3s/brand-lock.md` tokens (`#fb49b6`, `#48e1fd`, `#ffffff`, `#03041d`); never redraw. Reference-observed `#FC01A4` is pixel evidence, not a token replacement.
- Repeating motifs: pink ECG, pink-cyan split rule, cyan title arc, two-tier white + hot-pink brush-script title with underline swipe, neon broken-heart/lightning ECG emblem, violet awareness ribbon, Polaroid inset, hourglass, candle/lantern, hospital IV + green ECG monitor `#00BD89`, white wristband, acoustic guitar, `AN3S` mug, crown + `AN3S` mark, handwritten `Julze♡` notepad, standalone black-ink signature graphic.
- Type described by form only (no commercial font named from the covers): high-contrast italic brush script; wide-tracked uppercase sans secondary line; condensed bold uppercase sans tagline; slanted geometric sans brand lock. No identity attributed to the signature.

---

## Character 01 — sheets / rules

Sheet: `assets/sheets/character-01.png`. Canonical frame: `Rainlit Window Romance.png`. Detail frame: `Let Your Guard Down.png`.

- **FRONT (partial)** — exact crop `Rainlit Window Romance.png` (0,180)-(500,880). Guides: head top crop y=30 (source 210); eye line y=160 (340); chin y=395 (560); shoulders y=430 (610); chest y=580 (760). Waist, hips, knees, ankles, feet = **GAP**.
- **SIDE / THREE-QUARTER** — exact crop `Let Your Guard Down.png` (80,0)-(620,430). True 90-degree profile = **GAP**; cross-view guide alignment = **GAP**.
- **BACK** — **GAP**. Only small back silhouettes in `The Last Goodbye_ Between Us.png` (walking pair (1390,560)-(1672,910), Polaroid (10,430)-(410,910)) as pixel evidence. Back seams, pockets, hair = **GAP**.
- **Visible callouts / HEX:** wavy near-black hair `#2D1917` / `#39292D` with magenta rim `#DF0984` and cyan rim `#21E8FC`; diagonal cheek scar `#E16648`; blue eyes, dark brows, full beard `#000000` / `#2D1917`; nasal cannula `#A79CA1`; black leather jacket `#0C0E1A` with blue specular `#0966AA`, magenta hood rim `#E60587`, metal snaps/zip; skin `#C76141` / `#BA5238` / `#622C1E` with blue shift `#C16869`; scene states hospital gown `#98A7D1` / `#323351`, white wristband `#FFFFFF`, ribbed beanie `#1F111C`.
- **Expressions visible:** closed-eye calm, slight smile, open-eyed calm, tearful/pained in `The Last Goodbye_ Between Us P.png`. No others.
- **Proportion note:** `Rainlit Window Romance.png` crown y=210 to chin y=560 = 350 px; crown to chest y=760 = 550 px (about 1.6 heads, foreground perspective). Full-body head-count = **GAP**.
- **Gaps:** full-body front, true 90-degree side, full-detail back, waist/hips/knees/ankles/feet, limb lengths, full silhouette, cross-view guide alignment. Dog-tag wearer conflict resolved by winning frame `Let Your Guard Down.png` (see ledger).

## Character 02 — sheets / rules

Sheet: `assets/sheets/character-02.png`. Canonical frame: `Rainlit Window Romance.png`. Detail frame: `Let Your Guard Down.png`.

- **FRONT (partial)** — exact crop `Rainlit Window Romance.png` (530,100)-(940,1000). Guides: head top crop y=10 (source 110); eye line y=115 (215); chin y=210 (310); shoulders y=290 (390); chest y=400 (500); waist y=700 (800); hips y=760 (860). Knees, ankles, feet = **GAP**.
- **SIDE / THREE-QUARTER** — exact crop `Let Your Guard Down.png` (430,270)-(950,941). True 90-degree profile = **GAP**; cross-view guide alignment = **GAP**.
- **BACK** — **GAP**. Same two real back-silhouette crops from `The Last Goodbye_ Between Us.png` as evidence only. Back seams, pockets, accessory/tattoo placement = **GAP**.
- **Visible callouts / HEX:** tight corkscrew curls `#481412` / `#E47690` with faded sides; small silver hoop `#CCC7DA` (ear side = **GAP**); thick brows, moustache, pointed goatee `#000000`, freckled skin `#E26F51` / `#EF8462` / `#A5453B` / `#3D1607`; compass-rose tattoo on left upper chest `#000000`; silver ball chain + rectangular `AN3S` dog tag `#CCC7DA` / `#FFFFFF`; open white linen shirt `#B4C6F3` / `#F8F8F8` + white ribbed tank `#C8DEFF`; dark indigo jeans `#12253D`; dark bead bracelets `#3C1715`. Scene variants: cracked silver shoulder armour `#F6F6F6` with buckled strap, black tank, charcoal hoodie `#36140F`, black T-shirt, magenta rain rim `#F32AD0`.
- **Expressions visible:** open-mouth laugh, closed-eye smile, sombre/neutral, tearful in `Neon Hospital_ The Burden Between Us.png` and `The Burden Between Us.png`. No others.
- **Proportion note:** `Rainlit Window Romance.png` crown y=110 to chin y=300 = 190 px; crown to waist y=800 = 690 px (about 3.6 heads to waist). Full-body head-count = **GAP**.
- **Gaps:** full-body front, true 90-degree side, full-detail back, knees/ankles/feet, limb lengths, full silhouette, cross-view guide alignment, earring ear side.

---

## Regeneration rule

Regenerate one character at a time from `Caracters_exsample/` plus this frozen palette and style lock. Do not redraw a character sheet that already passed acceptance. If a sheet and the text spec disagree, fix the text spec; never restyle the character to make them agree.

## Assumption ledger

- ASSUMPTION: All 29 PNGs are readable and used; folder exists at the stated `X:` path and workspace mirror with identical sizes. Reason: `scripts/audit_workspace.py` reports 29 checked, 0 unreadable.
- ASSUMPTION: Exactly two distinct characters. Reason: same two physically different figures appear together simultaneously in 28 covers; not two views of one figure.
- ASSUMPTION: Sequential labels Character 01 / Character 02. Reason: no character name printed in any image; `AN3S` is a brand mark.
- ASSUMPTION: `Rainlit Window Romance.png` wins as canonical measurement frame for both. Reason: only frame showing both heads, upper bodies, waist and accessories unobscured; no proportion averaging.
- ASSUMPTION: `Let Your Guard Down.png` wins the dog-tag wearer conflict (Character 02). Reason: clearest unobstructed tag, corroborated by three other frames; conflicting frames `The Real You_ Neon Embrace.png` and `Neon Tenderness_ The Real You.png` are recorded, not averaged.
- ASSUMPTION: Silver hoop earring belongs to Character 02, ear side = GAP. Reason: hoop appears on whichever ear is camera-facing across frames.
- ASSUMPTION: Diagonal cheek scar on Character 01's camera-facing cheek; strict anatomical left/right unresolved. Reason: tilted three-quarter head poses.
- ASSUMPTION: All palette HEX values are EXACT; zero APPROXIMATE. Reason: lossless pixel reads with Pillow, no quantisation.
- ASSUMPTION: No single world-space light direction. Reason: rig direction varies by scene; rule locks rig type and deferred frame.
- ASSUMPTION: Hospital gown, beanie, cannula, IV line, wristband, violet ribbon, shoulder armour and plaid blanket are scene states, not permanent costume. Reason: subset of frames only.
- ASSUMPTION: Full-body front/side/back turnarounds, lower-body landmarks and cross-view guide alignment are GAPs. Reason: all covers are bust-to-waist crops; only tiny back silhouettes exist in `The Last Goodbye_ Between Us.png`.
- ASSUMPTION: File 3 signature is a graphic mark only; no personal identity attributed. Reason: privacy rule.
- ASSUMPTION: Reference-observed cover pink (`#FC01A4`, `#F701A6`) is pixel evidence; official AN3S branding uses `.an3s/brand-lock.md` tokens verbatim. Reason: visible-pixel precedence for describing references vs brand-lock for official logos.

## Non-goals

- Do not redesign, modernize, or improve a character or mark.
- Do not invent missing views, expressions, or accessories.
- Do not make marketing or promotional art.
- Do not change the art style past what the references show.
- Do not add expressions that are not in the references.
- Do not pull references from any folder other than `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`.

## Self-audit

1. **PASS** — all 29 readable PNGs used; listed in `docs/CHARACTER_DESIGN_SYSTEM.md` § Ingest.
2. **PASS** — Character 01 and Character 02 each have FRONT, SIDE and BACK labels with explicit GAPs.
3. **PASS** — all 10 guide landmarks named/drawn on both character sheets, unmeasurable ones marked GAP.
4. **PASS** — 46 swatches across 6 groups, all labelled EXACT with source file and region; zero unlabelled swatches.
5. **PASS** — five do-not-deviate rendering rules with visible evidence: line, shade, light, surface, edge.
6. **PASS** — same two characters, same 6 HEX groups, same GAP list as the design document; `scripts/audit_workspace.py` enforces zero HEX mismatch.
7. **PASS** — Assumption ledger and Non-goals headings present.
8. **PASS** — no real person identified, source folder unmodified, no external publish described.
