# 09 — Asset Manifest & Gap-Closure Scorecard

**Status key:** `INHERITED` | `CREATED_RASTER` | `CREATED_SVG` | `CREATED_CODE` | `QUEUED_NEXT_BATCH` | `PENDING_RASTER_RENDER` | `PARENT_ASSET_SLOT_LOCKED` | `QUARANTINED_INPUT`

## 1. Class C — Foundations, tokens and code

| Asset ID | Category | Status | Dimensions / Format | Parent-alignment check | File path / block |
| --- | --- | --- | --- | --- | --- |
| AM-C-001 | Token bundle | `CREATED_CODE` | W3C DTCG JSON | 23 parent tokens verbatim under `parent`; 0 overrides | `tokens/tokens.an3s-music.json` |
| AM-C-002 | CSS system | `CREATED_CODE` | CSS v1.0.0 | All 23 hexes present; dark-only; `on-glow` vs `ink` contrast resolved; reduced-motion and print | `css/an3s-music.css` |
| AM-C-003 | Tailwind preset | `CREATED_CODE` | CommonJS | Exact token mirror, zero new hex | `tailwind/tailwind.an3s-music.config.js` |
| AM-C-004 | Interactive UI | `CREATED_CODE` | Self-contained HTML/CSS/JS | Player, waveform, tracklist, stems, Chaos Gap, 48/20 icon demo; 0 external build | `css/an3s-music-ui.html` |
| AM-C-005 | Token builder | `CREATED_CODE` | Python 3.14 | Reads `.an3s/tokens.json` verbatim | `scripts/build_tokens.py` |
| AM-C-006 | Verification | `CREATED_CODE` | Python 3.14 | Hex allowlist, JSON/SVG validity, references, no stubs | `scripts/verify_deliverables.py` |
| AM-C-007 | Parent tagline & law | `INHERITED` | Verbatim string | Oxford comma preserved; Pink asks, cyan answers | `docs/01-positioning-and-lockups.md` §1 |
| AM-C-008 | Figma Variables import payload | `CREATED_CODE` | JSON (23 parent + 69 additive variables) | Exact allowlisted hex strings in two collections; hex-to-RGBA conversion deferred to importer | `integrations/figma/tokens.an3s-music.figma-variables.json`, `scripts/build_figma_variables.py` |
| AM-C-009 | CI verification workflow | `CREATED_CODE` | GitHub Actions YAML | Runs 6 quality gates plus deterministic rebuild check | `.github/workflows/verify-an3s-music.yml` |

## 2. Class B — Production vectors

