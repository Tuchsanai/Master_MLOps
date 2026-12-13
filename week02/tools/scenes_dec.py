"""ฉากชุดหลัง: ฉาก D (9 เฟรม), ฉาก E (9 เฟรมรวมสูตรเต็มจอ), ฉาก C (9 เฟรมสาธิตแยก), w_sort, จุดตรวจ LAB และสรุปตอบพี่เลี้ยง"""
from assets_loader import esc
from scenes_fb import render_stage_badges, curved_arrow


# ==================================================================
# 1. Scene D — 9 Frames (D01..D09) · Fixed anchors, clean terminals, zero overlaps
# ==================================================================
def build_scene_d_stage(step):
    assert step in ("D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08", "D09")
    cx = [268, 512, 756, 1000, 1244]
    is_peer = step in ("D06", "D07", "D08", "D09")

    # 3 pointers: (local main, local origin/main, remote main)
    shas = ["0a2f7fc", "c71c7b3", "da3d5ae", "ef030d6", "35cc479"]
    tags = ["C1", "C2", "C3", "C4", "C5"]

    # Pure command + real verbatim canonical stdout ONLY (MUST 3: no fabricated git status, full commit messages, exact whitespace!)
    cfg = {
        # L261-263 (student right after push 1; untracked note kept OUTSIDE terminal!)
        "D01": (
            1, 1, 1, "both", "ป้ายทั้งสามเริ่มตรงกันที่ C2 (ยังเหลือ untracked 3 ไฟล์)", "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git log --oneline</div>'
            '<div class="mt-out">c71c7b3 (HEAD -&gt; main, origin/main, origin/HEAD) Add training script with fixed random_state\n0a2f7fc Initial commit</div>',
        ),
        # L345-347 (exact verbatim git status lines)
        "D02": (
            2, 1, 1, "ahead1", "commit ไม่เลื่อนที่คั่น", "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git status</div>'
            '<div class="mt-out">On branch main\nYour branch is <span class="mt-hl">ahead of \'origin/main\' by 1 commit.</span></div>',
        ),
        # L439-441 (exact verbatim git commit C4; ahead 2 shown outside in badge)
        "D03": (
            3, 1, 1, "ahead2", "commit ไม่เลื่อนที่คั่น (ahead 2)", "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git log --oneline</div>'
            '<div class="mt-out"><span class="mt-hl">ef030d6</span> (HEAD -&gt; main) Experiment: train without days_late\nda3d5ae Ignore data and model files, track result\nc71c7b3 (origin/main, origin/HEAD) Add training script with fixed random_state</div>',
        ),
        # L477-479 (exact verbatim git commit C5; ahead 3 shown outside in badge)
        "D04": (
            4, 1, 1, "ahead3", "commit ไม่เลื่อนที่คั่น (ahead 3)", "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git commit -m \'Put days_late back: accuracy returns to 0.880\'</div>'
            '<div class="mt-out">[main <span class="mt-hl">35cc479</span>] Put days_late back: accuracy returns to 0.880\n 2 files changed, 2 insertions(+), 2 deletions(-)</div>',
        ),
        # L517-519, L523 (exact verbatim git push + top line of git log --oneline)
        "D05": (
            4, 4, 4, "pushed", "ตรงกันที่ C5 หลัง push", "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git push</div>'
            '<div class="mt-out">   c71c7b3..35cc479  main -&gt; main</div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git log --oneline</div>'
            '<div class="mt-out"><span class="mt-ok">35cc479</span> (HEAD -&gt; main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880</div>',
        ),
        # L570 (guess prompt placed OUTSIDE terminal box — MUST 3!)
        "D06": (
            1, 1, 4, "peer0", "เครื่องเพื่อนยังจำว่าปลายทางอยู่ C2", "รอเฉลยหน้าถัดไป",
            '<div class="mt-cmd"><span class="mt-p">$</span> git status</div>'
            '<div class="mt-out"> </div>',
        ),
        # L570-572 & L287 (full commit message, zero truncation, exact verbatim lines — MUST 3!)
        "D07": (
            1, 1, 4, "peer1", "origin/main=c71c7b3 · ปลายทาง=35cc479", "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git status</div>'
            '<div class="mt-out"><span class="mt-hl">Your branch is up to date with \'origin/main\'.</span></div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git log --oneline</div>'
            '<div class="mt-out">c71c7b3 (HEAD -&gt; main, origin/main, origin/HEAD) Add training script with fixed random_state</div>',
        ),
        # L591-596 (exact 7 spaces between 'main' and '->' per L593 — MUST 3!)
        "D08": (
            1, 4, 4, "fetched", "หลัง fetch เลื่อนไป C5 · โฟลเดอร์ยัง 3 ไฟล์", "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git fetch</div>'
            '<div class="mt-out">   c71c7b3..35cc479  main       -&gt; origin/main</div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git status</div>'
            '<div class="mt-out">Your branch is <span class="mt-hl">behind \'origin/main\' by 3 commits</span>, and can be fast-forwarded.</div>',
        ),
        # L622-624 (pure git pull stdout, Thai note outside terminal)
        "D09": (
            4, 4, 4, "pulled", "Fast-forward ตามมา C5 (+2 ไฟล์)", "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git pull</div>'
            '<div class="mt-out">Updating c71c7b3..35cc479\n<span class="mt-ok">Fast-forward</span></div>',
        ),
    }
    flag_idx, bm_idx, rem_idx, mode, bm_note_txt, term_ref, term_body_html = cfg[step]

    tri = [
        ("main ในเครื่อง", shas[flag_idx], tags[flag_idx], "tp-main"),
        ("origin/main", shas[bm_idx], tags[bm_idx], "tp-origin"),
        ("main ปลายทาง", shas[rem_idx], tags[rem_idx], "tp-remote"),
    ]

    # Remote nodes
    rem_nodes = []
    for i in range(5):
        if i <= rem_idx:
            kind = "pushed" if (step == "D05" and i >= 2) else "present"
            rem_nodes.append((tags[i], shas[i], kind, i == rem_idx))
        else:
            if (not is_peer) and i <= flag_idx:
                rem_nodes.append((tags[i], "", "unpushed", False))
            else:
                rem_nodes.append((tags[i], "", "blank", False))

    # Local nodes (D06 & D07: C3-C5 HIDDEN on teammate rail before fetch!)
    loc_meta = [
        ("C1", "0a2f7fc", "Initial commit", "README.md", "", ""),
        ("C2", "c71c7b3", "fixed random_state", "3 ไฟล์ · พื้นฐาน", "", ""),
        ("C3", "da3d5ae", "เพิ่ม .gitignore + ผล", "", "0.880", "m-good"),
        ("C4", "ef030d6", "ตัด days_late", "", "0.858", "m-drop"),
        ("C5", "35cc479", "คืน days_late", "", "0.880", "m-good"),
    ]
    loc_max = max(flag_idx, bm_idx)
    loc_nodes = []
    for i in range(5):
        tag, sha, msg, sub, metric, mcls = loc_meta[i]
        if i > loc_max:
            loc_nodes.append((tag, "", "", "", "blank", "", ""))
        else:
            if i == flag_idx and flag_idx == bm_idx and step in ("D05", "D09"):
                st = "synced"
            elif i == flag_idx:
                st = "active"
            elif i == bm_idx and bm_idx != flag_idx:
                st = "pinned"
            elif (not is_peer) and i > bm_idx and i < flag_idx:
                st = "ahead"
            elif is_peer and i > flag_idx:
                st = "behind"
            else:
                st = "done"
            loc_nodes.append((tag, sha, msg, sub, st, metric, mcls))

    # Render Remote nodes (top=82, h=48 — tightened vertically for clean breathing room above d-term)
    rem_html = []
    for i, (tag, sha, kind, is_head) in enumerate(rem_nodes):
        w = 192
        x = cx[i] - w // 2
        if kind in ("present", "pushed"):
            head_cls = " rem-head" if is_head else (" rem-pushed" if kind == "pushed" else "")
            ptr = '<span class="ptr ptr-remote rem-ptr-top" data-anchor="d-rem-ptr">main ปลายทาง</span>' if is_head else ""
            rem_html.append(
                f'<div class="rem-node{head_cls}" data-anchor="rem-{tag.lower()}" style="left:{x}px;top:82px;width:{w}px;height:48px">'
                f'  {ptr}<span class="rn-tag">{tag}</span><span class="rn-sha">{sha}</span>'
                f'</div>'
            )
        elif kind == "unpushed":
            rem_html.append(
                f'<div class="rem-node rem-unpushed" data-anchor="rem-{tag.lower()}" style="left:{x}px;top:82px;width:{w}px;height:48px">'
                f'  <span class="rn-empty-lbl">{tag} · ยังไม่ push</span>'
                f'</div>'
            )
        else:
            rem_html.append(
                f'<div class="rem-node rem-blank" data-anchor="rem-{tag.lower()}" style="left:{x}px;top:82px;width:{w}px;height:48px">'
                f'  <span class="rn-blank-lbl">{tag}</span>'
                f'</div>'
            )

    # Render Local commit photos (top=216, h=134 -> ends at 350px, fits 20px Thai line-height 1.65 cleanly!)
    loc_html = []
    for i, (tag, sha, msg, sub, st, metric, mcls) in enumerate(loc_nodes):
        w = 214
        x = cx[i] - w // 2
        if st == "blank":
            blank_txt = f"{tag} · ยังไม่ fetch" if (step in ("D06", "D07") and i >= 2) else tag
            loc_html.append(
                f'<div class="rail-photo rail-blank" data-anchor="loc-{tag.lower()}" style="left:{x}px;top:216px;width:{w}px;height:134px">'
                f'  <span class="rp-blank-lbl">{esc(blank_txt)}</span>'
                f'</div>'
            )
        else:
            foot_html = (
                f'<div class="rp-score {mcls}">acc = <b>{esc(metric)}</b></div>'
                if metric
                else f'<div class="rp-sub">{esc(sub)}</div>'
            )
            loc_html.append(
                f'<div class="rail-photo rp-{st}" data-anchor="loc-{tag.lower()}" style="left:{x}px;top:216px;width:{w}px;height:134px">'
                f'  <div class="rp-top"><span class="pc-tag">{tag}</span><span class="pc-sha">{sha}</span></div>'
                f'  <div class="rp-msg">{esc(msg)}</div>'
                f'  {foot_html}'
                f'</div>'
            )

    # SVG rails & motion indicators
    rem_lines = []
    for i in range(rem_idx):
        rem_lines.append(f'<line x1="{cx[i]+96}" y1="106" x2="{cx[i+1]-96}" y2="106" stroke="#0f8f8c" stroke-width="4.5"/>')

    loc_links = []
    for i in range(loc_max):
        col = "#d97706" if ((not is_peer) and i >= bm_idx) else ("#0f8f8c" if (step in ("D05", "D08", "D09") and i >= 1) else "#12305e")
        loc_links.append(f'<line x1="{cx[i]+107}" y1="286" x2="{cx[i+1]-107}" y2="286" stroke="{col}" stroke-width="4.2"/>')
        loc_links.append(f'<polygon points="{cx[i]+109},286 {cx[i]+121},280 {cx[i]+121},292" fill="{col}"/>')

    vert_col = "#0f8f8c" if bm_idx == rem_idx else "#6d4bb3"
    vert_sync = f'<line x1="{cx[bm_idx]}" y1="134" x2="{cx[bm_idx]}" y2="218" stroke="{vert_col}" stroke-width="2.4" stroke-dasharray="6 5" opacity="0.78"/>'

    motion_svg = ""
    if step in ("D02", "D03"):
        n_ah = flag_idx - bm_idx
        prev_i = flag_idx - 1
        motion_svg = f"""
          <path d="M {cx[prev_i]+16},210 C {cx[prev_i]+72},156 {cx[flag_idx]-88},156 {cx[flag_idx]-48},190"
                fill="none" stroke="#12305e" stroke-width="3.2" stroke-dasharray="6 4"/>
          <polygon points="{cx[flag_idx]-42},196 {cx[flag_idx]-57},192 {cx[flag_idx]-47},181" fill="#12305e"/>
          <rect x="{(cx[prev_i]+cx[flag_idx])//2 - 96}" y="146" width="192" height="34" rx="17" fill="#eef3fa" stroke="#12305e" stroke-width="1.5"/>
          <text x="{(cx[prev_i]+cx[flag_idx])//2}" y="170" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#12305e">main ขยับมา {tags[flag_idx]}</text>

          <path d="M {cx[bm_idx]+114},360 L {cx[bm_idx]+114},384 L {cx[flag_idx]},384 L {cx[flag_idx]},360"
                fill="none" stroke="#d97706" stroke-width="3"/>
          <rect x="{(cx[bm_idx]+114+cx[flag_idx])//2 - 112}" y="366" width="224" height="36" rx="18" fill="#fff3e0" stroke="#e87f1c" stroke-width="1.8"/>
          <text x="{(cx[bm_idx]+114+cx[flag_idx])//2}" y="391" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">ahead {n_ah} commit{"s" if n_ah > 1 else ""}</text>
        """
    elif step == "D04":
        motion_svg = f"""
          <path d="M {cx[3]},210 C {cx[3]-4},150 960,144 1008,172"
                fill="none" stroke="#12305e" stroke-width="3.2" stroke-dasharray="6 4"/>
          <polygon points="1014,175 999,175 1005,163" fill="#12305e"/>
          <rect x="768" y="148" width="192" height="34" rx="17" fill="#eef3fa" stroke="#12305e" stroke-width="1.5"/>
          <text x="864" y="172" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#12305e">main ขยับมา C5</text>

          <path d="M {cx[1]+114},360 L {cx[1]+114},384 L {cx[4]},384 L {cx[4]},360"
                fill="none" stroke="#d97706" stroke-width="3"/>
          <rect x="{(cx[1]+114+cx[4])//2 - 112}" y="366" width="224" height="36" rx="18" fill="#fff3e0" stroke="#e87f1c" stroke-width="1.8"/>
          <text x="{(cx[1]+114+cx[4])//2}" y="391" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">ahead 3 commits</text>
        """
    elif step == "D05":
        motion_svg = f"""
          <path d="M {cx[2]},210 C {cx[2]+110},150 {cx[3]+55},144 1174,136"
                fill="none" stroke="#0f8f8c" stroke-width="3.4" stroke-dasharray="6 4"/>
          <polygon points="1182,134 1167,130 1170,143" fill="#0f8f8c"/>
          <rect x="{cx[2]-38}" y="148" width="246" height="36" rx="18" fill="#e3f5f4" stroke="#0f8f8c" stroke-width="1.6"/>
          <text x="{cx[2]+85}" y="173" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#0b6e6c">git push ส่ง C3–C5</text>

          <path d="M {cx[1]},366 C {cx[1]+120},406 820,406 996,382"
                fill="none" stroke="#6d4bb3" stroke-width="3.2" stroke-dasharray="6 4"/>
          <polygon points="1004,380 989,377 994,390" fill="#6d4bb3"/>
          <rect x="{cx[1]+58}" y="378" width="290" height="34" rx="17" fill="#f1ebfc" stroke="#6d4bb3" stroke-width="1.5"/>
          <text x="{cx[1]+203}" y="402" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#5b3b9e">origin/main เลื่อน C2 → C5</text>
        """
    elif step in ("D06", "D07"):
        motion_svg = f"""
          <line x1="{cx[4]}" y1="134" x2="{cx[4]}" y2="212" stroke="#d97706" stroke-width="2.6" stroke-dasharray="5 5"/>
          <rect x="{cx[3]-70}" y="152" width="380" height="36" rx="18" fill="#fff4e5" stroke="#e87f1c" stroke-width="1.6"/>
          <text x="{cx[3]+120}" y="177" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#9a3412">ปลายทางไป C5 แล้ว · เพื่อนยังไม่รู้</text>
        """
    elif step == "D08":
        motion_svg = f"""
          <path d="M {cx[4]},134 L {cx[4]},206" fill="none" stroke="#6d4bb3" stroke-width="3.6" stroke-dasharray="6 4"/>
          <polygon points="{cx[4]},214 {cx[4]-7},202 {cx[4]+7},202" fill="#6d4bb3"/>
          <rect x="{cx[3]+6}" y="152" width="256" height="36" rx="18" fill="#f1ebfc" stroke="#6d4bb3" stroke-width="1.6"/>
          <text x="{cx[3]+134}" y="177" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#5b3b9e">git fetch รับ C3–C5</text>

          <path d="M {cx[1]},360 L {cx[1]},384 L {cx[4]-210},384" fill="none" stroke="#6d4bb3" stroke-width="3"/>
          <rect x="{cx[1]+78}" y="366" width="234" height="36" rx="18" fill="#fff3e0" stroke="#e87f1c" stroke-width="1.8"/>
          <text x="{cx[1]+195}" y="391" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">behind 3 commits</text>
        """
    elif step == "D09":
        motion_svg = f"""
          <path d="M {cx[1]+20},210 C {cx[2]+40},144 890,144 1006,170"
                fill="none" stroke="#0f8f8c" stroke-width="3.6" stroke-dasharray="6 4"/>
          <polygon points="1014,172 999,176 1003,163" fill="#0f8f8c"/>
          <rect x="616" y="142" width="316" height="36" rx="18" fill="#e3f5f4" stroke="#0f8f8c" stroke-width="1.6"/>
          <text x="774" y="167" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#0b6e6c">Fast-forward: main C2 → C5</text>
        """

    flag_x = cx[flag_idx]
    flag_badge_left = flag_x + 36 if flag_idx <= 3 else flag_x - 226

    # MUST 11: Keep >= 12px gap between .bm-info text and sp-bookmark icon at ALL positions!
    bm_x = cx[bm_idx]
    if bm_idx == 1:
        if step in ("D02", "D03", "D04"):
            bm_info_left = bm_x - 394
            bm_info_w = 360
            bm_align = ""
        else:
            bm_info_left = bm_x + 34
            bm_info_w = 420
            bm_align = " align-left"
    else:
        bm_info_left = bm_x - 418
        bm_info_w = 384
        bm_align = ""

    svg_d = f"""
    <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
      <line x1="168" y1="106" x2="1348" y2="106" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="6 6"/>
      {"".join(rem_lines)}
      {vert_sync}
      <line x1="160" y1="286" x2="1352" y2="286" stroke="#d4dce6" stroke-width="4" stroke-dasharray="6 6"/>
      {"".join(loc_links)}
      {motion_svg}
      <line x1="{flag_x}" y1="204" x2="{flag_x}" y2="214" stroke="#12305e" stroke-width="3.5"/>
      <polygon points="{flag_x},220 {flag_x-7},210 {flag_x+7},210" fill="#12305e"/>
      <line x1="{bm_x}" y1="372" x2="{bm_x}" y2="358" stroke="#6d4bb3" stroke-width="3.5"/>
      <polygon points="{bm_x},352 {bm_x-7},362 {bm_x+7},362" fill="#6d4bb3"/>
    </svg>
    """

    tri_html = "".join(
        f'<div class="tp-item {cls}"><span class="tp-k">{esc(k)}</span><span class="tp-v">{esc(v)}</span><span class="tp-c">({esc(c)})</span></div>'
        for k, v, c, cls in tri
    )

    mach_cls = " teammate" if is_peer else ""
    mach_lbl = 'เครื่องเพื่อนทีม ML (GPU)' if is_peer else 'เครื่องนักศึกษา (<code>devtools</code>)'
    mach_sprite = "sp-gpu" if is_peer else "sp-laptop"
    loc_wash_cls = " peer" if is_peer else ""
    rem_pill_d01 = '<div class="reminder-pill" style="left:874px;top:158px">ดูเหตุการณ์เดิมตั้งแต่จบ LAB 2</div>' if step == "D01" else ""
    d06_q_pill = (
        '<div style="position:absolute;z-index:10;left:954px;top:372px;width:486px;background:#fff4e5;border:2.5px solid #e87f1c;border-radius:12px;padding:6px 14px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6;text-align:center">'
        'ทายก่อนเปิดหน้าถัดไป: behind 3 หรือ up to date?'
        '</div>'
        if step == "D06" else ""
    )
    term_title = "Terminal · เครื่องเพื่อนทีม ML (GPU)" if is_peer else "Terminal · เครื่องนักศึกษา (devtools)"
    term_body_cls = "mt-body compact" if step in ("D03", "D05", "D07", "D08") else "mt-body"
    term_body_style = ' style="padding:3px 14px;line-height:1.18"' if step in ("D03", "D05", "D07", "D08") else ""

    return f"""
    <div class="scene-stage scene-d" data-scene="D" data-step="{step}">
      <div class="rail-wash wash-rem-rail" data-anchor="d-rem-wash" style="left:14px;top:44px;width:1428px;height:94px"></div>
      <div class="rail-wash wash-loc-rail{loc_wash_cls}" data-anchor="d-loc-wash" style="left:14px;top:144px;width:1428px;height:304px"></div>

      <div class="sp sp-vault sp-abs" data-anchor="d-vault" style="left:36px;top:48px;width:78px;height:66px"></div>
      <div class="sp {mach_sprite} sp-abs" data-anchor="d-machine-sp" style="left:22px;top:232px;width:124px;height:82px"></div>
      <div class="sp sp-flag sp-abs" data-anchor="d-flag" style="left:{flag_x-34}px;top:144px;width:60px;height:62px"></div>
      <div class="sp sp-bookmark sp-abs" data-anchor="d-bookmark" style="left:{bm_x-22}px;top:362px;width:44px;height:58px"></div>

      <div class="machine-pill{mach_cls}" data-anchor="d-machine" style="left:14px;top:6px">
        <span class="mp-dot"></span>{mach_lbl}
      </div>
      {rem_pill_d01}

      <div class="tri-pointers" data-anchor="d-pointers" style="right:14px;top:4px">{tri_html}</div>

      <div class="rail-side-lbl" data-anchor="d-rem-lbl" style="left:8px;top:110px;width:152px">Remote (origin)</div>
      <div class="rail-side-lbl" data-anchor="d-loc-lbl" style="left:12px;top:314px;width:146px">{"Local เพื่อน" if is_peer else "Local Repo"}</div>

      {"".join(rem_html)}

      <div class="flag-badge" data-anchor="d-flag-badge" style="left:{flag_badge_left}px;top:156px">
        HEAD <span class="arr">→</span> main
      </div>

      {"".join(loc_html)}

      <div class="bm-info{bm_align}" data-anchor="d-bookmark-info" style="left:{bm_info_left}px;top:356px;width:{bm_info_w}px">
        <div class="bm-badge">origin/main</div>
        <div class="bm-note">{esc(bm_note_txt)}</div>
      </div>

      {d06_q_pill}

      {svg_d}

      <div class="mini-term" data-anchor="d-term" style="left:14px;top:452px;width:1428px;height:156px">
        <div class="mt-bar">
          <span class="mt-dots"><i></i><i></i><i></i></span>
          <span class="mt-title">{esc(term_title)}</span>
          <span class="mt-ref">{esc(term_ref)}</span>
        </div>
        <div class="{term_body_cls}"{term_body_style}>
          {term_body_html}
        </div>
      </div>

      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """


