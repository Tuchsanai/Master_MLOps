#!/usr/bin/env node
/**
 * Render all slides to site/shots/s001.png..sNNN.png (1600x900) and run full automated QA:
 *  - slide count, image naturalWidth > 0, zero network requests, zero console/page errors
 *  - text clipping/overflow (.hd h2, .caption, .rp-msg, .pc-msg, .mt-out, .mt-body, .mini-term, .b-diff-box)
 *  - SVG <text> bounding-box clipping against parent <svg>
 *  - flag/bookmark/label bounding-box overlap detection in Scene D
 *  - 1280x720 #hud collision check against .caption on EVERY slide
 *  - visible internal-code leak check on all slides, Overview (O), and interactive states
 *  - coordinate stability across Scene B (17 frames) and Scene D (9 frames)
 *  - interactive QA: arrows, O, Lightbox + single-pane Lightbox + dup IDs + Esc, copy fallback,
 *    w_run (>7 clicks stop test), w_sort (8 items + dynamic icons), lab1-exp (reveal one-by-one)
 *  - optional deliver/ link & anchor verification when deliver/ exists
 */
const fs = require('fs');
const path = require('path');
const { chromium } = require('/usr/lib/node_modules/@playwright/mcp/node_modules/playwright-core');

const TOOLS_DIR = __dirname;
const SITE_DIR = path.dirname(TOOLS_DIR);
const ROOT_DIR = path.dirname(SITE_DIR);
const HTML_PATH = path.join(SITE_DIR, 'Week02_Git_Slides.html');
const SHOTS_DIR = path.join(ROOT_DIR, 'site', 'shots');
const REPORT_JSON = path.join(ROOT_DIR, 'site', 'tools', 'auto_report.json');
const REPORT_MD = path.join(ROOT_DIR, 'site', 'B2_auto.md');
const CHROME_EXEC = '/opt/ms-playwright/chromium-1255/chrome-linux64/chrome';

const FORBIDDEN_RE = /\bL\d{2,3}\b|canonical_output|canonical\s+L|checks\/q\d|\bI[1-6]\b|\b[ABCDEF]\.\d{2}\b|ฉาก\s*[ABCDEF]\b|main_lab\/|init_demo\/complaint|rev-parse|rev-list|ls-remote|ls-files|ls-tree|cat-file|git show|check-ignore|branch -vv|status -sb|status --short|GIT_TRACE|git -C|mktemp|--no-hardlinks|log --format|diff HEAD~2|\bnano\b|Terminal ของ JupyterLab|grep -n|--decorate|\bhostname\b|ssh-keygen|git merge|remote add backup|git restore/g;

function rectsOverlap(a, b, pad = 0) {
  return !(
    a.right + pad <= b.left ||
    b.right + pad <= a.left ||
    a.bottom + pad <= b.top ||
    b.bottom + pad <= a.top
  );
}

