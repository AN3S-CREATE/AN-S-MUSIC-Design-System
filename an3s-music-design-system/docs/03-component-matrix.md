# 03 — Component Matrix, Platform Templates & Physical System

## 1. Release Artwork Master Grid — 3000x3000 (1:1)

Every master is built on `deep-space` fading to `void`, lower-left `nebula` haze, pink lower-left smoke, blue right smoke, pinpoint stars, upper-right streaks, upper-left cyan circuit traces, and a `2.5%` monochrome dither overlay to survive H.264/JPEG compression.

```text
  0                    720                   2160                 3000
0 ┌──────────────────────────────────────────────────────────────────┐
  │ CLEAR 144px  [PARENT_ASSET_SLOT_LOCKED: ΛN3S + MUSIC]  144px    │
720│ PINK BLOCK  │       SINGLE HALO RING + PERSONA / ENTITY   │BLUE  │
  │ (left lead) │          CHARACTER SAFE CORE 1440x1440      │BLOCK │
  │             │       CHAOS GAP TITLE BAND (y=2440-2640)    │      │
3000└──────────────────────────────────────────────────────────────────┘
```

| Release type | Differentiator at 64x64 | Halo | Character treatment | Title band |
| --- | --- | --- | --- | --- |
| Single | One bold pink vertical block left + cyan square right | 1 ring, full brightness | Tier 1 bust center | One line `heading` centered |
| EP | Three stacked pink/blue graphic steps on left edge | 1 ring, 80 percent | Tier 1 half-body, offset right | `AN3SM-00x / EP` eyebrow + title |
| Album | Full concentric graphic-block halo arcs around core | 1 ring, concentric outer arcs | Tier 1 full torso, centered | Title 2 lines max, 72px inset |
| Remix / Acoustic | Reduced neon rim (-35 percent), warm 5000K key | 1 hairline ring | Tier 1 or companion entity | `REWORK` or `ACOUSTIC` cyan chip |
| Live Session | Stage-wall blue glow right, crowd bokeh (never daylight) | 1 ring behind persona | Tier 1 with WD-01 + mic PR-02 | `LIVE` pink chip + venue/date |

**64x64 legibility test:** flatten to 64x64; the pink-left / cyan-right block polarity, single halo arc and silhouette must still read. If not, increase block weight before shipping. Procedural graphic-block master created at `raster/flagship-cover-graphic-block-1x1.png`; photoreal anchor queued as `RP-05`.

## 2. Spotify Canvas / Vertical Stage Loop — 1080x1920 (9:16)

3-8s seamless loop, BPM-locked. Center `720x960` safe zone stays clear of Spotify player chrome and caption overlays: keep persona and title outside or at the upper/lower rim of that zone, and place motion primarily in the halo breathing, starfield parallax and lower waveform bars.

```text
┌────────────────────────┐ 1080
│  TOP SAFE 180px        │  locked ΛN3S + MUSIC slot (flat <120px)
│   [single halo arc]    │
│ ┌────────────────────┐ │
│ │ CENTER CLEAR       │ │ 720x960 — no critical text or eyes
│ │ 720 x 960          │ │
│ │                    │ │
│ └────────────────────┘ │
│  LOWER WAVEFORM       │  pink played -> cyan buffered
│  BOTTOM SAFE 180px    │  caption / CTA area
└────────────────────────┘ 1920
```

Flash ceiling below 2 Hz (WCAG 2.3.1), `prefers-reduced-motion` static fallback for web embeds. Render packet `RP-06`.

## 3. Social & DSP Asset Matrix