# ==================================================================
# 2. Scene E — 4-Area Visual Pipeline (E01..E09 using Scene B objects & coordinates!)
# ==================================================================
def _e_mini_file(sp_cls, name, badge="", badge_cls="", left=0, top=0):
    b = f'<span class="fbadge {badge_cls}" style="font-size:20px;padding:0 6px;right:4px;top:0">{esc(badge)}</span>' if badge else ""
    return (
        f'<div style="position:absolute;left:{left}px;top:{top}px;width:166px;height:68px;display:flex;flex-direction:column;align-items:center">'
        f'  {b}'
        f'  <div class="sp {sp_cls}" style="width:38px;height:38px"></div>'
        f'  <div style="font-family:var(--mono);font-size:20px;font-weight:700;letter-spacing:-0.04em;color:var(--navy);background:rgba(251,250,246,0.92);padding:0 5px;border-radius:5px;white-space:nowrap">{esc(name)}</div>'
        f'</div>'
    )


def build_scene_e_stage(step):
    assert step in ("E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08")

    if step == "E08":
        return f"""
        <div class="scene-stage hero-formula-stage" data-scene="E" data-step="E08">
          <div class="hf-eq" style="font-size:40px;gap:18px">
            <span class="hf-box hf-pull" style="padding:12px 24px">git pull</span>
            <span class="hf-op" style="font-size:42px">=</span>
            <span class="hf-box hf-fetch" style="padding:12px 24px">git fetch</span>
            <span class="hf-op" style="font-size:42px">+</span>
            <span class="hf-box hf-merge" style="padding:12px 24px;font-family:var(--font)">รวมเข้า <code>main</code> (Fast-forward)</span>
          </div>
          <div class="hf-cards">
            <div class="hf-card">
              <h4>ขั้นที่ 1 · <code>git fetch</code> (ทวนตั้งแต่ก่อน fetch · ไม่แตะไฟล์งาน)</h4>
              <p>ดึงประวัติใหม่จาก <code>origin</code> ลง <b>Local Repo</b> และเลื่อนที่คั่น <code>origin/main</code> เมื่อพบ commit ใหม่ที่ปลายทาง</p>
            </div>
            <div class="hf-card">
              <h4>ขั้นที่ 2 · รวมเข้า <code>main</code> แบบ Fast-forward (อัปเดตโฟลเดอร์งาน)</h4>
              <p>เลื่อน <code>HEAD → main</code> ตามมาที่ C5 พร้อมอัปเดต index และเพิ่ม <code>.gitignore</code> กับ <code>result.txt</code> ลงโฟลเดอร์</p>
            </div>
          </div>
          <div class="hf-cond">
            เงื่อนไขรอบนี้: สายเดียว (<code>main</code> ตามหลังตรง) + โฟลเดอร์งานสะอาด → <b>Fast-forward</b> (ไม่มี commit ที่ 6 · แตกสาขาและรวมแบบ 3-way เรียน Week 03)
          </div>
          {render_stage_badges(has_bare=True, has_ai=False, extra_pill="กรณีสายเดียวและงานสะอาด (Fast-forward)")}
        </div>
        """

    is_return = step in ("E06", "E07")
    is_dirty = False

    # Revealed zones (same 4-column x-coords as Scene B: 12, 396, 764, 1112!)
    rev = {
        "E01": (True, False, False, False),
        "E02": (True, True, False, False),
        "E03": (True, True, True, False),
        "E04": (True, True, True, True),
        "E05": (True, True, True, True),
        "E06": (True, True, True, True),
        "E07": (True, True, True, True),
    }[step]

    # Visual files & commit badges inside each zone (no heavy text boxes!)
    # Zone 1: Working Directory (x=12..384)
    if step in ("E01", "E02"):
        wd_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 22, 232)
            + _e_mini_file("sp-file-py", "make_data.py", "??" if step == "E01" else "", "st-untracked", 198, 232)
            + _e_mini_file("sp-file-py", "train.py", "??" if step == "E01" else "", "st-untracked", 22, 306)
            + _e_mini_file("sp-file-csv", "complaints.csv", "??", "st-untracked", 198, 306)
            + _e_mini_file("sp-file-pkl", "model.pkl", "??", "st-untracked", 22, 380)
            + _e_mini_file("sp-file-result", "result.txt", "??", "st-untracked", 198, 380)
        )
        wd_sub = "ก่อน add ที่ C1: README + 5 ไฟล์ใหม่" if step == "E01" else "เลือก 2 สคริปต์ · อีก 3 ไฟล์ยัง ??"
    elif step in ("E03", "E04", "E05"):
        wd_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 22, 232)
            + _e_mini_file("sp-file-py", "make_data.py", "", "", 198, 232)
            + _e_mini_file("sp-file-py", "train.py", "", "", 22, 306)
            + _e_mini_file("sp-file-csv", "complaints.csv", "??", "st-untracked", 198, 306)
            + _e_mini_file("sp-file-pkl", "model.pkl", "??", "st-untracked", 22, 380)
            + _e_mini_file("sp-file-result", "result.txt", "??", "st-untracked", 198, 380)
        )
        wd_sub = "2 สคริปต์บันทึกแล้ว · อีก 3 ไฟล์ยัง ??"
    elif step == "E06":
        wd_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 22, 248)
            + _e_mini_file("sp-file-py", "make_data.py", "", "", 198, 248)
            + _e_mini_file("sp-file-py", "train.py", "", "", 110, 326)
        )
        wd_sub = "คง 3 ไฟล์เดิม (fetch ไม่แตะโฟลเดอร์)"
    elif step == "E07":
        wd_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 22, 232)
            + _e_mini_file("sp-file-py", "make_data.py", "", "", 198, 232)
            + _e_mini_file("sp-file-py", "train.py", "", "", 22, 306)
            + _e_mini_file("sp-file-gitignore", ".gitignore", "+", "st-added", 198, 306)
            + _e_mini_file("sp-file-result", "result.txt", "+", "st-added", 110, 380)
        )
        wd_sub = "เพิ่ม .gitignore กับ result.txt"
    else:  # E09 dirty pull
        wd_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 22, 232)
            + _e_mini_file("sp-file-py", "make_data.py", "", "", 198, 232)
            + _e_mini_file("sp-file-py", "train.py", "", "", 22, 306)
            + _e_mini_file("sp-file-result", "result.txt", "??", "st-untracked", 198, 306)
        )
        wd_sub = "คง ?? result.txt เดิม (ไม่ถูกเขียนทับ)"

    # Zone 2: Staging Area / Tray (x=396..752)
    if step == "E01":
        st_objs = ""
        st_sub = ""
    elif step == "E02":
        st_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 416, 252)
            + _e_mini_file("sp-file-py", "make_data.py", "A", "st-added", 582, 252)
            + _e_mini_file("sp-file-py", "train.py", "A", "st-added", 496, 330)
        )
        st_sub = "2 สคริปต์เข้าถาด (A) + README เดิม"
    elif step in ("E03", "E04", "E05", "E06", "E09"):
        st_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 416, 252)
            + _e_mini_file("sp-file-py", "make_data.py", "", "", 582, 252)
            + _e_mini_file("sp-file-py", "train.py", "", "", 496, 330)
        )
        st_sub = "คง 3 ไฟล์เดิมใน index" if is_return else "ครบ 3 ไฟล์ตรงกับ C2"
    else:  # E07
        st_objs = (
            _e_mini_file("sp-file-readme", "README.md", "", "", 416, 236)
            + _e_mini_file("sp-file-py", "make_data.py", "", "", 582, 236)
            + _e_mini_file("sp-file-py", "train.py", "", "", 416, 304)
            + _e_mini_file("sp-file-gitignore", ".gitignore", "", "", 582, 304)
            + _e_mini_file("sp-file-result", "result.txt", "", "", 496, 372)
        )
        st_sub = "อัปเดต index ครบ 5 ไฟล์ตรง C5"

    # Zone 3: Local Repo (.git) (x=764..1098)
    def _e_commit_pill(left, top, tag, sha, note, border="#cfd8e6", bg="#ffffff"):
        return (
            f'<div style="position:absolute;left:{left}px;top:{top}px;width:304px;background:{bg};border:2.5px solid {border};border-radius:12px;padding:6px 10px;box-shadow:0 4px 10px rgba(18,48,94,0.07)">'
            f'  <div style="display:flex;align-items:center;gap:8px"><span class="pc-tag">{tag}</span><span class="pc-sha">{sha}</span></div>'
            f'  <div style="font-size:20px;font-weight:700;color:var(--ink);margin-top:2px;line-height:1.5;white-space:nowrap">{note}</div>'
            f'</div>'
        )

    if step in ("E01", "E02"):
        loc_objs = _e_commit_pill(782, 314, "C1", "0a2f7fc", "HEAD → main · origin/main")
        loc_sub = ""
    elif step in ("E03", "E04"):
        loc_objs = (
            _e_commit_pill(782, 236, "C2", "c71c7b3", '<b>HEAD → main</b> (ใหม่)', "#e87f1c", "#fff8ee")
            + _e_commit_pill(782, 336, "C1", "0a2f7fc", '<span style="color:#6d4bb3">origin/main</span> (ยังอยู่ที่นี่)')
        )
        loc_sub = "C2 ในเครื่อง · ahead 1 commit"
    elif step == "E05":
        loc_objs = (
            _e_commit_pill(782, 236, "C2", "c71c7b3", '<b>HEAD → main</b> · <span style="color:#6d4bb3">origin/main</span>', "#0f8f8c", "#f0fbfa")
            + _e_commit_pill(782, 336, "C1", "0a2f7fc", "Initial commit")
        )
        loc_sub = "ป้ายตรงกันที่ C2 แล้ว"
    elif step == "E06":
        loc_objs = (
            _e_commit_pill(782, 236, "C5", "35cc479", '<span style="color:#6d4bb3"><b>origin/main</b></span> (รับ C3–C5 แล้ว)', "#6d4bb3", "#f6f2fe")
            + _e_commit_pill(782, 336, "C2", "c71c7b3", '<b>HEAD → main</b> (ยังอยู่ที่เดิม)', "#12305e", "#f2f6fc")
        )
        loc_sub = "main ตาม origin/main 3 commits"
    elif step == "E07":
        loc_objs = (
            _e_commit_pill(782, 236, "C5", "35cc479", '<b>HEAD → main</b> · <span style="color:#6d4bb3">origin/main</span>', "#0f8f8c", "#e3f5f4")
            + _e_commit_pill(782, 336, "C2", "c71c7b3", "รุ่นเดิม (Fast-forward ขึ้นมา)")
        )
        loc_sub = "ทั้ง main และ origin/main ตรงที่ C5"
    else:  # E09 dirty pull
        loc_objs = (
            _e_commit_pill(782, 236, "C5", "35cc479", '<span style="color:#6d4bb3"><b>origin/main</b></span> (fetch ผ่านแล้ว)', "#6d4bb3", "#f6f2fe")
            + _e_commit_pill(782, 336, "C2", "c71c7b3", '<b>HEAD → main</b> (ยังไม่เลื่อน!)', "#c92a2a", "#fdf1f1")
        )
        loc_sub = "fetch ผ่านแล้ว · หยุดก่อนเลื่อน main"

    # Zone 4: Remote (origin) (x=1112..1444)
    if step in ("E01", "E02", "E03", "E04"):
        rem_objs = _e_commit_pill(1130, 314, "C1", "0a2f7fc", "main ปลายทาง (1 ไฟล์)")
        rem_sub = "ยังอยู่ที่ C1 (ยังไม่รับ C2)" if step == "E04" else ""
    elif step == "E05":
        rem_objs = (
            _e_commit_pill(1130, 236, "C2", "c71c7b3", "<b>main ปลายทาง</b> (3 ไฟล์)", "#0f8f8c", "#e3f5f4")
            + _e_commit_pill(1130, 336, "C1", "0a2f7fc", "Initial commit")
        )
        rem_sub = "รับ C2 ครบ 3 ไฟล์แล้ว"
    else:
        rem_objs = (
            _e_commit_pill(1130, 236, "C5", "35cc479", "<b>main ปลายทาง</b> (5 ไฟล์)", "#0f8f8c", "#e3f5f4")
            + _e_commit_pill(1130, 336, "C2", "c71c7b3", "C1..C4 อยู่ในประวัติ")
        )
        rem_sub = "มีครบ C1–C5 (35cc479)"

    # Pipes SVG (Top: add, commit, push · Bottom: fetch, separated pull stages, dirty stop!)
    pipes = []
    if step in ("E02", "E03", "E04", "E05", "E06", "E07", "E09"):
        pipes.append(curved_arrow("M 272,144 C 322,92 422,92 474,148", "480,154 464,148 475,137", 376, 108, "git add", "active-teal" if step == "E02" else "idle", pill_w=112))
    if step in ("E03", "E04", "E05", "E06", "E07", "E09"):
        pipes.append(curved_arrow("M 664,174 C 722,196 862,196 936,164", "944,160 929,159 935,172", 804, 184, "git commit", "active-amber" if step == "E03" else "idle", pill_w=134))
    if step in ("E05", "E06", "E07", "E09"):
        pipes.append(curved_arrow("M 1054,138 C 1094,90 1158,90 1204,136", "1210,142 1195,137 1205,126", 1130, 104, "git push", "active-teal" if step == "E05" else "idle", pill_w=118))

    # Bottom return pipes (MUST 1 + MUST 10: separated segments, no git merge command!)
    if step == "E06":
        pipes.append(curved_arrow("M 1244,490 C 1170,562 1030,562 960,496", "954,490 969,494 960,506", 1102, 546, "git fetch", "active-purple", pill_w=148))
    elif step == "E07":
        pipes.append(curved_arrow("M 1244,490 C 1174,556 1036,556 964,496", "958,490 973,494 964,506", 1104, 542, "1. fetch", "active-purple", pill_w=136))
        pipes.append(curved_arrow("M 862,490 C 744,586 360,586 214,496", "208,490 223,492 215,505", 540, 566, "2. Fast-forward (main → โฟลเดอร์)", "active-teal", pill_w=432))
    elif step == "E09":
        # Fetch succeeds Remote -> Local Repo; merge stops with stop sprite BEFORE Staging/Working Dir!
        pipes.append(curved_arrow("M 1244,474 C 1174,548 1036,548 964,480", "958,474 973,478 964,490", 1104, 536, "1. fetch ผ่าน ✓", "active-purple", pill_w=166))
        pipes.append(
            '<path d="M 862,474 C 824,522 794,522 764,496" fill="none" stroke="#c92a2a" stroke-width="4.5" stroke-dasharray="7 5"/>'
            '<rect x="378" y="532" width="388" height="36" rx="18" fill="#fdecec" stroke="#c92a2a" stroke-width="1.8"/>'
            '<text x="572" y="556" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="18" font-weight="700" fill="#991b1b">วาล์ว merge หยุดก่อนแตะ index / โฟลเดอร์งาน</text>'
        )

    stop_sprite_html = (
        '<div class="sp sp-stop sp-abs" style="left:700px;top:454px;width:74px;height:74px;z-index:11"></div>'
        if is_dirty
        else ""
    )

    top_badge = (
        '<div class="machine-pill demo" style="left:16px;top:8px"><span class="mp-dot"></span>ทดสอบแยก · กรณีมีไฟล์ค้างชนชื่อ (เริ่มจากสำเนา 2 / 2 / 5)</div>'
        if is_dirty
        else (
            '<div class="machine-pill teammate" style="left:16px;top:8px"><span class="mp-dot"></span>ขากลับ · เครื่องเพื่อนทีม ML (GPU) หลังส่งงานครั้งที่ 2</div>'
            if is_return
            else '<div class="machine-pill" style="left:16px;top:8px"><span class="mp-dot"></span>ขาไป · เครื่องนักศึกษา (<code>devtools</code> · เหตุการณ์ C1 → C2)</div>'
        )
    )

    mach_sp = "sp-gpu" if is_return else "sp-laptop"
    cam_sp = "sp-camera-flash" if step == "E03" else "sp-camera-rest"
    op = [("" if r else "opacity:0.22;") for r in rev]
    extra_pill = "ทดสอบแยก · ไม่ทำใน LAB" if is_dirty else None

    return f"""
    <div class="scene-stage scene-e" data-scene="E" data-step="{step}">
      {top_badge}
      <div style="position:absolute;right:18px;top:10px;font-size:20px;font-weight:700;color:var(--muted);line-height:1.6">
        {"บน: ส่งออก (add → commit → push) · ล่าง: รับเข้า (fetch / pull)" if is_return else "ตำแหน่งเดียวกับบทก่อน — เปิดทีละโซนเพื่อเห็นขอบเขตคำสั่ง"}
      </div>

      <!-- Zone 1: Working Directory (same coords as Scene B) -->
      <div style="position:absolute;inset:0;{op[0]}">
        <div class="zone-wash wash-wd" style="left:12px;top:46px;width:372px;height:446px"></div>
        <div class="zone-hd" style="left:16px;top:52px;width:364px">Working Directory</div>
        <div class="sp {mach_sp} sp-abs" style="left:124px;top:92px;width:142px;height:96px"></div>
        {wd_objs}
        <div style="position:absolute;left:16px;top:450px;width:364px;text-align:center;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">{esc(wd_sub)}</div>
      </div>

      <!-- Zone 2: Staging Area / Tray -->
      <div style="position:absolute;inset:0;{op[1]}">
        <div class="zone-wash wash-stage" style="left:396px;top:46px;width:356px;height:446px"></div>
        <div class="zone-hd" style="left:400px;top:52px;width:348px">Staging Area (index)</div>
        <div class="sp sp-tray sp-abs" style="left:394px;top:198px;width:360px;height:252px"></div>
        {st_objs}
        <div style="position:absolute;left:400px;top:450px;width:348px;text-align:center;font-size:20px;font-weight:700;color:#0b6e6c;line-height:1.6">{esc(st_sub)}</div>
      </div>

      <!-- Zone 3: Local Repo (.git) -->
      <div style="position:absolute;inset:0;{op[2]}">
        <div class="zone-wash wash-local" style="left:764px;top:46px;width:334px;height:446px"></div>
        <div class="zone-hd" style="left:768px;top:52px;width:326px">Local Repo (.git)</div>
        <div class="sp {cam_sp} sp-abs" style="left:774px;top:88px;width:120px;height:106px"></div>
        <div class="sp sp-album sp-abs" style="left:934px;top:86px;width:136px;height:120px"></div>
        {loc_objs}
        <div style="position:absolute;left:768px;top:450px;width:326px;text-align:center;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">{esc(loc_sub)}</div>
      </div>

      <!-- Zone 4: Remote (origin) -->
      <div style="position:absolute;inset:0;{op[3]}">
        <div class="zone-wash wash-rem" style="left:1112px;top:46px;width:332px;height:446px"></div>
        <div class="zone-hd" style="left:1116px;top:52px;width:324px">Remote (origin)</div>
        <div class="sp sp-vault sp-abs" style="left:1218px;top:86px;width:120px;height:120px"></div>
        {rem_objs}
        <div style="position:absolute;left:1116px;top:450px;width:324px;text-align:center;font-size:20px;font-weight:700;color:#0b6e6c;line-height:1.6">{esc(rem_sub)}</div>
      </div>

      {stop_sprite_html}

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="1104" y1="46" x2="1104" y2="594" stroke="#c7d1de" stroke-width="2" stroke-dasharray="7 7"/>
        {"".join(pipes)}
      </svg>
      {render_stage_badges(has_bare=True, has_ai=True, extra_pill=extra_pill)}
    </div>
    """