| Asset ID | Category | Status | Dimensions / Format | Parent-alignment check | File path / block |
| --- | --- | --- | --- | --- | --- |
| AM-B-001 | Sub-brand lockup template | `CREATED_SVG` | 960x360 SVG | Official wordmark via `<image>`; clear space 1x `3` height; `<120px` flat fallback | `svg/an3s-music-lockup-template.svg` |
| AM-B-002 | Parent wordmark slot | `PARENT_ASSET_SLOT_LOCKED` | Official SVG | Never redrawn; referenced from `assets/brand/Logos/an3s-wordmark.svg` | `svg/an3s-music-lockup-template.svg`, `svg/concentric-vinyl-label.svg`, `raster/flagship-cover-graphic-block-1x1.png` |
| AM-B-003 | Chaos Gap divider | `CREATED_SVG` | 1200x180 SVG | Pink lead / deep-space gap 2x `3` / cyan answer | `svg/chaos-gap-divider.svg` |
| AM-B-004 | Strata timeline | `CREATED_SVG` | 1600x220 SVG | 27 hairlines 2000-2026; cyan `Est. 2003`; pink `2026`; release slots | `svg/strata-discography-timeline.svg` |
| AM-B-005 | Concentric vinyl label | `CREATED_SVG` | 800x800 SVG | Graphic-block arcs; 100mm label; 7.24mm spindle; 12mm safe; flat parent slot | `svg/concentric-vinyl-label.svg` |
| AM-B-006 | Key-to-rim lighting diagram | `CREATED_SVG` | 1000x620 SVG | 5000-5600K key 45%; pink left / cyan right 1:1; 1 halo | `svg/key-light-diagram.svg` |
| AM-B-007 | Tier 3 character silhouette | `CREATED_SVG` | 256x256 SVG | Glasses, goatee, swept hair, blazer collar, single halo; allowlist only | `svg/tier3-character-silhouette.svg` |
| AM-B-008 | 3-Core companion blueprint | `CREATED_SVG` | 800x800 SVG | Bevelled `3` core; cyan circuit nodes; no cartoon eyes, no second halo | `svg/companion-entity-blueprint.svg` |
| AM-B-009..024 | 16 two-tone music icons | `CREATED_SVG` | 16 x 48x48 SVG | 48 grid, 2px round stroke, zero fills, pink primary / cyan detail | `svg/icons/{play-pause,waveform,equalizer,stem-split,mic-vocals,synth-keys,vinyl-disc,cassette-tape,headphones,bpm-metronome,loop-repeat,live-speaker,lyrics-script,master-check,halo-orbit,circuit-spatial}.svg` |
| AM-B-025 | Icon sprite sheet | `CREATED_SVG` | 16 `<symbol>` | Same 16 icons; 48px glow and 20px flat CSS modes | `svg/icons/an3s-music-icon-sprite.svg` |
| AM-B-026 | Explicit badge | `CREATED_SVG` | 64x64 SVG | `deep-space` ground, `pink` 2px edge, white `E`; no stock red | `svg/badges/explicit-badge.svg` |
| AM-B-027 | HUMAN ORIGINAL badge | `CREATED_SVG` | 208x32 SVG | Subtle `line-strong` edge, `ink-soft` label | `svg/badges/human-original.svg` |
| AM-B-028 | HYBRID / AI-ASSISTED badge | `CREATED_SVG` | 224x32 SVG | Pink-left / cyan-right waveform detail | `svg/badges/hybrid-ai-assisted.svg` |
| AM-B-029 | AI-EXPERIMENTAL badge | `CREATED_SVG` | 224x32 SVG | Dashed cyan edge, pink node | `svg/badges/ai-experimental.svg` |
| AM-B-030 | Icon builder | `CREATED_CODE` | Python 3.14 | Deterministic 16-icon + sprite generation | `scripts/build_icons.py` |
| AM-B-031 | Diagram builder | `CREATED_CODE` | Python 3.14 | Deterministic 4-diagram generation | `scripts/build_diagrams.py` |
| AM-B-032 | Parent icon set & wordmark | `INHERITED` | 8 icons, 6 logo files | Byte-identical in `assets/brand/`; never modified | `assets/brand/Icons/`, `assets/brand/Logos/` |

## 3. Class A — Raster visuals

