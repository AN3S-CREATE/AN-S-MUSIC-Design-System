# 02 — Extended Typography, Micro-Copy & Bilingual Lyric Rules

## 1. Inherited type lock

Sole sans: **Montserrat 300-800**. Sole mono: **Cascadia Code** (fallback `monospace`). Never substitute a commercial font or brush script. Display styles set in capitals with tracking widening as size drops; text and code styles in sentence case. Full 12-style hierarchy is preserved verbatim in `css/an3s-music.css` and `tailwind/tailwind.an3s-music.config.js`.

| Style | Size / Line | Weight | Tracking | AN3S-Music role |
| --- | --- | --- | --- | --- |
| `name-light` | 56 / 68px | 300 | 0.04em | Upper half of crossover artist lockups |
| `name-bold` | 56 / 68px | 800 | 0.02em | Lower half of crossover artist lockups |
| `tagline` | 20 / 28px | 600 | 0.32em | `gradient-glow` campaign lines, one line only |
| `statement` | 24 / 34px | 400 | 0.14em | Release descriptor under title |
| `label` | 15 / 20px | 600 | 0.22em | Panel tab labels, section kickers |
| `eyebrow` | 13 / 16px | 500 | 0.24em | `EST. 2003`, release date, format markers |
| `service` | 14 / 18px | 500 | 0.03em | Featured artist credits, discipline labels |
| `action` | 14 / 20px | 700 | 0.16em | CTA labels, verb first |
| `heading` | 28 / 36px | 700 | 0.01em | Track titles, section headings |
| `body` | 16 / 26px | 400 | 0 | Blurbs, liner notes, lyric sheets |
| `caption` | 13 / 18px | 500 | 0.02em | Metadata, figure notes, footers |
| `code` | 14 / 22px | 400 | 0 | Stems, DSP metadata, catalog tables |

## 2. Tabular numerals law

Apply `font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;` (`.an3sm-tabular`) to every numeric field so columns stay aligned during playback, scrubbing and metadata updates:

- BPM: `124 BPM`
- Duration: `03:42`
- Catalog ID: `AN3SM-001`
- Chart position: `#14`
- Timestamps: `00:00 / 02:14 / 03:42`
- Strata years: `2000` through `2026`

Never use proportional numerals in transport bars, tracklists, stems tables or timeline SVG labels.

## 3. Release title and credit lockups

```text
┌──────────────────────────────────────────────────────────┐
│ [LOCKED ΛN3S WORDMARK]  MUSIC                            │  eyebrow / 0.737W clear space
│                                                          │
│ SIGNAL & SYNTHESIS                                       │  heading 28/36 700, ink
│ AN3S-MUSIC & GUESTS                                      │  service 14/18 500, ink-soft
│ ──────────────────────────────────────────────────────── │  line hairline
│ [124 BPM] [D MINOR] [AN3SM-001] [EXPLICIT SVG]           │  eyebrow chips + explicit badge
└──────────────────────────────────────────────────────────┘
```

- Use `&` in titles, service names and track credits: `Signal & Synthesis`, `AN3S-MUSIC & Guests`.
- Use `and` in running prose: `Strategy and synthesis meet in the chorus.`
- `feat.` only when the featured performer is a single guest vocalist or instrumentalist; `&` for co-lead billing. Both set in `service` style, uppercase, no extra punctuation.
- Never place `MUSIC` in violet (`#9020ca`), never set `AN3S` in anything but capitals with numeral `3`.

## 4. Explicit badge and provenance badges

| Asset | Size | Placement | Rule |
| --- | --- | --- | --- |
| `svg/badges/explicit-badge.svg` | 64x64 master, 28x28 inline | Lower-right of cover art or DSP metadata slot | `deep-space` ground, `pink` 2px edge, white `E` + `EXPLICIT`; never stock red or black box |
| `svg/badges/human-original.svg` | 208x32 | Liner notes, release description, press kit | Subtle `line-strong` edge; `ink-soft` label |
| `svg/badges/hybrid-ai-assisted.svg` | 224x32 | Same, when any stem is AI-assisted | Pink-left / cyan-right mini waveform |
| `svg/badges/ai-experimental.svg` | 224x32 | Experimental lab releases | Dashed cyan edge, pink node |

Badges never sit on top of the character face, halo or title. Maximum two badges per release surface (one explicit if applicable plus one provenance).

## 5. Key / BPM metadata chips

`an3sm-meta-chip` (13px / 16px / 500 / 0.24em uppercase, `radius-chip: 6px`, `line-strong` edge):
- Pink variant (`pink` edge, `pink-glow` label) = human lead domain.
- Cyan variant (`cyan` edge, `cyan-glow` label) = system / tempo / mastering domain.
- Neutral (`ink-muted`) = key, catalog ID, format.

## 6. Liner notes and DSP descriptions

Cascadia Code 14/22 for the machine-readable block; Montserrat `body` 16/26 for prose. Order: catalog ID, BPM, key, credits, provenance statement, one link. Zero exclamation marks, zero emoji.

```text
AN3SM-001 / 124 BPM / D MINOR / 03:42
VOCALS: HUMAN / ANALOG SUB: HUMAN / HARMONIC BED: AI-ASSISTED
MASTER: 48 kHz / 24-BIT / -9 LUFS / TRUE PEAK -1.0 dBTP
A sub-bass question answered by a cyan arpeggio. Mastered for small speakers.
```

## 7. Bilingual English / Afrikaans lyric sheets

Montserrat ships with Latin Extended coverage. Verify these characters render with consistent cap height, diacritic clearance and no fallback substitution before release:

`ê`, `ë`, `ï`, `ô`, `û`, `é`, `è`, `á`, `í`, `ó`, `ú`

| Diacritic | Example word | Check |
| --- | --- | --- |
| `ê` | `sê` | Circumflex clears cap line in uppercase `SÊ` |
| `ë` | `reën` | Diaeresis does not collide with line-height 26px |
| `ï` | `ïets` | Dot centered above i, no tofu box |
| `ô` | `môre` | Circumflex centered, no clipping in `heading` |
| `û` | `hûs` | Circumflex centered |
| `é`, `è` | `verléé`, `wèrld` | Acute and grave distinct at 13px `caption` |
| `á`, `í`, `ó`, `ú` | `á`, `í`, `ó`, `ú` | Consistent stroke weight with base glyph |

Layout rules:
- English and Afrikaans lines stack in separate `an3sm-lyric-sheet` blocks with a `line` hairline between stanzas, never side-by-side columns on mobile.
- Line height 26px minimum so stacked diacritics never touch the line above.
- `unicode-range: U+0000-024F` on `.an3sm-lyric-sheet` prevents silent mono fallback.
- Never place lyrics in violet or cyan over nebula haze; use `ink-soft` on `deep-space` or `panel`, with one `pink-glow` or `cyan-glow` emphasized word per line maximum.
- Lyric-video subtitles use the low-density backdrop (`RP-08`) with a `deep-space` center safe zone and `ink` text.

## 8. Strata release years

Set years on the `strata-discography-timeline.svg` band in Cascadia Code tabular numerals, one hairline per calendar year `2000-2026`. Cyan `Est. 2003` tick; pink `2026` current-year marker; release ticks `AN3SM-001` through `AN3SM-004` as slots, filled only when a release ships.