# ==================================================================
# 3. Scene C — 9 Frames (C01..C09): Separate init + remote demo
#    MUST 4 (no ls-remote before origin, fixed right header), MUST 5 (branch -M guard), MUST 6 (pure terminals), MUST 14 (stop sprite on C07)
# ==================================================================
def build_scene_c_stage(step):
    assert step in ("C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", "C09")

    has_commit = step != "C01"
    branch_name = "main" if step in ("C08", "C09") else "master"
    pushed = step == "C09"
    push_fail = step == "C07"

    remotes = {
        "C01": [],
        "C02": [],
        "C03": [("origin", "active")],
        "C04": [("origin", "calm"), ("backup", "new")],
        "C05": [("origin", "calm"), ("upstream", "renamed")],
        "C06": [("origin", "calm")],
        "C07": [("origin", "calm")],
        "C08": [("origin", "calm")],
        "C09": [("origin", "synced")],
    }[step]

    # Pure commands + genuine stdout/stderr ONLY (Thai explanation moved to outside note pill!)
    # Internal refs: L708-764
    term_cfg = {
        "C01": (
            "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git add make_data.py train.py</div>'
            '<div class="mt-out"> </div>',
            "คำสั่ง git add สำเร็จแบบเงียบ ๆ (ไม่พิมพ์ข้อความออกหน้าจอ)",
        ),
        "C02": (
            "คัดเฉพาะบรรทัดสำคัญ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git commit -m \'Initial commit\'</div>'
            '<div class="mt-out">[master (root-commit) <span class="mt-ok">10b193c</span>] Initial commit</div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote -v</div>'
            '<div class="mt-out"> </div>',
            "git remote -v คืนค่าว่าง เพราะยังไม่ได้ผูกชื่อปลายทางใด ๆ",
        ),
        "C03": (
            "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote add origin "/workspace/w02/canonical/init_demo/origin.git"</div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote -v</div>'
            '<div class="mt-out">origin\t/workspace/w02/canonical/init_demo/origin.git (fetch)\norigin\t/workspace/w02/canonical/init_demo/origin.git (push)</div>',
            "หนึ่งชื่อ remote แสดงทั้งทิศ (fetch) และ (push) — ชื่อเล่นในเครื่องเท่านั้น",
        ),
        "C04": (
            "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote -v</div>'
            '<div class="mt-out">backup\t/workspace/w02/canonical/init_demo/origin.git (fetch)\norigin\t/workspace/w02/canonical/init_demo/origin.git (fetch)</div>',
            "สภาพตัวอย่างมีป้ายชื่อเสริม backup ผูกไว้คู่กับ origin อยู่แล้ว ตรวจด้วย git remote -v (คัดเฉพาะบรรทัด fetch · บรรทัด push ชี้ที่เดียวกัน)",
        ),
        "C05": (
            "คัดย่อ",
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote rename backup upstream</div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote -v</div>'
            '<div class="mt-out">origin\t/workspace/w02/canonical/init_demo/origin.git (fetch)\n<span class="mt-hl">upstream</span>\t/workspace/w02/canonical/init_demo/origin.git (fetch)</div>',
            "rename ไม่พิมพ์ผลเอง จึงตรวจด้วย git remote -v · แก้เฉพาะชื่อเรียกในเครื่อง",
        ),
        "C06": (
            "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote remove upstream</div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> git remote -v</div>'
            '<div class="mt-out">origin\t/workspace/w02/canonical/init_demo/origin.git (fetch)\norigin\t/workspace/w02/canonical/init_demo/origin.git (push)</div>',
            "ถอดป้ายเสริมแล้วเหลือเฉพาะ origin (ปลายทางยังว่าง) ส่วนในเครื่องยังอยู่บนสาขา master",
        ),
        "C07": (
            "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git push -u origin main</div>'
            '<div class="mt-out"><span class="mt-err">error: src refspec main does not match any</span>\n<span class="mt-err">error: failed to push some refs to \'/workspace/w02/canonical/init_demo/origin.git\'</span></div>',
            "สาเหตุ: ในเครื่องมีเฉพาะสาขา master (ยังไม่มีสาขาชื่อ main ให้ส่ง)",
        ),
        "C08": (
            "ผลรันจริง",
            '<div class="mt-cmd"><span class="mt-p">$</span> git branch -M main</div>'
            '<div class="mt-out"> </div>',
            "รีโปสาธิตมีเพียง master (git status ดูสาขาปัจจุบันเท่านั้น) · ระวัง: -M บังคับแทนที่ main ที่มีอยู่ได้ ไม่แน่ใจให้หยุด · clone ข้ามได้",
        ),
        "C09": (
            "คัดย่อ",
            '<div style="display:flex;gap:14px;letter-spacing:-0.045em">'
            '  <div style="flex:1.18"><span class="mt-p">$</span> git push -u origin main<div class="mt-out"> * [new branch]      main -&gt; main\nbranch \'main\' set up to track \'origin/main\'.</div></div>'
            '  <div style="flex:0.42;border-left:1px solid #2b446b;padding-left:12px"><span class="mt-p">$</span> git branch -r<div class="mt-out">  <span class="mt-ok">origin/main</span></div></div>'
            '  <div style="flex:1.34;border-left:1px solid #2b446b;padding-left:12px"><span class="mt-p">$</span> git log --oneline<div class="mt-out"><span class="mt-ok">10b193c</span> (HEAD -&gt; main, origin/main) Initial commit</div></div>'
            '</div>',
            "ปลายทางเปลี่ยนจาก 0 → 1 commit และ main ผูกติดตาม origin/main เรียบร้อย",
        ),
    }
    t_ref, t_body_html, outside_note = term_cfg[step]

    # Local branch card
    if has_commit:
        br_bg = "#12305e" if branch_name == "main" else "#b45309"
        track_pill = '<span class="ptr ptr-origin" style="font-size:20px;margin-left:8px">[origin/main]</span>' if pushed else ""
        loc_card = (
            f'<div style="position:absolute;left:56px;top:228px;width:436px;background:#ffffff;border:3px solid {br_bg};border-radius:14px;padding:12px 16px;box-shadow:0 6px 16px rgba(18,48,94,0.09)">'
            f'  <div style="display:flex;align-items:center;gap:10px">'
            f'    <span style="font-family:var(--mono);font-size:21px;font-weight:700;background:{br_bg};color:#fff;padding:2px 12px;border-radius:8px">HEAD → {branch_name}</span>'
            f'    {track_pill}'
            f'  </div>'
            f'  <div style="margin-top:8px;display:flex;align-items:center;gap:10px">'
            f'    <span class="pc-tag">root</span><span class="pc-sha">10b193c</span>'
            f'    <span style="font-size:20px;font-weight:700;color:var(--ink);line-height:1.6">Initial commit</span>'
            f'  </div>'
            f'  <div style="margin-top:4px;font-family:var(--mono);font-size:20px;font-weight:700;color:#475569;line-height:1.5">ไฟล์: make_data.py, train.py</div>'
            f'</div>'
        )
    else:
        loc_card = (
            '<div style="position:absolute;left:56px;top:228px;width:436px;background:#fff8ee;border:3px dashed #e87f1c;border-radius:14px;padding:14px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">'
            '<div>branch <code>master</code> · <b>No commits yet</b></div>'
            '<div style="margin-top:6px;font-family:var(--mono);font-size:20px;color:#15803d">A make_data.py · A train.py</div>'
            '</div>'
        )

    # Center plug tags (remotes)
    plug_html = []
    if not remotes:
        plug_html.append(
            '<div style="position:absolute;left:566px;top:232px;width:324px;background:#f8fafc;border:2.5px dashed #94a3b8;border-radius:14px;padding:14px;text-align:center;font-size:20px;font-weight:700;color:#64748b;line-height:1.6">'
            'ยังไม่มีป้ายชื่อ remote<br><code style="font-size:20px">git remote -v</code> → ว่าง'
            '</div>'
        )
    else:
        for idx, (rname, rstate) in enumerate(remotes):
            ry = 208 + idx * 96
            bg = "#e3f5f4" if rstate in ("active", "synced") else ("#fff4e5" if rstate in ("new", "renamed") else "#eef3fa")
            bd = "#0f8f8c" if rstate in ("active", "synced") else ("#e87f1c" if rstate in ("new", "renamed") else "#9cb4d6")
            fg = "#0b6e6c" if rstate in ("active", "synced") else ("#9a3412" if rstate in ("new", "renamed") else "#12305e")
            tag_note = "ป้ายชื่อเสริม (fetch / push)" if rstate == "new" else ("เปลี่ยนชื่อจาก backup" if rstate == "renamed" else "ชี้ไป origin.git (fetch / push)")
            plug_html.append(
                f'<div style="position:absolute;left:560px;top:{ry}px;width:336px;background:{bg};border:2.5px solid {bd};border-radius:13px;padding:7px 14px">'
                f'  <div style="font-family:var(--mono);font-size:21px;font-weight:700;color:{fg}">{esc(rname)} → &lt;url&gt;</div>'
                f'  <div style="font-size:20px;font-weight:600;color:#475569;margin-top:2px;line-height:1.6">{esc(tag_note)}</div>'
                f'</div>'
            )

    # Right remote vault card (MUST 4: no ls-remote before origin exists; clear 0 -> 1 commit status)
    if pushed:
        rem_card = (
            '<div style="position:absolute;left:994px;top:228px;width:404px;background:#e3f5f4;border:3px solid var(--teal);border-radius:14px;padding:12px 16px;box-shadow:0 0 0 4px rgba(15,143,140,0.16)">'
            '  <div style="display:flex;align-items:center;gap:10px">'
            '    <span class="ptr ptr-remote">refs/heads/main</span>'
            '    <span class="pc-sha">10b193c</span>'
            '  </div>'
            '  <div style="margin-top:6px;font-size:20px;font-weight:700;color:#0b6e6c;line-height:1.6">สถานะ: <b>1 commit</b> (รับ 2 สคริปต์)</div>'
            '  <div style="margin-top:2px;font-family:var(--mono);font-size:20px;color:#334e70">origin.git · 0 → 1 commit</div>'
            '</div>'
        )
    else:
        sub_rem = (
            '<div style="margin-top:4px;font-size:20px;color:#64748b;font-weight:600;line-height:1.6">ผูกชื่อ origin แล้ว · ยังไม่เคย push</div>'
            if remotes
            else '<div style="margin-top:4px;font-size:20px;color:#64748b;font-weight:600;line-height:1.6">ยังไม่ผูกชื่อ remote จากเครื่อง</div>'
        )
        rem_card = (
            '<div style="position:absolute;left:994px;top:228px;width:404px;background:#f8fafc;border:3px dashed #94a3b8;border-radius:14px;padding:14px;text-align:center">'
            '  <div style="font-family:var(--mono);font-size:21px;font-weight:700;color:#475569">origin.git</div>'
            '  <div style="margin-top:4px;font-size:20px;font-weight:700;color:#64748b;line-height:1.6">สถานะ: <b>0 commits</b> (ยังว่าง)</div>'
            f'  {sub_rem}'
            '</div>'
        )

    # Cable SVG + MUST 14 stop sprite on C07!
    cable_svg = ""
    stop_c07 = ""
    if remotes:
        if push_fail:
            cable_svg = (
                '<path d="M 498,288 L 560,288 M 896,288 L 986,288" stroke="#c92a2a" stroke-width="4" stroke-dasharray="7 5"/>'
                '<rect x="494" y="110" width="468" height="38" rx="19" fill="#fdecec" stroke="#c92a2a" stroke-width="1.8"/>'
                '<text x="728" y="136" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#991b1b">src refspec main does not match any</text>'
            )
            stop_c07 = '<div class="sp sp-stop sp-abs" style="left:694px;top:150px;width:68px;height:68px;z-index:11"></div>'
        elif pushed:
            cable_svg = curved_arrow("M 498,194 C 640,122 820,122 986,194", "994,198 978,198 985,185", 742, 134, "git push -u origin main ✓", "active-teal", pill_w=330)
        else:
            cable_svg = (
                '<line x1="498" y1="264" x2="560" y2="264" stroke="#0f8f8c" stroke-width="4"/>'
                '<line x1="896" y1="264" x2="988" y2="264" stroke="#0f8f8c" stroke-width="4" stroke-dasharray="7 5"/>'
            )

    note_cls = "background:#fdecec;border-color:#c92a2a;color:#991b1b;" if push_fail else (
        "background:#fff4e5;border-color:#e87f1c;color:#9a3412;" if step == "C08" else "background:#eef3fa;border-color:#9cb4d6;color:var(--navy);"
    )

    return f"""
    <div class="scene-stage scene-c" data-scene="C" data-step="{step}">
      <div class="zone-wash wash-wd"    style="left:32px;top:48px;width:484px;height:356px"></div>
      <div class="zone-wash wash-stage" style="left:542px;top:48px;width:372px;height:356px"></div>
      <div class="zone-wash wash-rem"   style="left:940px;top:48px;width:484px;height:356px"></div>

      <div class="machine-pill demo" style="left:32px;top:6px"><span class="mp-dot"></span>สาธิตแยก · ไม่ทำใน LAB (โฟลเดอร์เริ่มจาก <code>git init</code>)</div>

      <div class="sp sp-laptop sp-abs" style="left:92px;top:106px;width:132px;height:90px"></div>
      <div class="sp sp-album sp-abs"  style="left:316px;top:100px;width:118px;height:104px"></div>
      <div class="sp sp-vault sp-abs"  style="left:1126px;top:96px;width:118px;height:116px"></div>

      <div class="zone-hd" style="left:36px;top:52px;width:476px">Local Repo (เริ่มจาก git init)</div>
      <div class="zone-hd" style="left:546px;top:52px;width:364px">ป้ายชื่อ Remote บนสายเชื่อม</div>
      <div class="zone-hd" style="left:944px;top:52px;width:476px">ปลายทาง origin.git</div>

      {loc_card}
      {"".join(plug_html)}
      {rem_card}
      {stop_c07}

      <!-- Outside Thai explanation strip (separated from pure terminal stdout!) -->
      <div style="position:absolute;left:32px;top:410px;width:1392px;border:2px solid;border-radius:10px;padding:4px 16px;font-size:20px;font-weight:700;line-height:1.6;{note_cls}">
        {esc(outside_note)}
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {cable_svg}
      </svg>

      <div class="mini-term" style="left:32px;top:456px;width:1392px;height:150px">
        <div class="mt-bar">
          <span class="mt-dots"><i></i><i></i><i></i></span>
          <span class="mt-title">Terminal · โฟลเดอร์สาธิตแยก (git init)</span>
          <span class="mt-ref">{esc(t_ref)}</span>
        </div>
        <div class="mt-body compact" style="padding:5px 14px;line-height:1.22">
          {t_body_html}
        </div>
      </div>

      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """


