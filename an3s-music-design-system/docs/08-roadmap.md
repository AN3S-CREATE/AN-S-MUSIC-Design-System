# 08 — Phased Implementation Roadmap & Definition of Done

## Phase 0 — Audit & Input Reconciliation
- **Owner:** Brand Architect / Design Systems Lead
- **Tools:** `.an3s/tokens.json`, `.an3s/brand-lock.md`, attached session archive audit, `scripts/audit_workspace.py`
- **Milestone:** `10-gap-audit.md` signed off; attached off-palette ZIPs quarantined; unconfirmed inputs registered
- **KPI:** 100 percent of INHERITED vs MISSING items enumerated; 0 off-palette assets in `assets/brand/`
- **Status:** COMPLETE (2026-12-31)

## Phase 1 — Tokens, Lockups & Foundations
- **Owner:** Design Systems Lead / Frontend Engineer
- **Tools:** `scripts/build_tokens.py`, `css/an3s-music.css`, `tailwind/tailwind.an3s-music.config.js`, `svg/an3s-music-lockup-template.svg`, `scripts/build_icons.py`, `scripts/build_diagrams.py`
- **Milestone:** W3C JSON, CSS, Tailwind, 16 icon SVGs, 4 badges, 4 diagrams, lockup template generated and verified
- **KPI:** 23 parent tokens preserved verbatim; 0 unapproved hex; 0 stubs; SVG XML and JSON parse 100 percent pass
- **Status:** COMPLETE (2026-12-31)

## Phase 2 — Character Bible, Dataset & Anchor Renders
- **Owner:** Character Concept Artist / AI Pipeline Lead
- **Tools:** `tokens/character-bible.an3s-music.json`, `tokens/lora-caption-schema.json`, `docs/05-character-bible.md`, `docs/11-render-packets.md`, Tier 3 SVG + raster
- **Milestone:** RP-01 anchor approved, then RP-02, RP-02B, RP-03, RP-04, RP-09 fired in anchor-first order; LoRA dataset captioned and consent-gated
- **KPI:** 64px glasses/goatee test pass on every frame; 0 reversed polarity; 0 off-palette hex; consent documented before training
- **Status:** SPEC + KIT + PILOT TIER 3 COMPLETE; photoreal renders `QUEUED_NEXT_BATCH`

## Phase 3 — DSP & Social Templates
- **Owner:** DSP Release Manager / Motion Director
- **Tools:** `docs/03-component-matrix.md`, `raster/flagship-cover-graphic-block-1x1.png`, `raster/vinyl-label-concentric-1x1.png`, `svg/badges/*`, `css/an3s-music-ui.html`
- **Milestone:** 1:1 release master, 9:16 Canvas, 16:9 YouTube, 4:5 social, OG card, banners and vinyl label approved
- **KPI:** 64x64 thumbnail test pass; 2.5 percent dither on every dark gradient; explicit and provenance badges compliant; locked parent wordmark composited only from official file
- **Status:** GRAPHIC-BLOCK MASTER + VECTORS COMPLETE; photoreal variants `QUEUED_NEXT_BATCH`

## Phase 4 — Motion, Video & 3D Rig
- **Owner:** Motion Director / 3D Character Artist
- **Tools:** `docs/04-motion-and-lighting.md`, `svg/key-light-diagram.svg`, `tokens/ai-prompts.json`, `tokens/character-bible.an3s-music.json → rig3D`
- **Milestone:** BPM-locked Canvas loop, lyric video backdrop, LOD0-LOD3 rig and 22 blendshapes including 10 visemes
- **KPI:** Flash ceiling <=2 Hz; `prefers-reduced-motion` static fallback verified; LOD3 legible at 64px; LUT/HDRI uses Neon Night only
- **Status:** SPEC + CSS MOTION COMPLETE; production rig and video `QUEUED_NEXT_BATCH`

## Phase 5A — Design-Ops Sync (PROD-028)
- **Owner:** Design Systems Lead
- **Tools:** `scripts/build_figma_variables.py`, `.github/workflows/verify-an3s-music.yml`
- **Milestone:** Figma Variables payload generated from `tokens.an3s-music.json`; CI runs all 6 quality gates plus deterministic rebuild check
- **KPI:** 23 parent + 69 additive variables, 0 unapproved hex, 30 generated artifacts byte-identical on rebuild
- **Status:** COMPLETE (2026-12-31)

## Phase 5 — Governance, Merch & Release Operations
- **Owner:** Music Label Creative Director / Legal & IP
- **Tools:** `docs/06-multi-angle-analysis.md`, `docs/07-edge-case-playbook.md`, `docs/09-asset-manifest.md`, `scripts/verify_deliverables.py`
- **Milestone:** Per-release provenance log, font license confirmation, consent records, merch print proofs, 3-5 year persona refresh calendar
- **KPI:** 0 undisclosed AI stems; 0 unconsented likenesses; 0 brand-lock regressions across releases; print proof spot UV / underbase approved
- **Status:** PLAYBOOK + VERIFICATION COMPLETE; operational rollout pending first release

## Ship-Ready Definition of Done

- [ ] All 23 parent colour tokens preserved verbatim; 0 unapproved hex in `an3s-music-design-system/`
- [ ] Parent wordmark never redrawn; all lockups reference `assets/brand/Logos/an3s-wordmark*.svg`
- [ ] `AN3S` casing lock passes; zero `ANES`, `An3s`, `A.N.3.S`, emoji or exclamation marks in sample copy
- [ ] Polarity verified: pink camera-left / lead, cyan camera-right / answer, violet midpoint only, never text
- [ ] Filled CTA uses `on-glow #03041d`; outline CTA uses `ink #ffffff`
- [ ] 2.5 percent monochrome dither present on dark gradient exports
- [ ] All JSON parse, all SVG XML parse, all HTML/CSS files complete with zero stub markers or ellipsis placeholders
- [ ] `scripts/audit_workspace.py`, `pytest`, `ruff check .`, `ruff format --check .`, `scripts/verify_deliverables.py` pass
- [ ] Photoreal Class A renders either created from an approved anchor or explicitly tagged `[PENDING_RASTER_RENDER]` with ready packets, never fabricated
- [ ] Unconfirmed inputs (genre, stage alias, language mix, AI-disclosure policy) resolved by owner before Wave 1 render execution
