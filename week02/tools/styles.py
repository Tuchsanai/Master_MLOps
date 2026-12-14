"""CSS และ JavaScript หลักของเด็ค Week02_Git_Slides.html (รวมแก้ MUST/SHOULD จาก B0_review.md ครบทุกข้อ)"""

BASE_CSS = r"""
:root {
  --paper: #fbfaf6;
  --paper-warm: #f3efe4;
  --navy: #12305e;
  --navy-deep: #0b1c38;
  --navy-soft: #e9eff8;
  --teal: #0f8f8c;
  --teal-dark: #0b6e6c;
  --teal-soft: #e3f5f4;
  --amber: #d97706;
  --amber-bright: #e87f1c;
  --amber-soft: #fff4e5;
  --green: #15803d;
  --green-soft: #e7f8ed;
  --red: #c92a2a;
  --red-soft: #fdecec;
  --purple: #6d4bb3;
  --purple-soft: #f1ebfc;
  --ink: #1b2636;
  --muted: #4b5d73;
  --line: #dedad0;
  --code-bg: #112035;
  --font: 'NotoSansThaiEmbed', 'NotoSansEmbed', 'IBM Plex Sans Thai', 'Noto Sans Thai', 'Leelawadee UI', 'Segoe UI', sans-serif;
  --mono: 'NotoMonoEmbed', 'JetBrains Mono', 'Cascadia Code', Consolas, monospace;
}

* { box-sizing: border-box; }
html, body {
  margin: 0;
  height: 100%;
  background: #0b1322;
  overflow: hidden;
  font-family: var(--font);
  color: var(--ink);
  -webkit-font-smoothing: antialiased;
}

html.no-anim *, html.no-anim *::before, html.no-anim *::after {
  transition: none !important;
  animation: none !important;
}

#viewport {
  position: fixed;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

#deck {
  width: 1600px;
  height: 900px;
  position: relative;
  transform-origin: center center;
  flex: none;
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.55);
}

.slide {
  position: absolute;
  inset: 0;
  width: 1600px;
  height: 900px;
  background: var(--paper);
  display: none;
  overflow: hidden;
}
.slide.active { display: block; }

/* ==================================================================
   DARK FULL-BLEED COVER / DIVIDER / CLOSING SLIDES
   ================================================================== */
.slide.dark-slide {
  background: #0b162a;
  color: #ffffff;
}
.dark-bg {
  position: absolute;
  inset: 0;
  width: 1600px;
  height: 900px;
  object-fit: cover;
  opacity: 0.92;
}
.dark-scrim {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    95deg,
    rgba(7, 17, 36, 0.90) 0%,
    rgba(10, 24, 48, 0.72) 48%,
    rgba(10, 24, 48, 0.30) 100%
  );
}
.dark-scrim.scrim-center {
  background: linear-gradient(
    180deg,
    rgba(7, 17, 36, 0.76) 0%,
    rgba(9, 21, 43, 0.62) 55%,
    rgba(7, 17, 36, 0.88) 100%
  );
}
.dark-content {
  position: absolute;
  left: 88px;
  top: 130px;
  width: 1020px;
  z-index: 4;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
.dark-kicker {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  align-self: flex-start;
  background: rgba(15, 143, 140, 0.28);
  border: 1.5px solid rgba(94, 234, 212, 0.55);
  color: #99f6e4;
  font-size: 20px;
  font-weight: 700;
  padding: 6px 18px;
  border-radius: 999px;
}
.dark-kicker.amber {
  background: rgba(232, 127, 28, 0.25);
  border-color: rgba(251, 191, 36, 0.65);
  color: #fde68a;
}
.dark-title {
  margin: 0;
  font-size: 52px;
  line-height: 1.48;
  font-weight: 700;
  color: #ffffff;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.45);
}
.dark-title code {
  font-family: var(--mono);
  font-size: 0.88em;
  background: rgba(94, 234, 212, 0.18);
  color: #7ee3dc;
  padding: 2px 14px;
  border-radius: 10px;
  border: 1px solid rgba(94, 234, 212, 0.35);
}
.dark-sub {
  margin: 0;
  font-size: 25px;
  line-height: 1.6;
  color: #dbe7ff;
  max-width: 920px;
  text-shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
}
.dark-meta {
  margin-top: 18px;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 20px;
  color: #cbd5e1;
}
.dark-chip {
  background: rgba(15, 31, 58, 0.78);
  border: 1px solid rgba(203, 213, 225, 0.32);
  padding: 7px 16px;
  border-radius: 10px;
  font-weight: 600;
  color: #f1f5f9;
}
.dark-chip.warn {
  background: rgba(180, 83, 9, 0.35);
  border-color: rgba(251, 191, 36, 0.65);
  color: #fef3c7;
}
.dark-ai-pill {
  position: absolute;
  left: 88px;
  bottom: 22px;
  z-index: 5;
  font-size: 20px;
  line-height: 1.6;
  font-weight: 600;
  color: #e2e8f0;
  background: rgba(11, 22, 42, 0.78);
  border: 1px solid rgba(203, 213, 225, 0.32);
  border-radius: 999px;
  padding: 2px 16px;
}

/* ==================================================================
   STANDARD HEADER (106px) · MUST #1: line-height: 1.65 on .hd h2
   ================================================================== */
.hd {
  position: absolute;
  left: 72px;
  top: 8px;
  width: 1456px;
  height: 108px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding-bottom: 3px;
  border-bottom: 1.5px solid var(--line);
}
.hd-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1px;
}
.kicker {
  font-size: 20px;
  font-weight: 700;
  color: var(--teal-dark);
  line-height: 1.6;
}
.kicker.demo-kicker { color: #b45309; }
.hd-badges {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}
.frame-pill {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  background: var(--paper-warm);
  border: 1px solid #dfd8c8;
  padding: 1px 12px;
  border-radius: 999px;
  line-height: 1.6;
}
.demo-pill {
  font-size: 20px;
  font-weight: 700;
  color: #9a3412;
  background: #ffedd5;
  border: 1.5px solid #e87f1c;
  padding: 1px 12px;
  border-radius: 999px;
  line-height: 1.6;
}
.lab-link-pill {
  font-size: 20px;
  font-weight: 700;
  color: #0b6e6c;
  background: #e3f5f4;
  border: 1.5px solid #0f8f8c;
  padding: 1px 12px;
  border-radius: 999px;
  text-decoration: none;
  line-height: 1.6;
}
.lab-link-pill:hover { background: #0f8f8c; color: #ffffff; }

.hd h2 {
  margin: 0;
  font-size: 28px;
  line-height: 1.65;
  font-weight: 700;
  color: var(--navy);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.hd h2 code {
  font-family: var(--mono);
  font-size: 0.9em;
  background: #e6eef8;
  color: #0e3a75;
  padding: 0 8px;
  border-radius: 7px;
  font-weight: 700;
}

/* ==================================================================
   FIXED STAGE WRAPPER (1456x648 at x=72, y=120)
   ================================================================== */
.stage-wrap {
  position: absolute;
  left: 72px;
  top: 120px;
  width: 1456px;
  height: 648px;
  cursor: zoom-in;
}
.stage-wrap.no-zoom { cursor: default; }

.scene-stage {
  position: relative;
  width: 1456px;
  height: 648px;
  background:
    radial-gradient(ellipse at 18% 18%, rgba(255, 250, 236, 0.92), transparent 55%),
    radial-gradient(ellipse at 85% 22%, rgba(226, 244, 243, 0.48), transparent 52%),
    var(--paper);
  border-radius: 14px;
  overflow: hidden;
}

.stage-svg {
  position: absolute;
  left: 0;
  top: 0;
  width: 1456px;
  height: 648px;
  pointer-events: none;
  z-index: 8;
}
.scene-d .stage-svg { z-index: 3; }
.scene-e .stage-svg { z-index: 7; }
.scene-c .stage-svg { z-index: 7; }

.sp {
  background-repeat: no-repeat;
  background-position: center;
  background-size: contain;
  mix-blend-mode: multiply;
  pointer-events: none;
}
.sp-abs { position: absolute; }

/* ==================================================================
   FULL-STAGE IMAGE SLIDES (Basics, Story, LAB Media)
   ================================================================== */
.media-stage {
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f2ea;
  border: 1.5px solid #e4dfd3;
}
.media-stage.clean-white { background: #fbfaf6; }
.media-stage img.stage-img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  display: block;
  border-radius: 10px;
}
.media-stage img.stage-img.fill-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 12px;
}

/* Split media stage (e.g., GIF + annotated image / 2 GIFs side by side) */
.media-split {
  display: flex;
  gap: 18px;
  padding: 16px 18px 46px;
  align-items: stretch;
  justify-content: center;
  background: #f5f2ea;
  border: 1.5px solid #e4dfd3;
}
.media-pane {
  flex: 1 1 0;
  min-width: 0;
  background: #ffffff;
  border: 2px solid #d9e1ec;
  border-radius: 12px;
  padding: 10px 12px 12px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  position: relative;
  cursor: zoom-in;
  transition: border-color 0.15s, box-shadow 0.15s;
}
.media-pane:hover {
  border-color: var(--teal);
  box-shadow: 0 4px 16px rgba(15, 143, 140, 0.18);
}
.media-pane.pane-wide { flex: 1.28 1 0; }
.media-pane.pane-narrow { flex: 0.92 1 0; }
.lb-single-pane {
  width: 1456px;
  height: 648px;
  background: #ffffff;
  border-radius: 14px;
  padding: 16px 22px 44px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  position: relative;
  overflow: hidden;
}
.lb-single-pane .mp-hdr { font-size: 22px; }
.lb-single-pane .mp-img-box {
  flex: 1 1 0;
  min-height: 0;
  background: #fbfaf6;
}
.lb-single-pane .mp-img-box img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
}
.mp-hdr {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.6;
}
.mp-tag {
  font-size: 20px;
  font-weight: 700;
  background: #fff4e5;
  color: #9a3412;
  border: 1.5px solid #e87f1c;
  padding: 1px 10px;
  border-radius: 999px;
  white-space: nowrap;
  line-height: 1.6;
}
.mp-tag.teal { background: var(--teal-soft); color: var(--teal-dark); border-color: var(--teal); }
.mp-img-box {
  flex: 1 1 0;
  min-height: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border-radius: 8px;
  background: #faf9f5;
}
.mp-img-box img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  display: block;
}

/* HTML Overlay Chips on AI Illustrations */
.ov-chip {
  position: absolute;
  z-index: 6;
  background: rgba(255, 255, 255, 0.94);
  border: 2px solid #cbd5e1;
  border-radius: 12px;
  padding: 4px 14px;
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.6;
  box-shadow: 0 5px 14px rgba(18, 48, 94, 0.12);
  white-space: nowrap;
}
.ov-chip.teal  { border-color: var(--teal); background: rgba(227, 245, 244, 0.96); color: #0b5d5b; }
.ov-chip.amber { border-color: var(--amber-bright); background: rgba(255, 244, 229, 0.96); color: #9a3412; }
.ov-chip.navy  { border-color: var(--navy); background: rgba(18, 48, 94, 0.94); color: #ffffff; }
.ov-chip.red   { border-color: var(--red); background: rgba(253, 236, 236, 0.97); color: #991b1b; }
.ov-chip.green { border-color: var(--green); background: rgba(231, 248, 237, 0.96); color: #14532d; }
.ov-chip code {
  font-family: var(--mono);
  font-size: 1em;
  background: rgba(18, 48, 94, 0.09);
  padding: 0 6px;
  border-radius: 5px;
}
.ov-chip.navy code { background: rgba(255, 255, 255, 0.18); color: #99f6e4; }

.ov-code-card {
  position: absolute;
  z-index: 7;
  background: var(--code-bg);
  color: #e6eefc;
  border: 2px solid #2b446b;
  border-radius: 12px;
  padding: 10px 16px;
  box-shadow: 0 10px 24px rgba(11, 22, 42, 0.25);
}
.ov-code-card .oc-hd {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: #7ee3dc;
  margin-bottom: 6px;
  line-height: 1.6;
}
.ov-code-card pre {
  margin: 0;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.5;
  color: #f8fafc;
}

/* ==================================================================
   STAGE META PILLS (bare repo + AI credit + commit note)
   ================================================================== */
.stage-meta {
  position: absolute;
  right: 14px;
  bottom: 6px;
  z-index: 12;
  display: flex;
  align-items: center;
  gap: 8px;
}
.meta-pill {
  font-size: 20px;
  font-weight: 600;
  color: #3f4f63;
  background: rgba(242, 238, 228, 0.95);
  border: 1px solid #d5ccb8;
  border-radius: 999px;
  padding: 1px 13px;
  white-space: nowrap;
  line-height: 1.6;
}
.meta-pill.warn {
  background: rgba(255, 244, 229, 0.96);
  border-color: #e87f1c;
  color: #9a3412;
  font-weight: 700;
}

/* ==================================================================
   SCENE B — 4 AREAS WORKBENCH (Fixed coordinates 0 px delta!)
   ================================================================== */
.zone-wash { position: absolute; border-radius: 26px; }
.wash-wd    { background: linear-gradient(180deg, rgba(232, 127, 28, 0.06) 0%, rgba(232, 127, 28, 0.024) 100%); }
.wash-stage { background: linear-gradient(180deg, rgba(15, 143, 140, 0.065) 0%, rgba(15, 143, 140, 0.024) 100%); }
.wash-local { background: linear-gradient(180deg, rgba(18, 48, 94, 0.055) 0%, rgba(18, 48, 94, 0.02) 100%); }
.wash-rem   { background: linear-gradient(180deg, rgba(15, 143, 140, 0.058) 0%, rgba(18, 48, 94, 0.022) 100%); }

.machine-pill {
  position: absolute;
  z-index: 9;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.92);
  border: 1.5px solid #d5cebe;
  border-radius: 999px;
  padding: 1px 14px;
  font-size: 20px;
  color: var(--navy);
  font-weight: 700;
  line-height: 1.6;
}
.machine-pill.teammate {
  background: #fff7ed;
  border-color: #e87f1c;
  color: #9a3412;
}
.machine-pill.demo {
  background: #fef3c7;
  border-color: #d97706;
  color: #92400e;
}
.machine-pill code {
  font-family: var(--mono);
  font-size: 20px;
  color: var(--teal-dark);
  background: transparent;
  padding: 0;
}
.machine-pill.teammate code { color: #c2410c; }
.mp-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--teal);
  display: inline-block;
}
.machine-pill.teammate .mp-dot { background: #e87f1c; }
.machine-pill.demo .mp-dot { background: #d97706; }

.reminder-pill {
  position: absolute;
  z-index: 9;
  background: var(--teal-soft);
  border: 1.5px solid var(--teal);
  color: var(--teal-dark);
  border-radius: 999px;
  padding: 1px 14px;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.6;
}

.zone-hd {
  position: absolute;
  z-index: 6;
  text-align: center;
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.6;
}

/* File items (image-first, fixed 2.5px border) */
.fitem {
  position: absolute;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  padding: 4px 2px 2px;
  border-radius: 14px;
  border: 2.5px solid transparent;
  background: transparent;
}
.fitem.st-added {
  border-color: var(--green);
  background: rgba(231, 248, 237, 0.52);
  box-shadow: 0 0 0 4px rgba(21, 128, 61, 0.16);
}
.fitem.st-modified {
  border-color: var(--amber-bright);
  background: rgba(255, 244, 229, 0.58);
  box-shadow: 0 0 0 4px rgba(232, 127, 28, 0.16);
}
.fitem.st-staged-mod {
  border-color: var(--green);
  background: rgba(231, 248, 237, 0.56);
  box-shadow: 0 0 0 4px rgba(21, 128, 61, 0.18);
}
.fitem .ficon { width: 48px; height: 48px; flex: none; }
.fitem.on-tray .ficon { width: 44px; height: 44px; }
.fitem .ficon.is-dim { opacity: 0.45; }
.fitem .fname {
  margin-top: 2px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.025em;
  color: var(--navy);
  line-height: 1.25;
  text-align: center;
  white-space: nowrap;
}
.fitem.on-tray .fname {
  background: rgba(251, 250, 246, 0.94);
  padding: 1px 8px;
  border-radius: 6px;
  box-shadow: 0 1px 4px rgba(18, 48, 94, 0.08);
}
.fitem.st-untracked .fname { color: #9a3412; }
.fitem.st-added .fname, .fitem.st-staged-mod .fname { color: #14532d; }
.fitem.st-modified .fname { color: #b45309; }
.fitem .fname.is-dim { color: #64748b; }
.fitem .fname.is-calm { color: #334e70; }

.fbadge {
  position: absolute;
  top: 1px;
  right: 12px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  line-height: 1.1;
  padding: 1px 7px;
  border-radius: 7px;
}
.fbadge.st-untracked  { background: #ffedd5; color: #9a3412; border: 1.5px solid #e87f1c; }
.fbadge.st-added      { background: var(--green); color: #ffffff; }
.fbadge.st-staged-mod { background: var(--green); color: #ffffff; }
.fbadge.st-modified   { background: #fef3c7; color: #b45309; border: 1.5px solid #d97706; }
.fbadge.st-ignored    { background: #e2e8f0; color: #475569; border: 1.5px solid #94a3b8; }

/* SHOULD #4: Status text >= 20px so >= 16px at 720p */
.tray-note {
  position: absolute;
  z-index: 6;
  text-align: center;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.6;
  white-space: nowrap;
}
.tray-note.tn-add  { color: var(--green); }
.tray-note.tn-mod  { color: #b45309; }
.tray-note.tn-calm { color: #334e70; }

/* Inline diff popover for B.11 / B.12 / B.13 (doesn't move any files!) */
.b-diff-box {
  position: absolute;
  z-index: 9;
  left: 394px;
  top: 444px;
  width: 360px;
  background: var(--code-bg);
  border: 2px solid #2c466e;
  border-radius: 10px;
  padding: 5px 10px;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.24;
  color: #e2e8f0;
  box-shadow: 0 6px 16px rgba(11, 22, 42, 0.2);
}
.b-diff-box .bd-hd { color: #7ee3dc; font-weight: 700; margin-bottom: 1px; }
.b-diff-box .bd-del { color: #fca5a5; white-space: pre-wrap; word-break: break-word; }
.b-diff-box .bd-add { color: #86efac; white-space: pre-wrap; word-break: break-word; }
.b-diff-box .bd-meta { color: #cbd5e1; white-space: pre-wrap; word-break: break-word; }

/* Interactive LAB 1 Experiments (click-to-reveal one set at a time) */
.exp-card {
  position: absolute;
  background: #ffffff;
  border: 2.5px solid #cfd8e6;
  border-radius: 14px;
  padding: 11px 16px;
  display: flex;
  align-items: flex-start;
  gap: 14px;
  cursor: pointer;
  transition: border-color 0.15s, box-shadow 0.15s, background 0.15s;
}
.exp-card:hover {
  border-color: var(--teal);
  box-shadow: 0 4px 14px rgba(15, 143, 140, 0.14);
}
.exp-card.revealed {
  border-color: var(--teal);
  background: #f5fcfb;
}
.exp-ans {
  display: none;
  margin-top: 4px;
  padding: 3px 10px;
  background: #e3f5f4;
  border-radius: 8px;
  font-size: 20px;
  font-weight: 700;
  color: #0b5d5b;
  line-height: 1.6;
}
.exp-card.revealed .exp-ans { display: block; }
.exp-card.revealed .exp-prompt-hint { display: none; }
.exp-prompt-hint {
  margin-top: 4px;
  display: inline-block;
  font-size: 20px;
  font-weight: 700;
  color: #9a3412;
  background: #fff4e5;
  border: 1.5px solid #e87f1c;
  border-radius: 8px;
  padding: 1px 10px;
  line-height: 1.6;
}
.exp-cmd-code {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: #0e3a75;
  background: #eef3fa;
  padding: 1px 7px;
  border-radius: 6px;
  display: inline-block;
  margin-top: 2px;
}

/* Teammate GPU callout on B.07 */
.b-peer-callout {
  position: absolute;
  z-index: 10;
  left: 1116px;
  top: 400px;
  width: 326px;
  background: #fff8ee;
  border: 2.5px solid #e87f1c;
  border-radius: 13px;
  padding: 8px 12px;
  box-shadow: 0 8px 20px rgba(217, 119, 6, 0.16);
}
.b-peer-top {
  display: flex;
  align-items: center;
  gap: 8px;
}
.b-peer-ic { width: 68px; height: 50px; flex: none; }
.b-peer-title { font-size: 20px; font-weight: 700; color: #9a3412; line-height: 1.6; }
.b-peer-sub { font-family: var(--mono); font-size: 20px; font-weight: 700; color: var(--navy); margin-top: 2px; letter-spacing: -0.04em; }

/* Commit Polaroid card in Scene B */
.photo-card {
  position: absolute;
  z-index: 6;
  background: #ffffff;
  border-radius: 13px;
  border: 3px solid #cfd8e6;
  padding: 6px 10px 7px;
  box-shadow: 0 5px 14px rgba(18, 48, 94, 0.08);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.photo-card.st-new {
  border-color: var(--amber-bright);
  box-shadow: 0 0 0 4px rgba(232, 127, 28, 0.16), 0 8px 18px rgba(217, 119, 6, 0.15);
}
.photo-card.st-new-teal {
  border-color: var(--teal);
  box-shadow: 0 0 0 4px rgba(15, 143, 140, 0.16), 0 8px 18px rgba(15, 143, 140, 0.15);
}
.photo-card.st-synced { border-color: #7ea3cf; }

.pc-head { display: flex; align-items: center; gap: 8px; }
.pc-tag {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: var(--navy);
  color: #ffffff;
  padding: 1px 8px;
  border-radius: 6px;
  line-height: 1.25;
}
.pc-sha {
  font-family: var(--mono);
  font-size: 21px;
  font-weight: 700;
  color: var(--teal-dark);
  line-height: 1.25;
}
.pc-cnt {
  margin-left: auto;
  font-size: 20px;
  font-weight: 700;
  color: var(--muted);
  white-space: nowrap;
  line-height: 1.6;
}
.pc-snap {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: center;
  gap: 1px;
  background: #f5f7fb;
  border-radius: 8px;
  padding: 2px 8px;
}
.pc-icons { display: inline-flex; align-items: center; gap: 4px; flex: none; }
.p-mini-ic { display: inline-block; width: 22px; height: 24px; flex: none; }
/* MUST #1: line-height: 1.65 so Thai vowels/tones NEVER clip */
.pc-msg {
  font-size: 20px;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.65;
  white-space: nowrap;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
}

.ptr-slots {
  display: grid;
  grid-template-columns: 146px 144px;
  gap: 6px;
  align-items: center;
  min-height: 32px;
}
.ptr-slots-rem { grid-template-columns: 104px; }
.ptr {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.04em;
  padding: 2px 5px;
  border-radius: 7px;
  white-space: nowrap;
  line-height: 1.25;
}
.ptr-ghost { visibility: hidden; border: 1.5px solid transparent; }
.arr { font-family: var(--font); font-weight: 700; margin: 0 2px; }
.ptr-main   { background: var(--navy); color: #ffffff; border: 1.5px solid var(--navy); }
.ptr-origin { background: var(--purple-soft); color: var(--purple); border: 1.5px solid #b99ef0; }
.ptr-remote { background: var(--teal); color: #ffffff; border: 1.5px solid var(--teal); }

.par-arrow {
  position: absolute;
  left: 50%;
  bottom: -22px;
  transform: translateX(-50%);
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1;
}

/* SHOULD #3: Compact stacked photo spines without duplicated 8-row tables */
.photo-edge {
  position: absolute;
  z-index: 6;
  background: #ffffff;
  border: 2.5px solid #d4dde9;
  border-radius: 10px;
  padding: 0 12px;
  display: flex;
  align-items: center;
  gap: 10px;
  box-shadow: 0 2px 6px rgba(18, 48, 94, 0.05);
}
.photo-edge.edge-arrived {
  border-color: var(--teal);
  background: #f0fbfa;
}
.photo-edge.edge-muted {
  background: #f8fafc;
  border-color: #dde3ec;
}
.edge-badge {
  margin-left: auto;
  font-size: 20px;
  font-weight: 700;
  color: var(--teal-dark);
  background: var(--teal-soft);
  padding: 0 9px;
  border-radius: 999px;
  white-space: nowrap;
  line-height: 1.6;
}
.edge-sub {
  margin-left: auto;
  font-size: 20px;
  font-weight: 600;
  color: #64748b;
  white-space: nowrap;
  line-height: 1.6;
}

/* SHOULD #4: Status text >= 20px (>= 16px at 720p) */
.zone-line {
  position: absolute;
  z-index: 6;
  top: 556px;
  width: 332px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.04em;
  white-space: nowrap;
  line-height: 1.35;
}
.zone-line.zl-calm  { left: 766px; color: #334e70; }
.zone-line.zl-ahead { left: 766px; color: #9a3412; }
.zone-line.zl-teal  { left: 1114px; color: #0b6e6c; }
.zl-pill {
  background: var(--amber-soft);
  color: #b45309;
  border: 1.5px solid #e87f1c;
  padding: 0 6px;
  border-radius: 6px;
  font-size: 20px;
}

.status-legend {
  position: absolute;
  left: 16px;
  bottom: 6px;
  z-index: 9;
  display: flex;
  align-items: center;
  gap: 14px;
  font-size: 20px;
  font-weight: 600;
  color: var(--muted);
  line-height: 1.6;
}
.leg-item { display: inline-flex; align-items: center; gap: 6px; }
.sw {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-style: normal;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  min-width: 30px;
  height: 26px;
  padding: 0 6px;
  border-radius: 6px;
}
.sw-untracked { background: #ffedd5; color: #9a3412; border: 1.5px solid #e87f1c; }
.sw-added     { background: var(--green); color: #ffffff; }
.sw-modified  { background: #fef3c7; color: #b45309; border: 1.5px solid #d97706; }
.sw-ignored   { background: #e2e8f0; color: #475569; border: 1.5px solid #94a3b8; }

/* ==================================================================
   SCENE D — POINTERS ON DUAL RAIL (D.01..D.09)
   ================================================================== */
.rail-wash { position: absolute; border-radius: 22px; }
.wash-rem-rail { background: linear-gradient(90deg, rgba(15, 143, 140, 0.068) 0%, rgba(15, 143, 140, 0.025) 100%); }
.wash-loc-rail { background: linear-gradient(90deg, rgba(18, 48, 94, 0.048) 0%, rgba(232, 127, 28, 0.03) 100%); }
.wash-loc-rail.peer { background: linear-gradient(90deg, rgba(232, 127, 28, 0.07) 0%, rgba(15, 143, 140, 0.035) 100%); }

.tri-pointers {
  position: absolute;
  z-index: 9;
  display: flex;
  gap: 8px;
}
.tp-item {
  display: flex;
  align-items: center;
  gap: 6px;
  background: #ffffff;
  border: 2px solid #dce2ea;
  border-radius: 10px;
  padding: 1px 10px;
  box-shadow: 0 2px 6px rgba(18, 48, 94, 0.05);
}
.tp-k { font-size: 20px; font-weight: 700; color: var(--muted); line-height: 1.6; }
.tp-v { font-family: var(--mono); font-size: 20px; font-weight: 700; }
.tp-c { font-family: var(--font); font-size: 20px; font-weight: 700; opacity: 0.85; line-height: 1.6; }
.tp-main   { border-color: #9cb4d6; background: #f2f6fc; }
.tp-main .tp-v { color: var(--navy); }
.tp-origin { border-color: #cbb6f5; background: var(--purple-soft); }
.tp-origin .tp-v { color: var(--purple); }
.tp-remote { border-color: #8bd4cf; background: var(--teal-soft); }
.tp-remote .tp-v { color: #0b6e6c; }

.rail-side-lbl {
  position: absolute;
  z-index: 6;
  text-align: center;
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.6;
}

.rem-node {
  position: absolute;
  z-index: 6;
  background: #ffffff;
  border: 3px solid #cfd9e6;
  border-radius: 12px;
  padding: 0 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}
.rem-node.rem-pushed { border-color: #7ccfc9; }
.rem-node.rem-head {
  border-color: var(--teal);
  box-shadow: 0 0 0 4px rgba(15, 143, 140, 0.16);
}
.rem-ptr-top {
  position: absolute;
  top: -36px;
  left: 50%;
  transform: translateX(-50%);
  font-family: var(--font);
  font-size: 20px;
  letter-spacing: 0;
  padding: 1px 13px;
}
.rn-tag {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: var(--teal);
  color: #ffffff;
  padding: 1px 8px;
  border-radius: 6px;
}
.rn-sha {
  font-family: var(--mono);
  font-size: 21px;
  font-weight: 700;
  color: var(--navy);
}
.rem-node.rem-unpushed { background: #f5f9f7; border: 3px dashed #cbd5e1; }
.rn-empty-lbl { font-size: 20px; color: #526378; font-weight: 700; white-space: nowrap; line-height: 1.6; }
.rem-node.rem-blank { background: #f4f9f7; border: 3px dashed #d5dfe9; }
.rn-blank-lbl { font-family: var(--mono); font-size: 20px; color: #94a3b8; font-weight: 700; }

.rail-photo {
  position: absolute;
  z-index: 6;
  background: #ffffff;
  border-radius: 13px;
  border: 3px solid #d4dde9;
  padding: 5px 10px 6px;
  box-shadow: 0 6px 14px rgba(18, 48, 94, 0.08);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.rail-photo.rp-pinned { border-color: #9f82db; box-shadow: 0 6px 14px rgba(109, 75, 179, 0.14); }
.rail-photo.rp-ahead  { border-color: #eab36c; }
.rail-photo.rp-behind { border-color: #8bd4cf; background: #f5fcfb; }
.rail-photo.rp-active { border-color: var(--navy); box-shadow: 0 0 0 4px rgba(18, 48, 94, 0.16), 0 10px 20px rgba(18, 48, 94, 0.14); }
.rail-photo.rp-synced { border-color: var(--teal); box-shadow: 0 0 0 4px rgba(15, 143, 140, 0.16), 0 10px 20px rgba(15, 143, 140, 0.14); }
.rail-photo.rail-blank {
  background: #f8f6f0;
  border: 3px dashed #d2dbe6;
  box-shadow: none;
  align-items: center;
  justify-content: center;
}
.rp-blank-lbl { font-family: var(--mono); font-size: 20px; font-weight: 700; color: #94a3b8; line-height: 1.6; }
.rp-top { display: flex; align-items: center; gap: 8px; }
/* MUST #1: line-height: 1.65 so Thai stacked vowels/tones NEVER clip */
.rp-msg {
  font-size: 20px;
  font-weight: 700;
  color: var(--ink);
  letter-spacing: -0.025em;
  line-height: 1.65;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.rp-sub {
  font-size: 20px;
  font-weight: 600;
  color: var(--muted);
  background: #f5f7fb;
  border-radius: 7px;
  padding: 1px 8px;
  line-height: 1.65;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.rp-score {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 600;
  border-radius: 8px;
  padding: 1px 8px;
  display: flex;
  align-items: baseline;
  justify-content: space-between;
}
.rp-score b { font-size: 21px; font-weight: 700; }
.rp-score.m-good { background: var(--green-soft); color: var(--green); }
.rp-score.m-drop { background: var(--amber-soft); color: #b45309; }

.flag-badge {
  position: absolute;
  z-index: 9;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: var(--navy);
  color: #ffffff;
  padding: 5px 14px;
  border-radius: 10px;
  box-shadow: 0 4px 12px rgba(18, 48, 94, 0.22);
  white-space: nowrap;
}
.bm-info {
  position: absolute;
  z-index: 9;
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 3px;
  text-align: right;
}
.bm-info.align-left { align-items: flex-start; text-align: left; }
.bm-badge {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: var(--purple);
  color: #ffffff;
  padding: 4px 14px;
  border-radius: 9px;
  box-shadow: 0 3px 10px rgba(109, 75, 179, 0.22);
}
/* SHOULD #4: bm-note >= 20px so >= 16px at 720p */
.bm-note {
  font-size: 20px;
  color: #53388d;
  font-weight: 700;
  line-height: 1.6;
  white-space: nowrap;
}

/* Terminal box (used in D, C, Read Commit, E.08, etc.) */
.mini-term {
  position: absolute;
  z-index: 9;
  background: var(--code-bg);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 8px 20px rgba(11, 22, 42, 0.22);
  border: 1.5px solid #263c5e;
}
.mt-bar {
  display: flex;
  align-items: center;
  gap: 9px;
  background: #1a2d4a;
  padding: 3px 14px;
  font-size: 20px;
  line-height: 1.6;
  color: #a9bdd9;
}
.mt-dots { display: inline-flex; gap: 5px; }
.mt-dots i { width: 9px; height: 9px; border-radius: 50%; background: #476085; display: block; }
.mt-title { font-weight: 700; color: #dbe7ff; }
.mt-ref { margin-left: auto; font-family: var(--mono); font-size: 20px; color: #7cd4ce; line-height: 1.6; }
/* SHOULD #4: terminal output >= 20px (>= 16px at 720p) */
.mt-body {
  padding: 7px 16px 9px;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.42;
  color: #e6eefc;
}
.mt-body.compact { font-size: 20px; line-height: 1.38; }
.mt-p { color: #5eead4; margin-right: 7px; user-select: none; }
.mt-out { color: #cbd5e1; white-space: pre; }
.mt-hl {
  color: #fbbf24;
  font-weight: 700;
  background: rgba(251, 191, 36, 0.16);
  padding: 0 6px;
  border-radius: 6px;
}
.mt-ok { color: #5eead4; font-weight: 700; }
.mt-err { color: #fca5a5; font-weight: 700; }
.mt-mask {
  color: #fde68a;
  background: rgba(232, 127, 28, 0.24);
  border: 1px dashed #fbbf24;
  padding: 1px 10px;
  border-radius: 6px;
  font-family: var(--font);
  font-weight: 700;
}

/* ==================================================================
   SCENE F — REPRODUCIBILITY WORKBENCH & INTERACTIVE w_run
   ================================================================== */
.f-panel {
  position: absolute;
  background: #ffffff;
  border: 2px solid #d9e1ec;
  border-radius: 16px;
  padding: 16px 20px;
  box-shadow: 0 6px 16px rgba(18, 48, 94, 0.06);
}
.f-panel-hd {
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.f-code-box {
  background: var(--code-bg);
  color: #e6eefc;
  border-radius: 11px;
  padding: 10px 16px;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.48;
}
.f-code-hl {
  background: rgba(21, 128, 61, 0.35);
  color: #86efac;
  border: 1px solid #4ade80;
  padding: 1px 6px;
  border-radius: 5px;
  font-weight: 700;
}
.f-warn-chip {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #fff4e5;
  border: 1.5px solid #e87f1c;
  color: #9a3412;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.6;
  padding: 3px 12px;
  border-radius: 10px;
}

/* ==================================================================
   SCENE E — PIPELINE & HERO FORMULA
   ================================================================== */
.e-station {
  position: absolute;
  width: 288px;
  height: 296px;
  border-radius: 20px;
  border: 3px solid #cfd8e6;
  background: #ffffff;
  padding: 14px 14px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  box-shadow: 0 6px 16px rgba(18, 48, 94, 0.07);
}
.e-station.st-dim {
  background: #f5f3ec;
  border: 3px dashed #d3dae5;
  box-shadow: none;
  opacity: 0.42;
}
.e-station.st-lit-teal  { border-color: var(--teal); box-shadow: 0 0 0 4px rgba(15, 143, 140, 0.14); }
.e-station.st-lit-amber { border-color: var(--amber-bright); box-shadow: 0 0 0 4px rgba(232, 127, 28, 0.16); }
.e-station.st-lit-navy  { border-color: var(--navy); box-shadow: 0 0 0 4px rgba(18, 48, 94, 0.14); }
.e-station.st-lit-red   { border-color: var(--red); box-shadow: 0 0 0 4px rgba(201, 42, 42, 0.16); }
.e-st-hd { font-size: 20px; font-weight: 700; color: var(--navy); text-align: center; line-height: 1.35; }
.e-st-sp { width: 120px; height: 96px; flex: none; }
.e-st-list {
  width: 100%;
  background: #f5f7fb;
  border-radius: 10px;
  padding: 8px 10px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.45;
  text-align: center;
}
.e-st-list.teal  { background: var(--teal-soft); color: var(--teal-dark); }
.e-st-list.amber { background: var(--amber-soft); color: #9a3412; }
.e-st-list.red   { background: var(--red-soft); color: #991b1b; }

/* Hero Formula E.08 */
.hero-formula-stage {
  background: linear-gradient(135deg, #0d1f3d 0%, #12305e 52%, #0e4a57 100%);
  color: #ffffff;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 28px 48px 54px;
  gap: 24px;
}
.hf-eq {
  display: flex;
  align-items: center;
  gap: 24px;
  font-family: var(--mono);
  font-size: 56px;
  font-weight: 700;
}
.hf-box {
  padding: 14px 32px;
  border-radius: 18px;
  border: 3px solid transparent;
}
.hf-pull  { background: #0f8f8c; border-color: #5eead4; color: #ffffff; box-shadow: 0 10px 30px rgba(15, 143, 140, 0.45); }
.hf-fetch { background: rgba(109, 75, 179, 0.92); border-color: #c4b5fd; color: #ffffff; }
.hf-merge { background: rgba(232, 127, 28, 0.92); border-color: #fde68a; color: #ffffff; }
.hf-op    { color: #99f6e4; font-size: 54px; }
.hf-cards {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  width: 100%;
  max-width: 1240px;
}
.hf-card {
  background: rgba(255, 255, 255, 0.10);
  border: 2px solid rgba(255, 255, 255, 0.22);
  border-radius: 16px;
  padding: 18px 24px;
}
.hf-card h4 { margin: 0 0 8px; font-size: 23px; color: #fde68a; line-height: 1.5; }
.hf-card p  { margin: 0; font-size: 20px; line-height: 1.55; color: #eef4ff; }
.hf-cond {
  width: 100%;
  max-width: 1240px;
  background: rgba(254, 243, 199, 0.16);
  border: 2px solid #fbbf24;
  border-radius: 14px;
  padding: 14px 24px;
  font-size: 21px;
  font-weight: 700;
  color: #fef3c7;
  text-align: center;
  line-height: 1.55;
}

/* ==================================================================
   INTERACTIVE WIDGETS (w_run & w_sort)
   ================================================================== */
.widget-stage {
  padding: 20px 24px 48px;
  display: flex;
  gap: 24px;
  align-items: stretch;
  background: var(--paper);
  border: 1.5px solid #e4dfd3;
}
.wg-col { display: flex; flex-direction: column; gap: 14px; min-width: 0; }
.wg-left  { flex: 1.12 1 0; }
.wg-right { flex: 1.05 1 0; }
.wg-code {
  margin: 0;
  background: var(--code-bg);
  color: #e6eefc;
  border-radius: 12px;
  padding: 14px 18px;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.5;
  white-space: pre-wrap;
}
.wg-code .seed-part { display: none; color: #86efac; font-weight: 700; }
.wg-code.seed-on .seed-part { display: inline; }
.wg-btns { display: flex; flex-wrap: wrap; gap: 10px; }
.wbtn {
  font-family: var(--font);
  font-size: 20px;
  font-weight: 700;
  background: var(--navy);
  color: #ffffff;
  border: 2px solid var(--navy);
  border-radius: 10px;
  padding: 9px 18px;
  cursor: pointer;
  line-height: 1.35;
}
.wbtn:hover:not(:disabled) { background: var(--teal); border-color: var(--teal); }
.wbtn:disabled { opacity: 0.4; cursor: not-allowed; }
.wbtn.alt { background: #ffffff; color: var(--navy); border-color: #9cb4d6; }
.wbtn.alt:hover:not(:disabled) { background: #e9eff8; }
.wbtn.on  { background: var(--green); border-color: var(--green); color: #ffffff; }
.wbtn.bad { background: var(--red); border-color: var(--red); color: #ffffff; }
.wg-term {
  margin: 0;
  flex: 1 1 0;
  background: var(--code-bg);
  color: #dbe7ff;
  border-radius: 12px;
  padding: 14px 18px;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.55;
  overflow: auto;
  white-space: pre-wrap;
}
.wg-plot-box {
  flex: 1 1 0;
  background: #ffffff;
  border: 2px solid #d9e1ec;
  border-radius: 14px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.wg-msg {
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.5;
  min-height: 60px;
  background: #f5f2ea;
  border-radius: 10px;
  padding: 10px 14px;
}

/* w_sort specific */
.sort-card {
  background: #ffffff;
  border: 3px solid var(--navy);
  border-radius: 16px;
  padding: 20px 24px;
  display: flex;
  align-items: center;
  gap: 18px;
  box-shadow: 0 8px 20px rgba(18, 48, 94, 0.1);
}
.sort-fname {
  font-family: var(--mono);
  font-size: 32px;
  font-weight: 700;
  color: var(--navy);
}
.sort-hint { font-size: 20px; color: var(--muted); font-weight: 600; margin-top: 4px; line-height: 1.6; }
.sort-bins {
  flex: 1 1 0;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}
.sort-bin {
  border-radius: 14px;
  border: 2.5px solid #cbd5e1;
  padding: 12px 12px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.sort-bin.keep { border-color: var(--green); background: #eef9f1; }
.sort-bin.skip { border-color: var(--amber-bright); background: #fff4e6; }
.sort-bin.ban  { border-color: var(--red); background: #fdf1f1; }
.sort-bin h5 { margin: 0; font-size: 20px; font-weight: 700; line-height: 1.6; }
.sort-bin.keep h5 { color: var(--green); }
.sort-bin.skip h5 { color: #b45309; }
.sort-bin.ban  h5 { color: var(--red); }
.sort-slot { display: flex; flex-direction: column; gap: 7px; }
.sort-chip {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 8px;
  padding: 4px 10px;
  color: var(--navy);
}

/* ==================================================================
   COMMAND BAR & CAPTION BAR
   ================================================================== */
.cmd-bar {
  position: absolute;
  left: 72px;
  top: 774px;
  width: 1456px;
  height: 50px;
  background: var(--code-bg);
  border-radius: 11px;
  border-left: 6px solid var(--teal);
  display: flex;
  align-items: center;
  padding: 0 10px 0 18px;
  gap: 10px;
  box-shadow: 0 4px 14px rgba(17, 32, 53, 0.14);
}
.cmd-bar.tone-amber { border-left-color: var(--amber-bright); }
.cmd-bar.tone-navy  { border-left-color: #60a5fa; }
.cmd-bar.tone-red   { border-left-color: #f87171; }
.cmd-prompt {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: #5eead4;
  user-select: none;
  flex: none;
}
.cmd-text {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 600;
  color: #f1f6ff;
  background: transparent;
  padding: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  flex: 1;
}
.cmd-nocopy {
  flex: none;
  font-size: 20px;
  font-weight: 700;
  color: #fde68a;
  background: rgba(232, 127, 28, 0.25);
  border: 1px solid rgba(251, 191, 36, 0.55);
  border-radius: 8px;
  padding: 2px 13px;
  line-height: 1.6;
}
.copy-btn {
  flex: none;
  font-family: var(--font);
  font-size: 20px;
  font-weight: 700;
  background: #233c63;
  color: #ffffff;
  border: 1px solid #355484;
  border-radius: 8px;
  padding: 2px 14px;
  line-height: 1.6;
  cursor: pointer;
  transition: background 0.15s;
}
.copy-btn:hover { background: var(--teal); border-color: var(--teal); }
.copy-btn.done  { background: var(--green); border-color: var(--green); }
.copy-btn.fail  { background: #b45309; border-color: #d97706; }

/* Caption box (<= 2 lines, 20px so 16px at 720p; leaves generous right clearance for #hud at 720p!) */
.caption-box {
  position: absolute;
  left: 72px;
  top: 827px;
  width: 1152px;
  height: 66px;
  display: flex;
  align-items: center;
}
.caption-box.no-cmd {
  top: 780px;
  height: 106px;
  width: 1152px;
}
.caption {
  margin: 0;
  font-size: 20px;
  line-height: 1.48;
  color: #243347;
  display: block;
}
.caption b { color: var(--navy); }
.caption .q-ask {
  color: #9a3412;
  background: #fff4e5;
  padding: 1px 8px;
  border-radius: 6px;
  font-weight: 700;
}
.caption code {
  font-family: var(--mono);
  font-size: 1em;
  background: #ebe7dc;
  color: #0e3a75;
  padding: 0 6px;
  border-radius: 5px;
}

/* ==================================================================
   HUD / PROGRESS / OVERVIEW / LIGHTBOX / PRINT
   ================================================================== */
#bar {
  position: fixed;
  left: 0;
  bottom: 0;
  height: 4px;
  background: var(--amber-bright);
  transition: width 0.2s;
  z-index: 15;
}
#hud {
  position: fixed;
  right: 10px;
  bottom: 8px;
  display: flex;
  gap: 4px;
  align-items: center;
  z-index: 16;
  opacity: 0.48;
  transition: opacity 0.2s;
}
#hud:hover { opacity: 1; }
#hud button {
  background: rgba(18, 48, 94, 0.92);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.25);
  border-radius: 7px;
  height: 36px;
  min-width: 36px;
  font-size: 20px;
  line-height: 1;
  cursor: pointer;
  padding: 0 8px;
}
#hud button:hover { background: var(--teal); }
#count {
  color: #ffffff;
  background: rgba(18, 48, 94, 0.92);
  border-radius: 7px;
  padding: 5px 8px;
  font-size: 20px;
  line-height: 1.3;
  min-width: 96px;
  text-align: center;
  font-family: var(--mono);
}

body.ov #viewport { display: none; }
#ov {
  display: none;
  position: fixed;
  inset: 0;
  overflow: auto;
  padding: 32px 44px;
  z-index: 20;
  background: #0b1424;
  color: #dbe7ff;
}
body.ov #ov { display: block; }
#ov h4 {
  margin: 22px 0 10px;
  font-size: 22px;
  line-height: 1.6;
  color: #7ee3dc;
  border-bottom: 1px solid #22324d;
  padding-bottom: 6px;
}
#ov .grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(420px, 1fr));
  gap: 10px;
}
#ov .th {
  background: #16233a;
  border: 2px solid transparent;
  border-radius: 10px;
  padding: 10px 14px;
  cursor: pointer;
  font-size: 20px;
  line-height: 1.6;
}
#ov .th:hover, #ov .th.cur { border-color: var(--amber-bright); }
#ov .th span { color: var(--amber-bright); font-weight: 700; margin-right: 8px; font-family: var(--mono); }

#lb {
  display: none;
  position: fixed;
  inset: 0;
  z-index: 30;
  background: rgba(6, 12, 24, 0.92);
  align-items: center;
  justify-content: center;
  cursor: zoom-out;
}
#lb.on { display: flex; }
#lb-inner {
  width: 1456px;
  height: 648px;
  transform-origin: center center;
  box-shadow: 0 24px 80px rgba(0, 0, 0, 0.65);
  border-radius: 14px;
}
#lb-hint {
  position: fixed;
  top: 14px;
  right: 22px;
  color: #cbd5e1;
  font-size: 20px;
  line-height: 1.6;
  background: rgba(18, 48, 94, 0.85);
  padding: 4px 14px;
  border-radius: 999px;
}
@media (max-width: 1400px), (max-height: 800px) {
  #hud button { height: 34px; min-width: 34px; font-size: 16px; padding: 0 8px; }
  #count { font-size: 16px; padding: 5px 8px; min-width: 80px; }
  #lb-hint { font-size: 16px; }
}

@media print {
  html, body { overflow: visible; height: auto; background: #fff; }
  #hud, #bar, #ov, #lb, .copy-btn { display: none !important; }
  #viewport { position: static; display: block; }
  #deck { transform: none !important; height: auto; box-shadow: none; }
  .slide {
    display: block !important;
    position: relative;
    width: 1600px;
    height: 900px;
    page-break-after: always;
    break-after: page;
  }
}
@page { size: 1600px 900px; margin: 0; }
"""


