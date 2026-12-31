/** AN3S-Music Tailwind theme extension v1.0.0
 * Drop into tailwind.config.js:
 *   const an3sMusic = require("./an3s-music-design-system/tailwind/tailwind.an3s-music.config.js");
 *   module.exports = { presets: [an3sMusic], content: [...] };
 * Parent tokens are preserved verbatim; music tokens are additive.
 */
module.exports = {
  theme: {
    extend: {
      colors: {
        /* Parent grounds and surfaces */
        "an3s-void": "#000000",
        "an3s-deep-space": "#03041d",
        "an3s-panel": "#080a24",
        "an3s-nebula": "#250533",
        "an3s-line": "#d0ccd852",
        "an3s-line-strong": "#b2b1b68c",
        /* Parent inks */
        "an3s-ink": "#ffffff",
        "an3s-ink-soft": "#e3e5e5",
        "an3s-ink-muted": "#b2b1b6",
        /* Parent neons and glow tints */
        "an3s-pink": "#fb49b6",
        "an3s-violet": "#9020ca",
        "an3s-blue": "#2476f0",
        "an3s-cyan": "#48e1fd",
        "an3s-pink-glow": "#f589d7",
        "an3s-violet-glow": "#d395f0",
        "an3s-cyan-glow": "#85f5fd",
        "an3s-link": "#85f5fd",
        "an3s-on-glow": "#03041d",
        /* Parent system and status */
        "an3s-focus": "#48e1fd",
        "an3s-danger": "#f2564a",
        "an3s-on-danger": "#03041d",
        "an3s-success": "#8af5b6",
        "an3s-on-success": "#03041d",
        /* Additive AN3S-Music audio semantics (all aliases of parent values) */
        "an3sm-sub-bass": "#fb49b6",
        "an3sm-mid-harmonic": "#9020ca",
        "an3sm-treble": "#48e1fd",
        "an3sm-played": "#fb49b6",
        "an3sm-buffered": "#48e1fd",
        "an3sm-playhead": "#ffffff",
        "an3sm-peak-clip": "#f2564a",
        "an3sm-mastered": "#8af5b6",
      },
      fontFamily: {
        "an3s-sans": ['"Montserrat"', '"Segoe UI"', "system-ui", "sans-serif"],
        "an3s-mono": ['"Cascadia Code"', "ui-monospace", '"SF Mono"', "Menlo", "Consolas", "monospace"],
      },
      fontSize: {
        "an3s-name-light": ["56px", { lineHeight: "68px", fontWeight: "300", letterSpacing: "0.04em" }],
        "an3s-name-bold": ["56px", { lineHeight: "68px", fontWeight: "800", letterSpacing: "0.02em" }],
        "an3s-tagline": ["20px", { lineHeight: "28px", fontWeight: "600", letterSpacing: "0.32em" }],
        "an3s-statement": ["24px", { lineHeight: "34px", fontWeight: "400", letterSpacing: "0.14em" }],
        "an3s-label": ["15px", { lineHeight: "20px", fontWeight: "600", letterSpacing: "0.22em" }],
        "an3s-eyebrow": ["13px", { lineHeight: "16px", fontWeight: "500", letterSpacing: "0.24em" }],
        "an3s-service": ["14px", { lineHeight: "18px", fontWeight: "500", letterSpacing: "0.03em" }],
        "an3s-action": ["14px", { lineHeight: "20px", fontWeight: "700", letterSpacing: "0.16em" }],
        "an3s-heading": ["28px", { lineHeight: "36px", fontWeight: "700", letterSpacing: "0.01em" }],
        "an3s-body": ["16px", { lineHeight: "26px", fontWeight: "400" }],
        "an3s-caption": ["13px", { lineHeight: "18px", fontWeight: "500", letterSpacing: "0.02em" }],
        "an3s-code": ["14px", { lineHeight: "22px", fontWeight: "400" }],
      },
      spacing: {
        "an3s-1": "4px",
        "an3s-2": "8px",
        "an3s-3": "12px",
        "an3s-4": "16px",
        "an3s-5": "24px",
        "an3s-6": "32px",
        "an3s-7": "48px",
        "an3s-8": "72px",
        "an3sm-9": "96px",
        "an3sm-10": "144px",
      },
      borderRadius: {
        "an3s-sm": "6px",
        "an3s-md": "10px",
        "an3s-lg": "18px",
        "an3s-full": "9999px",
      },
      backgroundImage: {
        "an3s-gradient-neon": "linear-gradient(90deg, #fb49b6 0%, #9020ca 50%, #2476f0 100%)",
        "an3s-gradient-glow": "linear-gradient(90deg, #f589d7 0%, #d395f0 50%, #85f5fd 100%)",
        "an3s-gradient-space": "radial-gradient(120% 90% at 15% 110%, #250533 0%, #03041d 55%, #000000 100%)",
      },
      boxShadow: {
        "an3s-glow-pink": "0 0 14px #fb49b659, 0 0 40px #fb49b626",
        "an3s-glow-blue": "0 0 14px #2476f066, 0 0 40px #2476f02e",
        "an3s-glow-cyan": "0 0 12px #48e1fd66, 0 0 32px #48e1fd26",
        "an3s-focus-ring": "0 0 0 2px #03041d, 0 0 0 4px #48e1fd",
        "an3sm-stage-wall": "0 0 40px #2476f066, 0 0 96px #2476f02e",
      },
      maxWidth: {
        "an3s-measure": "68ch",
      },
      height: {
        "an3s-control": "44px",
        "an3s-icon-tile": "48px",
        "an3s-icon-inline": "20px",
      },
      zIndex: {
        "an3sm-starfield": "0",
        "an3sm-nebula": "10",
        "an3sm-wave": "20",
        "an3sm-halo": "30",
        "an3sm-character": "40",
        "an3sm-hud": "50",
        "an3sm-tab": "60",
        "an3sm-cta": "70",
        "an3sm-focus": "80",
      },
      transitionTimingFunction: {
        "an3s-enter": "cubic-bezier(.2,.7,.2,1)",
        "an3s-in-out": "cubic-bezier(.65,0,.35,1)",
      },
      transitionDuration: {
        "an3s-fast": "120ms",
        "an3s-base": "240ms",
        "an3s-slow": "420ms",
        "an3s-breath": "4000ms",
      },
    },
  },
  plugins: [],
};