| Asset ID | Category | Status | Dimensions / Format | Parent-alignment check | File path / block |
| --- | --- | --- | --- | --- | --- |
| AM-A-001 | Palette board | `CREATED_RASTER` | 1800x1200 PNG | 23 parent + 11 additive exact hex swatches | `raster/palette-board.png` |
| AM-A-002 | Tier 3 avatar | `CREATED_RASTER` | 1024x1024 PNG | 64px legibility lock, polarity and single halo | `raster/tier3-silhouette-1x1.png` |
| AM-A-003 | 3-Core companion | `CREATED_RASTER` | 1024x1024 PNG | Geometric, no face, no second halo | `raster/companion-entity-1x1.png` |
| AM-A-004 | Concentric vinyl label | `CREATED_RASTER` | 1024x1024 PNG | Graphic-block halo arcs, safe zones | `raster/vinyl-label-concentric-1x1.png` |
| AM-A-005 | Flagship cover graphic-block master | `CREATED_RASTER` | 3000x3000 PNG | Polarity blocks, 64x64 target, locked parent slot | `raster/flagship-cover-graphic-block-1x1.png` |
| AM-A-006 | Strata timeline | `CREATED_RASTER` | 1600x900 PNG | 2000-2026 hairlines, cyan Est. 2003, pink 2026 | `raster/strata-timeline-16x9.png` |
| AM-A-007 | Turnaround geometric blueprint | `CREATED_RASTER` | 1920x1080 PNG | 6 views, 10 guides, 7.8 heads, no invented back art | `raster/turnaround-blueprint-16x9.png` |
| AM-A-008 | Parent key visual & raster lifts | `INHERITED` | Official files | Byte-identical in `assets/brand/` | `assets/brand/Imagery/an3s-key-visual.webp`, `assets/brand/Logos/an3s-wordmark.png` |
| AM-A-009 | Tier 1 canonical anchor portrait | `PENDING_RASTER_RENDER` | 3000x3000 (1:1) | RP-01 packet; anchor-first gate | `docs/11-render-packets.md` RP-01 |
| AM-A-010 | 6-view photoreal turnaround | `PENDING_RASTER_RENDER` | 1920x1080 (16:9) | RP-02 packet; 85mm, 7.8 heads | `docs/11-render-packets.md` RP-02 |
| AM-A-011 | Head/shoulder close-up turnaround | `PENDING_RASTER_RENDER` | 1920x1080 (16:9) | RP-02B packet | `docs/11-render-packets.md` RP-02B |
| AM-A-012 | 12-expression portrait grid | `PENDING_RASTER_RENDER` | 1920x1080 (16:9, 4x3) | RP-03 packet; 12 locked expressions | `docs/11-render-packets.md` RP-03 |
| AM-A-013 | 5-wardrobe loadout sheet | `PENDING_RASTER_RENDER` | 1920x1080 (16:9) | RP-04 packet; WD-01..WD-05 | `docs/11-render-packets.md` RP-04 |
| AM-A-014 | Flagship photoreal cover | `PENDING_RASTER_RENDER` | 3000x3000 (1:1) | RP-05 packet; parent wordmark composited only from official file | `docs/11-render-packets.md` RP-05 |
| AM-A-015 | Spotify Canvas keyframe | `PENDING_RASTER_RENDER` | 1080x1920 (9:16) | RP-06 packet; 720x960 center clear | `docs/11-render-packets.md` RP-06 |
| AM-A-016 | YouTube thumbnail & lyric backdrop | `PENDING_RASTER_RENDER` | 1280x720 + 1920x1080 (16:9) | RP-07 packet; low-density center for subtitles | `docs/11-render-packets.md` RP-07 |
| AM-A-017 | Signature props & gear sheet | `PENDING_RASTER_RENDER` | 1920x1080 (16:9) | RP-09 packet; PR-01..PR-06 rigid geometry | `docs/11-render-packets.md` RP-09 |
| AM-A-018 | Attached session boards and posters | `QUARANTINED_INPUT` | 11 files in 3 identical ZIPs | Rejected: off-palette, light turnaround ground, script fonts, off-anchor characters | External temp audit folder; not copied into repo |

## 4. Class D — Character pipeline and AI prompts

