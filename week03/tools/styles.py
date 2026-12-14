"""CSS และ JavaScript หลักของสไลด์ Week 03 (site/Week03_Git_Slides.html)."""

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
html.no-hud #hud, html.no-hud #bar, html.no-hud .copy-btn {
  display: none !important;
}

.nowrap { white-space: nowrap; }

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
   DARK FULL-BLEED COVER / DIVIDER SLIDES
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
  opacity: 0.94;
}
.dark-scrim {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    95deg,
    rgba(7, 17, 36, 0.93) 0%,
    rgba(10, 24, 48, 0.74) 48%,
    rgba(10, 24, 48, 0.14) 100%
  );
}
.dark-content {
  position: absolute;
  left: 88px;
  top: 132px;
  width: 900px;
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
  font-size: 22px;
  font-weight: 700;
  padding: 5px 20px;
  border-radius: 999px;
  line-height: 1.62;
}
.dark-kicker.amber {
  background: rgba(232, 127, 28, 0.25);
  border-color: rgba(251, 191, 36, 0.65);
  color: #fde68a;
}
.dark-title {
  margin: 0;
  font-size: 50px;
  line-height: 1.62;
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
  line-height: 1.65;
  color: #dbe7ff;
  max-width: 880px;
  text-shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
}
.dark-meta {
  margin-top: 10px;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 21px;
  color: #cbd5e1;
}
.dark-chip {
  background: rgba(15, 31, 58, 0.82);
  border: 1.5px solid rgba(203, 213, 225, 0.34);
  padding: 6px 18px;
  border-radius: 11px;
  font-weight: 700;
  color: #f1f5f9;
  line-height: 1.62;
}
.dark-chip.teal {
  background: rgba(15, 143, 140, 0.28);
  border-color: rgba(94, 234, 212, 0.55);
  color: #ccfbf1;
}
.dark-chip.amber {
  background: rgba(180, 83, 9, 0.38);
  border-color: rgba(251, 191, 36, 0.65);
  color: #fef3c7;
}
.dark-ai-pill {
  position: absolute;
  left: 88px;
  bottom: 22px;
  z-index: 5;
  font-size: 20px;
  font-weight: 600;
  color: #e2e8f0;
  background: rgba(11, 22, 42, 0.82);
  border: 1px solid rgba(203, 213, 225, 0.34);
  border-radius: 999px;
  padding: 3px 18px;
  line-height: 1.62;
}

/* ==================================================================
   STANDARD HEADER (108px)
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
  padding-bottom: 4px;
  border-bottom: 1.5px solid var(--line);
}
.hd-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 2px;
  gap: 12px;
}
.kicker {
  font-size: 20px;
  font-weight: 700;
  color: var(--teal-dark);
  line-height: 1.62;
  white-space: nowrap;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
}
.hd-badges {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  flex: none;
}
.ctx-pill {
  font-size: 20px;
  font-weight: 700;
  color: #0b5d5b;
  background: var(--teal-soft);
  border: 1.5px solid var(--teal);
  padding: 1px 14px;
  border-radius: 999px;
  line-height: 1.62;
  white-space: nowrap;
}
.ctx-pill.win-jl {
  color: #7c2d12;
  background: var(--amber-soft);
  border-color: var(--amber-bright);
}
.ctx-pill.win-gh {
  color: #53388d;
  background: var(--purple-soft);
  border-color: var(--purple);
}
.ctx-pill code {
  font-family: var(--mono);
  font-size: 1em;
  color: #0e3a75;
}
.arr { font-family: var(--font); font-weight: 700; margin: 0 2px; }
.frame-pill {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  background: var(--paper-warm);
  border: 1px solid #dfd8c8;
  padding: 1px 14px;
  border-radius: 999px;
  line-height: 1.62;
  white-space: nowrap;
}

.hd h2 {
  margin: 0;
  font-size: 26px;
  line-height: 1.65;
  font-weight: 700;
  color: var(--navy);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.hd h2 code {
  font-family: var(--mono);
  font-size: 0.90em;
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
  border: 1.5px solid #e6e0d4;
  overflow: hidden;
}

.stage-svg {
  position: absolute;
  left: 0;
  top: 0;
  width: 1456px;
  height: 648px;
  pointer-events: none;
  z-index: 4;
}

.sp {
  background-repeat: no-repeat;
  background-position: center;
  background-size: contain;
  mix-blend-mode: multiply;
  pointer-events: none;
}
.sp-abs { position: absolute; }

.stage-meta {
  position: absolute;
  right: 12px;
  bottom: 6px;
  z-index: 14;
  display: flex;
  align-items: center;
  gap: 8px;
}
.meta-pill {
  font-size: 20px;
  font-weight: 600;
  color: #3f4f63;
  background: rgba(242, 238, 228, 0.96);
  border: 1px solid #d5ccb8;
  border-radius: 999px;
  padding: 1px 14px;
  white-space: nowrap;
  line-height: 1.62;
}
.meta-pill.warn {
  background: rgba(255, 244, 229, 0.97);
  border-color: #e87f1c;
  color: #9a3412;
  font-weight: 700;
}

/* ==================================================================
   REAL SCREENSHOT STAGES (SINGLE WINDOW & IN-SLIDE FRAME SWITCHER)
   ================================================================== */