| Surface | Canvas | Safe zone / key rule | Glow & grain | Status |
| --- | --- | --- | --- | --- |
| Instagram / LinkedIn portrait | 1080x1350 (4:5) | Inherited Chaos Gap: pink lead / gap / cyan answer, 72px outer margin | Parent glow + 2.5% grain | Spec + `an3s-music-lockup-template.svg` |
| Link Preview / OG Card | 1200x630 | Left 640px title/art, right 440px dark negative space; no text in outer 48px | Flat wordmark if <120px wide | Spec |
| YouTube Thumbnail | 1280x720 | Persona right third, title left third; test at 320x180 | Parent glow + grain | `RP-07` |
| YouTube Channel Banner | 2560x1440 | Center `1546x423` mobile safe zone holds locked lockup only; no critical content outside | Parent glow + grain | Spec |
| Spotify Artist Header | 2660x1140 | Center-left 1200x600 safe zone; blends into Spotify dark UI (`deep-space`) | Parent glow + grain | Spec |
| Apple Music Artist Page | Platform container | Dark tile framed with 2px `line-strong` inner edge when host UI is white; never render a light theme | Grain required | Spec |
| TikTok / Reels Hook Card | 1080x1920 (9:16) | Top 250px hook line, center clear, bottom 250px CTA | Reduced glow, grain | `RP-06` variant |
| Tour / Event Poster | 1080x1350 (4:5) and A3 297x420mm | Chaos Gap holds date or single CTA only; Strata strip at foot | Print zero-glow + spot UV | Spec |
| DSP Cover Art | 3000x3000 (1:1) | 72px title inset; explicit badge lower-right if applicable; `64x64` test pass | Parent glow + grain | `raster/flagship-cover-graphic-block-1x1.png`, `RP-05` |

## 4. Working UI Component Library

Complete, zero-build, working HTML/CSS/JS: `css/an3s-music-ui.html` with `css/an3s-music.css`.

| Component | Dimensions | Structure | Interactive states |
| --- | --- | --- | --- |
| Audio Player Bar | 44px min hit area, 72px bar height, `radius-lg: 18px`, 2px `gradient-neon` edge | Track meta left / waveform center / transport + BPM chip right | Play `aria-pressed`, hover `glow-cyan`, focus `focus-ring` |
| Waveform Scrubber | 48px tall, 3-6px rounded bars, 2px white playhead | Pink `#fb49b6` played / cyan `#48e1fd` buffered / `danger` clip marker at bar 11 | Pointer seek, ArrowLeft/Right +/-2%, Home/End, `role="slider"` |
| Notched-Tab Tracklist Panel | `panel` fill, 2px `gradient-neon` edge, 10px notched tab, `line` hairline rows | Index / title / BPM / duration / two-tone icon | Row hover, Enter/Space select, focus ring |
| Stems / AI-Production Card | Cascadia Code 14/22, 1px `line` grid cells | Stem / origin / polarity / status | `success` MASTERED, `danger` PEAK CHECK, provenance badge |
| Chaos Gap CTA Module | Pink lead / 112px gap / cyan answer (2x numeral `3` height at this scale) | One offer only: date, pre-save or ticket | Filled `gradient-glow` primary (`on-glow #03041d`) vs neon-outline secondary (`ink #ffffff`) |

ASCII schematic of the Chaos Gap module:

```text
┌───────────────────┬──────────┬───────────────────┐
│ PINK ASKS         │ 2026     │ CYAN ANSWERS      │
│ VOCALS / HUMAN    │ PRE-SAVE │ SYNTHS / STEMS    │
│ border-left: pink │ GAP      │ border-right: cyan│
│                   │ 112px    │                   │
└───────────────────┴──────────┴───────────────────┘
```

## 5. Custom Two-Tone Icon Set — 16 Complete SVGs

Grid `48x48`, `stroke-width="2"`, `stroke-linecap="round"`, `stroke-linejoin="round"`, `fill="none"`, `#fb49b6` primary / `#48e1fd` detail, zero fills, zero emoji. `48px` rendered with subtle glow (`.an3sm-icon--48`), `20px` inline flat (`.an3sm-icon--20`).