# ==================================================================
# 4. Interactive Widget w_sort (S80) — dynamic sprite icon per item!
# ==================================================================
def build_w_sort_stage():
    return f"""
    <div class="scene-stage widget-stage" id="w-sort" data-scene="IGNORE" data-step="W_SORT">
      <div class="wg-col" style="flex:0.95 1 0;justify-content:center">
        <div style="font-size:21px;font-weight:700;color:var(--teal-dark)">รายการงาน ML ชิ้นนี้ควรอยู่ใน Git หรือไม่?</div>
        <div class="sort-card">
          <div class="sp sp-file-py sort-icon" style="width:76px;height:86px;flex:none"></div>
          <div>
            <div class="sort-fname">train.py</div>
            <div class="sort-hint">โหลดคำถาม...</div>
          </div>
        </div>
        <div class="wg-btns">
          <button class="wbtn on" type="button" data-choice="keep">ควรอยู่ใน Git</button>
          <button class="wbtn" style="background:#d97706;border-color:#d97706" type="button" data-choice="skip">ไม่ควร (ใส่ .gitignore)</button>
          <button class="wbtn bad" type="button" data-choice="ban">ห้ามเด็ดขาด!</button>
          <button class="wbtn alt" type="button" data-a="reset">เริ่มใหม่</button>
        </div>
        <div class="wg-msg"></div>
      </div>
      <div class="wg-col" style="flex:1.25 1 0">
        <div class="sort-bins">
          <div class="sort-bin keep"><h5>ควรอยู่ใน Git</h5><div class="sort-slot"></div></div>
          <div class="sort-bin skip"><h5>ไม่ควรอยู่ใน Git</h5><div class="sort-slot"></div></div>
          <div class="sort-bin ban"><h5>ห้ามอยู่ใน Git</h5><div class="sort-slot"></div></div>
        </div>
      </div>
      {render_stage_badges(has_bare=False, has_ai=True)}
    </div>
    """