| Asset ID | Category | Status | Dimensions / Format | Parent-alignment check | File path / block |
| --- | --- | --- | --- | --- | --- |
| AM-D-001 | Character bible JSON | `CREATED_CODE` | Machine-readable JSON | 3 tiers, 12 expressions, 10 visemes, 5 wardrobes, 6 props, PBR, rig, lighting, anti-drift, eras | `tokens/character-bible.an3s-music.json` |
| AM-D-002 | Character bible prose | `CREATED_CODE` | Markdown | Mirrors JSON with tables and rules | `docs/05-character-bible.md` |
| AM-D-003 | LoRA caption schema | `CREATED_CODE` | JSON | Trigger token, angle/lighting/wardrobe/expression tags, ratios, examples, consent gate | `tokens/lora-caption-schema.json` |
| AM-D-004 | 7 AI prompt templates | `CREATED_CODE` | JSON | `[SLOT]` variables, aspect ratios, lighting lock, negative master | `tokens/ai-prompts.json` |
| AM-D-005 | Render packets | `CREATED_CODE` | Markdown (9 packets) | Execution-ready `[PENDING_RASTER_RENDER]` with seeds and reference slots | `docs/11-render-packets.md` |
| AM-D-006 | Single-file consolidated prompt pack | `CREATED_CODE` | Markdown (10 canonical + 7 template prompts) | All prompts self-contained with inline negative prompt, lighting lock, seeds and browser-control guidance | `docs/12-ALL-AI-IMAGE-PROMPTS.md` |

## 5. Documentation, analysis and governance

| Asset ID | Category | Status | Dimensions / Format | Parent-alignment check | File path / block |
| --- | --- | --- | --- | --- | --- |
| AM-G-001 | Gap audit | `CREATED_CODE` | Markdown | Explicit INHERITED vs MISSING vs QUARANTINED | `docs/10-gap-audit.md` |
| AM-G-002 | Positioning & lockups | `CREATED_CODE` | Markdown | Naming, casing, 3 taglines, 3 genre tracks, voice | `docs/01-positioning-and-lockups.md` |
| AM-G-003 | Typography & copy | `CREATED_CODE` | Markdown | 12 inherited styles, tabular numerals, diacritics, bilingual rules | `docs/02-typography-and-copy.md` |
| AM-G-004 | Component matrix | `CREATED_CODE` | Markdown | 3000x3000 grid, DSP matrix, icons, merch, print | `docs/03-component-matrix.md` |
| AM-G-005 | Motion & lighting | `CREATED_CODE` | Markdown | BPM tokens, easing, camera, <3 Hz compliance, rig | `docs/04-motion-and-lighting.md` |
| AM-G-006 | Multi-angle analysis | `CREATED_CODE` | Markdown | All 5 perspectives + decision register | `docs/06-multi-angle-analysis.md` |
| AM-G-007 | Edge-case playbook | `CREATED_CODE` | Markdown | All 13 listed edge cases + missing asset handling | `docs/07-edge-case-playbook.md` |
| AM-G-008 | Roadmap & DoD | `CREATED_CODE` | Markdown | Phases 0-5, owners, KPIs, ship-ready checklist | `docs/08-roadmap.md` |
| AM-G-009 | Index | `CREATED_CODE` | Markdown | Quick start and navigation | `README.md` |

## 6. Gap-closure scorecard

| Class | Required | Created now | Inherited | Queued / pending render | Quarantined | Closure |
| --- | --- | --- | --- | --- | --- | --- |
| A — Raster / visual | 11 target families | 7 token-locked procedural PNGs | Official parent key visual + logos | 9 photoreal packets `[PENDING_RASTER_RENDER]` | 1 off-brand prior session set | Geometry 100% / photoreal honestly queued (no image tool) |
| B — Production vectors | 14+ icons, 4 badges, 6 diagrams/templates | 16 icons + sprite, 4 badges, 7 diagrams/lockups | Parent wordmark, mark, 8 official icons | None | None | 100% created |
| C — Code, tokens, UI | 3 token/code files + 5 UI components | JSON, CSS, Tailwind, working HTML | 23 parent tokens verbatim | None | None | 100% created |
| D — Character pipeline | Bible, LoRA kit, 7 prompts | 3 JSON + 2 Markdown | Parent brand law | Photoreal anchor renders | None | 100% created |

**Zero silently skipped items.** Every item without an available image-generation tool is tagged `PENDING_RASTER_RENDER` with a complete, ready-to-execute packet in `docs/11-render-packets.md`.
