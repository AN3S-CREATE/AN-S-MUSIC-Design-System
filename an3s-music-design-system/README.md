# AN3S-Music — Design System & Persona Continuity Bible v1.0.0

Additive sub-brand extension of **AN3S — Neon Night** (`an3s-design-system` @ `7d2a913`, `main`).
One dark theme. **Pink asks, cyan answers.** Parent tagline verbatim: "Fueling growth at the intersection of Strategy, Chaos, and Experimental Tech."

## Quick start

```powershell
# Validate the whole package
.\.venv\Scripts\python.exe an3s-music-design-system\scripts\verify_deliverables.py
.\.venv\Scripts\python.exe scripts\audit_workspace.py

# Regenerate deterministic artifacts
.\.venv\Scripts\python.exe an3s-music-design-system\scripts\build_tokens.py
.\.venv\Scripts\python.exe an3s-music-design-system\scripts\build_icons.py
.\.venv\Scripts\python.exe an3s-music-design-system\scripts\build_diagrams.py
.\.venv\Scripts\python.exe an3s-music-design-system\scripts\render_token_visuals.py

# Open working UI prototype
.\.venv\Scripts\python.exe -m http.server 8000
# then browse http://localhost:8000/an3s-music-design-system/css/an3s-music-ui.html
```

## Directory map

| Path | Contents |
| --- | --- |
| `tokens/tokens.an3s-music.json` | 23 parent tokens verbatim + additive audio, glow, safe-area, print, motion tokens |
| `tokens/character-bible.an3s-music.json` | Machine-readable persona, expressions, visemes, wardrobe, PBR, lighting, rig, anti-drift |
| `tokens/lora-caption-schema.json` | Trigger token, tags, ratios, seed strategy, caption examples, consent gate |
| `tokens/ai-prompts.json` | 7 copy-paste `[SLOT]` image/video prompt templates |
| `integrations/figma/` | Figma Variables import payload (23 parent + 69 additive variables) |
| `css/an3s-music.css` | Production CSS custom properties, type scale, buttons, panels, player, waveform, grain, reduced-motion and print fallbacks |
| `css/an3s-music-ui.html` | Working player bar, waveform scrubber, notched-tab tracklist, stems card, Chaos Gap CTA, 48px/20px icon demo |
| `tailwind/tailwind.an3s-music.config.js` | Ready-to-drop Tailwind theme extension |
| `svg/icons/` | 16 complete two-tone 48x48 icons + symbol sprite |
| `svg/badges/` | Explicit badge + 3 human/AI provenance badges |
| `svg/` | Lockup alignment template, Chaos Gap divider, Strata timeline, concentric vinyl label, key-light diagram, Tier 3 silhouette, 3-Core companion blueprint |
| `raster/` | 7 deterministic, token-locked procedural PNGs (palette, silhouette, companion, vinyl label, 3000x3000 graphic-block cover, Strata, 6-view geometric blueprint) |
| `docs/01`–`docs/12` | Positioning, typography, component matrix, motion/lighting, character bible, 5-angle analysis, edge cases, roadmap, asset manifest, gap audit, render packets, single-file prompt pack |

## Completion state

- **Classes B, C, D:** 100% created, valid, complete, zero stubs.
- **Class A photoreal:** No image-generation tool available in the build session. Seven token-locked procedural rasters created; nine photoreal assets are honest `[PENDING_RASTER_RENDER]` packets in `docs/11-render-packets.md` with anchor-first ordering, exact prompts, lighting locks and seeds.
- **Parent assets:** Never redrawn. Official `assets/brand/Logos/an3s-wordmark*.svg` referenced via `PARENT_ASSET_SLOT_LOCKED` frames.
- **Attached session ZIPs:** Three identical archives audited as `QUARANTINED_INPUT` (off-palette, light studio background, script typography, off-anchor characters) and excluded from `assets/brand/`.

Full inventory: `docs/09-asset-manifest.md`. Gap audit: `docs/10-gap-audit.md`.
