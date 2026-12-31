# 01 — AN3S-Music Positioning, Naming & Sub-Brand Lockups

## 1. Relationship to parent AN3S

`AN3S` is the parent strategic advisory and experimental-technology identity (Andries Liebenberg, established 2003, South Africa), governed by one dark theme, Neon Night, and the law **"Pink asks, cyan answers."** Parent tagline, preserved verbatim with Oxford comma whenever quoted: **"Fueling growth at the intersection of Strategy, Chaos, and Experimental Tech."**

`AN3S-Music` is an **additive music imprint** of the same identity. It operates simultaneously as:

1. **Music imprint** — catalog, releases, distribution metadata, DSP artist pages.
2. **Artist persona** — Tier 1 digital-twin producer/vocalist anchor (Section 05).
3. **AI-experimental audio lab** — stems, spatial synthesis, discloseable AI-assisted workflows.

It never replaces or dilutes the executive authority of the parent. Parent advisory work keeps the wordmark alone; music releases add a descriptor in a separate locked slot. No parent glyph is re-set, recoloured, outlined, or stretched.

## 2. Naming and casing lock

| Usage | Exact form | Context |
| --- | --- | --- |
| Running prose, release notes, press bios | `AN3S-Music` | Sentences, metadata descriptions, documentation |
| Display descriptor paired with locked parent wordmark | `AN3S` + `MUSIC` | Artwork, banners, thumbnails, stage screens |
| Catalog IDs | `AN3SM-001` | Tabular numerals, DSP metadata, liner notes |
| Spotify / Apple Music artist display name | `AN3S-Music` | Exact string, no punctuation variance |
| Hashtag / handle stem | `AN3SMusic` | Social handles only |
| Forbidden | `ANES`, `An3s`, `A.N.3.S`, `AN3S MUSIC` in running prose, lowercase `an3s` | Hard spell-check gate in `scripts/verify_deliverables.py` |

Punctuation law: `&` in titles, service names and track credits where appropriate (`AN3S-Music & Guests`, `Strategy & Synthesis`); `and` in running prose. Zero exclamation marks, zero emoji.

## 3. Lockup architecture

Parent wordmark geometry is authoritative at `assets/brand/Logos/an3s-wordmark.svg` (glow, >=120px wide) and `assets/brand/Logos/an3s-wordmark-flat.svg` (flat, 72-120px). The `MUSIC` descriptor is a **new additive element** set in Montserrat 800, uppercase, tracking `0.22em`, filled with `gradient-glow` (`#f589d7` -> `#d395f0` -> `#85f5fd`) on dark grounds, or `ink` (`#ffffff`) on print fallback.

| Lockup | Geometry | Measurements (parent wordmark scaled to `W`) | Minimum size | Glow |
| --- | --- | --- | --- | --- |
| Horizontal primary | Official `ΛN3S` left, `MUSIC` right on baseline cap height | Gap `0.25W`; descriptor cap height `0.42 ×` wordmark cap height; clear space `1 ×` height of numeral `3` (`0.737W`) all sides | `W >= 120px`; descriptor omitted below 120px | Parent glow on >=120px; flat below |
| Stacked cover | Official `ΛN3S` top, `MUSIC` centered below | Gap `0.14W`; descriptor tracking `0.32em`; clear space `0.737W` | `W >= 160px` | Parent glow on >=120px |
| Vertical spine / vinyl | Official `ΛN3S` rotated 90deg with `MUSIC` beneath in stacked form | Preserve clear space; never distort aspect ratio | `W >= 96px` | Flat only |
| Dark-tile avatar | Official `an3s-mark.svg` (pink `3` on `deep-space` tile) | No `MUSIC` descriptor, no wordmark beside mark | `32px` minimum; at `<32px` use pure `3` silhouette only | Flat at `<120px` |
| Music-variant emblem | Additive waveform arc around official `3` mark (reserved, not issued in v1) | Only when a dedicated release needs instrumental/AI-lab identity | `64px` | Flat |

**Clear space:** `1 ×` height of numeral `3` (parent 90 units) on all four sides of the complete lockup. In the alignment SVG template this is drawn as dashed guides using `line` (`#d0ccd852`).

**Polarity law inside every lockup:** pink leads (left / top / vocal / human), cyan answers (right / bottom / system / code), violet is midpoint only and never text.