# ==================================================================
# 5. LAB Visual Checkpoint Stages & Closing Answer Stages
# ==================================================================
def build_lab1_exp_stage():
    """LAB 1 ง: เปิดเฉลยทีละชุด (4 ชุดพื้นฐานตาม whitelist) คู่ GIF จริง lab1-x-experiments-ssh.gif"""
    cards = [
        (
            "ชุด 1 · เห็นโฟลเดอร์ซ่อน .git",
            "ls  ·  ls -a",
            "ls เห็น README.md · ls -a เห็น .git ซ่อนอยู่ (ห้ามแก้หรือลบข้างใน)",
            "sp-laptop",
        ),
        (
            "ชุด 2 · เทียบประวัติในเครื่องกับ GitHub",
            "git log --oneline  ·  cat README.md",
            "รหัสย่อตรงกับหน้า GitHub และ cat อ่าน # complaint-urgency ได้",
            "sp-file-readme",
        ),
        (
            "ชุด 3 · ตรวจชื่อปลายทางและป้ายสาขา",
            "git remote -v  ·  git branch -r",
            "origin ชี้ URL ปลายทาง (ในเครื่อง) · branch -r เห็น origin/main",
            "sp-bookmark",
        ),
        (
            "ชุด 4 · สร้างไฟล์ใหม่แล้วลบทิ้ง",
            'echo "practice" > notes.txt · git status · rm notes.txt',
            "status เห็น notes.txt (GitHub ไม่มี) · หลัง rm กลับมาสะอาด",
            "sp-album",
        ),
    ]
    items = []
    for i, (hd, cmd_txt, ans_txt, sp) in enumerate(cards):
        y = 66 + i * 133
        items.append(
            f'<div class="exp-card" style="left:708px;top:{y}px;width:726px;height:126px;padding:7px 12px;gap:10px">'
            f'  <div class="sp {sp}" style="width:48px;height:48px;flex:none;margin-top:4px"></div>'
            f'  <div style="flex:1;min-width:0">'
            f'    <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">{esc(hd)}</div>'
            f'    <div class="exp-cmd-code" style="margin-top:1px;letter-spacing:-0.04em">{esc(cmd_txt)}</div>'
            f'    <div class="exp-prompt-hint" style="margin-top:2px;padding:0 10px">คลิกการ์ดนี้เพื่อเปิดเฉลย</div>'
            f'    <div class="exp-ans" style="margin-top:2px;padding:1px 9px;font-size:20px;line-height:1.6">{esc(ans_txt)}</div>'
            f'  </div>'
            f'</div>'
        )
    return f"""
    <div class="scene-stage" id="lab1-exp" data-scene="LAB1" data-step="L1_EXP">
      <div class="media-pane" data-ai="0" title="คลิกเพื่อขยายภาพนี้เดี่ยว" style="position:absolute;left:18px;top:12px;width:674px;height:558px">
        <div class="mp-hdr"><span>PowerShell (SSH) · ทดลองทั้ง 4 ชุด</span><span class="mp-tag teal">คลิกภาพขยาย</span></div>
        <div class="mp-img-box"><img data-asset="lab1_x_gif" alt="PowerShell SSH ทดลอง 4 ชุด LAB 1"/></div>
      </div>
      <div style="position:absolute;left:708px;top:12px;width:726px;height:48px;background:#f5f2ea;border:2px solid #dfd8c8;border-radius:12px;padding:0 14px;display:flex;align-items:center;justify-content:space-between">
        <span style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">ลองทายก่อนแล้วคลิกแต่ละชุดเพื่อเปิดเฉลย</span>
        <button class="wbtn alt" type="button" data-a="toggle-all" style="font-size:20px;padding:2px 12px">เปิดเฉลยทั้งหมด</button>
      </div>
      {"".join(items)}
      {render_stage_badges(has_bare=True, has_ai=True, extra_pill="รหัส commit ต่างกันได้")}
    </div>
    """


