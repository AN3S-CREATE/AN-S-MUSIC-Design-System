# 04 — Motion, Audio-Reactivity & Lighting Language

## 1. Inherited motion law

Parent Motion v1: light first, travel last. Four durations (`120ms`, `240ms`, `420ms`, `4000ms`), one `60ms` stagger capped at 8 children (6 mobile), two curves (`ease-enter`, `ease-in-out`), starfield parallax `0.04` desktop fine pointer only. All motion stops under `prefers-reduced-motion`.

## 2. BPM-locked additive motion tokens

Runtime variables in `css/an3s-music.css` driven by `--an3sm-bpm`:

| Token | Formula (BPM = tracks BPM) | Example at 120 BPM | Target |
| --- | --- | --- | --- |
| `--an3sm-beat-pulse` | `60000 / bpm / 4` | 125ms | 1/4-beat halo ring pulse, opacity 1 -> 0.72 -> 1 |
| `--an3sm-bar-breath` | `4 * 60000 / bpm` | 2000ms | 1-bar nebula and smoke drift |
| `--an3sm-flash-hz-ceiling` | `2` hard max | 2 Hz | Beat-drop flash ceiling, below WCAG 2.3.1 3 Hz limit |

Never strobe above 2 Hz. No full-frame white flashes. Beat-drop reveal uses `ease-drop: cubic-bezier(.2,.7,.2,1)`; halo breathing uses `ease-halo: cubic-bezier(.65,0,.35,1)`.

## 3. Audio-frequency mapping

| Band | Token | Motion response |
| --- | --- | --- |
| Sub-bass 20-120 Hz | `audio.sub-bass` `#fb49b6` | Halo radius +2 percent, 1/4-beat pulse, played waveform bars |
| Mid-harmonic 120 Hz-6 kHz | `audio.mid-harmonic` `#9020ca` | Nebula haze swell only; never text, never solid glyph |
| Treble 6 kHz+ | `audio.treble` `#48e1fd` | Transient-driven circuit trace pulses upper left, buffered waveform bars |
| Peak / clip | `audio.peak-clip` `#f2564a` | Single bar turns `danger` plus `PEAK CHECK` label in stems card |
| Mastered / ready | `audio.mastered` `#8af5b6` | Static status label, no pulse |

Pink asks, cyan answers applies in time as well as space: a pink transient leads, a cyan circuit response follows within 1/4 beat.

## 4. Easing, camera and transition grammar

| Move | Curve | Duration | Rule |
| --- | --- | --- | --- |
| Hover / press | `motion-fast` 120ms | Instant feedback | `glow-cyan` only, no positional jump |
| Edge glow / row fade | `motion-base` 240ms | State change | `ease-enter` |
| Panel reveal / chapter change | `motion-slow` 420ms | Scene transition | `ease-enter`, max 8 children staggered 60ms |
| Halo breathing | `motion-breath` 4000ms | Ambient | `ease-in-out`, 1 ring only |
| Camera slow dolly | Linear, 6-10s | Live visual / Canvas | 3-5 percent scale, never parallax on content |
| Starfield parallax | `0.04` factor | Scroll only | Desktop min-width 1024px, fine pointer, off under reduced motion |
| Orbital arc | `ease-halo` | Seamless loop | Companion entity nodes only, no camera roll |

**Era / chapter transitions:** Crossfade through `deep-space` Chaos Gap (240-420ms), never through white, never through violet-heavy nebula haze with blue marks on top.

## 5. Photosensitivity and accessibility compliance

- Flash/strobe ceiling: **2 Hz**, strictly below WCAG 2.3.1 3 Hz threshold.
- No full-screen luminance jumps; maximum per-frame halo bloom delta 15 percent.
- `@media (prefers-reduced-motion: reduce)` in `an3s-music.css` sets `animation: none !important; transition: none !important` on all descendants, removes halo glow via `--an3sm-glow-zero: none`, and forces `opacity: 1` on beat-reactive elements.
- When audio reactivity is disabled, scrubber playhead, waveform bars and stem statuses remain fully functional as static graphics.

## 6. Lighting rig (character & stage)

`svg/key-light-diagram.svg` and `tokens/character-bible.an3s-music.json → lightingRig` define the exact rig:

```text
        PINK RIM 120° left (1.0)         CYAN RIM 120° right (1.0)
                   \                       /
                    \      [1 HALO]       /
                     \    (SUBJECT)      /
    BEAUTY KEY 35° --->  (5000-5600K / 45%)  <--- FILL 30-45° off-axis 5200K / 25%
                              |
                           CAMERA
```

- Neutral 5000K-5600K beauty key at 45 percent preserves warm-light skin; prevents sickly magenta or corpse-cyan cast.
- Pink `#fb49b6` camera-left rim at ratio 1.0; cyan `#48e1fd` / blue `#2476f0` camera-right rim at ratio 1.0.
- Fill 30-45° off-axis at 25 percent; no frontal specular source.
- Eyeglass glare control: outer lens rim glint only, pupils and irises 100 percent legible in every frame.
- Hair and shoulder separation clears `#03041d` with clipped white pixels below 1 percent of silhouette area.
- Halo discipline: strictly ONE ring per composition; never double-stack, never angel wings or religious iconography.
- Print / small-size fallback: zero glow below 120px wordmark width and in `@media print`.