.media-stage {
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f3efe6;
  border: 1.5px solid #dfd8c8;
  padding: 8px 12px 44px;
}
.media-stage.has-no-meta {
  padding: 10px 14px;
}
.media-stage img.stage-img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
  border-radius: 10px;
  filter: drop-shadow(0 8px 20px rgba(18, 48, 94, 0.22));
}

.frame-stage {
  display: flex;
  flex-direction: column;
  gap: 8px;
  background: #f3efe6;
  border: 1.5px solid #dfd8c8;
  padding: 10px 8px 42px;
}
.frame-tabs {
  display: flex;
  align-items: center;
  gap: 10px;
  flex: none;
  z-index: 10;
}
.ftab {
  font-family: var(--font);
  font-size: 20px;
  font-weight: 700;
  line-height: 1.62;
  color: var(--navy);
  background: #ffffff;
  border: 2px solid #cbd5e1;
  border-radius: 10px;
  padding: 2px 14px;
  cursor: pointer;
  white-space: nowrap;
  transition: background 0.15s, border-color 0.15s, color 0.15s;
}
.ftab:hover {
  border-color: var(--teal);
  background: var(--teal-soft);
}
.ftab.active {
  background: var(--navy);
  color: #ffffff;
  border-color: var(--navy);
  box-shadow: 0 4px 12px rgba(18, 48, 94, 0.22);
}
.ftab.tone-jl.active {
  background: #b45309;
  border-color: #92400e;
}
.ftab.tone-gh.active {
  background: #53388d;
  border-color: #3f2870;
}
.frame-panels {
  flex: 1;
  min-height: 0;
  position: relative;
  display: flex;
}
.fpanel {
  display: none;
  width: 100%;
  height: 100%;
  align-items: center;
  justify-content: center;
  background: #0c0c0c;
  border: 2px solid #cbd5e1;
  border-radius: 12px;
  padding: 3px;
  overflow: hidden;
  cursor: zoom-in;
  box-shadow: 0 6px 18px rgba(18, 48, 94, 0.12);
}
.fpanel.light-bg {
  background: #ffffff;
}
.fpanel.fpanel-cards {
  background: #f8fafc;
  padding: 16px;
  align-items: stretch;
  justify-content: stretch;
  gap: 16px;
  cursor: default;
}
.fpanel.fpanel-evidence {
  flex-direction: column;
  align-items: stretch;
  justify-content: space-between;
  gap: 10px;
  padding: 12px 14px;
  background: #f8fafc;
  cursor: default;
}
.fpanel-ev-shot {
  flex: 1;
  min-height: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #0c0c0c;
  border: 1.5px solid #cbd5e1;
  border-radius: 10px;
  padding: 4px;
  overflow: hidden;
  cursor: zoom-in;
}
.fpanel-ev-shot.light-bg {
  background: #ffffff;
}
.fpanel-ev-shot img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}
.fpanel.active {
  display: flex;
}
.fpanel img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
  border-radius: 6px;
}
.fpanel-stack {
  flex-direction: column;
  justify-content: center;
  gap: 6px;
  padding: 6px 8px;
  background: #f8fafc;
}
.fpanel-stack.term-bg {
  background: #141a24;
}
.fpanel-strip {
  width: 100%;
  min-height: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 8px;
  padding: 3px 6px;
  overflow: hidden;
  cursor: zoom-in;
}
.fpanel-strip.term-bg {
  background: #0c0c0c;
  border-color: #2b446b;
}
.fpanel-strip img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}