function checkDeliverLinks(deliverDir) {
  if (!fs.existsSync(deliverDir)) return { checked: false, missing: [], total: 0 };
  const missing = [];
  let total = 0;

  function githubSlug(heading) {
    return heading
      .trim()
      .toLowerCase()
      .replace(/`+/g, '')
      .replace(/[^\p{L}\p{M}\p{N}\s_-]/gu, '')
      .replace(/\s+/g, '-');
  }

  function hasAnchor(filePath, frag) {
    const txt = fs.readFileSync(filePath, 'utf8');
    const decoded = decodeURIComponent(frag);
    if (txt.includes(`id="${decoded}"`) || txt.includes(`id='${decoded}'`) || txt.includes(`name="${decoded}"`)) {
      return true;
    }
    const headings = [...txt.matchAll(/^#{1,6}\s+(.+)$/gm)].map(m => githubSlug(m[1]));
    return headings.includes(decoded.toLowerCase()) || headings.includes(githubSlug(decoded));
  }

  function verifyRef(srcFile, rawHref, allowOutsideParent = false) {
    if (!rawHref || /^(https?:|mailto:|data:|javascript:)/i.test(rawHref)) return;
    total++;
    const [relPart, frag] = rawHref.split('#');
    const targetFile = relPart ? path.resolve(path.dirname(srcFile), relPart) : srcFile;
    if (allowOutsideParent && rawHref.startsWith('../../week')) {
      // Cross-week link in course repo (week01/week03 outside week02 folder); check against source/ if present
      return;
    }
    if (!fs.existsSync(targetFile)) {
      missing.push({ src: path.relative(deliverDir, srcFile), href: rawHref, reason: 'file_not_found' });
      return;
    }
    if (frag && targetFile.endsWith('.md')) {
      if (!hasAnchor(targetFile, frag)) {
        missing.push({ src: path.relative(deliverDir, srcFile), href: rawHref, reason: 'anchor_not_found' });
      }
    }
  }

  // 1. Check HTML links in deliver/Week02_Git_Slides.html
  const htmlFile = path.join(deliverDir, 'Week02_Git_Slides.html');
  if (fs.existsSync(htmlFile)) {
    const html = fs.readFileSync(htmlFile, 'utf8');
    for (const m of html.matchAll(/<a\b[^>]*href="([^"]+)"/g)) {
      verifyRef(htmlFile, m[1], false);
    }
  }

  // 2. Check Markdown links & images in deliver/README.md and deliver/0*_LAB*/README.md
  const mdFiles = [
    path.join(deliverDir, 'README.md'),
    path.join(deliverDir, '00_LAB1', 'README.md'),
    path.join(deliverDir, '01_LAB2', 'README.md'),
    path.join(deliverDir, '03_LAB3', 'README.md'),
  ].filter(f => fs.existsSync(f));

  for (const mf of mdFiles) {
    const txt = fs.readFileSync(mf, 'utf8');
    const isLab = mf.includes('_LAB');
    for (const m of txt.matchAll(/!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g)) {
      verifyRef(mf, m[1], isLab);
    }
  }

  return { checked: true, total, missing };
}

(async () => {
  fs.mkdirSync(SHOTS_DIR, { recursive: true });
  for (const f of fs.readdirSync(SHOTS_DIR)) {
    if (/^s\d+\.png$/.test(f)) fs.unlinkSync(path.join(SHOTS_DIR, f));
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

  const url = 'file://' + HTML_PATH + '?static=1';
  await page.goto(url, { waitUntil: 'load' });
  await page.evaluate(async () => {
    await Promise.all([...document.fonts].map(f => f.load()));
    await document.fonts.ready;
  });

  const totalSlides = await page.locator('.slide').count();
  const fontsLoaded = await page.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').length);

  const brokenImgs = [];
  const titleClips = [];
  const captionOverflows = [];
  const hiddenClips = [];
  const mtOutClips = [];
  const svgTextClips = [];
  const labelOverlaps = [];
  const internalCodeLeaks = [];
  const smallFonts = [];
  const smallFonts720 = [];
  const lowThaiLineHeight = [];
  let minFontAll = 999;

  const bAnchors = {};
  const dAnchors = {};
  const bCheckSteps = ['B01', 'B04', 'B05', 'B06', 'B10', 'B12', 'B13', 'B15', 'B16', 'B17'];
  const dCheckSteps = ['D01', 'D03', 'D05', 'D06', 'D08', 'D09'];

  for (let i = 0; i < totalSlides; i++) {
    await page.evaluate(idx => { location.hash = '#' + (idx + 1); }, i);
    await page.waitForTimeout(25);

    const shotName = `s${String(i + 1).padStart(3, '0')}.png`;
    await page.screenshot({ path: path.join(SHOTS_DIR, shotName) });

    const metrics = await page.evaluate(() => {
      const s = document.querySelector('.slide.active');
      const id = s.dataset.id;
      const visibleText = s.innerText || '';
      const imgs = [...s.querySelectorAll('img')].map(im => ({
        asset: im.getAttribute('data-asset') || '',
        complete: im.complete,
        nw: im.naturalWidth,
        nh: im.naturalHeight,
      }));

      const h2 = s.querySelector('.hd h2');
      let h2Info = null;
      if (h2) {
        h2Info = { text: h2.textContent.trim(), sh: h2.scrollHeight, ch: h2.clientHeight, sw: h2.scrollWidth, cw: h2.clientWidth };
      }

      const capBox = s.querySelector('.caption-box');
      const cap = s.querySelector('.caption');
      let capInfo = null;
      if (capBox && cap) {
        capInfo = { text: cap.textContent.trim().slice(0, 80), capH: Math.ceil(cap.getBoundingClientRect().height), boxH: capBox.clientHeight };
      }

      const hClips = [];
      for (const el of s.querySelectorAll('.rp-msg, .pc-msg, .rp-sub, .cmd-text, .hd h2')) {
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) {
          hClips.push({ cls: el.className || el.tagName, text: el.textContent.trim().slice(0, 60), sh: el.scrollHeight, ch: el.clientHeight, sw: el.scrollWidth, cw: el.clientWidth });
        }
      }

      // Check .mini-term / .mt-body / .mt-out / .b-diff-box clipping
      const mtClips = [];
      for (const term of s.querySelectorAll('.mini-term, .b-diff-box')) {
        const tr = term.getBoundingClientRect();
        if (tr.width === 0 || tr.height === 0) continue;
        if (term.scrollHeight > term.clientHeight + 2 || term.scrollWidth > term.clientWidth + 2) {
          mtClips.push({ cls: term.className, text: term.innerText.trim().slice(0, 60), sh: term.scrollHeight, ch: term.clientHeight, sw: term.scrollWidth, cw: term.clientWidth });
        }
        for (const out of term.querySelectorAll('.mt-out, .mt-cmd, .bd-del, .bd-add, .bd-meta')) {
          const r = out.getBoundingClientRect();
          if (r.width === 0 || r.height === 0) continue;
          if (out.scrollWidth > out.clientWidth + 2 || r.right > tr.right + 1 || r.bottom > tr.bottom + 1) {
            mtClips.push({ cls: out.className, text: out.textContent.trim().slice(0, 65), sw: out.scrollWidth, cw: out.clientWidth, overflowR: +(r.right - tr.right).toFixed(1), overflowB: +(r.bottom - tr.bottom).toFixed(1) });
          }
        }
      }

      // Check SVG <text> clipping against parent <svg>
      const svgClips = [];
      for (const svg of s.querySelectorAll('svg')) {
        const sr = svg.getBoundingClientRect();
        if (sr.width === 0 || sr.height === 0) continue;
        for (const t of svg.querySelectorAll('text')) {
          if (!t.textContent || !t.textContent.trim()) continue;
          const tr = t.getBoundingClientRect();
          if (tr.width === 0 || tr.height === 0) continue;
          if (tr.left < sr.left - 1 || tr.right > sr.right + 1 || tr.top < sr.top - 1 || tr.bottom > sr.bottom + 1) {
            svgClips.push({
              text: t.textContent.trim().slice(0, 50),
              overflowL: +(sr.left - tr.left).toFixed(1),
              overflowR: +(tr.right - sr.right).toFixed(1),
              overflowT: +(sr.top - tr.top).toFixed(1),
              overflowB: +(tr.bottom - sr.bottom).toFixed(1),
            });
          }
        }
      }

      // Check Scene D bookmark / flag / pill overlaps
      const overlaps = [];
      const st = s.querySelector('.scene-stage');
      const scene = st ? st.dataset.scene : '';
      const step = st ? st.dataset.step : '';
      if (scene === 'D') {
        const bmSp = s.querySelector('[data-anchor="d-bookmark"]');
        const bmInfo = s.querySelector('[data-anchor="d-bookmark-info"]');
        if (bmSp && bmInfo) {
          const r1 = bmSp.getBoundingClientRect();
          for (const child of bmInfo.querySelectorAll('.bm-badge, .bm-note')) {
            const r2 = child.getBoundingClientRect();
            const oX = Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left);
            const oY = Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top);
            if (oX > 0 && oY > 0) {
              overlaps.push({ pair: `d-bookmark vs ${child.className}`, overlapX: +oX.toFixed(1), overlapY: +oY.toFixed(1) });
            }
          }
        }
        const flBadge = s.querySelector('[data-anchor="d-flag-badge"]');
        if (flBadge) {
          const r1 = flBadge.getBoundingClientRect();
          for (const rectEl of s.querySelectorAll('svg rect')) {
            const r2 = rectEl.getBoundingClientRect();
            if (r2.width < 20 || r2.height < 10) continue;
            const oX = Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left);
            const oY = Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top);
            if (oX > 1 && oY > 1) {
              overlaps.push({ pair: 'd-flag-badge vs svg-pill', overlapX: +oX.toFixed(1), overlapY: +oY.toFixed(1) });
            }
          }
        }
        const dTerm = s.querySelector('[data-anchor="d-term"]');
        if (dTerm) {
          const rt = dTerm.getBoundingClientRect();
          for (const sel of ['[data-anchor="d-bookmark"]', '[data-anchor="d-bookmark-info"] .bm-badge', '[data-anchor="d-bookmark-info"] .bm-note']) {
            const el = s.querySelector(sel);
            if (!el) continue;
            const r2 = el.getBoundingClientRect();
            const oX = Math.min(rt.right, r2.right) - Math.max(rt.left, r2.left);
            const oY = Math.min(rt.bottom, r2.bottom) - Math.max(rt.top, r2.top);
            if (oX > 1 && oY > 1) {
              overlaps.push({ pair: `d-term vs ${sel}`, overlapX: +oX.toFixed(1), overlapY: +oY.toFixed(1) });
            }
          }
        }
      }
      if (scene === 'B') {
        const diffBox = s.querySelector('.b-diff-box');
        if (diffBox) {
          const rb = diffBox.getBoundingClientRect();
          for (const fi of s.querySelectorAll('.wd-file, .st-file, .tray-note')) {
            if (getComputedStyle(fi).visibility === 'hidden') continue;
            const r2 = fi.getBoundingClientRect();
            const oX = Math.min(rb.right, r2.right) - Math.max(rb.left, r2.left);
            const oY = Math.min(rb.bottom, r2.bottom) - Math.max(rb.top, r2.top);
            if (oX > 1 && oY > 1) {
              overlaps.push({ pair: `b-diff-box vs ${fi.className}`, overlapX: +oX.toFixed(1), overlapY: +oY.toFixed(1) });
            }
          }
        }
      }

      // MUST 6: Check rendered font size after scaling (>= 20px at 1600x900 => >= 16px at 1280x720) for EVERY visible text & SVG <text>!
      let minAll = 999;
      const smalls = [];
      const small720 = [];
      const lowLh = [];
      const thaiPillSel = '.rp-sub, .rp-msg, .pc-msg, .machine-pill, .meta-pill, .reminder-pill, .tray-note, .bm-note, .edge-badge, .edge-sub, .frame-pill, .demo-pill, .lab-link-pill, .dark-ai-pill';

      const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
      let node;
      const seenEl = new Set();
      while ((node = walker.nextNode())) {
        if (!node.nodeValue || !node.nodeValue.trim()) continue;
        const el = node.parentElement;
        if (!el || seenEl.has(el)) continue;
        seenEl.add(el);
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
        const rect = el.getBoundingClientRect();
        if (rect.width === 0 || rect.height === 0) continue;
        const fs = parseFloat(cs.fontSize);
        if (fs < minAll) minAll = fs;
        if (fs < 19.9) {
          smalls.push({ fs: +fs.toFixed(1), fs720: +(fs * 0.8).toFixed(1), cls: (typeof el.className === 'string' ? el.className : '') || el.tagName, txt: node.nodeValue.trim().slice(0, 35) });
        }
        if (fs * 0.8 < 15.9) {
          small720.push({ fs: +fs.toFixed(1), fs720: +(fs * 0.8).toFixed(1), cls: (typeof el.className === 'string' ? el.className : '') || el.tagName, txt: node.nodeValue.trim().slice(0, 35) });
        }
      }
      for (const el of s.querySelectorAll(thaiPillSel)) {
        if (!/[\u0E00-\u0E7F]/.test(el.textContent || '')) continue;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        const fs = parseFloat(cs.fontSize);
        const lh = parseFloat(cs.lineHeight);
        if (!Number.isNaN(lh) && fs > 0 && lh / fs < 1.58) {
          lowLh.push({ ratio: +(lh / fs).toFixed(2), fs: +fs.toFixed(1), lh: +lh.toFixed(1), cls: el.className, txt: el.textContent.trim().slice(0, 35) });
        }
      }

      const anchors = {};
      if (scene === 'B' || scene === 'D') {
        for (const a of s.querySelectorAll('[data-anchor]')) {
          const r = a.getBoundingClientRect();
          anchors[a.dataset.anchor] = { x: +r.x.toFixed(2), y: +r.y.toFixed(2), w: +r.width.toFixed(2), h: +r.height.toFixed(2) };
        }
      }

      return { id, visibleText, imgs, h2Info, capInfo, hClips, mtClips, svgClips, overlaps, minAll, smalls, small720, lowLh, scene, step, anchors };
    });

    const leaks = [...new Set(metrics.visibleText.match(FORBIDDEN_RE) || [])];
    if (leaks.length) internalCodeLeaks.push({ where: `slide ${i + 1} (${metrics.id})`, leaks });

    for (const im of metrics.imgs) {
      if (!im.complete || im.nw <= 0) brokenImgs.push({ slide: i + 1, id: metrics.id, ...im });
    }
    if (metrics.h2Info && (metrics.h2Info.sh > metrics.h2Info.ch + 1 || metrics.h2Info.sw > metrics.h2Info.cw + 1)) {
      titleClips.push({ slide: i + 1, id: metrics.id, ...metrics.h2Info });
    }
    if (metrics.capInfo && metrics.capInfo.capH > metrics.capInfo.boxH + 2) {
      captionOverflows.push({ slide: i + 1, id: metrics.id, ...metrics.capInfo });
    }
    for (const c of metrics.hClips) hiddenClips.push({ slide: i + 1, id: metrics.id, ...c });
    for (const m of metrics.mtClips) mtOutClips.push({ slide: i + 1, id: metrics.id, ...m });
    for (const sv of metrics.svgClips) svgTextClips.push({ slide: i + 1, id: metrics.id, ...sv });
    for (const ov of metrics.overlaps) labelOverlaps.push({ slide: i + 1, id: metrics.id, ...ov });
    for (const sm of metrics.smalls) smallFonts.push({ slide: i + 1, id: metrics.id, ...sm });
    for (const ss of metrics.small720) smallFonts720.push({ slide: i + 1, id: metrics.id, ...ss });
    for (const lh of metrics.lowLh) lowThaiLineHeight.push({ slide: i + 1, id: metrics.id, ...lh });

    if (metrics.minAll < minFontAll) minFontAll = metrics.minAll;

    if (metrics.scene === 'B' && bCheckSteps.includes(metrics.step)) bAnchors[metrics.step] = metrics.anchors;
    if (metrics.scene === 'D' && dCheckSteps.includes(metrics.step)) dAnchors[metrics.step] = metrics.anchors;
  }

  // Coordinate stability (including Scene B existing commit edges across B10 -> B12 -> B13 -> B15 -> B16 -> B17!)
  function maxAnchorDelta(map, keys, commonList) {
    let maxD = 0;
    for (const a of commonList) {
      let ref = null;
      for (const k of keys) {
        const cur = map[k];
        if (!cur || !cur[a]) continue;
        if (!ref) { ref = cur[a]; continue; }
        const dx = Math.abs(ref.x - cur[a].x);
        const dy = Math.abs(ref.y - cur[a].y);
        if (dx > maxD) maxD = dx;
        if (dy > maxD) maxD = dy;
      }
    }
    return +maxD.toFixed(2);
  }

  const bMaxDelta = maxAnchorDelta(bAnchors, bCheckSteps, [
    'zone-wd', 'zone-stage', 'zone-local', 'zone-rem',
    'sp-laptop', 'sp-tray', 'sp-camera', 'sp-album', 'sp-vault',
    'wd-icon-README.md', 'st-icon-README.md', 'tray-note', 'stage-meta', 'cmd-bar',
    'local-edge-c1', 'local-edge-c2', 'local-edge-c3', 'local-edge-c4',
  ]);
  const dMaxDelta = maxAnchorDelta(dAnchors, dCheckSteps, [
    'd-rem-wash', 'd-loc-wash', 'd-vault', 'd-machine-sp',
    'rem-c1', 'rem-c2', 'loc-c1', 'loc-c2', 'd-term', 'stage-meta',
  ]);

  // Interactive QA
  if (await page.locator('[data-id="Ivcs"] .shell-window, #shellToggle').count()) {
    throw new Error('The Git history slide must not include the Terminal demo');
  }
  for (const [plan, demo, expected] of [
    ['GsshPlan', 'Gpath', 'ssh root@localhost -p 2222|cd /workspace|pwd|git --version'],
    ['GlabPlan', 'Gversion', 'pwd|git --version'],
  ]) {
    const summary = page.locator('[data-id="' + plan + '"]');
    if (await summary.locator('.net-controls').count() || !(await summary.textContent()).includes('git --version')) {
      throw new Error('Expected static summary in ' + plan);
    }
    const commands = await page.locator('[data-id="' + demo + '"] .shell-screen .typing').allTextContents();
    if (commands.join('|') !== expected) throw new Error('Unexpected Terminal sequence in ' + demo);
  }
  const author = page.locator('[data-id="Gname"]');
  const copyCommands = await author.locator('.setup-code .copy-btn').evaluateAll(nodes=>nodes.map(n=>n.dataset.copy));
  if (await author.locator('.git-settings section').count() !== 2 ||
      copyCommands.join('|') !== 'git config --global user.name "Somchai Student"|git config --global user.email "student@example.com"|git config --global init.defaultBranch main') {
    throw new Error('Expected two sections and three copyable setup commands');
  }
  await gotoSelector('[data-id="S84"]');
  const exercise = page.locator('[data-id="S84"]');
  await exercise.locator('[data-net="practice"]').click();
  for (const cmd of [
    'git var GIT_DEFAULT_BRANCH',
    'git config --global init.defaultBranch main',
    'git var GIT_DEFAULT_BRANCH',
    'git config --global user.name "Somchai Student"',
    'git config --global user.email "student@example.com"',
    'git config --global --get user.name',
    'git config --global --get user.email'
  ]) {
    const input = exercise.locator('input');
    await input.fill(cmd);
    await input.press('Enter');
  }
  await exercise.locator('.answered .reply').last().waitFor({state:'visible'});
  await gotoSelector('[data-id="Gmain"]');
  const branch = page.locator('[data-id="Gmain"]');
  await branch.locator('[data-net="practice"]').click();
  for (const cmd of ["ssh root@localhost -p 2222","cd /workspace","pwd","git --version","cd git-practice","git branch","git log --oneline"]) {
    const input = branch.locator('input');
    await input.fill(cmd);
    await input.press('Enter');
  }
  await branch.locator('.answered .reply').last().waitFor({state:'visible'});
  if (!(await branch.locator('.answered').innerText()).includes('* main')) throw new Error('Missing branch output');
  for (const [id,expected] of [
    ['Goffline','git init'], ['GfileStatus','Untracked files'], ['GlocalBranches','git branch --show-current'],
    ['TrackSelect','git add train.py'], ['TrackFirst','282e99b'], ['TrackAll','git add .'],
    ['TrackSecond','278ecc0'], ['TrackNodes','d57811c'], ['TrackLog','git log --oneline'],
    ['LocalInit','No commits yet'], ['LocalCompare','On branch master'],
  ]) {
    const text=await page.locator('[data-id="' + id + '"]').textContent();
    if (!text.includes(expected)) throw new Error('Offline lesson: '+id);
  }
  if (await page.locator('[data-id="LocalInit"] + [data-id="TrackStart"]').count() !== 1) {
    throw new Error('Expected the local Git sequence after setup');
  }
  // Both HUD arrows must advance the chat before crossing the slide boundary.
  await gotoSelector('#fileSwap');
  if (await page.locator('.slide.active .dev-frame[data-index-case="1"]').isVisible()) {
    await page.locator('#fileSwap').click();
  }
  for (const [button, expected] of [
    ['bn', 'Iproblems'], ['bn', 'Icases'], ['bp', 'Iproblems'], ['bp', 'Iproblems'], ['bp', 'S01'],
  ]) {
    await page.locator('#' + button).click();
    const actual = await page.locator('.slide.active').getAttribute('data-id');
    if (actual !== expected) throw new Error('HUD ' + button + ' expected ' + expected + ', got ' + actual);
  }
  await gotoSelector('.slide[data-id="S33"] .stage-wrap');
  await page.waitForTimeout(40);
  await page.keyboard.press('ArrowRight');
  await page.waitForTimeout(30);
  const afterArrow = await page.evaluate(() => document.querySelector('.slide.active').dataset.id);

  // Overview (O) + check visible Overview text for internal codes, &lt;url&gt;, and >= 20px font!
  await page.keyboard.press('o');
  await page.waitForTimeout(30);
  const ovInfo = await page.evaluate(() => {
    const ov = document.getElementById('ov');
    const ovSmall = [];
    for (const el of ov.querySelectorAll('h4, .th')) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      if (fs < 19.9) ovSmall.push({ tag: el.tagName, cls: el.className, fs: +fs.toFixed(1) });
    }
    const hudSmall = [];
    for (const el of document.querySelectorAll('#hud button, #count, #lb-hint')) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      if (fs < 15.9) hudSmall.push({ id: el.id || el.tagName, fs: +fs.toFixed(1) });
    }
    return {
      opened: document.body.classList.contains('ov'),
      text: ov.innerText || '',
      hasEscapedUrl: (ov.innerText || '').includes('&lt;url&gt;'),
      ovSmall,
      hudSmall,
    };
  });
  const ovLeaks = [...new Set(ovInfo.text.match(FORBIDDEN_RE) || [])];
  if (ovLeaks.length) internalCodeLeaks.push({ where: 'Overview (O)', leaks: ovLeaks });
  if (ovInfo.hasEscapedUrl) internalCodeLeaks.push({ where: 'Overview (O)', leaks: ['&lt;url&gt;'] });
  await page.keyboard.press('Escape');
  await page.waitForTimeout(30);
  const ovClosed = await page.evaluate(() => !document.body.classList.contains('ov'));

  // Full-stage Lightbox on B.05 (S33)
  await gotoSelector('.slide[data-id="S33"] .stage-wrap');
  await page.waitForTimeout(40);
  await page.locator('.slide.active .stage-wrap').click();
  await page.waitForTimeout(40);
  const lbCheck = await page.evaluate(() => {
    const on = document.getElementById('lb').classList.contains('on');
    const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
    const dups = ids.filter((v, idx) => ids.indexOf(v) !== idx);
    return { on, dups };
  });
  await page.keyboard.press('Escape');
  await page.waitForTimeout(30);

  // Helper to jump to slide containing selector
  async function gotoSelector(sel) {
    const idx = await page.evaluate(s => {
      const el = document.querySelector(s);
      if (!el) return -1;
      const slide = el.closest('.slide');
      return slide ? Number(slide.dataset.index) : -1;
    }, sel);
    if (idx < 0) throw new Error(`Slide selector not found: ${sel}`);
    await page.evaluate(i => { location.hash = '#' + (i + 1); }, idx);
    await page.waitForTimeout(40);
    return idx + 1;
  }

  // Single-pane Lightbox on first .media-split slide (LAB 1 ก)
  await gotoSelector('.media-split .media-pane');
  await page.locator('.slide.active .media-pane').first().click();
  await page.waitForTimeout(40);
  const singleLbOk = await page.evaluate(() => (
    document.getElementById('lb').classList.contains('on') &&
    !!document.querySelector('#lb-inner .lb-single-pane')
  ));
  await page.keyboard.press('Escape');
  await page.waitForTimeout(30);

  // Copy button fallback test on S33
  await gotoSelector('.slide[data-id="S33"] .stage-wrap');
  await page.waitForTimeout(30);
  const copyFallback = await page.evaluate(() => {
    const origExec = document.execCommand;
    const origDesc = Object.getOwnPropertyDescriptor(Navigator.prototype, 'clipboard');
    Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true });
    document.execCommand = () => false;
    const btn = document.querySelector('.slide.active .copy-btn');
    btn.click();
    const selText = window.getSelection ? window.getSelection().toString() : '';
    const res = {
      text: btn.textContent,
      hasFail: btn.classList.contains('fail'),
      hasDone: btn.classList.contains('done'),
      selectedMatchesCmd: selText === (btn.dataset.copy || ''),
    };
    document.execCommand = origExec;
    if (origDesc) Object.defineProperty(Navigator.prototype, 'clipboard', origDesc);
    return res;
  });

  // w_run test: click 8 times per mode (MUST 13) + check no internal code leaks + no SVG clips
  await gotoSelector('#w-run');
  for (let k = 0; k < 8; k++) {
    await page.evaluate(() => document.querySelector('#w-run [data-a="run"]').click());
  }
  const dotsAfterFree8 = await page.locator('#w-run .pts circle').count();
  await page.locator('#w-run [data-a="seed"]').click();
  for (let k = 0; k < 8; k++) {
    await page.evaluate(() => document.querySelector('#w-run [data-a="run"]').click());
  }
  const wRunInfo = await page.evaluate(() => {
    const root = document.getElementById('w-run');
    const txt = root.innerText + ' ' + [...root.querySelectorAll('svg text')].map(t => t.textContent).join(' ');
    const dots = [...root.querySelectorAll('.pts circle')].map(c => ({ cx: +c.getAttribute('cx'), cy: +c.getAttribute('cy') }));
    let overlapDots = 0;
    for (let a = 0; a < dots.length; a++) {
      for (let b = a + 1; b < dots.length; b++) {
        if (Math.abs(dots[a].cy - dots[b].cy) < 24) overlapDots++;
      }
    }
    return {
      totalDots: dots.length,
      overlapDots,
      hasAllVals: txt.includes('0.890') && txt.includes('0.885') && txt.includes('0.880'),
      txt,
    };
  });
  const wRunLeaks = [...new Set(wRunInfo.txt.match(FORBIDDEN_RE) || [])];
  if (wRunLeaks.length) internalCodeLeaks.push({ where: 'w_run interactive', leaks: wRunLeaks });
  const wRunOk = dotsAfterFree8 === 2 && wRunInfo.totalDots === 4 && wRunInfo.overlapDots === 0 && wRunInfo.hasAllVals;

  // w_sort test: verify dynamic icon swaps across items
  await gotoSelector('#w-sort');
  const ic1 = await page.locator('#w-sort .sort-icon').getAttribute('class');
  await page.locator('#w-sort [data-choice="keep"]').click(); // train.py
  const ic2 = await page.locator('#w-sort .sort-icon').getAttribute('class'); // complaints.csv -> sp-file-csv
  const wSortCount = await page.locator('#w-sort .sort-bin.keep .sort-chip').count();
  const wSortIconChanged = ic1 !== ic2 && ic2.includes('sp-file-csv');

  // lab1-exp test (LAB 1 ง): verify click-to-reveal one set at a time
  await gotoSelector('#lab1-exp');
  const expInitRev = await page.locator('#lab1-exp .exp-card.revealed').count();
  await page.locator('#lab1-exp .exp-card').first().click();
  const expAfterOne = await page.locator('#lab1-exp .exp-card.revealed').count();
  await page.locator('#lab1-exp [data-a="toggle-all"]').click();
  const expAfterAll = await page.locator('#lab1-exp .exp-card.revealed').count();
  const lab1ExpOk = expInitRev === 0 && expAfterOne === 1 && expAfterAll === 4;

  // 1280x720 #hud collision check on ALL slides!
  const ctx720 = await browser.newContext({ viewport: { width: 1280, height: 720 }, offline: true });
  const page720 = await ctx720.newPage();
  await page720.goto(url, { waitUntil: 'load' });
  await page720.evaluate(async () => {
    await Promise.all([...document.fonts].map(f => f.load()));
    await document.fonts.ready;
  });

  const hudCollisions720 = [];
  for (let i = 0; i < totalSlides; i++) {
    await page720.evaluate(idx => { location.hash = '#' + (idx + 1); }, i);
    await page720.waitForTimeout(15);
    const col = await page720.evaluate(() => {
      const s = document.querySelector('.slide.active');
      const hud = document.getElementById('hud').getBoundingClientRect();
      const cap = s.querySelector('.caption');
      if (!cap) return null;
      const cr = cap.getBoundingClientRect();
      const oX = Math.min(cr.right, hud.right) - Math.max(cr.left, hud.left);
      const oY = Math.min(cr.bottom, hud.bottom) - Math.max(cr.top, hud.top);
      if (oX > 0 && oY > 0) {
        return { id: s.dataset.id, overlapX: +oX.toFixed(1), overlapY: +oY.toFixed(1), capRight: +cr.right.toFixed(1), hudLeft: +hud.left.toFixed(1) };
      }
      return null;
    });
    if (col) hudCollisions720.push({ slide: i + 1, ...col });
  }

  await browser.close();

  const deliverLinks = checkDeliverLinks(path.join(ROOT_DIR, 'deliver'));
  const htmlSize = fs.statSync(HTML_PATH).size;
  const report = {
    totalSlides,
    htmlSizeBytes: htmlSize,
    htmlSizeMB: +(htmlSize / (1024 * 1024)).toFixed(2),
    fontsLoaded,
    externalReqs,
    failedReqs,
    consoleErrors,
    pageErrors,
    brokenImgs,
    titleClips,
    captionOverflows,
    hiddenClips,
    mtOutClips,
    svgTextClips,
    labelOverlaps,
    hudCollisions720,
    internalCodeLeaks,
    minFont1600: +minFontAll.toFixed(1),
    minFont720: +(minFontAll * 0.8).toFixed(1),
    smallFontsCount: smallFonts.length,
    smallFontsSample: smallFonts.slice(0, 20),
    smallFonts720Count: smallFonts720.length,
    smallFonts720Sample: smallFonts720.slice(0, 20),
    lowThaiLineHeightCount: lowThaiLineHeight.length,
    lowThaiLineHeightSample: lowThaiLineHeight.slice(0, 15),
    ovSmallCount: ovInfo.ovSmall.length,
    hudSmallCount: ovInfo.hudSmall.length,
    ovHasEscapedUrl: ovInfo.hasEscapedUrl,
    bMaxDelta,
    dMaxDelta,
    interactive: {
      afterArrow,
      ovOpened: ovInfo.opened,
      ovClosed,
      lbOn: lbCheck.on,
      lbDupIds: lbCheck.dups,
      singleLbOk,
      copyFallback,
      wRunOk,
      dotsAfterFree8,
      wRunTotalDots: wRunInfo.totalDots,
      wSortCount,
      wSortIconChanged,
      lab1ExpOk,
    },
    deliverLinks,
  };

  fs.mkdirSync(path.dirname(REPORT_JSON), { recursive: true });
  fs.writeFileSync(REPORT_JSON, JSON.stringify(report, null, 2), 'utf8');

  const statusLine = (
    brokenImgs.length === 0 &&
    externalReqs.length === 0 &&
    failedReqs.length === 0 &&
    consoleErrors.length === 0 &&
    pageErrors.length === 0 &&
    titleClips.length === 0 &&
    captionOverflows.length === 0 &&
    hiddenClips.length === 0 &&
    mtOutClips.length === 0 &&
    svgTextClips.length === 0 &&
    labelOverlaps.length === 0 &&
    hudCollisions720.length === 0 &&
    internalCodeLeaks.length === 0 &&
    smallFonts.length === 0 &&
    smallFonts720.length === 0 &&
    lowThaiLineHeight.length === 0 &&
    ovInfo.ovSmall.length === 0 &&
    ovInfo.hudSmall.length === 0 &&
    !ovInfo.hasEscapedUrl &&
    bMaxDelta === 0 &&
    dMaxDelta === 0 &&
    wRunOk &&
    wSortIconChanged &&
    lab1ExpOk &&
    singleLbOk &&
    (!deliverLinks.checked || deliverLinks.missing.length === 0) &&
    htmlSize <= 25 * 1024 * 1024
  ) ? 'PASS' : 'NEEDS_FIX';

  const md = [
    `# Automated Verification Report (\`deliver/Week02_Git_Slides.html\`)`,
    ``,
    `**สรุปสถานะ:** \`${statusLine}\``,
    `**สภาพแวดล้อมทดสอบ:** Playwright Core + Chromium (\`offline: true\`, 1600×900 และ 1280×720)`,
    ``,
    `## 1. ผลตรวจอัตโนมัติรวมทั้งเด็ค`,
    ``,
    `| รายการตรวจ | ผลที่วัดได้ | เกณฑ์ | สถานะ |`,
    `|---|---|---|---|`,
    `| จำนวนหน้าทั้งหมด | **${totalSlides} หน้า** (\`s001.png\`–\`s${String(totalSlides).padStart(3,'0')}.png\`) | ครบทุกฉาก + SSH LAB | ${totalSlides >= 88 ? 'PASS' : 'FAIL'} |`,
    `| ขนาดไฟล์เดี่ยว HTML | **${report.htmlSizeMB} MB** (${htmlSize.toLocaleString()} bytes) | <= 25 MB | ${htmlSize <= 25*1024*1024 ? 'PASS' : 'FAIL'} |`,
    `| ฟอนต์ฝังออฟไลน์ | **${fontsLoaded} faces** | โหลดครบ ออฟไลน์ 100% | ${fontsLoaded >= 6 ? 'PASS' : 'FAIL'} |`,
    `| ภาพเสีย / Network / Console errors | **${brokenImgs.length}** / **${externalReqs.length + failedReqs.length}** / **${consoleErrors.length + pageErrors.length}** | 0 / 0 / 0 | ${brokenImgs.length === 0 && externalReqs.length === 0 && failedReqs.length === 0 && consoleErrors.length === 0 && pageErrors.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| หัวเรื่อง / คำบรรยาย / overflow:hidden ตัดข้อความ | **${titleClips.length}** / **${captionOverflows.length}** / **${hiddenClips.length}** | 0 / 0 / 0 | ${titleClips.length === 0 && captionOverflows.length === 0 && hiddenClips.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| กรอบ Terminal / \`.mt-out\` ตัดหรือล้น | **${mtOutClips.length}** จุด | 0 จุด | ${mtOutClips.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| ข้อความ SVG \`<text>\` ล้นขอบ | **${svgTextClips.length}** จุด | 0 จุด | ${svgTextClips.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| ธง / ที่คั่น / ป้ายทับกัน (ฉาก D) | **${labelOverlaps.length}** จุด | 0 จุด | ${labelOverlaps.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| คำบรรยายชน \`#hud\` ที่ 1280×720 | **${hudCollisions720.length}** หน้า | 0 หน้า | ${hudCollisions720.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| รหัสภายใน/คำสั่งนอกบัญชีหลุดขึ้นจอ | **${internalCodeLeaks.length}** จุด | 0 จุด | ${internalCodeLeaks.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| ขนาดตัวอักษรต่ำสุดทุกข้อความ (1600p / 720p) | **${report.minFont1600} px** / **${report.minFont720} px** (<20px@1600p: ${smallFonts.length}, O: ${ovInfo.ovSmall.length}, HUD<16: ${ovInfo.hudSmall.length}) | >= 20 px ที่ 1600×900 (>= 16 px ที่ 720p) | ${smallFonts.length === 0 && smallFonts720.length === 0 && ovInfo.ovSmall.length === 0 && ovInfo.hudSmall.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| ระยะบรรทัดป้ายไทย (\`line-height >= 1.6\`) | ต่ำกว่าเกณฑ์ **${lowThaiLineHeight.length}** จุด | 0 จุด | ${lowThaiLineHeight.length === 0 ? 'PASS' : 'FAIL'} |`,
    `| ความนิ่งพิกัดฉาก B (รวม commit เดิม) / ฉาก D | **${bMaxDelta} px** / **${dMaxDelta} px** | 0 px / 0 px | ${bMaxDelta === 0 && dMaxDelta === 0 ? 'PASS' : 'FAIL'} |`,
    `| ลิงก์และ anchor ใน \`deliver/\` | ${deliverLinks.checked ? `ตรวจ **${deliverLinks.total}** ลิงก์ · ขาด **${deliverLinks.missing.length}**` : 'ยังไม่สร้าง deliver/'} | 0 ลิงก์ขาด | ${!deliverLinks.checked ? 'PENDING' : (deliverLinks.missing.length === 0 ? 'PASS' : 'FAIL')} |`,
    ``,
    `## 2. การทดสอบโต้ตอบ`,
    ``,
    `- ลูกศรเปลี่ยนหน้า (S33 → ArrowRight): **${afterArrow}**`,
    `- สารบัญ (\`O\` / \`Esc\`): เปิด = **${ovInfo.opened}**, ปิด = **${ovClosed}**, รหัสภายในหลุด = **${ovLeaks.length}**, \`&lt;url&gt;\` = **${ovInfo.hasEscapedUrl}**`,
    `- Lightbox เต็มเวที B.05: เปิด = **${lbCheck.on}**, duplicate IDs = **${lbCheck.dups.length}** · Lightbox ภาพเดี่ยว S83: **${singleLbOk}**`,
    `- ปุ่มคัดลอกเมื่อจำลองล้มเหลว: ข้อความ = **"${copyFallback.text}"**, \`.fail\` = **${copyFallback.hasFail}**, \`.done\` = **${copyFallback.hasDone}**`,
    `- Widget \`w_run\` (กด 8 ครั้งต่อโหมด): หยุดที่ 2 จุด/โหมด (**${dotsAfterFree8} → ${wRunInfo.totalDots}** จุด), ซ้อนทับ = **${wRunInfo.overlapDots}** → **${wRunOk ? 'PASS' : 'FAIL'}**`,
    `- Widget \`w_sort\`: จัดหมวดสำเร็จ (**${wSortCount}**), สลับไอคอนตามชนิด = **${wSortIconChanged}**`,
    `- Widget \`lab1-exp\` (LAB 1 ง): เริ่มซ่อน 0 → คลิกเปิดทีละชุด 1 → เปิดทั้งหมด 4 → **${lab1ExpOk ? 'PASS' : 'FAIL'}**`,
    ``,
  ];

  const details = [];
  if (brokenImgs.length) details.push(`- **Broken images:** \`${JSON.stringify(brokenImgs)}\``);
  if (titleClips.length) details.push(`- **Title clips (${titleClips.length}):** \`${JSON.stringify(titleClips)}\``);
  if (captionOverflows.length) details.push(`- **Caption overflows (${captionOverflows.length}):** \`${JSON.stringify(captionOverflows)}\``);
  if (hiddenClips.length) details.push(`- **Hidden overflow clips (${hiddenClips.length}):** \`${JSON.stringify(hiddenClips.slice(0, 15))}\``);
  if (mtOutClips.length) details.push(`- **Terminal/.mt-out clips (${mtOutClips.length}):** \`${JSON.stringify(mtOutClips.slice(0, 15))}\``);
  if (svgTextClips.length) details.push(`- **SVG text clips (${svgTextClips.length}):** \`${JSON.stringify(svgTextClips.slice(0, 15))}\``);
  if (labelOverlaps.length) details.push(`- **Flag/Bookmark overlaps (${labelOverlaps.length}):** \`${JSON.stringify(labelOverlaps)}\``);
  if (hudCollisions720.length) details.push(`- **HUD 720p collisions (${hudCollisions720.length}):** \`${JSON.stringify(hudCollisions720)}\``);
  if (internalCodeLeaks.length) details.push(`- **Internal code leaks (${internalCodeLeaks.length}):** \`${JSON.stringify(internalCodeLeaks)}\``);
  if (smallFonts.length) details.push(`- **Small fonts <20px@1600p (${smallFonts.length}):** \`${JSON.stringify(smallFonts.slice(0, 20))}\``);
  if (lowThaiLineHeight.length) details.push(`- **Low Thai line-height <1.6 (${lowThaiLineHeight.length}):** \`${JSON.stringify(lowThaiLineHeight.slice(0, 15))}\``);
  if (deliverLinks.missing.length) details.push(`- **Missing deliver links (${deliverLinks.missing.length}):** \`${JSON.stringify(deliverLinks.missing)}\``);
  if (details.length) {
    md.push(`## 3. รายละเอียดจุดที่พบ`, ...details, ``);
  }

  fs.writeFileSync(REPORT_MD, md.join('\n') + '\n', 'utf8');
  console.log(JSON.stringify({
    statusLine, totalSlides, htmlSizeMB: report.htmlSizeMB,
    minFont1600: report.minFont1600, minFont720: report.minFont720,
    brokenImgs: brokenImgs.length, titleClips: titleClips.length, captionOverflows: captionOverflows.length,
    hiddenClips: hiddenClips.length, mtOutClips: mtOutClips.length, svgTextClips: svgTextClips.length,
    labelOverlaps: labelOverlaps.length, hudCollisions720: hudCollisions720.length,
    internalCodeLeaks: internalCodeLeaks.length, smallFonts: smallFonts.length,
    smallFonts720: smallFonts720.length, lowThaiLineHeight: lowThaiLineHeight.length,
    ovSmall: ovInfo.ovSmall.length, hudSmall: ovInfo.hudSmall.length, ovHasEscapedUrl: ovInfo.hasEscapedUrl,
    bMaxDelta, dMaxDelta,
    interactive: report.interactive, deliverLinks,
  }, null, 2));
})();