def build_lab2_push_stage():
    return f"""
    <div class="scene-stage" data-scene="LAB2" data-step="L2_PUSH">
      <div class="zone-wash wash-wd" style="left:36px;top:36px;width:620px;height:526px"></div>
      <div class="zone-wash wash-rem" style="left:796px;top:36px;width:620px;height:526px"></div>
      <div class="zone-hd" style="left:40px;top:48px;width:612px">ใน devtools (/workspace/complaint-urgency)</div>
      <div class="zone-hd" style="left:800px;top:48px;width:612px">บน GitHub (หลัง git push ครั้งแรก) · 3 ไฟล์</div>

      <div class="sp sp-laptop sp-abs" style="left:264px;top:92px;width:154px;height:108px"></div>
      <div class="sp sp-vault sp-abs"  style="left:1042px;top:88px;width:134px;height:132px"></div>

      <div style="position:absolute;left:64px;top:218px;width:564px;display:grid;grid-template-columns:1fr 1fr;gap:10px">
        <div style="background:#e7f8ed;border:2px solid #15803d;border-radius:11px;padding:9px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d">✓ README.md</div>
        <div style="background:#e7f8ed;border:2px solid #15803d;border-radius:11px;padding:9px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d">✓ make_data.py</div>
        <div style="background:#e7f8ed;border:2px solid #15803d;border-radius:11px;padding:9px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d">✓ train.py</div>
        <div style="background:#fff4e5;border:2px dashed #e87f1c;border-radius:11px;padding:9px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#9a3412">?? complaints.csv</div>
        <div style="background:#fff4e5;border:2px dashed #e87f1c;border-radius:11px;padding:9px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#9a3412">?? model.pkl</div>
        <div style="background:#fff4e5;border:2px dashed #e87f1c;border-radius:11px;padding:9px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#9a3412">?? result.txt</div>
        <div style="grid-column:1/-1;background:#fff4e5;border:2px dashed #e87f1c;border-radius:11px;padding:8px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">?? .ipynb_checkpoints/ <span style="font-family:var(--font);font-weight:600">(JupyterLab · กันใน LAB 3)</span></div>
      </div>

      <div style="position:absolute;left:828px;top:236px;width:556px;display:flex;flex-direction:column;gap:12px">
        <div style="background:#ffffff;border:2.5px solid var(--teal);border-radius:12px;padding:12px 18px;font-family:var(--mono);font-size:22px;font-weight:700;color:var(--navy)">1. README.md</div>
        <div style="background:#ffffff;border:2.5px solid var(--teal);border-radius:12px;padding:12px 18px;font-family:var(--mono);font-size:22px;font-weight:700;color:var(--navy)">2. make_data.py</div>
        <div style="background:#ffffff;border:2.5px solid var(--teal);border-radius:12px;padding:12px 18px;font-family:var(--mono);font-size:22px;font-weight:700;color:var(--navy)">3. train.py</div>
        <div style="background:#e3f5f4;border-radius:10px;padding:8px 14px;font-size:20px;font-weight:700;color:#0b6e6c;line-height:1.6">ตรวจ: ไม่มี CSV, โมเดล หรือ .ipynb_checkpoints/ · เก็บไฟล์ค้างทำ LAB 3</div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {curved_arrow("M 642,276 C 696,232 752,232 806,276", "812,282 797,279 805,267", 726, 236, "git push", "active-teal", pill_w=134)}
      </svg>
      {render_stage_badges(has_bare=False, has_ai=True, extra_pill="วาง PAT ด้วยคลิกขวา/Ctrl+V (ไม่ขึ้นตัวอักษร) · คนละชุดกับรหัสผ่าน SSH")}
    </div>
    """


def build_lab3_step9_stage():
    """Unused helper kept clean (LAB 3 step 9 now uses real JupyterLab + PowerShell GIFs)."""
    return ""