.dual-stage {
  display: flex;
  align-items: stretch;
  justify-content: space-between;
  gap: 14px;
  background: #f3efe6;
  border: 1.5px solid #dfd8c8;
  padding: 10px 14px 48px;
}
.dual-pane {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
  background: #ffffff;
  border: 2px solid #cbd5e1;
  border-radius: 12px;
  padding: 8px 10px;
  box-shadow: 0 6px 18px rgba(18, 48, 94, 0.10);
  cursor: zoom-in;
}
.dual-pane.pane-wide { flex: 1.38; }
.dual-pane.pane-narrow { flex: 0.85; }
.pane-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  flex: none;
}
.pane-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 20px;
  font-weight: 700;
  padding: 1px 14px;
  border-radius: 999px;
  line-height: 1.62;
  white-space: nowrap;
}
.pb-ssh { background: #112035; color: #5eead4; border: 1.5px solid #2b446b; }
.pb-jl  { background: #fff4e5; color: #9a3412; border: 1.5px solid #e87f1c; }
.pb-gh  { background: #f1ebfc; color: #53388d; border: 1.5px solid #6d4bb3; }
.pane-img-wrap {
  flex: 1;
  min-height: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border-radius: 8px;
  background: #0c0c0c;
}
.pane-img-wrap.light-bg {
  background: #f8fafc;
}
.pane-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}

/* ==================================================================
   SHARED SCENE ELEMENTS
   ================================================================== */
.zone-wash { position: absolute; border-radius: 22px; z-index: 1; }
.wash-navy   { background: linear-gradient(180deg, rgba(18, 48, 94, 0.055) 0%, rgba(18, 48, 94, 0.018) 100%); }
.wash-teal   { background: linear-gradient(180deg, rgba(15, 143, 140, 0.075) 0%, rgba(15, 143, 140, 0.022) 100%); }
.wash-amber  { background: linear-gradient(180deg, rgba(232, 127, 28, 0.085) 0%, rgba(232, 127, 28, 0.025) 100%); }
.wash-purple { background: linear-gradient(180deg, rgba(109, 75, 179, 0.075) 0%, rgba(109, 75, 179, 0.020) 100%); }
.wash-red    { background: linear-gradient(180deg, rgba(201, 42, 42, 0.085) 0%, rgba(201, 42, 42, 0.025) 100%); }
.wash-green  { background: linear-gradient(180deg, rgba(21, 128, 61, 0.080) 0%, rgba(21, 128, 61, 0.022) 100%); }

.mini-term {
  position: absolute;
  z-index: 8;
  background: var(--code-bg);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 8px 20px rgba(11, 22, 42, 0.20);
  border: 1.5px solid #263c5e;
}
.mt-body {
  padding: 10px 16px;
  font-family: var(--mono);
  font-size: 20px;
  line-height: 1.46;
  color: #e6eefc;
}
.mt-p   { color: #5eead4; margin-right: 6px; user-select: none; font-weight: 700; }
.mt-out { color: #cbd5e1; white-space: pre; }
.mt-out-wrap { color: #cbd5e1; white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-word; }
.mt-ok  { color: #5eead4; font-weight: 700; }
.mt-hl  { color: #fbbf24; font-weight: 700; }
.mt-err { color: #fca5a5; font-weight: 700; }
.mt-pur { color: #d8b4fe; font-weight: 700; }

.guess-box {
  position: absolute;
  z-index: 9;
  background: linear-gradient(135deg, #fff8ec 0%, #fff1d6 100%);
  border: 2.5px solid #e87f1c;
  border-radius: 14px;
  padding: 8px 16px;
  display: flex;
  align-items: center;
  gap: 14px;
  box-shadow: 0 6px 16px rgba(217, 119, 6, 0.14);
}
.guess-qmark {
  flex: none;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: #e87f1c;
  color: #ffffff;
  font-family: var(--mono);
  font-size: 26px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}
.guess-text {
  font-size: 20px;
  font-weight: 700;
  color: #7c2d12;
  line-height: 1.62;
}
.guess-text code {
  font-family: var(--mono);
  font-size: 1em;
  background: rgba(180, 83, 9, 0.12);
  color: #0e3a75;
  padding: 0 6px;
  border-radius: 5px;
}

/* ==================================================================
   COMMIT GRAPH NODES, BRANCH TAGS & HEAD PIN
   ================================================================== */
.cnode {
  position: absolute;
  z-index: 7;
  background: #ffffff;
  border: 3px solid #cbd5e1;
  border-radius: 14px;
  padding: 6px 10px;
  box-shadow: 0 6px 16px rgba(18, 48, 94, 0.08);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 2px;
}
.cnode.cn-tip {
  border-color: var(--teal);
  box-shadow: 0 0 0 4px rgba(15, 143, 140, 0.15), 0 8px 18px rgba(15, 143, 140, 0.14);
}
.cnode.cn-base {
  border-color: var(--navy);
  background: #f6f9fe;
}
.cnode.cn-purple {
  border-color: var(--purple);
  background: #faf7ff;
  box-shadow: 0 0 0 3px rgba(109, 75, 179, 0.12);
}
.cnode.cn-merge {
  border-color: var(--amber-bright);
  background: #fffcf6;
  box-shadow: 0 0 0 4px rgba(232, 127, 28, 0.18), 0 10px 22px rgba(217, 119, 6, 0.16);
}
.cnode.cn-ghost {
  border-style: dashed;
  border-color: #94a3b8;
  background: rgba(255, 255, 255, 0.72);
  box-shadow: none;
}
.cnode.cn-red {
  border-color: var(--red);
  background: #fff5f5;
  box-shadow: 0 0 0 3px rgba(201, 42, 42, 0.14);
}
.cn-top {
  display: flex;
  align-items: center;
  gap: 6px;
}
.cn-sha {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: var(--navy);
  letter-spacing: -0.02em;
}
.cnode.cn-tip .cn-sha { color: var(--teal-dark); }
.cnode.cn-purple .cn-sha { color: var(--purple); }
.cnode.cn-merge .cn-sha { color: #b45309; }
.cnode.cn-red .cn-sha { color: #b91c1c; }

.cn-msg {
  font-size: 20px;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.65;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.cn-sub {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: var(--teal-dark);
  line-height: 1.45;
}

.btag {
  position: absolute;
  z-index: 9;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--mono);
  font-size: 21px;
  font-weight: 700;
  padding: 2px 15px;
  border-radius: 12px;
  white-space: nowrap;
  line-height: 1.62;
  box-shadow: 0 5px 14px rgba(18, 48, 94, 0.14);
}
.btag-main {
  background: var(--navy);
  color: #ffffff;
  border: 2.5px solid var(--navy);
}
.btag-main.is-muted {
  background: #eef3fa;
  color: #334e70;
  border: 2.5px solid #9cb4d6;
  box-shadow: none;
}
.btag-teal {
  background: var(--teal);
  color: #ffffff;
  border: 2.5px solid #0b6e6c;
  box-shadow: 0 0 0 4px rgba(15, 143, 140, 0.18), 0 6px 16px rgba(15, 143, 140, 0.24);
}
.btag-purple {
  background: var(--purple);
  color: #ffffff;
  border: 2.5px solid #53388d;
}
.btag-red {
  background: var(--red);
  color: #ffffff;
  border: 2.5px solid #991b1b;
}
.btag-ghost {
  background: #f8fafc;
  color: #64748b;
  border: 2.5px dashed #94a3b8;
  box-shadow: none;
  text-decoration: line-through;
}

.head-badge {
  position: absolute;
  z-index: 10;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--mono);
  font-size: 21px;
  font-weight: 700;
  background: var(--amber-bright);
  color: #ffffff;
  border: 2.5px solid #b45309;
  padding: 4px 14px;
  border-radius: 12px;
  box-shadow: 0 6px 16px rgba(217, 119, 6, 0.28);
  white-space: nowrap;
  line-height: 1.62;
}
.head-ghost {
  position: absolute;
  z-index: 8;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: rgba(255, 244, 229, 0.88);
  color: #9a3412;
  border: 2.5px dashed #d97706;
  padding: 3px 12px;
  border-radius: 12px;
  white-space: nowrap;
  line-height: 1.62;
  opacity: 0.88;
}

.file-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.03em;
  background: #f1f5f9;
  color: var(--navy);
  border: 1.5px solid #cbd5e1;
  border-radius: 8px;
  padding: 2px 8px;
  line-height: 1.6;
  white-space: nowrap;
}
.file-chip.teal   { background: var(--teal-soft); border-color: #6bc4be; color: #0b5d5b; }
.file-chip.purple { background: var(--purple-soft); border-color: #b79de8; color: #53388d; }
.file-chip.amber  { background: var(--amber-soft); border-color: #e87f1c; color: #9a3412; }
.file-chip.red    { background: var(--red-soft); border-color: #f87171; color: #991b1b; }

.merge-cmd-pill {
  position: absolute;
  z-index: 10;
  background: var(--code-bg);
  color: #f8fafc;
  border: 2.5px solid #5eead4;
  border-radius: 14px;
  padding: 7px 14px;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.04em;
  line-height: 1.48;
  text-align: center;
  box-shadow: 0 10px 24px rgba(11, 22, 42, 0.28);
}
.merge-cmd-pill .mc-flag { color: #fde68a; }

/* ==================================================================
   CONFLICT EDITOR VIEW
   ================================================================== */
.conf-side-pill {
  position: absolute;
  z-index: 7;
  border-radius: 16px;
  padding: 8px 16px;
  display: flex;
  flex-direction: column;
  gap: 2px;
  box-shadow: 0 6px 16px rgba(18, 48, 94, 0.08);
}
.conf-side-pill.side-head {
  background: #eef9f8;
  border: 3px solid var(--teal);
}
.conf-side-pill.side-in {
  background: #f6f1fe;
  border: 3px solid var(--purple);
}
.conf-side-hd {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  line-height: 1.62;
}
.side-head .conf-side-hd { color: var(--teal-dark); }
.side-in   .conf-side-hd { color: var(--purple); }
.conf-side-sub {
  font-size: 20px;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.62;
}

.conf-editor {
  position: absolute;
  z-index: 8;
  background: var(--code-bg);
  border: 2.5px solid #2b446b;
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 12px 26px rgba(11, 22, 42, 0.24);
}
.conf-ed-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #1a2d4a;
  padding: 5px 16px;
  border-bottom: 1px solid #2b446b;
}
.conf-ed-title {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: #e6eefc;
  line-height: 1.62;
}
.conf-ed-badge {
  margin-left: auto;
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  background: rgba(201, 42, 42, 0.28);
  color: #fecaca;
  border: 1.5px solid #f87171;
  border-radius: 999px;
  padding: 0 14px;
  line-height: 1.62;
}
.conf-ed-badge.ok {
  background: rgba(21, 128, 61, 0.30);
  color: #bbf7d0;
  border-color: #4ade80;
}
.conf-ed-lines {
  padding: 6px 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.conf-line {
  display: flex;
  align-items: center;
  padding: 3px 14px;
  font-family: var(--mono);
  font-size: 20px;
  letter-spacing: -0.045em;
  line-height: 1.44;
  white-space: nowrap;
}
.conf-lno {
  width: 40px;
  flex: none;
  color: #7c93b5;
  font-weight: 700;
  user-select: none;
}
.conf-code { flex: 1; color: #f1f5f9; }
.conf-line.cl-mk-head { background: rgba(15, 143, 140, 0.26); border-left: 5px solid #2dd4bf; }
.conf-line.cl-mk-head .conf-code { color: #5eead4; font-weight: 700; }
.conf-line.cl-head    { background: rgba(15, 143, 140, 0.14); border-left: 5px solid #0f8f8c; }
.conf-line.cl-sep     { background: rgba(232, 127, 28, 0.24); border-left: 5px solid #fbbf24; }
.conf-line.cl-sep .conf-code { color: #fde68a; font-weight: 700; }
.conf-line.cl-in      { background: rgba(109, 75, 179, 0.18); border-left: 5px solid #a78bfa; }
.conf-line.cl-mk-in   { background: rgba(109, 75, 179, 0.30); border-left: 5px solid #c4b5fd; }
.conf-line.cl-mk-in .conf-code { color: #ddd6fe; font-weight: 700; }
.conf-line.cl-clean   { background: rgba(21, 128, 61, 0.20); border-left: 5px solid #4ade80; }

.hl-keep {
  background: rgba(21, 128, 61, 0.42);
  color: #86efac;
  border: 1.5px solid #4ade80;
  border-radius: 6px;
  padding: 0 6px;
  font-weight: 700;
}
.hl-drop {
  background: rgba(109, 75, 179, 0.45);
  color: #f3e8ff;
  border: 1.5px solid #c4b5fd;
  border-radius: 6px;
  padding: 0 6px;
  font-weight: 700;
}

.conf-callout {
  position: absolute;
  z-index: 9;
  border-radius: 12px;
  padding: 5px 14px;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.62;
  white-space: nowrap;
  box-shadow: 0 4px 12px rgba(18, 48, 94, 0.10);
}
.cc-teal   { background: var(--teal-soft); border: 2px solid var(--teal); color: #0b5d5b; }
.cc-amber  { background: var(--amber-soft); border: 2px solid var(--amber-bright); color: #9a3412; }
.cc-purple { background: var(--purple-soft); border: 2px solid var(--purple); color: #53388d; }
.cc-green  { background: var(--green-soft); border: 2px solid var(--green); color: #14532d; }

/* ==================================================================
   DATA LEAKAGE & ML VISUALS
   ================================================================== */
.leak-step-tag {
  position: absolute;
  z-index: 8;
  font-size: 20px;
  font-weight: 700;
  padding: 2px 16px;
  border-radius: 999px;
  white-space: nowrap;
  line-height: 1.62;
}
.lst-amber { background: #ffedd5; color: #9a3412; border: 2px solid #e87f1c; }
.lst-red   { background: #fdecec; color: #991b1b; border: 2px solid #c92a2a; }
.lst-navy  { background: var(--navy); color: #ffffff; border: 2px solid var(--navy); }
.lst-teal  { background: var(--teal-soft); color: #0b5d5b; border: 2px solid var(--teal); }
.lst-green { background: var(--green-soft); color: #14532d; border: 2px solid var(--green); }

.leak-bin {
  position: absolute;
  z-index: 7;
  background: #ffffff;
  border: 2.5px solid #cbd5e1;
  border-radius: 14px;
  padding: 8px 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 5px;
  box-shadow: 0 4px 12px rgba(18, 48, 94, 0.06);
}
.leak-bin.bin-train { border-color: var(--teal); background: #f4fbfa; }
.leak-bin.bin-test  { border-color: var(--red); background: #fff5f5; box-shadow: 0 0 0 3px rgba(201, 42, 42, 0.14); }
.leak-bin.bin-clean { border-color: var(--green); background: #f2fbf5; }
.lb-hd { font-size: 20px; font-weight: 700; color: var(--navy); line-height: 1.62; }
.bin-test .lb-hd { color: #991b1b; }
.bin-clean .lb-hd { color: #14532d; }

.env-row { display: flex; gap: 6px; align-items: center; justify-content: center; }
.env-tag {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  padding: 0 10px;
  border-radius: 8px;
  border: 2px solid #e87f1c;
  background: #fff4e5;
  color: #9a3412;
  line-height: 1.62;
}
.env-tag.is-leak {
  background: #c92a2a;
  color: #ffffff;
  border-color: #991b1b;
}
.env-tag.is-ok {
  background: #15803d;
  color: #ffffff;
  border-color: #14532d;
}

.vis-card {
  position: absolute;
  z-index: 7;
  background: #ffffff;
  border: 2.5px solid #cbd5e1;
  border-radius: 16px;
  padding: 12px 18px;
  box-shadow: 0 6px 18px rgba(18, 48, 94, 0.08);
}
.vis-card.vc-navy   { border-color: var(--navy); background: #f6f9fe; }
.vis-card.vc-teal   { border-color: var(--teal); background: #f2fbfa; }
.vis-card.vc-purple { border-color: var(--purple); background: #f8f4ff; }
.vis-card.vc-amber  { border-color: var(--amber-bright); background: #fffaf0; }
.vis-card.vc-red    { border-color: var(--red); background: #fff5f5; }
.vis-card.vc-green  { border-color: var(--green); background: #f2fbf5; }
.vis-card.vc-dark   { border-color: #2b446b; background: linear-gradient(155deg, #102342 0%, #192c4d 100%); color: #ffffff; }

.vc-title {
  font-size: 22px;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.62;
}
.vc-dark .vc-title { color: #fde68a; }
.vc-body {
  font-size: 20px;
  font-weight: 600;
  color: var(--ink);
  line-height: 1.62;
}
.vc-dark .vc-body { color: #e2e8f0; }
.vc-body code, .vc-title code {
  font-family: var(--mono);
  font-size: 1em;
  background: #e6eef8;
  color: #0e3a75;
  padding: 0 6px;
  border-radius: 5px;
}
.vc-dark .vc-body code {
  background: rgba(94, 234, 212, 0.16);
  color: #7ee3dc;
}

/* Command Summary Table */
.cmd-tbl-wrap {
  width: 1456px;
  height: 648px;
  background: var(--paper);
  border-radius: 14px;
  border: 1.5px solid #e6e0d4;
  padding: 12px 18px;
  display: flex;
  align-items: stretch;
  gap: 16px;
}
.cmd-tbl {
  flex: 1;
  border-collapse: collapse;
  width: 100%;
  height: 100%;
  background: #ffffff;
  border-radius: 12px;
  overflow: hidden;
  border: 2px solid #cbd5e1;
}
.cmd-tbl th {
  background: var(--navy);
  color: #ffffff;
  font-size: 20px;
  font-weight: 700;
  text-align: left;
  padding: 6px 12px;
  line-height: 1.62;
}
.cmd-tbl td {
  font-size: 20px;
  line-height: 1.62;
  padding: 4px 12px;
  border-bottom: 1px solid #e2e8f0;
  color: var(--ink);
  vertical-align: middle;
}
.cmd-tbl tr:nth-child(even) td { background: #f8fafc; }
.cmd-tbl td code {
  font-family: var(--mono);
  font-size: 20px;
  font-weight: 700;
  color: #0e3a75;
  white-space: nowrap;
  letter-spacing: -0.04em;
}

/* ==================================================================
   COMMAND BAR & CAPTION BAR (1 button = 1 command)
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
.cmd-bar.tone-amber  { border-left-color: var(--amber-bright); }
.cmd-bar.tone-navy   { border-left-color: #60a5fa; }
.cmd-bar.tone-red    { border-left-color: #f87171; }
.cmd-bar.tone-purple { border-left-color: #a78bfa; }

.cmd-bar-multi {
  position: absolute;
  left: 72px;
  top: 774px;
  width: 1456px;
  height: 50px;
  display: flex;
  align-items: stretch;
  gap: 12px;
}
.tab-cmd-wrap {
  display: none;
}
.tab-cmd-wrap.active {
  display: block;
}
.cmd-slot {
  flex: 1;
  min-width: 0;
  background: var(--code-bg);
  border-radius: 11px;
  border-left: 6px solid var(--teal);
  display: flex;
  align-items: center;
  padding: 0 10px 0 14px;
  gap: 8px;
  box-shadow: 0 4px 14px rgba(17, 32, 53, 0.14);
}
.cmd-slot.tone-amber  { border-left-color: var(--amber-bright); }
.cmd-slot.tone-navy   { border-left-color: #60a5fa; }
.cmd-slot.tone-red    { border-left-color: #f87171; }
.cmd-slot.tone-purple { border-left-color: #a78bfa; }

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
  line-height: 1.65;
  flex: 1;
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
  cursor: pointer;
  line-height: 1.62;
  transition: background 0.15s;
}
.copy-btn:hover { background: var(--teal); border-color: var(--teal); }
.copy-btn.done  { background: var(--green); border-color: var(--green); }
.copy-btn.fail  { background: #b45309; border-color: #d97706; }

.caption-box {
  position: absolute;
  left: 72px;
  top: 826px;
  width: 1150px;
  height: 68px;
  display: flex;
  align-items: center;
}
.caption-box.no-cmd {
  top: 778px;
  height: 112px;
  width: 1150px;
}
.caption {
  margin: 0;
  font-size: 20px;
  line-height: 1.62;
  color: #243347;
  display: block;
}
.caption b { color: var(--navy); }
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
  opacity: 0.56;
  transition: opacity 0.2s;
}
#hud:hover { opacity: 1; }
#hud button {
  background: rgba(18, 48, 94, 0.92);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.25);
  border-radius: 7px;
  height: 32px;
  min-width: 32px;
  font-size: 16px;
  cursor: pointer;
  padding: 0 8px;
}
#hud button:hover { background: var(--teal); }
#count {
  color: #ffffff;
  background: rgba(18, 48, 94, 0.92);
  border-radius: 7px;
  padding: 5px 8px;
  font-size: 16px;
  min-width: 84px;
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
  font-size: 20px;
  color: #7ee3dc;
  border-bottom: 1px solid #22324d;
  padding-bottom: 6px;
  line-height: 1.62;
}
#ov .grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
  gap: 10px;
}
#ov .th {
  background: #16233a;
  border: 2px solid transparent;
  border-radius: 10px;
  padding: 12px 16px;
  cursor: pointer;
  font-size: 18px;
  line-height: 1.62;
}
#ov .th:hover, #ov .th.cur { border-color: var(--amber-bright); }
#ov .th span { color: var(--amber-bright); font-weight: 700; margin-right: 8px; font-family: var(--mono); }

#lb {
  display: none;
  position: fixed;
  inset: 0;
  z-index: 30;
  background: rgba(6, 12, 24, 0.94);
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
#lb-inner.lb-img-mode {
  width: auto;
  height: auto;
  max-width: 94vw;
  max-height: 90vh;
  transform: none !important;
  box-shadow: none;
  display: flex;
  align-items: center;
  justify-content: center;
}
#lb-inner.lb-img-mode img {
  max-width: 94vw;
  max-height: 90vh;
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 10px;
  box-shadow: 0 24px 80px rgba(0, 0, 0, 0.72);
  border: 2px solid rgba(255, 255, 255, 0.25);
  background: #ffffff;
}
#lb-hint {
  position: fixed;
  top: 14px;
  right: 22px;
  z-index: 32;
  color: #cbd5e1;
  font-size: 18px;
  line-height: 1.62;
  background: rgba(18, 48, 94, 0.88);
  padding: 4px 16px;
  border-radius: 999px;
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
  if (/[?&]nohud=1\b/.test(location.search)) {
    document.documentElement.classList.add('no-hud');
  }

  document.querySelectorAll('img[data-asset]').forEach(img => {
    const k = img.getAttribute('data-asset');
    if (IMG_ASSETS[k]) img.src = IMG_ASSETS[k];
  });

  const deck = document.getElementById('deck');
  const slides = [...deck.querySelectorAll('.slide')];
  const N = slides.length;
  let cur = 0;

  function fit() {
    const s = Math.min(window.innerWidth / 1600, window.innerHeight / 900);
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

  const next = () => go(cur + 1);
  const prev = () => go(cur - 1);

  function toggleFS() {
    if (!document.fullscreenElement) {
      const r = document.documentElement;
      r.requestFullscreen && r.requestFullscreen();
    } else {
      document.exitFullscreen && document.exitFullscreen();
    }
  }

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
    d.onclick = () => { go(k); toggleOV(false); };
    grid.appendChild(d);
  });

  function toggleOV(on) {
    const v = on === undefined ? !document.body.classList.contains('ov') : on;
    document.body.classList.toggle('ov', v);
  }

  // In-slide frame switcher (one full-width window per frame + per-tab command bar sync)
  function switchSlideFrame(slideEl, frameIdx) {
    const fStr = String(frameIdx);
    const tabs = [...slideEl.querySelectorAll('.ftab')];
    const panels = [...slideEl.querySelectorAll('.fpanel')];
    if (!tabs.length) return;
    tabs.forEach(t => t.classList.toggle('active', t.dataset.frame === fStr));
    panels.forEach(p => p.classList.toggle('active', p.dataset.frame === fStr));

    const tabCmdWraps = [...slideEl.querySelectorAll('.tab-cmd-wrap')];
    if (tabCmdWraps.length) {
      let hasCmd = false;
      tabCmdWraps.forEach(w => {
        const isMatch = w.dataset.frame === fStr;
        w.classList.toggle('active', isMatch);
        if (isMatch) hasCmd = true;
      });
      const capBox = slideEl.querySelector('.caption-box');
      if (capBox) capBox.classList.toggle('no-cmd', !hasCmd);
    } else {
      const activeTab = tabs.find(t => t.dataset.frame === fStr);
      if (activeTab && activeTab.dataset.cmd) {
        const bar = slideEl.querySelector('.cmd-bar');
        if (bar) {
          const codeEl = bar.querySelector('.cmd-text');
          const btn = bar.querySelector('.copy-btn');
          if (codeEl) codeEl.textContent = activeTab.dataset.cmd;
          if (btn) btn.dataset.copy = activeTab.dataset.cmd;
        }
      }
    }

    const activeTab = tabs.find(t => t.dataset.frame === fStr);
    if (activeTab && activeTab.dataset.ctx) {
      const pill = slideEl.querySelector('.ctx-pill');
      if (pill) {
        pill.textContent = activeTab.dataset.ctx;
        pill.className = ('ctx-pill ' + (activeTab.dataset.ctxCls || '')).trim();
      }
    }
  }

  document.querySelectorAll('.ftab').forEach(tab => {
    tab.addEventListener('click', ev => {
      ev.stopPropagation();
      const slideEl = tab.closest('.slide');
      if (slideEl) switchSlideFrame(slideEl, tab.dataset.frame);
    });
  });

  // Lightbox
  const lb = document.getElementById('lb');
  const lbInner = document.getElementById('lb-inner');
  function fitLightbox() {
    if (!lb.classList.contains('on')) return;
    if (lbInner.classList.contains('lb-img-mode')) {
      lbInner.style.transform = '';
      return;
    }
    const s = Math.min((window.innerWidth - 48) / 1456, (window.innerHeight - 48) / 648);
    lbInner.style.transform = 'scale(' + s + ')';
  }
  function openImageLightbox(assetKey, altText) {
    lbInner.innerHTML = '';
    lbInner.classList.add('lb-img-mode');
    const im = document.createElement('img');
    im.src = IMG_ASSETS[assetKey] || '';
    im.alt = altText || '';
    lbInner.appendChild(im);
    lb.classList.add('on');
    fitLightbox();
  }
  function openStageLightbox(stageEl) {
    lbInner.innerHTML = '';
    lbInner.classList.remove('lb-img-mode');
    const clone = stageEl.cloneNode(true);
    clone.querySelectorAll('[id]').forEach(el => {
      el.id = el.id + '-lb';
    });
    lbInner.appendChild(clone);
    lb.classList.add('on');
    fitLightbox();
  }
  function closeLightbox() {
    lb.classList.remove('on');
    lbInner.classList.remove('lb-img-mode');
    lbInner.innerHTML = '';
  }

  deck.addEventListener('click', e => {
    if (e.target.closest('button, a')) return;
    const zoomTarget = e.target.closest('[data-full-asset]');
    if (zoomTarget) {
      const fk = zoomTarget.getAttribute('data-full-asset');
      if (fk && IMG_ASSETS[fk]) {
        const im = zoomTarget.querySelector('img') || zoomTarget;
        openImageLightbox(fk, im.getAttribute('alt') || '');
        return;
      }
    }
    const wrap = e.target.closest('.stage-wrap');
    if (wrap && !wrap.classList.contains('no-zoom')) {
      const st = wrap.querySelector('.scene-stage');
      if (st) {
        const fullKey = st.getAttribute('data-full-asset');
        if (fullKey && IMG_ASSETS[fullKey]) {
          openImageLightbox(fullKey, '');
        } else {
          openStageLightbox(st);
        }
      }
    }
  });
  lb.addEventListener('click', closeLightbox);

  // Copy button with visible selection fallback
  function selectCmdText(btn) {
    const host = btn.closest('.cmd-slot') || btn.closest('.cmd-bar');
    const codeEl = host && host.querySelector('.cmd-text');
    if (codeEl && window.getSelection && document.createRange) {
      try {
        const range = document.createRange();
        range.selectNodeContents(codeEl);
        const sel = window.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
      } catch (e) {}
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
      selectCmdText(btn);
      btn.classList.remove('done');
      btn.textContent = 'กด Ctrl+C';
      btn.classList.add('fail');
      setTimeout(() => { btn.textContent = label; btn.classList.remove('fail'); }, 2400);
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

  document.addEventListener('keydown', e => {
    if (e.target.tagName === 'INPUT' || e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    if (lb.classList.contains('on')) {
      if (k === 'Escape' || k === 'Enter' || k === ' ') { e.preventDefault(); closeLightbox(); }
      return;
    }
    if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
    else if (k === 'Home') go(0);
    else if (k === 'End') go(N - 1);
    else if (k === 'f' || k === 'F') toggleFS();
    else if (k === 'o' || k === 'O') toggleOV();
    else if (k === 'Escape' && document.body.classList.contains('ov')) toggleOV(false);
    else if (k >= '1' && k <= '4') {
      const activeSlide = slides[cur];
      const idx = parseInt(k, 10) - 1;
      if (activeSlide && activeSlide.querySelector(`.ftab[data-frame="${idx}"]`)) {
        switchSlideFrame(activeSlide, idx);
      }
    }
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
