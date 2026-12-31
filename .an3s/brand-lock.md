# Verified Brand Allowlist — AN3S

Single source of truth: `https://github.com/AN3S-CREATE/an3s-design-system.git`

- **Source:** local clone at `C:\Users\creat\AppData\Local\Temp\opencode\an3s-design-system`
- **Branch:** `main`
- **Commit SHA:** `7d2a91392611c8310e000f131716b0ca2ac05e52`
- **Read date:** 2026-12-31
- **Token source:** `project/tokens.json` (byte-identical snapshot at `.an3s/tokens.json`, SHA256 `a0c65006c63290c1024b3b56a56e432d161bd6a6341f59e5cd975de333e2b6ee`)
- **Official asset source:** `project/assets/` (copied byte-for-byte into `assets/brand/`)

## Approved palette (exact values from project/tokens.json)

| Token | Value | Permitted usage |
| --- | --- | --- |
| void | #000000 | Outer black bleeds, far end of gradient-space, starfield base |
| deep-space | #03041d | Page ground, fill of panel tab labels, on-glow/on-danger/on-success alias |
| panel | #080a24 | Raised surface fill |
| nebula | #250533 | Purple haze in backgrounds |
| line | #d0ccd852 | Decorative hairline dividers only |
| line-strong | #b2b1b68c | Sole edge of a control (input, select, checkbox) |
| ink | #ffffff | Names, headlines, tab labels, button labels |
| ink-soft | #e3e5e5 | Body copy and service labels |
| ink-muted | #b2b1b6 | Secondary lines, captions, metadata |
| pink | #fb49b6 | Lead neon pole: panel edges, icon primaries, first gradient-neon stop |
| violet | #9020ca | Gradient midpoint, halo ring, nebula light; never text |
| blue | #2476f0 | Electric blue: Core Work panel edge, last gradient-neon stop |
| cyan | #48e1fd | Tech pole: icon details, circuit traces, focus |
| pink-glow | #f589d7 | Light-emitting type, first gradient-glow stop |
| violet-glow | #d395f0 | Middle gradient-glow stop, violet highlighted words |
| cyan-glow | #85f5fd | Light-emitting type, last gradient-glow stop, link alias |
| danger | #f2564a | Errors, failed states, destructive actions |
| success | #8af5b6 | Confirmations and completed states |
| glow-pink stop 1 | #fb49b659 | Bloom around pink-led elements |
| glow-pink stop 2 | #fb49b626 | Bloom around pink-led elements |
| glow-blue stop 1 | #2476f066 | Bloom around blue-led elements |
| glow-blue stop 2 | #2476f02e | Bloom around blue-led elements |
| glow-cyan stop 1 | #48e1fd66 | Hover and active light |
| glow-cyan stop 2 | #48e1fd26 | Hover and active light |

Aliases: `on-glow`, `on-danger`, `on-success` = `deep-space`; `link` = `cyan-glow`; `focus` = `cyan`.
Approved gradients: `linear-gradient(90deg, #f589d7 0%, #d395f0 50%, #85f5fd 100%)`, `linear-gradient(90deg, #fb49b6 0%, #9020ca 50%, #2476f0 100%)`, `radial-gradient(120% 90% at 15% 110%, #250533 0%, #03041d 55%, #000000 100%)`.

## Approved typography

- **sans:** `"Montserrat", "Segoe UI", system-ui, sans-serif`
- **mono:** `ui-monospace, "Cascadia Code", "SF Mono", Menlo, Consolas, monospace`

No font substitutions are permitted unless documented in the design system.

## Approved official assets (copied verbatim to assets/brand/)

Logos: `an3s-loader.svg`, `an3s-mark-180.png`, `an3s-mark-512.png`, `an3s-mark.svg`, `an3s-wordmark-flat.svg`, `an3s-wordmark-on-space.png`, `an3s-wordmark.png`, `an3s-wordmark.svg`, `README.md`.
Icons: `3d-virtualization.svg`, `ai-systems.svg`, `brand-strategy.svg`, `business-growth.svg`, `experimental-marketing.svg`, `innovation-mentorship.svg`, `sales-leadership.svg`, `web-app-development.svg`, `README.md`.
Imagery: `an3s-key-visual.webp`, `an3s-share.png`, `README.md`.

## Rules

- Every hex, RGB/HSL value, gradient stop, SVG fill/stroke, badge colour, and Mermaid theme variable must match an entry above verbatim.
- No AI-generated brand imagery, invented wordmarks, or custom palettes.
- Mermaid diagrams use unstyled GitHub default theme or only allowlisted values.
- Run `python scripts/audit_workspace.py` before finishing any visual change.