def build_lab3_verify_stage():
    """MUST 14 / B3_gyolo SHOULD #2: Visual sprite diagram (vault + 5 file sprites + barred CSV/pkl | album + commit chain)"""
    kept = [
        (".gitignore", "sp-file-gitignore", 64, 246),
        ("README.md", "sp-file-readme", 232, 246),
        ("make_data.py", "sp-file-py", 400, 246),
        ("result.txt", "sp-file-result", 148, 344),
        ("train.py", "sp-file-py", 316, 344),
    ]
    kept_html = "".join(
        f'<div style="position:absolute;left:{x}px;top:{y}px;width:164px;display:flex;flex-direction:column;align-items:center">'
        f'  <div class="sp {sp}" style="width:52px;height:52px"></div>'
        f'  <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d;background:#e7f8ed;border:1.5px solid #15803d;border-radius:7px;padding:1px 8px;margin-top:3px;white-space:nowrap">✓ {esc(fn)}</div>'
        f'</div>'
        for fn, sp, x, y in kept
    )

    commits = [
        ("C5", "Put days_late back: accuracy returns to 0.880", True),
        ("C4", "Experiment: train without days_late", False),
        ("C3", "Ignore data and model files, track result", False),
        ("C2", "Add training script with fixed random_state", False),
        ("C1", "Initial commit", False),
    ]
    chain_html = []
    chain_arrows = []
    for i, (tag, msg, is_head) in enumerate(commits):
        y = 144 + i * 76
        bd = "var(--teal)" if is_head else "#cfd8e6"
        bg = "#f0fbfa" if is_head else "#ffffff"
        hd_pill = '<span class="ptr ptr-main" style="font-size:20px;padding:1px 9px;margin-left:auto">HEAD → main</span>' if is_head else ""
        chain_html.append(
            f'<div style="position:absolute;left:642px;top:{y}px;width:760px;height:58px;background:{bg};border:2.5px solid {bd};border-radius:12px;padding:0 14px;display:flex;align-items:center;gap:10px">'
            f'  <span class="pc-tag">{tag}</span>'
            f'  <span style="font-size:20px;font-weight:700;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.6">{esc(msg)}</span>'
            f'  {hd_pill}'
            f'</div>'
        )
        if i < 4:
            ay1 = y + 58
            ay2 = y + 74
            chain_arrows.append(
                f'<line x1="680" y1="{ay1}" x2="680" y2="{ay2-6}" stroke="#12305e" stroke-width="3"/>'
                f'<polygon points="680,{ay2} 674,{ay2-8} 686,{ay2-8}" fill="#12305e"/>'
            )

    return f"""
    <div class="scene-stage" data-scene="LAB3" data-step="L3_VERIFY">
      <div class="zone-wash wash-stage" style="left:24px;top:24px;width:568px;height:558px"></div>
      <div class="zone-wash wash-local" style="left:610px;top:24px;width:822px;height:558px"></div>

      <div class="zone-hd" style="left:32px;top:36px;width:552px">บน GitHub ต้องมีครบ 5 ไฟล์นี้เท่านั้น</div>
      <div class="sp sp-vault sp-abs" style="left:242px;top:88px;width:132px;height:132px"></div>
      {kept_html}

      <!-- Barred CSV & model.pkl with stop sprite -->
      <div style="position:absolute;left:44px;top:444px;width:528px;background:#fdf1f1;border:2px dashed #c92a2a;border-radius:13px;padding:8px 12px;display:flex;align-items:center;gap:12px">
        <div class="sp sp-stop" style="width:52px;height:52px;flex:none"></div>
        <div class="sp sp-file-csv" style="width:42px;height:42px;flex:none;opacity:0.45"></div>
        <div class="sp sp-file-pkl" style="width:42px;height:42px;flex:none;opacity:0.45"></div>
        <div style="font-size:20px;font-weight:700;color:#991b1b;line-height:1.55">
          ต้อง <b>ไม่มี</b> <code>complaints.csv</code>, <code>model.pkl</code>, <code>.ipynb_checkpoints/</code>
        </div>
      </div>

      <div class="sp sp-album sp-abs" style="left:642px;top:42px;width:86px;height:78px"></div>
      <div class="zone-hd" style="left:740px;top:58px;width:662px;text-align:left">สายประวัติ 5 Commits ตรงกับ <code>git log --oneline</code></div>
      {"".join(chain_html)}

      <div style="position:absolute;left:642px;top:528px;width:760px;font-size:20px;font-weight:700;color:var(--navy);text-align:center;line-height:1.6">
        ตรวจลำดับและข้อความ commit ทั้ง 5 รุ่น — รหัส hash ของแต่ละคนต่างกันได้
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {"".join(chain_arrows)}
      </svg>

      {render_stage_badges(has_bare=False, has_ai=True, extra_pill="รหัส commit ของแต่ละคนต่างกันได้")}
    </div>
    """


def build_lab3_submit_stage():
    """MUST 6: Visual artifact-first submission preview (NO 3-column numbered text boxes!)"""
    return f"""
    <div class="scene-stage" data-scene="LAB3" data-step="L3_SUBMIT">
      <!-- Left: Visual Private GitHub Repo Artifact -->
      <div class="zone-wash wash-stage" style="left:24px;top:20px;width:640px;height:446px"></div>
      <div style="position:absolute;left:46px;top:38px;width:596px;background:#ffffff;border:3px solid var(--teal);border-radius:16px;overflow:hidden;box-shadow:0 8px 20px rgba(15,143,140,0.12)">
        <div style="background:#0b1c38;color:#ffffff;padding:8px 16px;display:flex;align-items:center;justify-content:space-between">
          <span style="font-family:var(--mono);font-size:20px;font-weight:700;color:#99f6e4">github.com/&lt;user&gt;/complaint-urgency</span>
          <span style="background:#0f8f8c;color:#ffffff;padding:1px 12px;border-radius:999px;font-size:20px;font-weight:700;line-height:1.6">Private</span>
        </div>
        <div style="padding:14px 18px;display:flex;align-items:center;gap:18px">
          <div class="sp sp-vault" style="width:128px;height:128px;flex:none"></div>
          <div style="flex:1;display:flex;flex-direction:column;gap:8px">
            <div style="font-size:22px;font-weight:700;color:var(--navy);line-height:1.6">ลิงก์ Private Repository</div>
            <div style="display:flex;flex-wrap:wrap;gap:6px;font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d">
              <span style="background:#e7f8ed;border:1.5px solid #15803d;border-radius:7px;padding:1px 8px">.gitignore</span>
              <span style="background:#e7f8ed;border:1.5px solid #15803d;border-radius:7px;padding:1px 8px">README.md</span>
              <span style="background:#e7f8ed;border:1.5px solid #15803d;border-radius:7px;padding:1px 8px">make_data.py</span>
              <span style="background:#e7f8ed;border:1.5px solid #15803d;border-radius:7px;padding:1px 8px">result.txt</span>
              <span style="background:#e7f8ed;border:1.5px solid #15803d;border-radius:7px;padding:1px 8px">train.py</span>
            </div>
          </div>
        </div>
        <div style="background:#e3f5f4;padding:8px 18px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.6">
          ส่งลิงก์ตามวิธีเชิญที่ผู้สอนแจ้ง (ห้ามเปิด Public ถ้าไม่ได้สั่ง)
        </div>
      </div>

      <!-- Top-Right: Privacy note above Terminal + Visual Terminal Screenshot Artifact -->
      <div style="position:absolute;left:692px;top:16px;width:740px;background:#fff4e5;border:2px solid #e87f1c;border-radius:10px;padding:4px 14px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">
        ปิดชื่อบัญชี / URL ก่อนส่ง · ตัวอย่าง 3 จาก 5 บรรทัด — ภาพส่งจริงต้องเห็นครบ 5 · รหัสของแต่ละคนต่างกัน
      </div>
      <div style="position:absolute;left:692px;top:98px;width:740px;background:#112035;border:3px solid var(--navy);border-radius:16px;overflow:hidden;box-shadow:0 8px 20px rgba(18,48,94,0.14)">
        <div class="mt-bar">
          <span class="mt-dots"><i></i><i></i><i></i></span>
          <span class="mt-title">ภาพผล git log --oneline (ตัวอย่าง LAB 3)</span>
          <span class="mt-ref">คัดย่อ</span>
        </div>
        <div style="padding:9px 14px;font-family:var(--mono);font-size:20px;line-height:1.35;letter-spacing:-0.04em;color:#e6eefc">
          <div style="color:#5eead4;margin-bottom:2px">$ git log --oneline</div>
          <div style="color:#86efac">9348b24 (HEAD -&gt; main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880</div>
          <div style="color:#cbd5e1">02760e5 Experiment: train without days_late</div>
          <div style="color:#cbd5e1">b0c6c3e Ignore data and model files, track result</div>
        </div>
      </div>

      <!-- Bottom-Right: Visual 2-Question Answer Sheet Artifact -->
      <div style="position:absolute;left:692px;top:314px;width:740px;background:#fffaf0;border:3px solid #d97706;border-radius:16px;padding:12px 18px;display:flex;align-items:center;gap:16px;box-shadow:0 6px 16px rgba(217,119,6,0.12)">
        <div class="sp sp-file-result" style="width:94px;height:106px;flex:none"></div>
        <div style="flex:1;min-width:0">
          <div style="font-size:22px;font-weight:700;color:#9a3412;line-height:1.6">กระดาษคำตอบสั้น 2 ข้อ</div>
          <div style="font-size:20px;font-weight:700;color:var(--ink);line-height:1.6;margin-top:2px">
            (ก) ทำไม <code>model.pkl</code> ไม่ควรอยู่ใน Git?<br>
            (ข) เพื่อนรัน <code>train.py</code> ได้ <code>0.880</code> เท่ากันแปลว่าอะไร?
          </div>
        </div>
      </div>

      <!-- Bottom: PAT & Privacy Warning Banner -->
      <div style="position:absolute;left:24px;top:486px;width:1408px;background:#fdecec;border:2.5px solid #c92a2a;border-radius:14px;padding:10px 22px;display:flex;align-items:center;justify-content:center;gap:14px">
        <div class="sp sp-stop" style="width:46px;height:46px;flex:none"></div>
        <span style="font-size:20px;font-weight:700;color:#991b1b;line-height:1.6">ไม่ขอภาพ token และตรวจทุกภาพก่อนส่งว่าไม่มี PAT หรือข้อมูลส่วนตัวหลุดติดไป</span>
      </div>
      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """


def build_lab3_cleanup_stage():
    """MUST 3 & MUST 6: Pure commands inside terminal box (no Thai comment after exit!), all fonts >= 20px"""
    return f"""
    <div class="scene-stage" data-scene="LAB3" data-step="L3_CLEANUP">
      <div class="zone-wash wash-local" style="left:36px;top:30px;width:668px;height:536px"></div>
      <div class="zone-wash wash-wd"    style="left:752px;top:30px;width:668px;height:536px"></div>

      <!-- Left: Local devtools cache cleared + SSH exit -->
      <div class="zone-hd" style="left:48px;top:44px;width:644px">ฝั่งเครื่อง devtools — ล้าง cache ชั่วคราว (4 ชม.)</div>
      <div class="sp sp-laptop sp-abs" style="left:92px;top:114px;width:176px;height:126px"></div>
      <div style="position:absolute;left:292px;top:114px;width:380px;background:#eef3fa;border:2.5px solid var(--navy);border-radius:14px;padding:10px 14px;text-align:center">
        <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">หน่วยความจำ cache 4 ชม.</div>
        <div style="margin-top:6px;height:16px;border-radius:8px;background:#cbd5e1;overflow:hidden">
          <div style="width:12%;height:100%;background:var(--teal)"></div>
        </div>
        <div style="margin-top:6px;font-size:20px;font-weight:700;color:#0b6e6c;line-height:1.6">ล้างทันที · token บน GitHub ยังอยู่</div>
      </div>

      <div class="f-code-box" style="position:absolute;left:78px;top:284px;width:584px;font-size:21px">
        <div>$ git credential-cache exit</div>
        <div style="color:#94a3b8;margin-top:4px">$ exit</div>
      </div>

      <div style="position:absolute;left:78px;top:412px;width:584px;font-size:20px;font-weight:700;color:#243347;text-align:center;line-height:1.6">
        ล้าง cache ให้ Git ลืมรหัสในเครื่อง (ไม่เพิกถอนบน GitHub)<br>แล้วพิมพ์ <code>exit</code> ออกจาก SSH session เมื่อจบคาบ
      </div>

      <!-- Right: GitHub Revoke / Delete Token -->
      <div class="zone-hd" style="left:764px;top:44px;width:644px;color:#991b1b">ฝั่ง GitHub — เพิกถอน token ถาวร (Delete)</div>
      <div class="sp sp-vault sp-abs" style="left:814px;top:110px;width:142px;height:142px"></div>
      <div class="sp sp-stop sp-abs"  style="left:980px;top:134px;width:92px;height:92px"></div>
      <div style="position:absolute;left:1092px;top:128px;width:296px;background:#fdf1f1;border:2.5px solid #c92a2a;border-radius:14px;padding:12px 14px;text-align:center">
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#991b1b;text-decoration:line-through">devtools-mlops</div>
        <div style="margin-top:6px;font-size:20px;font-weight:700;color:#991b1b;line-height:1.6">ยกเลิกสิทธิ์ถาวรทันที</div>
      </div>

      <div style="position:absolute;left:792px;top:284px;width:588px;background:#fdecec;border:2.5px solid #c92a2a;border-radius:12px;padding:12px 16px;font-size:20px;font-weight:700;color:#991b1b;text-align:center;line-height:1.6">
        Settings → Developer settings → Tokens (classic) → Delete
      </div>

      <div style="position:absolute;left:792px;top:412px;width:588px;font-size:20px;font-weight:700;color:#243347;text-align:center;line-height:1.6">
        เก็บไว้ใช้ต่อ Week 03 ได้ (ตรวจ Note ก่อนลบ)<br><span style="color:#991b1b">หาก token หลุดบนจอ/ไฟล์: กด Delete ทันที!</span>
      </div>

      {render_stage_badges(has_bare=False, has_ai=True)}
    </div>
    """


def build_closing_answer1_stage():
    """MUST 2, MUST 3, MUST 6: Accurate C3/C4/C5 diff order, separate -/+ lines, all fonts >= 20px"""
    def xp(v):
        return 56 + ((v - 0.84) / 0.06) * 480

    grid = []
    for v in (0.84, 0.86, 0.88, 0.90):
        x = xp(v)
        grid.append(f'<line x1="{x:.1f}" y1="20" x2="{x:.1f}" y2="170" stroke="#e2e8f0" stroke-width="1.5"/>')
        grid.append(f'<text x="{x:.1f}" y="196" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#475569">{v:.2f}</text>')

    return f"""
    <div class="scene-stage" data-scene="CLOSE" data-step="ANS1">
      <!-- Left: Mini Accuracy Plot (Scene F summary) -->
      <div class="f-panel" style="left:28px;top:18px;width:624px;height:292px;border-color:var(--teal);padding:12px 16px">
        <div class="f-panel-hd" style="margin-bottom:4px">
          <span style="color:var(--teal-dark)">คำตอบข้อ 1 · ตัวเลขไหนคือของจริง?</span>
          <span style="font-size:20px;color:#15803d">ฐาน = 0.880</span>
        </div>
        <svg viewBox="0 0 580 212" width="580" height="212" style="display:block">
          {"".join(grid)}
          <line x1="56" y1="170" x2="536" y2="170" stroke="#64748b" stroke-width="2"/>
          <circle cx="{xp(0.890):.1f}" cy="42" r="9" fill="#d97706" stroke="#fff" stroke-width="2"/>
          <text x="{xp(0.890)-14:.1f}" y="49" text-anchor="end" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">ไม่ตั้ง seed: 0.890</text>
          <circle cx="{xp(0.885):.1f}" cy="80" r="9" fill="#d97706" stroke="#fff" stroke-width="2"/>
          <text x="{xp(0.885)-14:.1f}" y="87" text-anchor="end" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">ไม่ตั้ง seed: 0.885</text>
          <circle cx="{xp(0.880):.1f}" cy="118" r="11" fill="#15803d" stroke="#fff" stroke-width="2.5"/>
          <text x="{xp(0.880)-16:.1f}" y="125" text-anchor="end" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#15803d">seed=42: 0.880</text>
          <circle cx="{xp(0.858):.1f}" cy="154" r="10" fill="#c92a2a" stroke="#fff" stroke-width="2"/>
          <text x="{xp(0.858)+15:.1f}" y="161" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#991b1b">ตัด days_late: 0.858</text>
        </svg>
      </div>

      <!-- Right: Extra Question from LAB 3 (accurate C3->C4->C5 evidence order!) -->
      <div class="f-panel" style="left:668px;top:18px;width:760px;height:292px;border-color:var(--amber-bright);padding:12px 16px">
        <div class="f-panel-hd" style="margin-bottom:4px">
          <span style="color:#b45309">คำถามเพิ่มจาก LAB 3 · ทำไมผลตกจาก 0.880 → 0.858?</span>
        </div>
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:6px">
          <div style="flex:1;background:#e7f8ed;border:2.5px solid #15803d;border-radius:12px;padding:6px 10px;text-align:center">
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d">C3 (da3d5ae)</div>
            <div style="font-family:var(--mono);font-size:22px;font-weight:700;color:#15803d">0.880</div>
            <div style="font-size:20px;font-weight:700;color:#334e70;line-height:1.6">มี days_late</div>
          </div>
          <div style="font-size:24px;font-weight:700;color:#b45309">←</div>
          <div style="flex:1;background:#fff4e5;border:2.5px solid #e87f1c;border-radius:12px;padding:6px 10px;text-align:center">
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#9a3412">C4 (ef030d6)</div>
            <div style="font-family:var(--mono);font-size:22px;font-weight:700;color:#c92a2a">0.858</div>
            <div style="font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">ตัด days_late</div>
          </div>
          <div style="font-size:24px;font-weight:700;color:var(--navy)">←</div>
          <div style="flex:1;background:#eef3fa;border:2.5px solid var(--navy);border-radius:12px;padding:6px 10px;text-align:center">
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy)">C5 (35cc479)</div>
            <div style="font-family:var(--mono);font-size:22px;font-weight:700;color:#0b6e6c">0.880</div>
            <div style="font-size:20px;font-weight:700;color:#334e70;line-height:1.6">คืน days_late</div>
          </div>
        </div>
        <div style="margin-top:8px;background:#fff8ee;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#9a3412;text-align:center;line-height:1.5">
          ที่ C3 ก่อน add ใช้ <code>git diff</code> เห็นตัด <code>days_late</code> · หลัง add ตรวจ <code>--staged</code> → บันทึก C4 · หลังบันทึกเทียบ <code>result.txt</code> (รหัส LAB ต่างจากตัวอย่างทฤษฎีนี้)
        </div>
      </div>

      <div class="mini-term" style="left:28px;top:324px;width:1400px;height:278px">
        <div class="mt-bar">
          <span class="mt-dots"><i></i><i></i><i></i></span>
          <span class="mt-title">หลักฐานรอบทฤษฎีที่ C5 (HEAD) · git log --oneline และ git diff HEAD~1 HEAD -- result.txt</span>
          <span class="mt-ref">คัดย่อ</span>
        </div>
        <div class="mt-body compact" style="padding:6px 16px;line-height:1.3">
          <div><span class="mt-p">$</span> git log --oneline</div>
          <div class="mt-out"><span class="mt-ok">35cc479</span> (HEAD -&gt; main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
<span class="mt-hl">ef030d6</span> Experiment: train without days_late
da3d5ae Ignore data and model files, track result</div>
          <div style="margin-top:4px"><span class="mt-p">$</span> git diff HEAD~1 HEAD -- result.txt</div>
          <div class="mt-out"><span class="mt-err">-accuracy = 0.858</span>
<span class="mt-ok">+accuracy = 0.880</span></div>
        </div>
      </div>
      {render_stage_badges(has_bare=True, has_ai=False)}
    </div>
    """


def build_closing_answer23_stage():
    """MUST 2, MUST 14, MUST 6: Visual recovery flow with curved SVG arrows & all fonts >= 20px"""
    steps = [
        ("1. โค้ดอยู่ที่ Private Repo", "sp-vault", "5 commits · 5 ไฟล์บน origin\n(.gitignore, README, make_data, result, train)", 24),
        ("2. เครื่องเพื่อน / เครื่องใหม่", "sp-gpu", "ได้โค้ด กฎ และประวัติครบ\n(งานที่ยังไม่ push ไม่ตามมา)", 384),
        ("3. สร้างข้อมูลสมมติซ้ำ", "sp-file-csv", "รัน train.py ก่อนได้ Error\nรัน make_data.py ได้ 2,000 แถว", 744),
        ("4. เทรนซ้ำได้ 0.880 เดิม", "sp-file-result", "python train.py → 0.880\nตรงกับ result.txt ที่บันทึกไว้", 1104),
    ]
    nodes = []
    for hd, sp, desc, x in steps:
        nodes.append(
            f'<div style="position:absolute;left:{x}px;top:98px;width:328px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center">'
            f'  <div class="sp {sp}" style="width:132px;height:132px"></div>'
            f'  <div style="font-size:21px;font-weight:700;color:var(--navy);line-height:1.6">{esc(hd)}</div>'
            f'  <div style="font-size:20px;font-weight:600;color:#334e70;line-height:1.6;white-space:pre-line">{esc(desc)}</div>'
            f'</div>'
        )
    return f"""
    <div class="scene-stage" data-scene="CLOSE" data-step="ANS23">
      <div class="zone-wash wash-stage" style="left:16px;top:36px;width:1424px;height:412px"></div>
      {"".join(nodes)}
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {curved_arrow("M 262,144 C 314,90 364,90 416,144", "422,150 407,146 417,134", 340, 102, "git clone", "active-teal", pill_w=146)}
        {curved_arrow("M 622,144 C 674,90 724,90 776,144", "782,150 767,146 777,134", 700, 102, "make_data.py", "active-amber", pill_w=182)}
        {curved_arrow("M 982,144 C 1034,90 1084,90 1136,144", "1142,150 1127,146 1137,134", 1060, 102, "train.py", "active-teal", pill_w=136)}
      </svg>
      <div style="position:absolute;left:16px;top:468px;width:1424px;background:#fff4e5;border:2.5px solid #e87f1c;border-radius:14px;padding:12px 24px;font-size:20px;font-weight:700;color:#9a3412;text-align:center;line-height:1.6">
        ขอบเขตที่ต้องจำ: Git กู้ได้เฉพาะสิ่งที่ <b>commit + push</b> ไว้แล้ว — ข้อมูลจริงขนาดใหญ่และโมเดลเก็บนอก Git (เรียน DVC ท้ายเทอม)
      </div>
      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """
