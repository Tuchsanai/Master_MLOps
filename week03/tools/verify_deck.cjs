#!/usr/bin/env node
/**
 * Render all slides of site/Week03_Git_Slides.html to site/shots/s001.png..sNNN.png (1600x900),
 * export the 26 README-referenced frames to site/frames/w03-*.png (1600x900, no HUD/no copy-btn),
 * and run comprehensive automated QA checks (line-height >= 1.6, no && / &amp;, no team comments,
 * full clipping, scene node-by-hash drift, interactive controls, and 720p screenshot scale).
 */
const fs = require('fs');
const path = require('path');
const { chromium } = require('/usr/lib/node_modules/@playwright/mcp/node_modules/playwright-core');

const TOOLS_DIR = __dirname;
const SITE_DIR = path.dirname(TOOLS_DIR);
const HTML_PATH = path.join(SITE_DIR, 'Week03_Git_Slides.html');
const MANIFEST_PATH = path.join(TOOLS_DIR, 'deck_manifest.json');
const SHOTS_DIR = path.join(SITE_DIR, 'shots');
const FRAMES_DIR = path.join(SITE_DIR, 'frames');
const REPORT_JSON = path.join(TOOLS_DIR, 'auto_report.json');
const CHROME_EXEC = '/opt/ms-playwright/chromium-1255/chrome-linux64/chrome';

// Forbidden internal codes, paths, and non-whitelist commands in visible content & Overview
const FORBIDDEN_VISIBLE_RE = /\bL\d{1,3}\b|\bA[1-5]\b|\bB[0-3]\b|\bI[1-9]\b|\bQ\d{1,2}\b|\bT[1-8]\b|\bLO[1-5]\b|ฉาก\s*[A-I]\b|canonical_output|\/workspace\/canon|rev-parse|ls-remote|cat-file|status -sb|GIT_TRACE|git -C|\breflog\b|\bgit\s+rebase\b|cherry-pick|\bstash\b|diff --stat|grep -n|advice\.forceDeleteBranch|pull\.rebase\s+true|pull\.ff\s+only|\bnano\b|\bgit\s+init\b|git\s+config\s+--global\s+--list/g;

// Forbidden team comments / internal terms in raw exported HTML/CSS/JS (after stripping base64 payloads)
const FORBIDDEN_RAW_RE = /\bMUST\s*\d*\b|\bSHOULD\s*\d*\b|course-style\.md|B0_review|B2_build|B3_review|B3_decision|canonical_output|\/workspace\/canon|advice\.forceDeleteBranch|\bgit\s+init\b|git\s+config\s+--global\s+--list|\bA[1-5]\s*§|\bB[0-3]\s*§/g;