| # | Icon file | Primary (pink) form | Detail (cyan) form |
| --- | --- | --- | --- |
| 1 | `svg/icons/play-pause.svg` | Play triangle | Pause bars |
| 2 | `svg/icons/waveform.svg` | Left played bars | Right buffered bars |
| 3 | `svg/icons/equalizer.svg` | Left low-mid bars | Right high bars |
| 4 | `svg/icons/stem-split.svg` | Trunk and split branches | Terminal node circles |
| 5 | `svg/icons/mic-vocals.svg` | Capsule, cradle, stand | Grille lines |
| 6 | `svg/icons/synth-keys.svg` | Keybed frame and dividers | Black-key accents |
| 7 | `svg/icons/vinyl-disc.svg` | Disc and center label | Concentric halo arcs |
| 8 | `svg/icons/cassette-tape.svg` | Shell and two spools | Tape window path |
| 9 | `svg/icons/headphones.svg` | Arch and earcups | Cable path |
| 10 | `svg/icons/bpm-metronome.svg` | Pendulum body | Arm and scale |
| 11 | `svg/icons/loop-repeat.svg` | Upper loop arrow | Lower loop arrow |
| 12 | `svg/icons/live-speaker.svg` | Cabinet and woofer | Tweeter and wave arcs |
| 13 | `svg/icons/lyrics-script.svg` | Lyric lines | Cursor bar |
| 14 | `svg/icons/master-check.svg` | Circle and check | Tick marks |
| 15 | `svg/icons/halo-orbit.svg` | Core ring and upper arc | Lower arc and nodes |
| 16 | `svg/icons/circuit-spatial.svg` | Upper and lower traces | Terminal nodes and bridge |

Sprite sheet: `svg/icons/an3s-music-icon-sprite.svg` (`<symbol id="an3sm-{name}">` for all 16).

## 6. Strata, Chaos Gap and Vinyl Production Vectors

- `svg/chaos-gap-divider.svg` — 1200x180 three-part divider; central 224px gap equals 2x numeral `3` height.
- `svg/strata-discography-timeline.svg` — 1600x220; 27 hairlines for 2000-2026, cyan `Est. 2003`, pink `2026`, four numbered release-tick slots.
- `svg/concentric-vinyl-label.svg` — 800x800; concentric halo arcs, graphic blocks, 100mm label, 7.24mm spindle hole, 12mm safe radius, locked flat parent wordmark slot.
- `raster/strata-timeline-16x9.png`, `raster/vinyl-label-concentric-1x1.png` — deterministic rasters.

## 7. Merch & Physical Sleeve System

| Item | Spec | Neon reproduction tactic |
| --- | --- | --- |
| 12" vinyl jacket | 315x315mm, 3mm bleed, `deep-space` rich black CMYK `C100 M85 Y60 K65` | Spot UV over pink and cyan strokes; cool silver foil circuit traces |
| Gatefold interior | Left: Strata timeline; right: liner notes + provenance badge | Reflective ink on outer halo arc only |
| Center label | 100mm diameter, 7.24mm spindle, 12mm safe radius | Pantone 219 C pink, Pantone 306 C cyan; no gradient screen on uncoated stock |
| CD booklet / digipak | 125x125mm, zero-glow print fallback | Solid tier rings, no radial gradients |
| Hoodie (black cotton) | Front Tier 3 silhouette, back Strata strip | White underbase before neon screen print; 2px minimum line weight |
| Enamel pin | 32mm Tier 3 silhouette, raised pink-left / cyan-right rim | Hard enamel fill, brushed gunmetal plating |
| Sticker pack | Explicit badge, 3-Core companion, wordmark slot sheet | Die-cut 3mm white border outside `deep-space` tile; no glow |

## 8. Print / CMYK / Display-P3 adaptation

- Screens: Display-P3 retains full neon; sRGB export uses exact token hexes.
- Uncoated print: spot colours and spot UV restore neon energy; CMYK approximations are guidance only, never token replacements.
- Print CSS: `@media print` preserves `deep-space`, removes `box-shadow`, gradients and grain, switches to `line-strong` borders and `ink` text (`css/an3s-music.css`).