APP_JS = r"""
(function(){
  if (/[?&]static=1\b/.test(location.search)) {
    document.documentElement.classList.add('no-anim');
  }

  // 1. Hydrate all embedded images synchronously (embedded once in IMG_ASSETS)
  document.querySelectorAll('img[data-asset]').forEach(img => {
    const k = img.getAttribute('data-asset');
    if (IMG_ASSETS[k]) img.src = IMG_ASSETS[k];
  });

  const deck = document.getElementById('deck');
  const slides = [...deck.querySelectorAll('.slide')];
  const N = slides.length;
  let cur = 0;

  function fit() {
    const viewport = document.getElementById('viewport');
    const s = Math.min((viewport.clientWidth || window.innerWidth) / 1600, (viewport.clientHeight || window.innerHeight) / 900);
    deck.style.transform = 'scale(' + s + ')';
    fitLightbox();
  }

  function go(i, push) {
    cur = Math.max(0, Math.min(N - 1, i));
    slides.forEach((el, k) => el.classList.toggle('active', k === cur));
    document.getElementById('count').textContent = (cur + 1) + ' / ' + N;
    document.getElementById('bar').style.width = ((cur + 1) / N * 100) + '%';
    if (push !== false) {
      try { history.replaceState(null, '', '#' + (cur + 1)); } catch (e) {}
    }
    document.querySelectorAll('#ov .th').forEach((t, k) => t.classList.toggle('cur', k === cur));
  }

  function stepSlide(delta) {
    const cases = slides[cur].querySelector('.devcases');
    if (cases?.advanceCase?.(delta)) return;
    slides[cur+delta]?.setDivider?.(delta<0);
    go(cur + delta);
  }
  const next = () => stepSlide(1);
  const prev = () => stepSlide(-1);

  function toggleFS() {
    if (!document.fullscreenElement) {
      const r = document.documentElement;
      r.requestFullscreen && r.requestFullscreen();
    } else {
      document.exitFullscreen && document.exitFullscreen();
    }
  }

  // Overview (O)
  const ovEl = document.getElementById('ov');
  let grid = null, lastGrp = null;
  slides.forEach((s, k) => {
    if (s.dataset.group !== lastGrp) {
      lastGrp = s.dataset.group;
      const h = document.createElement('h4');
      h.textContent = lastGrp;
      ovEl.appendChild(h);
      grid = document.createElement('div');
      grid.className = 'grid';
      ovEl.appendChild(grid);
    }
    const d = document.createElement('div');
    d.className = 'th';
    const n = document.createElement('span');
    n.textContent = (k + 1);
    d.appendChild(n);
    d.appendChild(document.createTextNode(s.dataset.title || ''));
    d.onclick = () => { s.setDivider?.(false); go(k); toggleOV(false); };
    grid.appendChild(d);
  });

  function toggleOV(on) {
    const v = on === undefined ? !document.body.classList.contains('ov') : on;
    document.body.classList.toggle('ov', v);
    if(!v)fit();
  }

  // Lightbox (full stage 1456x648 with unique SVG IDs)
  const lb = document.getElementById('lb');
  const lbInner = document.getElementById('lb-inner');
  function fitLightbox() {
    if (!lb.classList.contains('on')) return;
    const s = Math.min((window.innerWidth - 48) / 1456, (window.innerHeight - 48) / 648);
    lbInner.style.transform = 'scale(' + s + ')';
  }
  function openLightbox(stageEl) {
    lbInner.innerHTML = '';
    const clone = stageEl.cloneNode(true);
    clone.querySelectorAll('[id]').forEach(el => {
      const oldId = el.id;
      const newId = oldId + '-lb';
      el.id = newId;
      clone.querySelectorAll('[fill="url(#' + oldId + ')"]').forEach(t => t.setAttribute('fill', 'url(#' + newId + ')'));
    });
    lbInner.appendChild(clone);
    lb.classList.add('on');
    fitLightbox();
  }
  function closeLightbox() {
    lb.classList.remove('on');
    lbInner.innerHTML = '';
  }
  function openSinglePaneLightbox(paneEl, stageEl) {
    lbInner.innerHTML = '';
    const wrap = document.createElement('div');
    wrap.className = 'lb-single-pane';
    const clonePane = paneEl.cloneNode(true);
    clonePane.style.border = 'none';
    clonePane.style.padding = '0';
    clonePane.style.flex = '1 1 0';
    clonePane.style.minHeight = '0';
    clonePane.style.boxShadow = 'none';
    clonePane.style.cursor = 'zoom-out';
    wrap.appendChild(clonePane);
    const meta = stageEl && stageEl.querySelector('.stage-meta');
    if (paneEl.dataset.ai === '1') {
      const m = document.createElement('div');
      m.className = 'stage-meta';
      m.innerHTML = '<span class="meta-pill ai">ภาพประกอบสร้างด้วย AI</span>';
      wrap.appendChild(m);
    } else if (meta) {
      wrap.appendChild(meta.cloneNode(true));
    }
    lbInner.appendChild(wrap);
    lb.classList.add('on');
    fitLightbox();
  }
  deck.addEventListener('click', e => {
    if (e.target.closest('button, a, .widget-stage')) return;
    const pane = e.target.closest('.media-pane');
    if (pane) {
      const st = pane.closest('.scene-stage');
      openSinglePaneLightbox(pane, st);
      return;
    }
    if (e.target.closest('#lab1-exp')) return;
    const wrap = e.target.closest('.stage-wrap');
    if (wrap && !wrap.classList.contains('no-zoom')) {
      const st = wrap.querySelector('.scene-stage');
      if (st) openLightbox(st);
    }
  });
  lb.addEventListener('click', closeLightbox);

  // Copy button with truthful fallback
  function selectCmdText(btn) {
    if(btn.closest('.network-demo,.branch-probe')){
      const field=document.createElement('textarea');
      field.value=btn.dataset.copy;
      field.readOnly=true;
      field.style.cssText='position:absolute;bottom:90px;left:12%;z-index:20;width:76%;height:140px;font:21px var(--mono)';
      btn.closest('.scene-stage').append(field);
      field.onblur=()=>field.remove();
      field.focus();
      field.select();
      return;
    }
    const consoleBox=btn.closest('.local-console');
    if(consoleBox){
      const field=document.createElement('textarea');
      field.value=btn.dataset.copy;
      field.readOnly=true;
      field.style.cssText='width:100%;height:92px;font:21px var(--mono)';
      consoleBox.querySelector('header').after(field);
      field.onblur=()=>field.remove();
      field.focus();
      field.select();
      return;
    }
    const bar = btn.closest('.cmd-bar,.setup-code');
    const codeEl = bar && bar.querySelector('.cmd-text,code');
    if (codeEl && window.getSelection) {
      const range = document.createRange();
      range.selectNodeContents(codeEl);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
    }
  }
  function copyText(text, btn, label) {
    const showSuccess = () => {
      btn.classList.remove('fail');
      btn.textContent = 'คัดลอกแล้ว ✓';
      btn.classList.add('done');
      setTimeout(() => { btn.textContent = label; btn.classList.remove('done'); }, 1500);
    };
    const showManual = () => {
      btn.classList.remove('done');
      selectCmdText(btn);
      btn.textContent = 'กด Ctrl+C';
      btn.classList.add('fail');
      setTimeout(() => { btn.textContent = label; btn.classList.remove('fail'); }, 2200);
    };
    const fallback = () => {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      let ok = false;
      try { ok = !!document.execCommand('copy'); } catch (e) { ok = false; }
      ta.remove();
      if (ok) showSuccess();
      else showManual();
    };
    if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function' && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(showSuccess, fallback);
    } else {
      fallback();
    }
  }
  document.querySelectorAll('.copy-btn').forEach(btn => {
    const label = btn.textContent;
    btn.addEventListener('click', ev => {
      ev.stopPropagation();
      copyText(btn.dataset.copy || '', btn, label);
    });
  });

  // Widget 1: w_run (เล่นผลที่บันทึกไว้จริงใน devtools — หยุดหลัง 2 ครั้งต่อโหมด)
  const wRun = document.getElementById('w-run');
  if (wRun) {
    const codeEl  = wRun.querySelector('.wg-code');
    const termEl  = wRun.querySelector('.wg-term');
    const ptsEl   = wRun.querySelector('.pts');
    const msgEl   = wRun.querySelector('.wg-msg');
    const runBtn  = wRun.querySelector('[data-a="run"]');
    const seedBtn = wRun.querySelector('[data-a="seed"]');
    const freeRuns = [
      { v: 0.890, tag: 'รอบ 1', cy: 56,  note: 'รอบที่ 1 (ไม่ล็อก seed): แบ่งชุดทดสอบแบบสุ่ม → 0.890' },
      { v: 0.885, tag: 'รอบ 2', cy: 118, note: 'รอบที่ 2 (ไม่ล็อก seed): สุ่มชุดทดสอบใหม่ → 0.885 (ครบ 2 รอบแล้ว ลองเปิด random_state=42)' }
    ];
    const fixedRuns = [
      { v: 0.880, tag: 'seed=42 · รอบ 1', cy: 196, note: 'รอบที่ 1 (random_state=42): ล็อกชุดทดสอบ 400 แถวเดิม → 0.880' },
      { v: 0.880, tag: 'seed=42 · รอบ 2', cy: 258, note: 'รอบที่ 2 (random_state=42): ได้ 0.880 เท่าเดิมทั้งสองรอบ (ครบแล้ว กดเริ่มใหม่เพื่อลองอีกครั้ง)' }
    ];
    let seeded = false, fIdx = 0, sIdx = 0;

    function xPos(v) { return 60 + ((v - 0.84) / 0.08) * 520; }
    function syncRunBtn() {
      const done = seeded ? (sIdx >= fixedRuns.length) : (fIdx >= freeRuns.length);
      runBtn.disabled = done;
      if (done) {
        runBtn.textContent = seeded ? 'ครบ 2 รอบ (seed=42) แล้ว' : 'ครบ 2 รอบ (ยังไม่ตั้ง seed) แล้ว';
      } else {
        runBtn.textContent = '▶ เล่นผลที่บันทึกไว้ (python train.py)';
      }
    }
    function resetRun() {
      seeded = false; fIdx = 0; sIdx = 0;
      codeEl.classList.remove('seed-on');
      seedBtn.classList.remove('on');
      seedBtn.textContent = 'เพิ่ม random_state=42';
      termEl.textContent = '';
      ptsEl.innerHTML = '';
      msgEl.textContent = 'กด "เล่นผลที่บันทึกไว้" 2 ครั้งก่อนเปิด seed แล้วกด "เพิ่ม random_state=42" เพื่อเทียบอีก 2 ครั้ง';
      syncRunBtn();
    }
    wRun.addEventListener('click', ev => {
      const btn = ev.target.closest('[data-a]');
      if (!btn || btn.disabled) return;
      ev.stopPropagation();
      const act = btn.dataset.a;
      if (act === 'reset') { resetRun(); return; }
      if (act === 'seed') {
        seeded = !seeded;
        codeEl.classList.toggle('seed-on', seeded);
        seedBtn.classList.toggle('on', seeded);
        seedBtn.textContent = seeded ? 'random_state=42 เปิดอยู่ ✓' : 'เพิ่ม random_state=42';
        syncRunBtn();
        if (seeded && sIdx >= fixedRuns.length) {
          msgEl.textContent = 'เล่นครบ 2 รอบของโหมด seed=42 แล้ว — กด "เริ่มใหม่" เพื่อลองอีกครั้ง';
        } else if (!seeded && fIdx >= freeRuns.length) {
          msgEl.textContent = 'เล่นครบ 2 รอบก่อนตั้ง seed แล้ว — กด "เพิ่ม random_state=42" หรือ "เริ่มใหม่"';
        } else {
          msgEl.textContent = seeded
            ? 'เปิด random_state=42 แล้ว กดเล่นเพื่อดูผลรันจริง 2 รอบ'
            : 'ปิด random_state แล้ว กดเล่นเพื่อดูผลรันจริง 2 รอบก่อนตั้ง seed';
        }
        return;
      }
      if (act === 'run') {
        if (seeded && sIdx >= fixedRuns.length) { syncRunBtn(); return; }
        if (!seeded && fIdx >= freeRuns.length) { syncRunBtn(); return; }
        const rec = seeded ? fixedRuns[sIdx++] : freeRuns[fIdx++];
        const cx = xPos(rec.v);
        const cy = rec.cy;
        const col = seeded ? '#15803d' : '#d97706';
        termEl.textContent += `$ python train.py\naccuracy = ${rec.v.toFixed(3)}\n`;
        termEl.scrollTop = termEl.scrollHeight;
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        const tx = seeded ? (cx + 18) : (cx - 18);
        const anc = seeded ? 'start' : 'end';
        g.innerHTML = `<circle cx="${cx}" cy="${cy}" r="11" fill="${col}" stroke="#ffffff" stroke-width="2.5"/>` +
          `<text x="${tx}" y="${cy + 7}" text-anchor="${anc}" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="${col}">${rec.tag}: ${rec.v.toFixed(3)}</text>`;
        ptsEl.appendChild(g);
        msgEl.textContent = rec.note;
        syncRunBtn();
      }
    });
    resetRun();
  }

  // Widget 2: w_sort (คัดแยก 8 รายการงาน ML จากกรณีศึกษา complaint-urgency)
  const wSort = document.getElementById('w-sort');
  if (wSort) {
    const items = [
      { f: 'train.py',       sp: 'sp-file-py',        ans: 'keep', hint: 'สคริปต์เทรน LogisticRegression (725 ไบต์)', ok: 'ใช่! โค้ดขนาดเล็กและอ่าน diff ได้ ต้องอยู่ใน Git' },
      { f: 'complaints.csv', sp: 'sp-file-csv',       ans: 'skip', hint: 'ข้อมูลคำร้อง 2,000 แถว (41,557 ไบต์ · งานจริงใหญ่กว่ามาก)', ok: 'ใช่! ข้อมูลไม่เก็บใน Git ใช้ .gitignore กันไว้ (และใช้ DVC ท้ายเทอม)' },
      { f: 'model.pkl',      sp: 'sp-file-pkl',       ans: 'skip', hint: 'ไฟล์โมเดลไบนารีที่เทรนได้ใหม่จากโค้ด (1,231 ไบต์)', ok: 'ใช่! ไฟล์ไบนารีสร้างใหม่ได้จากโค้ด ไม่ควรเข้า Git' },
      { f: '.env',           sp: 'sp-stop',           ans: 'ban',  hint: 'ไฟล์เก็บความลับ / รหัสผ่าน / token', ok: 'ใช่! ห้ามเข้า Git เด็ดขาด และ .gitignore 4 บรรทัดของ LAB 3 ไม่ได้กันไฟล์นี้' },
      { f: 'result.txt',     sp: 'sp-file-result',    ans: 'keep', hint: 'ไฟล์ข้อความ 1 บรรทัด accuracy = 0.880', ok: 'ใช่! ผลวัดขนาดเล็กที่เป็นข้อความช่วยเทียบผลใน git diff ได้ทันที' },
      { f: '.gitignore',     sp: 'sp-file-gitignore', ans: 'keep', hint: 'กฎ 4 บรรทัดกันข้อมูล/โมเดล/__pycache__/.ipynb_checkpoints/', ok: 'ใช่! ต้อง commit เพื่อให้เพื่อนร่วมทีมได้กฎกันไฟล์ชุดเดียวกัน' },
      { f: 'make_data.py',   sp: 'sp-file-py',        ans: 'keep', hint: 'สคริปต์สร้างข้อมูลจำลอง seed 2569 (2,723 ไบต์)', ok: 'ใช่! โค้ดสร้างข้อมูลช่วยให้เพื่อนสร้าง complaints.csv ชุดเดิมซ้ำได้' },
      { f: 'TOKEN_SAMPLE (PAT)',  sp: 'sp-stop',           ans: 'ban',  hint: 'Personal Access Token สำหรับยืนยันตัวตน GitHub', ok: 'ใช่! ห้ามใส่ในโค้ด URL หรือ commit เด็ดขาด หลุดให้เพิกถอนทันที' }
    ];
    let idx = 0;
    const icEl = wSort.querySelector('.sort-icon');
    const fnEl = wSort.querySelector('.sort-fname');
    const hiEl = wSort.querySelector('.sort-hint');
    const msEl = wSort.querySelector('.wg-msg');
    const slots = {
      keep: wSort.querySelector('.sort-bin.keep .sort-slot'),
      skip: wSort.querySelector('.sort-bin.skip .sort-slot'),
      ban:  wSort.querySelector('.sort-bin.ban  .sort-slot')
    };
    const actBtns = wSort.querySelectorAll('[data-choice]');

    function showCur() {
      if (idx < items.length) {
        if (icEl) icEl.className = 'sp ' + items[idx].sp + ' sort-icon';
        fnEl.textContent = items[idx].f;
        hiEl.textContent = `(${idx + 1}/${items.length}) ${items[idx].hint}`;
        actBtns.forEach(b => b.disabled = false);
      } else {
        if (icEl) icEl.className = 'sp sp-album sort-icon';
        fnEl.textContent = 'ครบทั้ง 8 รายการแล้ว ✓';
        hiEl.textContent = 'กด "เริ่มใหม่" เพื่อทบทวนอีกรอบ';
        actBtns.forEach(b => b.disabled = true);
      }
    }
    function resetSort() {
      idx = 0;
      Object.values(slots).forEach(s => s.innerHTML = '');
      msEl.textContent = 'เลือกหมวดให้รายการทีละชิ้น แล้วดูเหตุผลด้านล่าง';
      showCur();
    }
    wSort.addEventListener('click', ev => {
      const btn = ev.target.closest('button');
      if (!btn) return;
      ev.stopPropagation();
      if (btn.dataset.a === 'reset') { resetSort(); return; }
      const ch = btn.dataset.choice;
      if (!ch || idx >= items.length) return;
      const it = items[idx];
      if (ch === it.ans) {
        const chip = document.createElement('div');
        chip.className = 'sort-chip';
        chip.textContent = it.f;
        slots[ch].appendChild(chip);
        msEl.textContent = '✓ ' + it.ok;
        idx++;
        showCur();
      } else {
        msEl.textContent = `ลองคิดอีกทีสำหรับ ${it.f}: ${it.hint}`;
      }
    });
    resetSort();
  }

  // Widget 3: LAB 1 ง (เปิดเฉลยทีละชุดทดลอง)
  const lab1Exp = document.getElementById('lab1-exp');
  if (lab1Exp) {
    const cards = [...lab1Exp.querySelectorAll('.exp-card')];
    const toggleBtn = lab1Exp.querySelector('[data-a="toggle-all"]');
    function syncToggleBtn() {
      if (!toggleBtn) return;
      const allOpen = cards.every(c => c.classList.contains('revealed'));
      toggleBtn.textContent = allOpen ? 'ซ่อนเฉลยทั้งหมด' : 'เปิดเฉลยทั้งหมด';
    }
    lab1Exp.addEventListener('click', ev => {
      const btn = ev.target.closest('[data-a="toggle-all"]');
      if (btn) {
        ev.stopPropagation();
        const allOpen = cards.every(c => c.classList.contains('revealed'));
        cards.forEach(c => c.classList.toggle('revealed', !allOpen));
        syncToggleBtn();
        return;
      }
      const card = ev.target.closest('.exp-card');
      if (card) {
        ev.stopPropagation();
        card.classList.toggle('revealed');
        syncToggleBtn();
      }
    });
    syncToggleBtn();
  }

  // Keyboard & HUD
  document.addEventListener('keydown', e => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    const demo=slides[cur].querySelector('.network-demo');
    if(demo?.togglePlay && k===' ' && !document.body.classList.contains('ov') && !lb.classList.contains('on')){
      e.preventDefault();
      if(!e.repeat)demo.togglePlay();
      return;
    }
    if (k===' ' && e.target.closest?.('.git-guide button')) return;
    if (e.target.closest?.('.copy-btn,.dev-controls button,.net-controls button,.local-console button,.git-settings button,#fileSwap') && (k === 'Enter' || k === ' ')) return;
    if (e.repeat && slides[cur].querySelector('.dev-frame')) return;
    if (lb.classList.contains('on')) {
      if (k === 'Escape' || k === 'Enter' || k === ' ') { e.preventDefault(); closeLightbox(); }
      return;
    }
    if (demo && !document.body.classList.contains('ov') && ['ArrowUp','ArrowDown'].includes(k)) {
      e.preventDefault();
      if(!e.repeat)demo.stepFrame(k==='ArrowDown'?1:-1);
      return;
    }
    if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
    else if (k === 'Home') go(0);
    else if (k === 'End') go(N - 1);
    else if (k === 'f' || k === 'F') toggleFS();
    else if (k === 'o' || k === 'O') toggleOV();
    else if (k === 'Escape' && document.body.classList.contains('ov')) toggleOV(false);
  });

  document.getElementById('bn').onclick = next;
  document.getElementById('bp').onclick = prev;
  document.getElementById('bf').onclick = toggleFS;
  document.getElementById('bo').onclick = () => toggleOV();

  window.addEventListener('resize', fit);
  window.addEventListener('hashchange', () => {
    const n = parseInt(location.hash.slice(1), 10);
    if (n >= 1 && n <= N) go(n - 1, false);
  });

  fit();
  const start = parseInt(location.hash.slice(1), 10);
  go(start >= 1 && start <= N ? start - 1 : 0, false);
})();
"""