// Leaked HTML entities in visible text / Overview / data-title / copy buttons
const ENTITY_LEAK_RE = /&(amp|lt|gt|quot|#\d+);/g;

function checkDrift(records, groupLabel, anchorList) {
  const drifts = [];
  for (const anc of anchorList) {
    let ref = null;
    let refPage = null;
    for (const rec of records) {
      const box = rec.anchors[anc];
      if (!box) continue;
      if (!ref) {
        ref = box;
        refPage = rec.page;
      } else {
        const dx = Math.abs(box.x - ref.x);
        const dy = Math.abs(box.y - ref.y);
        const dw = Math.abs(box.w - ref.w);
        const dh = Math.abs(box.h - ref.h);
        if (dx > 0.5 || dy > 0.5 || dw > 0.5 || dh > 0.5) {
          drifts.push({
            group: groupLabel,
            anchor: anc,
            refPage,
            page: rec.page,
            dx: +dx.toFixed(1),
            dy: +dy.toFixed(1),
            dw: +dw.toFixed(1),
            dh: +dh.toFixed(1),
          });
        }
      }
    }
  }
  return drifts;
}

(async () => {
  const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, 'utf8'));
  const rawHtml = fs.readFileSync(HTML_PATH, 'utf8');
  const rawHtmlNoB64 = rawHtml.replace(/data:[^"'\s)]+;base64,[A-Za-z0-9+/=]+/g, 'data:BASE64_OMITTED');

  const issues = [];

  // Raw exported file check (team comments, internal names, non-whitelist commands)
  const rawTeamLeaks = [...rawHtmlNoB64.matchAll(FORBIDDEN_RAW_RE)].map(m => m[0]);
  if (rawTeamLeaks.length) {
    issues.push(`Raw HTML/CSS/JS team comments or forbidden strings (${rawTeamLeaks.length}): ${JSON.stringify([...new Set(rawTeamLeaks)].slice(0, 10))}`);
  }

  // Delete all old shots & frames before rendering fresh
  fs.mkdirSync(SHOTS_DIR, { recursive: true });
  fs.mkdirSync(FRAMES_DIR, { recursive: true });
  for (const f of fs.readdirSync(SHOTS_DIR)) {
    if (/^s\d+\.png$/.test(f)) fs.unlinkSync(path.join(SHOTS_DIR, f));
  }
  for (const f of fs.readdirSync(FRAMES_DIR)) {
    if (/^w03-.*\.png$/.test(f)) fs.unlinkSync(path.join(FRAMES_DIR, f));
  }

  const browser = await chromium.launch({
    executablePath: CHROME_EXEC,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });

  const context = await browser.newContext({
    viewport: { width: 1600, height: 900 },
    offline: true,
  });
  const page = await context.newPage();

  const externalReqs = [];
  const failedReqs = [];
  const consoleErrors = [];
  const pageErrors = [];

  page.on('request', req => {
    const u = req.url();
    if (!u.startsWith('file://') && !u.startsWith('data:')) externalReqs.push(u);
  });
  page.on('requestfailed', req => failedReqs.push(`${req.url()} (${req.failure()?.errorText})`));
  page.on('console', msg => {
    if (msg.type() === 'error') consoleErrors.push(msg.text());
  });
  page.on('pageerror', err => pageErrors.push(String(err)));

  await page.goto('file://' + HTML_PATH + '?static=1', { waitUntil: 'load' });
  await page.evaluate(async () => {
    await Promise.all([...document.fonts].map(f => f.load()));
    await document.fonts.ready;
  });

  const totalSlides = await page.locator('.slide').count();
  const fontsLoaded = await page.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').length);

  const forwardRecords = [];
  let minFontAll = 999;
  let minThaiLHAll = 999;
  let totalCopyButtons = 0;

  // PASS 1: Forward 1 -> N (render site/shots/s001..sNNN.png + collect strict metrics)
  for (let i = 0; i < totalSlides; i++) {
    await page.evaluate(idx => { location.hash = '#' + (idx + 1); }, i);
    await page.waitForTimeout(20);

    const pno = i + 1;
    const shotName = `s${String(pno).padStart(3, '0')}.png`;
    await page.screenshot({ path: path.join(SHOTS_DIR, shotName) });

    const m = await page.evaluate(() => {
      const s = document.querySelector('.slide.active');
      const id = s.dataset.id;
      const dTitle = s.dataset.title || '';
      const dGroup = s.dataset.group || '';
      const text = s.innerText || '';

      // 1. Images (including inside inactive .fpanel!)
      const brokenImgs = [...s.querySelectorAll('img')]
        .filter(im => !im.complete || im.naturalWidth === 0)
        .map(im => im.getAttribute('data-asset') || im.src.slice(0, 40));

      // Helper: measure effective line-height ratio (never skips 'normal'!)
      const measureRatio = (cs) => {
        const fs = parseFloat(cs.fontSize);
        const parsed = parseFloat(cs.lineHeight);
        if (!isNaN(parsed)) {
          return { ratio: parsed / fs, isNormal: false };
        }
        const probe = document.createElement('div');
        probe.style.cssText = 'position:fixed;left:-9999px;top:0;visibility:hidden;white-space:pre;padding:0;margin:0;border:0;';
        probe.style.fontFamily = cs.fontFamily;
        probe.style.fontSize = cs.fontSize;
        probe.style.fontWeight = cs.fontWeight;
        probe.style.fontStyle = cs.fontStyle;
        probe.style.lineHeight = cs.lineHeight;
        probe.textContent = 'ก\nก';
        document.body.appendChild(probe);
        const h = probe.getBoundingClientRect().height;
        probe.remove();
        return { ratio: (h / 2) / fs, isNormal: true };
      };

      // 2. Min font & Thai line-height >= 1.6 across ALL visible Thai text nodes (both direct parent & nearest block, including 'normal'!)
      let minFont = 999;
      let minThaiLH = 999;
      const smallText = [];
      const badThaiLH = [];
      const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        const rawTxt = node.textContent || '';
        if (!rawTxt.trim()) continue;
        const el = node.parentElement;
        if (!el) continue;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        if (el.closest('.fpanel:not(.active)')) continue;
        if (el.closest('.tab-cmd-wrap:not(.active)')) continue;

        const fs = parseFloat(cs.fontSize);
        if (fs < minFont) minFont = fs;
        if (fs < 20) {
          smallText.push({ fs, fs720: +(fs * 0.8).toFixed(1), txt: rawTxt.trim().slice(0, 40) });
        }

        if (/[\u0E00-\u0E7F]/.test(rawTxt)) {
          const m1 = measureRatio(cs);
          if (m1.ratio < minThaiLH) minThaiLH = m1.ratio;
          if (m1.ratio < 1.6) {
            badThaiLH.push({ where: m1.isNormal ? 'el(normal)' : 'el', cls: el.className || el.tagName, ratio: +m1.ratio.toFixed(3), txt: rawTxt.trim().slice(0, 40) });
          }
          let blk = el;
          while (blk && blk !== s && getComputedStyle(blk).display === 'inline') {
            blk = blk.parentElement;
          }
          if (blk && blk !== el) {
            const bcs = getComputedStyle(blk);
            const m2 = measureRatio(bcs);
            if (m2.ratio < minThaiLH) minThaiLH = m2.ratio;
            if (m2.ratio < 1.6) {
              badThaiLH.push({ where: m2.isNormal ? 'block(normal)' : 'block', cls: blk.className || blk.tagName, ratio: +m2.ratio.toFixed(3), txt: rawTxt.trim().slice(0, 40) });
            }
          }
        }
      }

      // 3. Copy buttons & frame-tab data-cmd checks (no &&, no entity leaks, matches displayed cmd-text)
      const copyIssues = [];
      const copyBtns = [...s.querySelectorAll('.copy-btn')];
      for (const btn of copyBtns) {
        const dc = btn.dataset.copy || '';
        const host = btn.closest('.cmd-slot') || btn.closest('.cmd-bar');
        const displayed = host ? (host.querySelector('.cmd-text')?.textContent || '') : '';
        if (dc.includes('&&')) copyIssues.push({ kind: 'amp2-copy', dc });
        if (/&(amp|lt|gt|quot);/.test(dc)) copyIssues.push({ kind: 'entity-copy', dc });
        if (dc !== displayed) copyIssues.push({ kind: 'mismatch', dc, displayed });
      }
      for (const tab of s.querySelectorAll('.ftab[data-cmd]')) {
        const dc = tab.dataset.cmd || '';
        if (dc.includes('&&')) copyIssues.push({ kind: 'amp2-ftab', dc });
        if (/&(amp|lt|gt|quot);/.test(dc)) copyIssues.push({ kind: 'entity-ftab', dc });
      }

      // Check img alt texts for bare 'git commit' without '-m'
      const badAlts = [];
      for (const im of s.querySelectorAll('img[alt]')) {
        const alt = im.getAttribute('alt') || '';
        if (/\bgit\s+commit\b(?!\s+-m)/.test(alt)) {
          badAlts.push(alt.slice(0, 80));
        }
      }

      // 4. Clipping / overflow checks (includes .conf-editor, .conf-ed-lines, .frame-tabs!)
      const clips = [];
      for (const el of s.querySelectorAll('.hd h2, .cn-msg, .cmd-text, .conf-editor, .conf-ed-lines, .conf-line, .mt-out, .mini-term, .guess-box, .merge-cmd-pill, .vis-card, .cmd-tbl-wrap, .frame-tabs')) {
        const cs = getComputedStyle(el);
        if (cs.display === 'none') continue;
        if (el.closest('.tab-cmd-wrap:not(.active)')) continue;
        if (el.closest('.fpanel:not(.active)')) continue;
        if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
          clips.push({
            cls: el.className || el.tagName,
            sh: el.scrollHeight, ch: el.clientHeight,
            sw: el.scrollWidth, cw: el.clientWidth,
            txt: el.textContent.trim().slice(0, 60),
          });
        }
      }
      const hd = s.querySelector('.hd');
      const hdBadges = s.querySelector('.hd-badges');
      if (hd && hdBadges) {
        const hr = hd.getBoundingClientRect();
        const br = hdBadges.getBoundingClientRect();
        if (br.right > hr.right + 1.5) {
          clips.push({ cls: 'hd-badges-overflow', overR: +(br.right - hr.right).toFixed(1), txt: hdBadges.textContent.trim().slice(0, 60) });
        }
      }
      const kicker = s.querySelector('.kicker');
      if (kicker && kicker.scrollWidth > kicker.clientWidth + 2) {
        clips.push({ cls: 'kicker-clipped', sw: kicker.scrollWidth, cw: kicker.clientWidth, txt: kicker.textContent.trim().slice(0, 60) });
      }

      // 5. Caption <= 2 lines
      let capLines = 0;
      const cap = s.querySelector('.caption');
      if (cap) {
        const cs = getComputedStyle(cap);
        const lh = parseFloat(cs.lineHeight);
        const h = cap.getBoundingClientRect().height;
        capLines = Math.round(h / lh);
      }

      // 6. Stage overflow & anchor capture
      const stageOverflows = [];
      const anchors = {};
      const stage = s.querySelector('.scene-stage');
      if (stage) {
        const sr = stage.getBoundingClientRect();
        for (const el of stage.querySelectorAll('[data-anchor], .conf-callout, .leak-step-tag')) {
          const r = el.getBoundingClientRect();
          if (r.width === 0 || r.height === 0) continue;
          if (el.dataset.anchor) {
            anchors[el.dataset.anchor] = {
              x: +(r.left - sr.left).toFixed(1),
              y: +(r.top - sr.top).toFixed(1),
              w: +r.width.toFixed(1),
              h: +r.height.toFixed(1),
            };
          }
          if (r.right > sr.right + 1.5 || r.bottom > sr.bottom + 1.5 || r.left < sr.left - 1.5 || r.top < sr.top - 1.5) {
            stageOverflows.push({
              anchor: el.dataset.anchor || el.className,
              overL: +(sr.left - r.left).toFixed(1),
              overR: +(r.right - sr.right).toFixed(1),
              overT: +(sr.top - r.top).toFixed(1),
              overB: +(r.bottom - sr.bottom).toFixed(1),
            });
          }
        }
      }

      const hasAiCredit = text.includes('ภาพประกอบสร้างด้วย AI');
      const guessCount = s.querySelectorAll('.guess-box').length;
      const tableCount = s.querySelectorAll('table').length;

      return {
        id, dTitle, dGroup, text, brokenImgs, minFont, minThaiLH, smallText, badThaiLH,
        copyCount: copyBtns.length, copyIssues, badAlts, clips, capLines, stageOverflows,
        anchors, hasAiCredit, guessCount, tableCount,
      };
    });

    if (m.minFont < minFontAll) minFontAll = m.minFont;
    if (m.minThaiLH < minThaiLHAll) minThaiLHAll = m.minThaiLH;
    totalCopyButtons += m.copyCount;

    const meta = manifest[i];
    const combinedText = `${m.text}\n${m.dTitle}\n${m.dGroup}`;
    const leaks = [...combinedText.matchAll(FORBIDDEN_VISIBLE_RE)].map(x => x[0]);
    const entityLeaks = [...combinedText.matchAll(ENTITY_LEAK_RE)].map(x => x[0]);
    const amp2Visible = m.text.includes('&&');

    if (m.brokenImgs.length) issues.push(`${shotName}: broken images ${JSON.stringify(m.brokenImgs)}`);
    if (m.smallText.length) issues.push(`${shotName}: text < 20px at 1600p: ${JSON.stringify(m.smallText)}`);
    if (m.badThaiLH.length) issues.push(`${shotName}: Thai line-height < 1.6: ${JSON.stringify(m.badThaiLH.slice(0, 5))}`);
    if (m.copyIssues.length) issues.push(`${shotName}: copy-bar issues: ${JSON.stringify(m.copyIssues)}`);
    if (m.badAlts.length) issues.push(`${shotName}: alt text has bare 'git commit' without -m: ${JSON.stringify(m.badAlts)}`);
    if (amp2Visible) issues.push(`${shotName}: visible text contains '&&'`);
    if (entityLeaks.length) issues.push(`${shotName}: leaked HTML entities: ${JSON.stringify(entityLeaks)}`);
    if (m.clips.length) issues.push(`${shotName}: text/box clipping: ${JSON.stringify(m.clips)}`);
    if (m.capLines > 2) issues.push(`${shotName}: caption has ${m.capLines} lines (> 2)`);
    if (m.stageOverflows.length) issues.push(`${shotName}: stage overflow: ${JSON.stringify(m.stageOverflows)}`);
    if (m.tableCount > 0 && !meta.allow_table) issues.push(`${shotName}: unexpected HTML <table>`);
    if (leaks.length) issues.push(`${shotName}: forbidden codes/commands: ${JSON.stringify(leaks)}`);
    if (meta.has_ai && !m.hasAiCredit) issues.push(`${shotName}: missing 'ภาพประกอบสร้างด้วย AI'`);
    if (!meta.has_ai && m.hasAiCredit) issues.push(`${shotName}: unexpected AI credit on non-AI slide`);
    if (meta.scene_group && m.guessCount !== 1) issues.push(`${shotName}: scene frame (${meta.scene_group}) has ${m.guessCount} guess boxes (expected 1)`);

    // Also inspect all sub-tabs on tabbed slides (check Thai LH, clipping, &&, &amp;, and no shell copy-btn on JupyterLab tabs!)
    const ftabCount = await page.locator('.slide.active .ftab').count();
    if (ftabCount > 1) {
      for (let t = 0; t < ftabCount; t++) {
        await page.locator('.slide.active .ftab').nth(t).click();
        await page.waitForTimeout(10);
        const tm = await page.evaluate(() => {
          const s = document.querySelector('.slide.active');
          const activeTab = s.querySelector('.ftab.active');
          const isJL = !!(activeTab && activeTab.classList.contains('tone-jl'));
          const visCopyBtns = [...s.querySelectorAll('.copy-btn')].filter(b => {
            const cs = getComputedStyle(b);
            if (cs.display === 'none' || cs.visibility === 'hidden') return false;
            if (b.closest('.tab-cmd-wrap:not(.active)')) return false;
            return b.getBoundingClientRect().width > 0;
          }).map(b => b.dataset.copy || '');

          const measureRatio = (cs) => {
            const fs = parseFloat(cs.fontSize);
            const parsed = parseFloat(cs.lineHeight);
            if (!isNaN(parsed)) return parsed / fs;
            const probe = document.createElement('div');
            probe.style.cssText = 'position:fixed;left:-9999px;top:0;visibility:hidden;white-space:pre;padding:0;margin:0;border:0;';
            probe.style.fontFamily = cs.fontFamily;
            probe.style.fontSize = cs.fontSize;
            probe.style.fontWeight = cs.fontWeight;
            probe.style.fontStyle = cs.fontStyle;
            probe.style.lineHeight = cs.lineHeight;
            probe.textContent = 'ก\nก';
            document.body.appendChild(probe);
            const h = probe.getBoundingClientRect().height;
            probe.remove();
            return (h / 2) / fs;
          };

          let minLH = 999;
          const badLH = [];
          const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
          let node;
          while ((node = walker.nextNode())) {
            const rawTxt = node.textContent || '';
            if (!rawTxt.trim() || !/[\u0E00-\u0E7F]/.test(rawTxt)) continue;
            const el = node.parentElement;
            if (!el) continue;
            const cs = getComputedStyle(el);
            if (cs.display === 'none' || cs.visibility === 'hidden') continue;
            if (el.closest('.fpanel:not(.active)') || el.closest('.tab-cmd-wrap:not(.active)')) continue;
            const r = measureRatio(cs);
            if (r < minLH) minLH = r;
            if (r < 1.6) badLH.push({ cls: el.className || el.tagName, ratio: +r.toFixed(3), txt: rawTxt.trim().slice(0, 40) });
          }

          const clips = [];
          for (const el of s.querySelectorAll('.cmd-text, .fpanel-cards > div')) {
            const cs = getComputedStyle(el);
            if (cs.display === 'none' || el.closest('.tab-cmd-wrap:not(.active)') || el.closest('.fpanel:not(.active)')) continue;
            if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
              clips.push({ cls: el.className || el.tagName, sh: el.scrollHeight, ch: el.clientHeight, sw: el.scrollWidth, cw: el.clientWidth, txt: el.textContent.trim().slice(0, 50) });
            }
          }
          const txt = s.innerText || '';
          return {
            tabLabel: activeTab ? activeTab.textContent.trim() : '',
            isJL, visCopyBtns, minLH, badLH, clips,
            hasAmp2: txt.includes('&&'),
            entities: [...txt.matchAll(/&(amp|lt|gt|quot|#\d+);/g)].map(x => x[0]),
          };
        });
        if (tm.minLH < minThaiLHAll) minThaiLHAll = tm.minLH;
        if (tm.badLH.length) issues.push(`${shotName} tab${t}: Thai line-height < 1.6: ${JSON.stringify(tm.badLH.slice(0, 3))}`);
        if (tm.clips.length) issues.push(`${shotName} tab${t}: clipping: ${JSON.stringify(tm.clips)}`);
        if (tm.hasAmp2) issues.push(`${shotName} tab${t}: visible text contains '&&'`);
        if (tm.entities.length) issues.push(`${shotName} tab${t}: leaked entities: ${JSON.stringify(tm.entities)}`);
        if (tm.isJL && tm.visCopyBtns.length > 0) {
          issues.push(`${shotName} tab${t} (${tm.tabLabel}): JupyterLab/card tab exposes shell copy buttons: ${JSON.stringify(tm.visCopyBtns)}`);
        }
      }
      await page.locator('.slide.active .ftab').first().click();
      await page.waitForTimeout(10);
    }

    // Specific verification for Slide 54 (Scene H Frame 6: must keep a60c6b1, 1bafb1e, 1df5913, 94261fb!)
    if (pno === 54) {
      for (const h of ['1df5913', 'a60c6b1', '1bafb1e', '94261fb']) {
        if (!m.text.includes(h)) issues.push(`${shotName}: missing expected PR graph commit hash ${h}`);
      }
    }

    forwardRecords.push({ page: pno, scene_group: meta.scene_group, anchors: m.anchors });
  }

  // PASS 2: Backward N -> 1 coordinate check
  const backwardRecords = [];
  for (let i = totalSlides - 1; i >= 0; i--) {
    await page.evaluate(idx => { location.hash = '#' + (idx + 1); }, i);
    await page.waitForTimeout(10);
    const anchors = await page.evaluate(() => {
      const s = document.querySelector('.slide.active');
      const stage = s && s.querySelector('.scene-stage');
      if (!stage) return {};
      const sr = stage.getBoundingClientRect();
      const out = {};
      for (const el of stage.querySelectorAll('[data-anchor]')) {
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        out[el.dataset.anchor] = {
          x: +(r.left - sr.left).toFixed(1),
          y: +(r.top - sr.top).toFixed(1),
          w: +r.width.toFixed(1),
          h: +r.height.toFixed(1),
        };
      }
      return out;
    });
    backwardRecords.push({ page: i + 1, scene_group: manifest[i].scene_group, anchors });
  }
  backwardRecords.reverse();

  const fwdBackDrifts = [];
  for (let i = 0; i < totalSlides; i++) {
    const fa = forwardRecords[i].anchors;
    const ba = backwardRecords[i].anchors;
    for (const k of Object.keys(fa)) {
      if (!ba[k]) continue;
      if (Math.abs(fa[k].x - ba[k].x) > 0.5 || Math.abs(fa[k].y - ba[k].y) > 0.5) {
        fwdBackDrifts.push({ page: i + 1, anchor: k, fa: fa[k], ba: ba[k] });
      }
    }
  }
  if (fwdBackDrifts.length) issues.push(`Forward vs backward drift: ${JSON.stringify(fwdBackDrifts.slice(0, 5))}`);

  // Cross-frame scene anchor drift checks (including ALL 3 pinned PR nodes by hash in Scene H!)
  const sceneDrifts = [
    ...checkDrift(forwardRecords.filter(r => r.scene_group === 'A'), 'Config (9-12)', ['a-global', 'a-local', 'a-term', 'a-guess']),
    ...checkDrift(forwardRecords.filter(r => ['B', 'C', 'D', 'E'].includes(r.scene_group)), 'CommitGrid (B/C/D/E)', ['cnode-1', 'cnode-2', 'cnode-3', 'cnode-4', 'cnode-5', 'cnode-6']),
    ...checkDrift(forwardRecords.filter(r => r.scene_group === 'F'), '3-way (36-41)', ['f-base', 'f-recall', 'f-docs']),
    ...checkDrift(forwardRecords.filter(r => r.scene_group === 'G'), 'Conflict (42-46)', ['g-side-head', 'g-paper', 'g-side-in']),
    ...checkDrift(forwardRecords.filter(r => r.scene_group === 'H'), 'PR (49-54)', ['h-remote-lane', 'h-local-lane', 'h-rem-base', 'h-rem-exp', 'h-rem-fix', 'h-loc-base', 'h-loc-exp', 'h-loc-fix']),
    ...checkDrift(forwardRecords.filter(r => r.scene_group === 'I-flow'), 'Leakage->Balanced (57-58)', ['i-env', 'i-scissors', 'i-bin-train', 'i-bin-test']),
  ];
  if (sceneDrifts.length) issues.push(`Scene coordinate drift: ${JSON.stringify(sceneDrifts.slice(0, 10))}`);

  // PASS 3: Interactive QA (Arrows, Overview O + entity/forbidden checks, Lightbox, Frame-tab switcher, Copy fallback)
  await page.evaluate(() => { location.hash = '#1'; });
  await page.waitForTimeout(25);
  await page.keyboard.press('ArrowRight');
  await page.waitForTimeout(25);
  const afterRight = await page.locator('.slide.active').getAttribute('data-id');
  if (afterRight !== 'slide-02') issues.push(`ArrowRight failed: got ${afterRight}`);

  await page.keyboard.press('ArrowLeft');
  await page.waitForTimeout(25);
  const afterLeft = await page.locator('.slide.active').getAttribute('data-id');
  if (afterLeft !== 'slide-01') issues.push(`ArrowLeft failed: got ${afterLeft}`);

  await page.keyboard.press('o');
  await page.waitForTimeout(25);
  const ovVisible = await page.evaluate(() => document.body.classList.contains('ov'));
  const ovText = await page.locator('#ov').innerText();
  const ovLeaks = [...ovText.matchAll(FORBIDDEN_VISIBLE_RE)].map(x => x[0]);
  const ovEntities = [...ovText.matchAll(ENTITY_LEAK_RE)].map(x => x[0]);
  if (!ovVisible) issues.push('Overview (O) did not open');
  if (ovLeaks.length) issues.push(`Overview forbidden leaks: ${JSON.stringify(ovLeaks)}`);
  if (ovEntities.length) issues.push(`Overview HTML entity leaks: ${JSON.stringify(ovEntities)}`);
  if (ovText.includes('&&')) issues.push("Overview contains '&&'");
  await page.keyboard.press('Escape');
  await page.waitForTimeout(25);

  // Lightbox full-image zoom test on Slide 88 Tab 1 (LAB 3 Step 3.2 PR Form full screenshot)
  await page.evaluate(() => { location.hash = '#88'; });
  await page.waitForTimeout(25);
  await page.locator('.slide.active .ftab').nth(1).click();
  await page.waitForTimeout(20);
  await page.locator('.slide.active .fpanel.active .fpanel-strip').first().click();
  await page.waitForTimeout(30);
  const lbImgInfo = await page.evaluate(() => {
    const lb = document.getElementById('lb');
    const im = document.querySelector('#lb-inner img');
    if (!lb.classList.contains('on') || !im) return null;
    const r = im.getBoundingClientRect();
    return { on: true, w: Math.round(r.width), h: Math.round(r.height), nw: im.naturalWidth, nh: im.naturalHeight };
  });
  if (!lbImgInfo || lbImgInfo.h < 650) issues.push(`Lightbox full-image zoom failed on slide 88: ${JSON.stringify(lbImgInfo)}`);
  await page.keyboard.press('Escape');
  await page.waitForTimeout(25);
  await page.locator('.slide.active .ftab').first().click();
  await page.waitForTimeout(15);

  // Slide 91 forward + backward tab & command-bar sync test (5.1 -> 5.2 -> 5.3a -> 5.3b -> 5.1)
  await page.evaluate(() => { location.hash = '#91'; });
  await page.waitForTimeout(25);
  const readActiveCmds = async () => page.evaluate(() => {
    const s = document.querySelector('.slide.active');
    const tab = s.querySelector('.ftab.active')?.textContent.trim() || '';
    const btns = [...s.querySelectorAll('.tab-cmd-wrap.active .copy-btn')].map(b => b.dataset.copy || '');
    return { tab, btns };
  });
  const s91Seq = [];
  for (const idx of [0, 1, 2, 3, 1, 0]) {
    await page.locator('.slide.active .ftab').nth(idx).click();
    await page.waitForTimeout(15);
    s91Seq.push(await readActiveCmds());
  }
  const expectedS91 = [
    ['git branch'],
    [],
    ['python train.py', 'git add train.py result.txt'],
    ['git commit -m "Remove leakage: use class_weight balanced instead of oversampling"', 'git push'],
    [],
    ['git branch'],
  ];
  for (let k = 0; k < expectedS91.length; k++) {
    if (JSON.stringify(s91Seq[k].btns) !== JSON.stringify(expectedS91[k])) {
      issues.push(`Slide 91 tab sync mismatch at step ${k}: got ${JSON.stringify(s91Seq[k])}, expected ${JSON.stringify(expectedS91[k])}`);
    }
  }

  // Frame-tab switcher + cmd-bar sync test on Slide 94 (LAB 3 Step 7.1)
  await page.evaluate(() => { location.hash = '#94'; });
  await page.waitForTimeout(25);
  await page.locator('.slide.active .ftab').nth(1).click();
  await page.waitForTimeout(25);
  const tabSyncTest = await page.evaluate(() => {
    const s = document.querySelector('.slide.active');
    const p1 = s.querySelector('.fpanel[data-frame="1"]');
    const cmd = s.querySelector('.tab-cmd-wrap.active .cmd-text')?.textContent || '';
    const dc = s.querySelector('.tab-cmd-wrap.active .copy-btn')?.dataset.copy || '';
    return { panel1Active: !!(p1 && p1.classList.contains('active')), cmd, dc };
  });
  if (!tabSyncTest.panel1Active || tabSyncTest.cmd !== 'git log --oneline --graph --all' || tabSyncTest.dc !== tabSyncTest.cmd) {
    issues.push(`Frame-tab switcher cmd sync failed on slide 94: ${JSON.stringify(tabSyncTest)}`);
  }

  // Copy button fallback selection test on Slide 23
  await page.evaluate(() => { location.hash = '#23'; });
  await page.waitForTimeout(25);
  const copyFallbackTest = await page.evaluate(async () => {
    const origClip = navigator.clipboard;
    const origExec = document.execCommand;
    try {
      Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true });
      document.execCommand = () => false;
      const btn = document.querySelector('.slide.active .copy-btn');
      const expected = btn.dataset.copy;
      btn.click();
      const sel = window.getSelection().toString();
      return { btnText: btn.textContent, sel, expected, match: sel === expected };
    } finally {
      Object.defineProperty(navigator, 'clipboard', { value: origClip, configurable: true });
      document.execCommand = origExec;
    }
  });
  if (!copyFallbackTest.match || copyFallbackTest.btnText !== 'กด Ctrl+C') {
    issues.push(`Copy fallback selection failed: ${JSON.stringify(copyFallbackTest)}`);
  }

  // PASS 4: 1280x720 HUD collision check + Real Screenshot scale measurement (clicking ALL .ftab sub-frames!)
  await page.setViewportSize({ width: 1280, height: 720 });
  await page.waitForTimeout(40);
  const hudCollisions = [];
  const labShotScales = [];

  for (let i = 0; i < totalSlides; i++) {
    await page.evaluate(idx => { location.hash = '#' + (idx + 1); }, i);
    await page.waitForTimeout(10);
    const col = await page.evaluate(() => {
      const cap = document.querySelector('.slide.active .caption');
      const hud = document.getElementById('hud');
      if (!cap || !hud) return false;
      const a = cap.getBoundingClientRect();
      const b = hud.getBoundingClientRect();
      return !(a.right <= b.left || b.right <= a.left || a.bottom <= b.top || b.bottom <= a.top);
    });
    if (col) hudCollisions.push(`s${String(i + 1).padStart(3, '0')}`);

    // Measure every visible real screenshot (non-AI slide with <img>) across all sub-frames
    if (!manifest[i].has_ai) {
      const tabCount = await page.locator('.slide.active .ftab').count();
      const loops = Math.max(1, tabCount);
      for (let t = 0; t < loops; t++) {
        if (tabCount > 0) {
          await page.locator('.slide.active .ftab').nth(t).click();
          await page.waitForTimeout(10);
        }
        const imgs = await page.evaluate(() => {
          const s = document.querySelector('.slide.active');
          const out = [];
          for (const im of s.querySelectorAll('img[data-asset]')) {
            if (im.closest('.fpanel:not(.active)')) continue;
            const r = im.getBoundingClientRect();
            if (r.width === 0 || r.height === 0) continue;
            const scale = Math.min(r.width / im.naturalWidth, r.height / im.naturalHeight);
            out.push({
              asset: im.getAttribute('data-asset'),
              natW: im.naturalWidth,
              natH: im.naturalHeight,
              renW720: Math.round(im.naturalWidth * scale),
              renH720: Math.round(im.naturalHeight * scale),
              scale720: +scale.toFixed(3),
            });
          }
          return out;
        });
        for (const im of imgs) {
          labShotScales.push({ page: i + 1, tab: t, ...im });
        }
      }
      if (tabCount > 0) {
        await page.locator('.slide.active .ftab').first().click();
      }
    }
  }
  if (hudCollisions.length) issues.push(`720p HUD collides with caption on: ${hudCollisions.join(', ')}`);

  // PASS 5: Export 26 README frames to site/frames/w03-*.png (1600x900, NO HUD, NO copy-btn!)
  await page.setViewportSize({ width: 1600, height: 900 });
  await page.goto('file://' + HTML_PATH + '?static=1&nohud=1', { waitUntil: 'load' });
  await page.evaluate(async () => {
    await Promise.all([...document.fonts].map(f => f.load()));
    await document.fonts.ready;
  });
  const exportedFrames = [];
  for (const meta of manifest) {
    if (!meta.export_name) continue;
    await page.evaluate(pno => { location.hash = '#' + pno; }, meta.page);
    await page.waitForTimeout(20);
    const outPath = path.join(FRAMES_DIR, meta.export_name);
    await page.screenshot({ path: outPath });
    exportedFrames.push({ file: meta.export_name, page: meta.page, bytes: fs.statSync(outPath).size });
  }

  if (externalReqs.length) issues.push(`External requests: ${JSON.stringify(externalReqs)}`);
  if (failedReqs.length) issues.push(`Failed requests: ${JSON.stringify(failedReqs)}`);
  if (consoleErrors.length) issues.push(`Console errors: ${JSON.stringify(consoleErrors)}`);
  if (pageErrors.length) issues.push(`Page errors: ${JSON.stringify(pageErrors)}`);

  await browser.close();

  const minShotScale720 = labShotScales.length ? Math.min(...labShotScales.map(x => x.scale720)) : null;
  const lowestShots = [...labShotScales].sort((a, b) => a.scale720 - b.scale720).slice(0, 8);

  const report = {
    totalSlides,
    fontsLoaded,
    minFont1600: minFontAll,
    minFont720: +(minFontAll * 0.8).toFixed(1),
    minThaiLineHeightRatio: +minThaiLHAll.toFixed(3),
    totalCopyButtons,
    rawHtmlTeamLeaks: rawTeamLeaks.length,
    externalRequests: externalReqs.length,
    failedRequests: failedReqs.length,
    consoleErrors: consoleErrors.length,
    pageErrors: pageErrors.length,
    fwdBackDriftCount: fwdBackDrifts.length,
    sceneDriftCount: sceneDrifts.length,
    hudCollisions720: hudCollisions.length,
    lightboxSlide88: lbImgInfo,
    tabSyncSlide91: s91Seq,
    tabSyncSlide94: tabSyncTest,
    copyFallbackTest,
    labShotCountMeasured: labShotScales.length,
    minLabShotScale720: minShotScale720,
    lowestLabShots720: lowestShots,
    exportedFramesCount: exportedFrames.length,
    exportedFrames,
    issuesCount: issues.length,
    issues,
  };
  fs.writeFileSync(REPORT_JSON, JSON.stringify(report, null, 2), 'utf8');

  console.log(`Rendered ${totalSlides} slides -> ${SHOTS_DIR} (fonts loaded: ${fontsLoaded})`);
  console.log(`Exported ${exportedFrames.length} README frames (no HUD/no copy-btn) -> ${FRAMES_DIR}`);
  console.log(`Min font: ${minFontAll}px at 1600x900 (${(minFontAll * 0.8).toFixed(1)}px at 720p) | Min Thai LH ratio: ${minThaiLHAll.toFixed(3)}`);
  console.log(`Copy buttons checked: ${totalCopyButtons} | Raw HTML team leaks: ${rawTeamLeaks.length}`);
  console.log(`Drifts: fwd-vs-back=${fwdBackDrifts.length}, cross-scene=${sceneDrifts.length} | 720p HUD collisions=${hudCollisions.length}`);
  console.log(`Lab screenshots measured (all tabs at 720p): ${labShotScales.length} | min scale720=${minShotScale720}`);
  for (const x of lowestShots) {
    console.log(`  lowest: p${x.page} tab${x.tab} ${x.asset} (${x.natW}x${x.natH} -> ${x.renW720}x${x.renH720}, scale720=${x.scale720})`);
  }

  if (issues.length) {
    console.error(`\nQA ISSUES FOUND (${issues.length}):`);
    for (const iss of issues) console.error('  -', iss);
    process.exit(1);
  }
  console.log('\nALL AUTOMATED CHECKS PASSED (0 issues)!');
})();