## 4. Sonic-to-visual translation

| Sound domain | Lead pole | Visual mapping |
| --- | --- | --- |
| Vocals, raw lyrics, analog instruments, human impulse, crowd energy | Pink `#fb49b6`, glow `#f589d7` | Left rim light, played waveform, panel lead edge, track title emphasis |
| Reverb, harmony, transition, drop bridge | Violet `#9020ca`, glow `#d395f0` | Halo midpoint, nebula haze, crossfade only; never text |
| Synths, drums/programming, AI/DSP stems, spatial audio, mastering | Cyan `#48e1fd`, blue `#2476f0`, glow `#85f5fd` | Right rim light, buffered waveform, circuit traces, focus ring |
| Silence before the drop, play button, pre-save link, ticket CTA | Chaos Gap (`deep-space` `#03041d`) | 2x numeral-`3`-height central band holding only one offer or action |
| Peak / clip | `danger` `#f2564a` | Waveform clip bar; always with word or icon |
| Mastered / ready | `success` `#8af5b6` | Stem status; always with word or icon |

## 5. Three genre positioning tracks

Cohesion is governed by tokens and polarity, not by genre styling. The same palette, typography, character anchor, halo discipline and icon set apply to all three.

| Track | Genre | Lead expression | Pink asks | Cyan answers | Shared invariant |
| --- | --- | --- | --- | --- | --- |
| A | Cyberpunk / Electronic / Synthwave | Arena synth lead, 118-132 BPM |Analog-style lead vocal, handwritten human lyric fragments | Modular arpeggio, sidechained sub, spatial delay | Single halo, 2px two-tone icons, Chaos Gap drop |
| B | Afro-Electronic / SA Club / Experimental Fusion | Percussion-forward, 112-124 BPM |Call-and-response vocal, local percussion, Human Original badge | Log-drum sample chop, DSP stem grid, mastering telemetry | Same rim polarity; no daylight stock imagery |
| C | Hybrid Alt / Acoustic-Electronic / Bilingual EN-AF | Intimate dynamic, 82-104 BPM |Voice and guitar, Afrikaans/English lyric sheets, reduced neon rim |Subtle sub harmonic, processed texture, AI-assisted harmonic bed | Warm 5000K beauty key preserved; no violet/blue on dense nebula |

## 6. Candidate taglines

| Option | Copy | Use |
| --- | --- | --- |
| 1 — Parent-preserving (recommended) | `FUELING GROWTH AT THE INTERSECTION OF STRATEGY, CHAOS, AND EXPERIMENTAL TECH.` | Press kits, investor/advisory crossover, channel banner; parent tagline verbatim |
| 2 — Music-native | `SIGNAL, CHAOS, SYNTHESIS.` | Release sleeves, stage loops, lyricVideo end cards |
| 3 — Polarity-native | `PINK ASKS. CYAN ANSWERS.` | Campaign hooks, merch, beat-synced motion stingers |

Set all three in `tagline` style (20px / 28px / 600 / 0.32em, uppercase, `gradient-glow`). One line, nothing else on it.

## 7. Brand voice rules

| Surface | Rule | Example |
| --- | --- | --- |
| Song blurbs | One declarative sentence, 18-26 words, verb first, zero hyperbole | `A sub-bass question answered by a cyan arpeggio. Recorded in deep space, mastered for small speakers.` |
| Press bios | Third person, parent established 2003, South Africa, no personal biographical invention | `AN3S-Music extends the AN3S Neon Night identity into original releases, production and experimental audio systems.` |
| Liner notes | Tabular credits in Cascadia Code; `&` in credit strings; explicit stem disclosure | `AN3SM-001 / 124 BPM / D MINOR / VOCALS: HUMAN / HARMONIC BED: AI-ASSISTED` |
| YouTube / Spotify descriptions | Release ID, BPM, key, credits, one link, disclosure badge where applicable | `AN3SM-001. 124 BPM. D minor. Written and produced under the Neon Night law.` |
| Fan replies | Confident, compressed, direct, never emoji or exclamation marks | `The drop lands at 02:14. Listen on headphones.` |

## 8. Asset reference

Complete alignment SVG: `svg/an3s-music-lockup-template.svg`. The parent wordmark is placed via a locked `<image>` reference to `../../assets/brand/Logos/an3s-wordmark.svg`; zero parent paths are recreated.
