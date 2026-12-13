"""ฉากชุดต้น: ข้อมูล complaints.csv, ฉาก F (5 เฟรม + w_run), ฉาก A (4 เฟรม), ฉาก B (17 เฟรม), อ่าน Commit (2 หน้า)"""
from assets_loader import esc


def render_stage_badges(has_bare=True, has_ai=True, extra_pill=None):
    pills = []
    if extra_pill:
        pills.append(f'<span class="meta-pill warn">{esc(extra_pill)}</span>')
    if has_bare:
        pills.append('<span class="meta-pill bare">จำลอง GitHub ด้วย bare repo ใน devtools</span>')
    if has_ai:
        pills.append('<span class="meta-pill ai">ภาพประกอบสร้างด้วย AI</span>')
    if not pills:
        return ""
    return '<div class="stage-meta" data-anchor="stage-meta">' + "".join(pills) + "</div>"


def curved_arrow(path_d, tip_pts, label_x, label_y, label_txt, state_cls, pill_w=132):
    if state_cls == "active-teal":
        stroke, fill, sw, dash = "#0f8f8c", "#0f8f8c", 4.5, ""
        p_bg, p_fg, p_bd = "#0f8f8c", "#ffffff", "#0b6e6c"
    elif state_cls == "active-amber":
        stroke, fill, sw, dash = "#d97706", "#d97706", 4.5, ""
        p_bg, p_fg, p_bd = "#d97706", "#ffffff", "#b45309"
    elif state_cls == "active-purple":
        stroke, fill, sw, dash = "#6d4bb3", "#6d4bb3", 4.5, ""
        p_bg, p_fg, p_bd = "#6d4bb3", "#ffffff", "#53388d"
    elif state_cls == "active-red":
        stroke, fill, sw, dash = "#c92a2a", "#c92a2a", 4.5, 'stroke-dasharray="7 5"'
        p_bg, p_fg, p_bd = "#c92a2a", "#ffffff", "#991b1b"
    else:
        stroke, fill, sw, dash = "#b8c4d4", "#b8c4d4", 2.5, 'stroke-dasharray="6 5"'
        p_bg, p_fg, p_bd = "#f2efe6", "#5b6d82", "#d5dce5"
    pill_w = max(pill_w, len(label_txt) * 13 + 26)
    px = label_x - pill_w / 2
    py = label_y - 18
    return (
        f'<g class="flow-arrow {state_cls}">'
        f'  <path d="{path_d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" {dash}/>'
        f'  <polygon points="{tip_pts}" fill="{fill}"/>'
        f'  <rect x="{px:.1f}" y="{py:.1f}" width="{pill_w}" height="36" rx="18" fill="{p_bg}" stroke="{p_bd}" stroke-width="1.5"/>'
        f'  <text x="{label_x}" y="{label_y + 7}" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="{p_fg}">{esc(label_txt)}</text>'
        f'</g>'
    )


# ==================================================================
# 1. Dataset Visual Pipeline: complaints.csv (S04) — Complaint Card -> 6 Feature Tags -> Target (NO table, NO fabricated rows!)
# ==================================================================
def build_dataset_stage():
    features = [
        ("order_value",     "มูลค่าคำสั่งซื้อ (บาท)",        False),
        ("days_late",       "จำนวนวันที่ส่งช้า · ทดลองตัดใน LAB 3", True),
        ("prev_complaints", "จำนวนครั้งที่เคยร้องเรียน",     False),
        ("contact_count",   "จำนวนครั้งที่ติดต่อเรื่องนี้",    False),
        ("message_length",  "ความยาวข้อความ (ตัวอักษร)",     False),
        ("is_vip",          "สถานะลูกค้า VIP (0 หรือ 1)",     False),
    ]
    feat_cards = []
    for cname, cth, is_hi in features:
        bd = "#e87f1c" if is_hi else "#cbd5e1"
        bg = "#fff7ed" if is_hi else "#ffffff"
        tag_bg = "#e87f1c" if is_hi else "#12305e"
        th_col = "#9a3412" if is_hi else "#334e70"
        feat_cards.append(
            f'<div style="border:2.5px solid {bd};border-radius:12px;background:{bg};padding:7px 14px;display:flex;align-items:center;gap:12px;box-shadow:0 3px 8px rgba(18,48,94,0.05)">'
            f'  <span style="background:{tag_bg};color:#ffffff;padding:2px 11px;border-radius:8px;font-family:var(--mono);font-size:20px;font-weight:700;white-space:nowrap">{esc(cname)}</span>'
            f'  <span style="font-size:20px;font-weight:700;color:{th_col};line-height:1.6">{esc(cth)}</span>'
            f'</div>'
        )

    return f"""
    <div class="scene-stage" data-scene="DATA" data-step="S04">
      <div class="zone-wash wash-wd"    style="left:16px;top:20px;width:302px;height:568px"></div>
      <div class="zone-wash wash-stage" style="left:336px;top:20px;width:746px;height:568px"></div>
      <div class="zone-wash wash-local" style="left:1100px;top:20px;width:340px;height:568px"></div>

      <!-- Left: Single Complaint Card + CSV Source -->
      <div class="zone-hd" style="left:24px;top:30px;width:286px">คำร้องลูกค้า 1 ใบ</div>
      <div class="sp sp-envelope sp-abs" style="left:82px;top:76px;width:170px;height:146px"></div>
      <div class="sp sp-file-csv sp-abs" style="left:108px;top:234px;width:118px;height:132px"></div>
      <div style="position:absolute;left:24px;top:372px;width:286px;text-align:center;font-family:var(--mono);font-size:22px;font-weight:700;color:var(--navy)">complaints.csv</div>
      <div style="position:absolute;left:32px;top:412px;width:270px;background:#ffffff;border:2px solid #dfd8c8;border-radius:12px;padding:10px 12px;font-size:20px;line-height:1.6;color:var(--ink);text-align:center">
        <b>2,000 แถว</b> · <code>SEED=2569</code><br>
        <span style="color:#0b6e6c;font-weight:700">จาก make_data.py</span>
      </div>

      <!-- Center: 6 Feature Tags from One Complaint + Separate Leakage Warning -->
      <div class="zone-hd" style="left:354px;top:30px;width:710px;text-align:left">6 Feature ที่ดึงจากคำร้องแต่ละใบเข้าสู่โมเดล (เน้น <code>days_late</code>)</div>
      <div style="position:absolute;left:354px;top:78px;width:710px;display:flex;flex-direction:column;gap:8px">
        {"".join(feat_cards)}
      </div>

      <div style="position:absolute;left:354px;top:454px;width:710px;background:#fdf1f1;border:2.5px dashed #c92a2a;border-radius:14px;padding:8px 14px;display:flex;align-items:center;gap:14px">
        <div class="sp sp-stop" style="width:58px;height:58px;flex:none"></div>
        <div style="flex:1;min-width:0">
          <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#991b1b;text-decoration:line-through">refund_approved</div>
          <div style="font-size:20px;font-weight:700;color:#7f1d1d;line-height:1.6">ไม่ใช้ในสัปดาห์นี้ — กรอกหลังจัดเร่งด่วนแล้ว (ระวัง data leakage)</div>
        </div>
      </div>

      <!-- Right: Model & Target -->
      <div class="zone-hd" style="left:1110px;top:30px;width:320px">เป้าหมายทำนาย (Target)</div>
      <div style="position:absolute;left:1120px;top:82px;width:300px;background:#0f8f8c;color:#ffffff;border-radius:18px;padding:18px 16px;box-shadow:0 8px 20px rgba(15,143,140,0.22);text-align:center">
        <div style="font-family:var(--mono);font-size:32px;font-weight:700">urgent</div>
        <div style="font-size:20px;margin-top:6px;line-height:1.6"><b>1</b> = เร่งด่วน · <b>0</b> = ปกติ</div>
        <div style="margin-top:12px;background:rgba(255,255,255,0.18);border-radius:12px;padding:10px">
          <div style="font-size:20px;color:#ccfbf1;font-weight:700;line-height:1.6">สัดส่วนคำร้องเร่งด่วน</div>
          <div style="font-family:var(--mono);font-size:40px;font-weight:700;margin-top:2px">23.1%</div>
        </div>
      </div>

      <div style="position:absolute;left:1120px;top:362px;width:300px;background:#ffffff;border:2px solid #cfd8e6;border-radius:14px;padding:10px 14px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6;text-align:center">
        <code>LogisticRegression</code><br>
        <span style="color:#0b6e6c">Train 80% (1,600)<br>Test 20% (400)</span>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <path d="M 270,150 L 344,150" stroke="#0f8f8c" stroke-width="4"/>
        <polygon points="352,150 338,143 338,157" fill="#0f8f8c"/>
        <path d="M 1068,218 L 1110,218" stroke="#0f8f8c" stroke-width="4"/>
        <polygon points="1118,218 1104,211 1104,225" fill="#0f8f8c"/>
      </svg>

      {render_stage_badges(has_bare=False, has_ai=True)}
    </div>
    """


# ==================================================================
# 2. Scene F — Reproducibility (5 fixed frames F01..F05 + w_run)
# ==================================================================
def build_scene_f_stage(step):
    assert step in ("F01", "F02", "F03", "F04", "F05")

    def x_acc(v):
        return 70 + ((v - 0.84) / 0.08) * 510

    # Fixed 80/20 split bar with sample envelope marks (changes when random, locks when seed=42)
    split_patterns = {
        "F01": None,
        "F02": [0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0],
        "F03": [1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        "F04": [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0],
        "F05": [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0],
    }
    pat = split_patterns[step]
    locked = step in ("F04", "F05")

    if pat is None:
        split_svg = (
            '<rect x="16" y="22" width="598" height="48" rx="10" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/>'
            '<text x="315" y="53" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#475569">เตรียม complaints.csv 2,000 แถว (ยังไม่แบ่ง train/test)</text>'
        )
        split_sub = "SEED = 2569 (2,000 แถว)"
    else:
        cells = []
        for idx, is_test in enumerate(pat):
            cx = 20 + idx * 29.5
            fill = "#e87f1c" if (is_test and not locked) else ("#0f8f8c" if is_test else "#cbd5e1")
            cells.append(f'<rect x="{cx:.1f}" y="20" width="26" height="44" rx="5" fill="{fill}"/>')
        badge_col = "#15803d" if locked else "#b45309"
        badge_txt = "ล็อกชุดทดสอบ 400 แถวเดิม (random_state=42)" if locked else (
            "สุ่มเลือก 400 แถวรอบที่ 1 (ไม่ตั้ง seed)" if step == "F02" else "สุ่มเลือก 400 แถวใหม่รอบที่ 2 (สมาชิกเปลี่ยน!)"
        )
        split_svg = "".join(cells) + (
            f'<text x="20" y="96" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="{badge_col}">{esc(badge_txt)}</text>'
        )
        split_sub = "แถบสี = Test 20% (400 แถว)"

    # Plot dots (fixed axis 0.84 -> 0.92 across ALL 5 frames)
    grid_lines = []
    for g in range(9):
        v = 0.84 + g * 0.01
        gx = x_acc(v)
        grid_lines.append(f'<line x1="{gx:.1f}" y1="24" x2="{gx:.1f}" y2="234" stroke="#e2e8f0" stroke-width="1.5"/>')
        if g % 2 == 0:
            grid_lines.append(
                f'<text x="{gx:.1f}" y="264" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#475569">{v:.2f}</text>'
            )

    dots = []
    if step in ("F02", "F03", "F04", "F05"):
        # Dot 1: 0.890 (internal ref: L120)
        op = "0.38" if locked else "1"
        cx = x_acc(0.890)
        dots.append(
            f'<g opacity="{op}"><circle cx="{cx:.1f}" cy="60" r="12" fill="#d97706" stroke="#ffffff" stroke-width="3"/>'
            f'<text x="{cx - 18:.1f}" y="67" text-anchor="end" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">รอบ 1: 0.890</text></g>'
        )
    if step in ("F03", "F04", "F05"):
        # Dot 2: 0.885 (internal ref: L132)
        op = "0.38" if locked else "1"
        cx = x_acc(0.885)
        dots.append(
            f'<g opacity="{op}"><circle cx="{cx:.1f}" cy="108" r="12" fill="#d97706" stroke="#ffffff" stroke-width="3"/>'
            f'<text x="{cx - 18:.1f}" y="115" text-anchor="end" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#b45309">รอบ 2: 0.885</text></g>'
        )
    if step in ("F04", "F05"):
        # Dot 3: 0.880 (internal ref: L147)
        cx = x_acc(0.880)
        dots.append(
            f'<line x1="{cx:.1f}" y1="138" x2="{cx:.1f}" y2="232" stroke="#15803d" stroke-width="2.5" stroke-dasharray="5 5"/>'
            f'<circle cx="{cx:.1f}" cy="162" r="13" fill="#15803d" stroke="#ffffff" stroke-width="3"/>'
            f'<text x="{cx + 18:.1f}" y="169" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#15803d">seed=42 · รอบ 1: 0.880</text>'
        )
    if step == "F05":
        # Dot 4: 0.880 (internal ref: L158)
        cx = x_acc(0.880)
        dots.append(
            f'<circle cx="{cx:.1f}" cy="206" r="13" fill="#0f8f8c" stroke="#ffffff" stroke-width="3"/>'
            f'<text x="{cx + 18:.1f}" y="213" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#0b6e6c">seed=42 · รอบ 2: 0.880</text>'
        )

    # Left terminal & code panel (pure commands + real verbatim stdout only; MUST 3: no synthetic '...' on warning!)
    code_line = (
        'train_test_split(X, y, test_size=0.2<span class="f-code-hl">, random_state=42</span>)'
        if locked
        else 'train_test_split(X, y, test_size=0.2)'
    )
    if step == "F05":
        # L148-160: separate python train.py and cat result.txt, both print accuracy = 0.880
        term_body_html = (
            '<div class="mt-cmd"><span class="mt-p">$</span> python train.py</div>'
            '<div class="mt-out"><span class="mt-ok">accuracy = 0.880</span></div>'
            '<div class="mt-cmd"><span class="mt-p">$</span> cat result.txt</div>'
            '<div class="mt-out"><span class="mt-ok">accuracy = 0.880</span></div>'
        )
        t_ref = "คัดย่อ"
        term_h = 166
        term_top = 418
    else:
        term_map = {
            "F01": ("$ python make_data.py", "saved complaints.csv  rows=2000  urgent=23.1%", "ผลรันจริง"),
            "F02": ("$ python train.py", '<span class="mt-hl">accuracy = 0.890</span>', "คัดย่อ"),
            "F03": ("$ python train.py", '<span class="mt-hl">accuracy = 0.885</span>', "คัดย่อ"),
            "F04": ("$ python train.py", '<span class="mt-ok">accuracy = 0.880</span>', "คัดย่อ"),
        }
        t_cmd, t_out, t_ref = term_map[step]
        term_body_html = (
            f'<div class="mt-cmd"><span class="mt-p">$</span> {esc(t_cmd[2:])}</div>'
            f'<div class="mt-out">{t_out}</div>'
        )
        term_h = 124
        term_top = 446

    res_sprite = (
        '<div class="sp sp-file-result sp-abs" style="left:552px;top:92px;width:94px;height:106px"></div>'
        '<div style="position:absolute;left:532px;top:202px;width:136px;text-align:center;font-family:var(--mono);font-size:20px;font-weight:700;color:#15803d">result.txt</div>'
        if step == "F05"
        else ""
    )

    warn_note = (
        '<div class="f-warn-chip" style="position:absolute;left:44px;top:364px">ผลเต็มมี ConvergenceWarning ก่อนบรรทัด accuracy</div>'
        if step != "F01"
        else '<div class="f-warn-chip" style="position:absolute;left:44px;top:364px;background:#e3f5f4;border-color:#0f8f8c;color:#0b6e6c">SEED = 2569 สร้างตารางเดิมทุกเครื่อง</div>'
    )

    return f"""
    <div class="scene-stage scene-f" data-scene="F" data-step="{step}">
      <div class="zone-wash wash-wd" style="left:18px;top:20px;width:676px;height:570px"></div>
      <div class="zone-wash wash-stage" style="left:712px;top:20px;width:726px;height:570px"></div>

      <!-- Left: Laptop + Files + Code + Terminal -->
      <div class="sp sp-laptop sp-abs"   style="left:46px;top:76px;width:162px;height:112px"></div>
      <div class="sp sp-file-py sp-abs"  style="left:238px;top:92px;width:92px;height:106px"></div>
      <div style="position:absolute;left:206px;top:202px;width:156px;text-align:center;font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy)">{"make_data.py" if step == "F01" else "train.py"}</div>
      <div class="sp sp-file-csv sp-abs" style="left:392px;top:92px;width:96px;height:106px"></div>
      <div style="position:absolute;left:350px;top:202px;width:182px;text-align:center;font-family:var(--mono);font-size:20px;font-weight:700;color:#b45309">complaints.csv</div>
      {res_sprite}

      <div class="machine-pill" style="left:36px;top:28px"><span class="mp-dot"></span>เครื่องนักศึกษา (<code>devtools</code>)</div>

      <div class="f-code-box" style="position:absolute;left:44px;top:248px;width:624px">
        <div style="font-size:20px;color:#7ee3dc;margin-bottom:2px">{"# make_data.py" if step == "F01" else "# train.py บรรทัดที่ 14"}</div>
        <div>{"N_ROWS = 2000  ;  SEED = 2569" if step == "F01" else code_line}</div>
      </div>

      {warn_note}

      <div class="mini-term" style="left:44px;top:{term_top}px;width:624px;height:{term_h}px">
        <div class="mt-bar">
          <span class="mt-dots"><i></i><i></i><i></i></span>
          <span class="mt-title">ผลรันจริงใน devtools</span>
          <span class="mt-ref">{esc(t_ref)}</span>
        </div>
        <div class="mt-body compact">
          {term_body_html}
        </div>
      </div>

      <!-- Right Top: 80/20 Split Bar -->
      <div class="f-panel" style="left:734px;top:36px;width:682px;height:184px">
        <div class="f-panel-hd">
          <span>การแบ่งข้อมูล Train 80% / Test 20%</span>
          <span style="font-size:20px;color:var(--muted)">{esc(split_sub)}</span>
        </div>
        <svg viewBox="0 0 630 108" width="630" height="108" style="display:block">
          {split_svg}
        </svg>
      </div>

      <!-- Right Bottom: Accuracy Plot (fixed scale 0.84 - 0.92) -->
      <div class="f-panel" style="left:734px;top:234px;width:682px;height:340px">
        <div class="f-panel-hd">
          <span>ค่า accuracy บนแกนคงที่ (0.84 – 0.92)</span>
          <span style="font-family:var(--mono);font-size:20px;color:#0b6e6c">{"ล็อกแล้ว: 0.880" if locked else "ยังไม่ล็อก seed"}</span>
        </div>
        <svg viewBox="0 0 640 282" width="640" height="282" style="display:block">
          {"".join(grid_lines)}
          <line x1="70" y1="234" x2="580" y2="234" stroke="#64748b" stroke-width="2.5"/>
          {"".join(dots)}
        </svg>
      </div>

      {render_stage_badges(has_bare=False, has_ai=True)}
    </div>
    """


def build_w_run_stage():
    grid = []
    for g in range(9):
        v = 0.84 + g * 0.01
        x = 60 + ((v - 0.84) / 0.08) * 520
        grid.append(f'<line x1="{x:.1f}" y1="20" x2="{x:.1f}" y2="306" stroke="#e2e8f0" stroke-width="1.5"/>')
        if g % 2 == 0:
            grid.append(
                f'<text x="{x:.1f}" y="336" text-anchor="middle" font-family="NotoMonoEmbed,monospace" font-size="20" font-weight="700" fill="#475569">{v:.2f}</text>'
            )
    return f"""
    <div class="scene-stage widget-stage" id="w-run" data-scene="F" data-step="W_RUN">
      <div class="wg-col wg-left">
        <pre class="wg-code">X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2<span class="seed-part">, random_state=42</span>
)</pre>
        <div class="wg-btns">
          <button class="wbtn" type="button" data-a="run">▶ เล่นผลที่บันทึกไว้ (python train.py)</button>
          <button class="wbtn alt" type="button" data-a="seed">เพิ่ม random_state=42</button>
          <button class="wbtn alt" type="button" data-a="reset">เริ่มใหม่</button>
        </div>
        <div style="font-size:20px;font-weight:700;color:#4b5d73;line-height:1.6">ผลรันจริงจาก devtools (คัดเฉพาะบรรทัด accuracy) — กดปุ่มด้านบนเพื่อเล่นทีละรอบ</div>
        <pre class="wg-term"></pre>
      </div>
      <div class="wg-col wg-right">
        <div class="wg-plot-box">
          <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">ผล accuracy ที่บันทึกไว้จริงใน devtools (0.890, 0.885 และ 0.880)</div>
          <svg viewBox="0 0 640 356" width="640" height="356" style="width:100%;height:auto;display:block">
            {"".join(grid)}
            <line x1="60" y1="306" x2="580" y2="306" stroke="#64748b" stroke-width="2.5"/>
            <g class="pts"></g>
          </svg>
        </div>
        <div class="wg-msg"></div>
      </div>
      {render_stage_badges(has_bare=False, has_ai=False, extra_pill="เล่นผลที่บันทึกไว้จริงใน devtools")}
    </div>
    """


# ==================================================================
# 3. Scene A — Two Starting Paths (init vs clone: A01..A04)
# ==================================================================
def build_scene_a_stage(step):
    assert step in ("A01", "A02", "A03", "A04")
    top_dim = step in ("A03", "A04")
    bot_dim = step in ("A01", "A02")

    top_op = "opacity:0.35;" if top_dim else ""
    bot_op = "opacity:0.28;" if bot_dim else ""

    # Top track: Separate demo (git init -b master)
    git_badge_top = (
        '<div style="position:absolute;left:510px;top:140px;background:#fef3c7;border:2px solid #d97706;border-radius:10px;padding:6px 14px;font-family:var(--mono);font-size:20px;font-weight:700;color:#92400e;line-height:1.5">'
        '.git/ · branch master<br><span>No commits yet</span></div>'
        if step in ("A02", "A03", "A04")
        else '<div style="position:absolute;left:510px;top:146px;background:#f1f5f9;border:2px dashed #94a3b8;border-radius:10px;padding:8px 14px;font-size:20px;font-weight:700;color:#64748b;line-height:1.6">ยังไม่มี .git และยังไม่เชื่อมปลายทาง</div>'
    )

    # Bottom track: LAB repo (C1 on remote -> git clone)
    bot_left = (
        '<div class="sp sp-laptop sp-abs" style="left:60px;top:384px;width:144px;height:100px"></div>'
        '<div class="sp sp-file-readme sp-abs" style="left:238px;top:392px;width:68px;height:76px"></div>'
        '<div style="position:absolute;left:208px;top:470px;width:132px;text-align:center;font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy)">README.md</div>'
        '<div style="position:absolute;left:354px;top:388px;background:#e7f8ed;border:2px solid #15803d;border-radius:12px;padding:9px 15px;font-family:var(--mono);font-size:20px;font-weight:700;color:#14532d;line-height:1.55">'
        'C1 0a2f7fc · HEAD → main<br><span style="color:#6d4bb3">origin/main</span> · ผูก <b>origin</b> อัตโนมัติ</div>'
        if step == "A04"
        else '<div class="sp sp-laptop sp-abs" style="left:60px;top:384px;width:144px;height:100px"></div>'
             '<div style="position:absolute;left:236px;top:414px;background:#f8fafc;border:2px dashed #94a3b8;border-radius:12px;padding:10px 18px;font-size:20px;font-weight:700;color:#64748b;line-height:1.6">ยังไม่มีโฟลเดอร์ complaint-urgency ในเครื่อง</div>'
    )

    svg_a = ""
    if step == "A04":
        svg_a = f"""
        <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
          {curved_arrow("M 1094,432 C 970,368 830,368 740,420", "732,424 748,423 742,411", 914, 378, "git clone", "active-teal", pill_w=148)}
        </svg>
        """
    elif step == "A02":
        svg_a = f"""
        <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
          <line x1="774" y1="184" x2="1084" y2="184" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="8 8"/>
          <rect x="782" y="164" width="294" height="40" rx="20" fill="#fff4e5" stroke="#e87f1c" stroke-width="1.5"/>
          <text x="929" y="191" text-anchor="middle" font-family="NotoSansThaiEmbed,sans-serif" font-size="20" font-weight="700" fill="#9a3412">พักไว้เชื่อมต่อในตอนสาธิต init</text>
        </svg>
        """

    return f"""
    <div class="scene-stage scene-a" data-scene="A" data-step="{step}">
      <!-- Track 1: Separate Demo (git init) -->
      <div style="position:absolute;inset:0;{top_op}">
        <div class="rail-wash" style="left:20px;top:24px;width:1416px;height:264px;background:rgba(232,127,28,0.06);border:2px solid rgba(232,127,28,0.25)"></div>
        <div class="machine-pill demo" style="left:36px;top:36px"><span class="mp-dot"></span>เส้นทางที่ 1 · สาธิตแยก (โฟลเดอร์เริ่มจาก <code>git init</code>)</div>
        <div class="sp sp-laptop sp-abs" style="left:60px;top:116px;width:144px;height:100px"></div>
        <div class="sp sp-file-py sp-abs" style="left:236px;top:124px;width:68px;height:76px"></div>
        <div style="position:absolute;left:198px;top:202px;width:152px;text-align:center;font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy)">make_data.py</div>
        <div class="sp sp-file-py sp-abs" style="left:368px;top:124px;width:68px;height:76px"></div>
        <div style="position:absolute;left:344px;top:202px;width:120px;text-align:center;font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy)">train.py</div>
        {git_badge_top}
        <div class="sp sp-vault sp-abs" style="left:1126px;top:106px;width:118px;height:118px"></div>
        <div style="position:absolute;left:1254px;top:134px;width:170px;font-size:20px;font-weight:700;color:#526378;line-height:1.6">
          <code>origin.git</code><br>(ปลายทางว่าง)
        </div>
      </div>

      <!-- Track 2: Main LAB (git clone) -->
      <div style="position:absolute;inset:0;{bot_op}">
        <div class="rail-wash" style="left:20px;top:308px;width:1416px;height:278px;background:rgba(15,143,140,0.065);border:2px solid rgba(15,143,140,0.32)"></div>
        <div class="machine-pill" style="left:36px;top:320px"><span class="mp-dot"></span>เส้นทางที่ 2 · งาน LAB จริง (เครื่องนักศึกษาใน <code>devtools</code>)</div>
        {bot_left}
        <div class="sp sp-vault sp-abs" style="left:1126px;top:378px;width:118px;height:118px"></div>
        <div style="position:absolute;left:1250px;top:388px;width:176px;background:#ffffff;border:2.5px solid var(--teal);border-radius:12px;padding:10px 12px;font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy);line-height:1.5">
          <span style="background:var(--teal);color:#fff;padding:1px 7px;border-radius:5px">C1</span> 0a2f7fc<br>
          <span style="color:#0b6e6c">README.md</span>
        </div>
      </div>

      {svg_a}
      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """


# ==================================================================
# 4. Scene B — 17 Frames (B01..B17) · Fixed coordinates 0 px delta
# ==================================================================
WD_SLOTS = [
    ("README.md",      "sp-file-readme",     18, 182),
    ("make_data.py",   "sp-file-py",        200, 182),
    ("train.py",       "sp-file-py",         18, 272),
    ("complaints.csv", "sp-file-csv",       200, 272),
    ("model.pkl",      "sp-file-pkl",        18, 362),
    ("result.txt",     "sp-file-result",    200, 362),
    (".gitignore",     "sp-file-gitignore",  18, 452),
]

# Lift tray bed to y=168..422 so all 5 staged files sit cleanly INSIDE the tray bed & leave room for B11-B13 diff box
STAGE_SLOTS = [
    ("README.md",    "sp-file-readme",    406, 180),
    ("make_data.py", "sp-file-py",        576, 180),
    ("train.py",     "sp-file-py",        406, 254),
    ("result.txt",   "sp-file-result",    576, 254),
    (".gitignore",   "sp-file-gitignore", 488, 328),
]


def render_file_item(zone_prefix, filename, sp_cls, left, top, status="tracked", badge="", width=176, height=88, on_tray=False):
    badge_html = (
        f'<span class="fbadge st-{status}" data-anchor="{zone_prefix}-badge-{esc(filename)}">{esc(badge)}</span>'
        if badge
        else ""
    )
    dim_cls = " is-dim" if status == "ignored" else (" is-calm" if status == "base" else "")
    tray_cls = " on-tray" if on_tray else ""
    return (
        f'<div class="fitem st-{status}{tray_cls}" data-anchor="{zone_prefix}-file-{esc(filename)}" '
        f'style="left:{left}px;top:{top}px;width:{width}px;height:{height}px">'
        f'{badge_html}'
        f'<div class="sp {sp_cls} ficon{dim_cls}" data-anchor="{zone_prefix}-icon-{esc(filename)}"></div>'
        f'<div class="fname{dim_cls}" data-anchor="{zone_prefix}-name-{esc(filename)}">{esc(filename)}</div>'
        f'</div>'
    )


def render_mini_file_icons(icon_classes):
    return "".join(f'<span class="sp {cls} p-mini-ic"></span>' for cls in icon_classes)


def render_commit_photo_b(slot_id, left, top, width, height, tag, sha, msg, file_icons,
                          has_head_main=False, has_origin_main=False, has_remote_main=False,
                          state="normal", show_parent_arrow=False, is_remote=False):
    if is_remote:
        p1 = (
            f'<span class="ptr ptr-remote" data-anchor="{esc(slot_id)}-ptr-remote">main</span>'
            if has_remote_main
            else '<span class="ptr ptr-ghost" aria-hidden="true">main</span>'
        )
        ptrs_html = f'<div class="ptr-slots ptr-slots-rem">{p1}</div>'
    else:
        p1 = (
            f'<span class="ptr ptr-main" data-anchor="{esc(slot_id)}-ptr-main">HEAD<span class="arr">→</span>main</span>'
            if has_head_main
            else '<span class="ptr ptr-ghost" aria-hidden="true">HEAD→main</span>'
        )
        p2 = (
            f'<span class="ptr ptr-origin" data-anchor="{esc(slot_id)}-ptr-origin">origin/main</span>'
            if has_origin_main
            else '<span class="ptr ptr-ghost" aria-hidden="true">origin/main</span>'
        )
        ptrs_html = f'<div class="ptr-slots">{p1}{p2}</div>'

    par = '<div class="par-arrow" aria-hidden="true">↓</div>' if show_parent_arrow else ""
    count_lbl = f"{len(file_icons)} ไฟล์"
    return (
        f'<div class="photo-card st-{state}" data-anchor="{esc(slot_id)}" '
        f'style="left:{left}px;top:{top}px;width:{width}px;height:{height}px">'
        f'  <div class="pc-head">'
        f'    <span class="pc-tag">{esc(tag)}</span>'
        f'    <span class="pc-sha">{esc(sha)}</span>'
        f'    <span class="pc-cnt">{esc(count_lbl)}</span>'
        f'  </div>'
        f'  <div class="pc-snap">'
        f'    <div class="pc-icons">{render_mini_file_icons(file_icons)}</div>'
        f'    <div class="pc-msg" data-anchor="{esc(slot_id)}-msg">{esc(msg)}</div>'
        f'  </div>'
        f'  {ptrs_html}'
        f'  {par}'
        f'</div>'
    )


# MUST 6: Fixed bottom-up Y slots for C1..C4 edges so existing commits NEVER shift across B10->B13->B16->B17!
EDGE_SLOT_Y = {
    "C1": 508,
    "C2": 465,
    "C3": 422,
    "C4": 379,
}


def render_stacked_history_b(prefix, left, width, items):
    """MUST 6: จองช่องจากล่างขึ้นบน (C1 อยู่ล่างสุดคงที่ที่ y=508) เพื่อไม่ให้ commit เดิมขยับข้ามเฟรม"""
    out = []
    h = 41
    for tag, sha, badge_txt, style_cls, is_origin in items:
        y = EDGE_SLOT_Y[tag]
        extra = ""
        if is_origin:
            extra = '<span class="ptr ptr-origin" style="font-size:20px;padding:0 8px;margin-left:auto">origin/main</span>'
        elif badge_txt:
            cls = "edge-badge" if style_cls == "edge-arrived" else "edge-sub"
            extra = f'<span class="{cls}">{esc(badge_txt)}</span>'
        out.append(
            f'<div class="photo-edge {style_cls}" data-anchor="{esc(prefix)}-edge-{tag.lower()}" '
            f'style="left:{left}px;top:{y}px;width:{width}px;height:{h}px">'
            f'  <span class="pc-tag" style="font-size:20px">{esc(tag)}</span>'
            f'  <span class="pc-sha" style="font-size:20px">{esc(sha)}</span>'
            f'  {extra}'
            f'</div>'
        )
    return "".join(out)


def build_scene_b_stage(step):
    """สร้างเวที 1456x648 สำหรับฉาก B ครบทั้ง 17 เฟรม (B01..B17) — พิกัดคงที่ 0 px"""
    icons_c1 = ["sp-file-readme"]
    icons_c2 = ["sp-file-readme", "sp-file-py", "sp-file-py"]
    icons_c3 = ["sp-file-gitignore", "sp-file-readme", "sp-file-py", "sp-file-result", "sp-file-py"]

    # 1. Working Directory files per step
    if step == "B01":
        wd_cfg = {"README.md": ("tracked", "")}
    elif step in ("B02", "B03"):
        wd_cfg = {
            "README.md": ("tracked", ""),
            "make_data.py": ("untracked", "??"),
            "train.py": ("untracked", "??"),
            "complaints.csv": ("untracked", "??"),
            "model.pkl": ("untracked", "??"),
            "result.txt": ("untracked", "??"),
        }
    elif step in ("B04", "B05", "B06", "B07"):
        wd_cfg = {
            "README.md": ("tracked", ""),
            "make_data.py": ("tracked", ""),
            "train.py": ("tracked", ""),
            "complaints.csv": ("untracked", "??"),
            "model.pkl": ("untracked", "??"),
            "result.txt": ("untracked", "??"),
        }
    elif step == "B08":
        wd_cfg = {
            "README.md": ("tracked", ""),
            "make_data.py": ("tracked", ""),
            "train.py": ("tracked", ""),
            "complaints.csv": ("ignored", "!!"),
            "model.pkl": ("ignored", "!!"),
            "result.txt": ("untracked", "??"),
            ".gitignore": ("untracked", "??"),
        }
    elif step in ("B09", "B10", "B12", "B13", "B15", "B16", "B17"):
        wd_cfg = {
            "README.md": ("tracked", ""),
            "make_data.py": ("tracked", ""),
            "train.py": ("tracked", ""),
            "complaints.csv": ("ignored", "!!"),
            "model.pkl": ("ignored", "!!"),
            "result.txt": ("tracked", ""),
            ".gitignore": ("tracked", ""),
        }
    elif step in ("B11", "B14"):
        wd_cfg = {
            "README.md": ("tracked", ""),
            "make_data.py": ("tracked", ""),
            "train.py": ("modified", " M"),
            "complaints.csv": ("ignored", "!!"),
            "model.pkl": ("ignored", "!!"),
            "result.txt": ("modified", " M"),
            ".gitignore": ("tracked", ""),
        }
    else:
        raise ValueError(f"Unknown Scene B step: {step}")

    wd_items = "".join(
        render_file_item("wd", fn, sp, x, y, status=wd_cfg[fn][0], badge=wd_cfg[fn][1], width=176, height=84)
        for fn, sp, x, y in WD_SLOTS
        if fn in wd_cfg
    )

    # 2. Staging Area (index) files per step
    if step in ("B01", "B02", "B03"):
        st_cfg = {"README.md": ("base", "")}
    elif step == "B04":
        st_cfg = {"README.md": ("base", ""), "make_data.py": ("added", "A"), "train.py": ("added", "A")}
    elif step in ("B05", "B06", "B07", "B08"):
        st_cfg = {"README.md": ("base", ""), "make_data.py": ("base", ""), "train.py": ("base", "")}
    elif step == "B09":
        st_cfg = {
            "README.md": ("base", ""), "make_data.py": ("base", ""), "train.py": ("base", ""),
            "result.txt": ("added", "A"), ".gitignore": ("added", "A"),
        }
    elif step in ("B10", "B11", "B13", "B14", "B16", "B17"):
        st_cfg = {
            "README.md": ("base", ""), "make_data.py": ("base", ""), "train.py": ("base", ""),
            "result.txt": ("base", ""), ".gitignore": ("base", ""),
        }
    elif step in ("B12", "B15"):
        st_cfg = {
            "README.md": ("base", ""), "make_data.py": ("base", ""), "train.py": ("staged-mod", "M "),
            "result.txt": ("staged-mod", "M "), ".gitignore": ("base", ""),
        }

    st_items = "".join(
        render_file_item("st", fn, sp, x, y, status=st_cfg[fn][0], badge=st_cfg[fn][1], width=168, height=76, on_tray=True)
        for fn, sp, x, y in STAGE_SLOTS
        if fn in st_cfg
    )

    tray_notes = {
        "B01": ("tn-calm", "ในถาด 1 ไฟล์ · ตรงกับ C1"),
        "B02": ("tn-calm", "ในถาดยัง 1 ไฟล์ (ยังไม่ add)"),
        "B03": ("tn-calm", "ในถาด 1 ไฟล์ · diff --staged ว่าง"),
        "B04": ("tn-add",  "ในถาด 3 ไฟล์ · ต่างจาก HEAD 2"),
        "B05": ("tn-calm", "ในถาดครบ 3 ไฟล์ · ตรงกับ C2"),
        "B06": ("tn-calm", "ในถาด 3 ไฟล์ (push ไม่แตะถาด)"),
        "B07": ("tn-calm", "ในถาด 3 ไฟล์ · ตรงกับ C2"),
        "B08": ("tn-calm", "ในถาดยัง 3 ไฟล์ (ยังไม่ add)"),
        "B09": ("tn-add",  "ในถาด 5 ไฟล์ · ต่างจาก HEAD 2"),
        "B10": ("tn-calm", "ในถาดครบ 5 ไฟล์ · ตรงกับ C3"),
        "B11": ("tn-mod",  "ถาดยังเป็นรุ่น C3 (ยังไม่ add)"),
        "B12": ("tn-add",  "ในถาด 5 ไฟล์ · แก้รอ commit 2"),
        "B13": ("tn-calm", "ในถาดครบ 5 ไฟล์ · ตรงกับ C4"),
        "B14": ("tn-mod",  "ถาดยังเป็นรุ่น C4 (ยังไม่ add)"),
        "B15": ("tn-add",  "ในถาด 5 ไฟล์ · คืนค่ารอ commit 2"),
        "B16": ("tn-calm", "ในถาดครบ 5 ไฟล์ · ตรงกับ C5"),
        "B17": ("tn-calm", "ในถาดครบ 5 ไฟล์ · ตรงกับ C5"),
    }
    tray_note_cls, tray_note_txt = tray_notes[step]

    # 3. Local & Remote Commit Cards
    local_top = ""
    local_bot = ""
    rem_top = ""
    rem_bot = ""
    local_line = '<div class="zone-line zl-calm" data-anchor="local-line">up to date with origin/main</div>'
    rem_line = ""

    if step in ("B01", "B02", "B03", "B04"):
        local_bot = render_commit_photo_b(
            "local-c1", 772, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_head_main=True, has_origin_main=True, state="normal",
        )
        rem_bot = render_commit_photo_b(
            "remote-c1", 1118, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_remote_main=True, state="normal", is_remote=True,
        )
    elif step == "B05":
        local_top = render_commit_photo_b(
            "local-c2", 772, 200, 322, 166, "C2", "c71c7b3", "fixed random_state", icons_c2,
            has_head_main=True, has_origin_main=False, state="new", show_parent_arrow=True,
        )
        local_bot = render_commit_photo_b(
            "local-c1", 772, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_head_main=False, has_origin_main=True, state="normal",
        )
        local_line = '<div class="zone-line zl-ahead" data-anchor="local-line">main <span class="zl-pill">ahead by 1 commit</span></div>'
        rem_bot = render_commit_photo_b(
            "remote-c1", 1118, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_remote_main=True, state="normal", is_remote=True,
        )
    elif step in ("B06", "B07", "B08", "B09"):
        local_top = render_commit_photo_b(
            "local-c2", 772, 200, 322, 166, "C2", "c71c7b3", "fixed random_state", icons_c2,
            has_head_main=True, has_origin_main=True, state="synced", show_parent_arrow=True,
        )
        local_bot = render_commit_photo_b(
            "local-c1", 772, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_head_main=False, has_origin_main=False, state="normal",
        )
        rem_state = "new-teal" if step == "B06" else "synced"
        rem_top = render_commit_photo_b(
            "remote-c2", 1118, 200, 322, 166, "C2", "c71c7b3", "fixed random_state", icons_c2,
            has_remote_main=True, state=rem_state, show_parent_arrow=(step != "B07"), is_remote=True,
        )
        if step != "B07":
            rem_bot = render_commit_photo_b(
                "remote-c1", 1118, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
                has_remote_main=False, state="normal", is_remote=True,
            )
        if step == "B06":
            rem_line = '<div class="zone-line zl-teal" data-anchor="rem-line">0a2f7fc..c71c7b3 main→main</div>'
    elif step in ("B10", "B11", "B12"):
        local_top = render_commit_photo_b(
            "local-c3", 772, 286, 322, 166, "C3", "da3d5ae", "Ignore data, track result", icons_c3,
            has_head_main=True, has_origin_main=False, state=("new" if step == "B10" else "normal"), show_parent_arrow=True,
        )
        local_bot = render_stacked_history_b("local", 772, 322, [
            ("C2", "c71c7b3", "", "", True),
            ("C1", "0a2f7fc", "", "edge-muted", False),
        ])
        local_line = '<div class="zone-line zl-ahead" data-anchor="local-line">main <span class="zl-pill">ahead by 1 commit</span></div>'
        rem_top = render_commit_photo_b(
            "remote-c2", 1118, 200, 322, 166, "C2", "c71c7b3", "fixed random_state", icons_c2,
            has_remote_main=True, state="normal", show_parent_arrow=True, is_remote=True,
        )
        rem_bot = render_commit_photo_b(
            "remote-c1", 1118, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_remote_main=False, state="normal", is_remote=True,
        )
    elif step in ("B13", "B14", "B15"):
        local_top = render_commit_photo_b(
            "local-c4", 772, 243, 322, 166, "C4", "ef030d6", "without days_late · 0.858", icons_c3,
            has_head_main=True, has_origin_main=False, state=("new" if step == "B13" else "normal"), show_parent_arrow=True,
        )
        local_bot = render_stacked_history_b("local", 772, 322, [
            ("C3", "da3d5ae", "", "", False),
            ("C2", "c71c7b3", "", "", True),
            ("C1", "0a2f7fc", "", "edge-muted", False),
        ])
        local_line = '<div class="zone-line zl-ahead" data-anchor="local-line">main <span class="zl-pill">ahead by 2 commits</span></div>'
        rem_top = render_commit_photo_b(
            "remote-c2", 1118, 200, 322, 166, "C2", "c71c7b3", "fixed random_state", icons_c2,
            has_remote_main=True, state="normal", show_parent_arrow=True, is_remote=True,
        )
        rem_bot = render_commit_photo_b(
            "remote-c1", 1118, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_remote_main=False, state="normal", is_remote=True,
        )
    elif step == "B16":
        local_top = render_commit_photo_b(
            "local-c5", 772, 200, 322, 166, "C5", "35cc479", "Put days_late back · 0.880", icons_c3,
            has_head_main=True, has_origin_main=False, state="new", show_parent_arrow=True,
        )
        local_bot = render_stacked_history_b("local", 772, 322, [
            ("C4", "ef030d6", "", "", False),
            ("C3", "da3d5ae", "", "", False),
            ("C2", "c71c7b3", "", "", True),
            ("C1", "0a2f7fc", "", "edge-muted", False),
        ])
        local_line = '<div class="zone-line zl-ahead" data-anchor="local-line">main <span class="zl-pill">ahead by 3 commits</span></div>'
        rem_top = render_commit_photo_b(
            "remote-c2", 1118, 200, 322, 166, "C2", "c71c7b3", "fixed random_state", icons_c2,
            has_remote_main=True, state="normal", show_parent_arrow=True, is_remote=True,
        )
        rem_bot = render_commit_photo_b(
            "remote-c1", 1118, 386, 322, 162, "C1", "0a2f7fc", "Initial commit", icons_c1,
            has_remote_main=False, state="normal", is_remote=True,
        )
    else:  # B17 (bottom-up slots match B16 0 px!)
        local_top = render_commit_photo_b(
            "local-c5", 772, 200, 322, 166, "C5", "35cc479", "Put days_late back · 0.880", icons_c3,
            has_head_main=True, has_origin_main=True, state="synced", show_parent_arrow=True,
        )
        local_bot = render_stacked_history_b("local", 772, 322, [
            ("C4", "ef030d6", "", "edge-muted", False),
            ("C3", "da3d5ae", "", "edge-muted", False),
            ("C2", "c71c7b3", "", "edge-muted", False),
            ("C1", "0a2f7fc", "", "edge-muted", False),
        ])
        rem_top = render_commit_photo_b(
            "remote-c5", 1118, 200, 322, 166, "C5", "35cc479", "Put days_late back · 0.880", icons_c3,
            has_remote_main=True, state="new-teal", show_parent_arrow=True, is_remote=True,
        )
        rem_bot = render_stacked_history_b("remote", 1118, 322, [
            ("C4", "ef030d6", "เพิ่งส่งถึง", "edge-arrived", False),
            ("C3", "da3d5ae", "เพิ่งส่งถึง", "edge-arrived", False),
            ("C2", "c71c7b3", "มีอยู่เดิม", "edge-muted", False),
            ("C1", "0a2f7fc", "มีอยู่เดิม", "edge-muted", False),
        ])
        rem_line = '<div class="zone-line zl-teal" data-anchor="rem-line">c71c7b3..35cc479 main→main</div>'

    # Extra inline callouts (without shifting any fixed anchors!)
    extra_html = ""
    if step == "B07":
        extra_html = (
            '<div class="b-peer-callout" data-anchor="b-peer">'
            '  <div class="b-peer-top">'
            '    <div class="sp sp-gpu b-peer-ic"></div>'
            '    <div><div class="b-peer-title">เพื่อนทีม ML (GPU)<br><code>git clone</code> ตอน C2</div></div>'
            '  </div>'
            '  <div class="b-peer-sub">ได้ 3 ไฟล์: README, make_data, train</div>'
            '</div>'
        )
    elif step == "B11":
        # MUST 3: Thai explanation OUTSIDE terminal frame; verbatim canonical L395-406 lines inside, - and + on separate lines!
        extra_html = (
            '<div style="position:absolute;z-index:9;left:386px;top:410px;width:370px;background:#fff4e5;border:1.5px solid #e87f1c;border-radius:9px;padding:1px 10px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6;white-space:nowrap">'
            'ถาดยังเป็น C3 · <code>git diff</code> (คัดย่อ)'
            '</div>'
            '<div class="b-diff-box" style="left:196px;top:448px;width:560px;letter-spacing:-0.045em">'
            '  <div class="bd-hd">$ git diff</div>'
            '  <div class="bd-del">-accuracy = 0.880</div>'
            '  <div class="bd-add">+accuracy = 0.858</div>'
            '  <div class="bd-del">-FEATURES = ["order_value", "days_late", "prev_complaints",</div>'
            '  <div class="bd-add">+FEATURES = ["order_value", "prev_complaints",</div>'
            '</div>'
        )
    elif step == "B12":
        # MUST 3: Thai explanation OUTSIDE terminal frame; verbatim canonical L424-435 lines inside
        extra_html = (
            '<div style="position:absolute;z-index:9;left:386px;top:410px;width:370px;background:#e7f8ed;border:1.5px solid #15803d;border-radius:9px;padding:1px 10px;font-size:20px;font-weight:700;color:#14532d;line-height:1.6;white-space:nowrap">'
            'ในถาด 5 ไฟล์ · <code>--staged</code> (คัดย่อ)'
            '</div>'
            '<div class="b-diff-box" style="left:196px;top:448px;width:560px;letter-spacing:-0.045em">'
            '  <div class="bd-hd">$ git diff --staged</div>'
            '  <div class="bd-del">-accuracy = 0.880</div>'
            '  <div class="bd-add">+accuracy = 0.858</div>'
            '  <div class="bd-del">-FEATURES = ["order_value", "days_late", "prev_complaints",</div>'
            '  <div class="bd-add">+FEATURES = ["order_value", "prev_complaints",</div>'
            '</div>'
        )
    elif step == "B13":
        # MUST 3: Thai explanation OUTSIDE terminal frame; verbatim canonical L449-462 lines inside, - and + on SEPARATE lines!
        extra_html = (
            '<div style="position:absolute;z-index:9;left:386px;top:410px;width:370px;background:#eef3fa;border:1.5px solid #9cb4d6;border-radius:9px;padding:1px 10px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6;white-space:nowrap">'
            'HEAD=C4 · <code>log -1</code> + <code>diff</code> (คัดย่อ)'
            '</div>'
            '<div class="b-diff-box" style="left:196px;top:448px;width:560px;letter-spacing:-0.045em">'
            '  <div class="bd-hd">$ git log -1</div>'
            '  <div class="bd-meta">commit ef030d68cea048e7bed4eb6a572dd33b572c2a81</div>'
            '  <div class="bd-meta">    Experiment: train without days_late</div>'
            '  <div class="bd-hd" style="margin-top:2px">$ git diff HEAD~1 HEAD -- result.txt</div>'
            '  <div class="bd-del">-accuracy = 0.880</div>'
            '  <div class="bd-add">+accuracy = 0.858</div>'
            '</div>'
        )

    # Arrows & camera flash (flash ONLY on commit frames: B05, B10, B13, B16)
    is_commit = step in ("B05", "B10", "B13", "B16")
    a_add = "active-teal" if step in ("B04", "B09", "B12", "B15") else "idle"
    a_commit = "active-amber" if is_commit else "idle"
    a_push = "active-teal" if step in ("B06", "B17") else "idle"
    cam_sp_cls = "sp-camera-flash" if is_commit else "sp-camera-rest"

    flash_defs = ""
    flash_svg = ""
    if is_commit:
        gid = f"flashGrad-{step}"
        flash_defs = (
            f'<defs><linearGradient id="{gid}" x1="1" y1="0" x2="0" y2="1">'
            f'  <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.82"/>'
            f'  <stop offset="100%" stop-color="#fbbf24" stop-opacity="0.0"/>'
            f'</linearGradient></defs>'
        )
        flash_svg = (
            f'<g class="flash-burst">'
            f'  <polygon points="814,136 720,174 742,208 824,154" fill="url(#{gid})" opacity="0.58"/>'
            f'  <circle cx="826" cy="134" r="14" fill="#fde68a" opacity="0.62"/>'
            f'</g>'
        )

    svg_overlay = f"""
    <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
      {flash_defs}
      <line x1="1106" y1="16" x2="1106" y2="594" stroke="#c7d1de" stroke-width="2" stroke-dasharray="7 7"/>
      <text x="1092" y="34" text-anchor="end" font-family="NotoSansThaiEmbed,NotoSansEmbed,sans-serif" font-size="20" font-weight="700" fill="#52657d">ในเครื่อง (Local)</text>
      <text x="1120" y="34" text-anchor="start" font-family="NotoSansThaiEmbed,NotoSansEmbed,sans-serif" font-size="20" font-weight="700" fill="#0f766e">ปลายทาง (Remote)</text>
      {flash_svg}
      {curved_arrow("M 272,134 C 322,94 422,94 474,148", "480,154 464,148 475,137", 376, 108, "git add", a_add, pill_w=120)}
      {curved_arrow("M 664,174 C 722,196 862,196 936,164", "944,160 929,159 935,172", 804, 184, "git commit", a_commit, pill_w=150)}
      {curved_arrow("M 1054,132 C 1094,88 1158,88 1204,132", "1210,138 1195,133 1205,122", 1130, 102, "git push", a_push, pill_w=132)}
    </svg>
    """

    # Legend (SHOULD #2: remove empty white box "ติดตามใน Git", show only symbols present on the slide!)
    leg_parts = []
    if any(st == "untracked" for st, _ in wd_cfg.values()):
        leg_parts.append('<span class="leg-item"><i class="sw sw-untracked">??</i> ยังไม่ติดตาม</span>')
    if any(st == "added" for st, _ in st_cfg.values()):
        leg_parts.append('<span class="leg-item"><i class="sw sw-added">A</i> เพิ่มเข้าถาด</span>')
    if any(st == "modified" for st, _ in wd_cfg.values()):
        leg_parts.append('<span class="leg-item"><i class="sw sw-modified"> M</i> แก้ในโฟลเดอร์งาน</span>')
    if any(st == "staged-mod" for st, _ in st_cfg.values()):
        leg_parts.append('<span class="leg-item"><i class="sw sw-added">M </i> แก้เข้าถาดแล้ว</span>')
    if any(st == "ignored" for st, _ in wd_cfg.values()):
        leg_parts.append('<span class="leg-item"><i class="sw sw-ignored">!!</i> ข้ามตาม .gitignore</span>')
    legend_html = "".join(leg_parts)

    return f"""
    <div class="scene-stage scene-b" data-scene="B" data-step="{step}">
      <div class="zone-wash wash-wd"    data-anchor="zone-wd"    style="left:12px;top:44px;width:372px;height:550px"></div>
      <div class="zone-wash wash-stage" data-anchor="zone-stage" style="left:396px;top:44px;width:356px;height:550px"></div>
      <div class="zone-wash wash-local" data-anchor="zone-local" style="left:764px;top:44px;width:334px;height:550px"></div>
      <div class="zone-wash wash-rem"   data-anchor="zone-rem"   style="left:1112px;top:44px;width:332px;height:550px"></div>

      <!-- Sprites: sp-tray lifted to y=168..422 so all 5 staged files sit cleanly inside the tray bed -->
      <div class="sp sp-laptop sp-abs"    data-anchor="sp-laptop" style="left:124px;top:82px;width:142px;height:96px"></div>
      <div class="sp sp-tray sp-abs"      data-anchor="sp-tray"   style="left:394px;top:168px;width:360px;height:254px"></div>
      <div class="sp {cam_sp_cls} sp-abs" data-anchor="sp-camera" style="left:774px;top:76px;width:126px;height:112px"></div>
      <div class="sp sp-album sp-abs"     data-anchor="sp-album"  style="left:934px;top:76px;width:142px;height:126px"></div>
      <div class="sp sp-vault sp-abs"     data-anchor="sp-vault"  style="left:1218px;top:74px;width:124px;height:124px"></div>

      {wd_items}
      {st_items}

      <div class="machine-pill" data-anchor="machine-pill" style="left:14px;top:6px">
        <span class="mp-dot"></span>เครื่องนักศึกษา (<code>devtools</code>)
      </div>

      <div class="zone-hd" data-anchor="zhd-wd"    style="left:16px;top:48px;width:364px">Working Directory</div>
      <div class="zone-hd" data-anchor="zhd-stage" style="left:400px;top:48px;width:348px">Staging Area (index)</div>
      <div class="zone-hd" data-anchor="zhd-local" style="left:768px;top:48px;width:326px">Local Repo (.git)</div>
      <div class="zone-hd" data-anchor="zhd-rem"   style="left:1116px;top:48px;width:324px">Remote (origin)</div>

      <div class="tray-note {tray_note_cls}" data-anchor="tray-note" style="left:400px;top:562px;width:348px{';visibility:hidden' if step in ('B11', 'B12', 'B13') else ''}">
        {esc(tray_note_txt)}
      </div>

      {local_top}
      {local_bot}
      {local_line}

      {rem_top}
      {rem_bot}
      {rem_line}

      {extra_html}
      {svg_overlay}

      <div class="status-legend" data-anchor="status-legend">{legend_html}</div>
      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """


# ==================================================================
# 5. Read Commit (2 slides: git log --oneline & git log -1 + I2)
# ==================================================================
def build_read_commit_stage(step):
    assert step in ("RC01", "RC02")
    if step == "RC01":
        # Chain C1 <- C2 <- C3 <- C4 <- C5 from canonical L522-527
        nodes = [
            ("C1", "0a2f7fc", "ไม่มี (root)", "Initial commit", "1 ไฟล์"),
            ("C2", "c71c7b3", "0a2f7fc", "fixed random_state", "3 ไฟล์"),
            ("C3", "da3d5ae", "c71c7b3", "เพิ่ม .gitignore + ผล", "0.880"),
            ("C4", "ef030d6", "da3d5ae", "without days_late", "0.858"),
            ("C5", "35cc479", "ef030d6", "Put days_late back", "0.880"),
        ]
        cards = []
        arrows = []
        xs = [46, 326, 606, 886, 1166]
        for i, (tag, sha, par, msg, badge) in enumerate(nodes):
            x = xs[i]
            hi = "border-color:var(--teal);box-shadow:0 0 0 4px rgba(15,143,140,0.16);" if i == 4 else ""
            cards.append(
                f'<div style="position:absolute;left:{x}px;top:114px;width:244px;height:224px;background:#ffffff;'
                f'border:3px solid #cfd8e6;border-radius:14px;padding:10px 12px;{hi}display:flex;flex-direction:column;justify-content:space-between">'
                f'  <div style="display:flex;align-items:center;gap:8px"><span class="pc-tag">{tag}</span><span class="pc-sha">{sha}</span></div>'
                f'  <div class="rp-msg">{esc(msg)}</div>'
                f'  <div style="background:#f5f7fb;border-radius:8px;padding:4px 8px;font-family:var(--mono);font-size:20px;font-weight:700;color:#475569;line-height:1.5;white-space:nowrap">parent: <span style="color:var(--navy)">{esc(par)}</span></div>'
                f'  <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#0b6e6c;text-align:right;line-height:1.5">{esc(badge)}</div>'
                f'</div>'
            )
            if i > 0:
                x1 = x - 4
                x2 = xs[i - 1] + 248
                arrows.append(
                    f'<line x1="{x1}" y1="224" x2="{x2 + 12}" y2="224" stroke="#12305e" stroke-width="4"/>'
                    f'<polygon points="{x2},224 {x2 + 14},216 {x2 + 14},232" fill="#12305e"/>'
                )
        return f"""
        <div class="scene-stage" data-scene="RC" data-step="RC01">
          <div class="sp sp-album sp-abs" style="left:46px;top:14px;width:86px;height:80px"></div>
          <div style="position:absolute;left:144px;top:32px;font-size:22px;font-weight:700;color:var(--navy)">
            ประวัติสายเดียวในบทนี้ไล่จากลูก (<code>HEAD</code> / C5) กลับไปหา <code>parent</code> จนถึง commit แรก
          </div>
          <div class="flag-badge" style="left:1202px;top:64px">HEAD → main</div>
          {"".join(cards)}
          <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
            {"".join(arrows)}
          </svg>
          <div class="mini-term" style="left:46px;top:368px;width:1364px;height:224px">
            <div class="mt-bar">
              <span class="mt-dots"><i></i><i></i><i></i></span>
              <span class="mt-title">Terminal · เครื่องนักศึกษา (devtools)</span>
              <span class="mt-ref">ผลรันจริง</span>
            </div>
            <div class="mt-body compact">
              <div><span class="mt-p">$</span> git log --oneline</div>
              <div class="mt-out"><span class="mt-ok">35cc479</span> (HEAD -&gt; main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
<span class="mt-hl">ef030d6</span> Experiment: train without days_late
da3d5ae Ignore data and model files, track result
c71c7b3 Add training script with fixed random_state
0a2f7fc Initial commit</div>
            </div>
          </div>
          {render_stage_badges(has_bare=True, has_ai=True)}
        </div>
        """

    # RC02: git log -1 (internal ref: L449-454) + I2 insight (C3 & C5 identical snapshot)
    return f"""
    <div class="scene-stage" data-scene="RC" data-step="RC02">
      <div class="sp sp-camera-rest sp-abs" style="left:44px;top:24px;width:112px;height:100px"></div>
      <div style="position:absolute;left:174px;top:42px;font-size:23px;font-weight:700;color:var(--navy)">
        อ่านรายละเอียด 1 Commit ด้วย <code>git log -1</code> — 4 ข้อมูลหลักในภาพถ่ายเดียว
      </div>

      <div class="mini-term" style="left:44px;top:144px;width:856px;height:292px">
        <div class="mt-bar">
          <span class="mt-dots"><i></i><i></i><i></i></span>
          <span class="mt-title">Terminal · git log -1 (ตัวอย่างเมื่อ HEAD อยู่ที่ C4)</span>
          <span class="mt-ref">ผลรันจริง</span>
        </div>
        <div class="mt-body compact">
          <div><span class="mt-p">$</span> git log -1</div>
          <div class="mt-out"><span class="mt-ok">commit</span> ef030d68cea048e7bed4eb6a572dd33b572c2a81
<span class="mt-hl">Author:</span> Somchai Student &lt;student@example.com&gt;
Date:   Sun Dec 13 09:15:00 2026 +0700

    Experiment: train without days_late</div>
        </div>
      </div>

      <!-- 4 annotated anatomy callouts connected via SVG leader lines -->
      <div style="position:absolute;left:940px;top:132px;width:476px;display:flex;flex-direction:column;gap:8px">
        <div style="background:#e3f5f4;border:2px solid var(--teal);border-radius:12px;padding:6px 14px;font-size:20px;line-height:1.6">
          <b style="color:#0b6e6c">1. SHA-1 (<code>ef030d6…</code>)</b> · รหัสภาพถ่าย 40 ตัวอักษร
        </div>
        <div style="background:#fff4e5;border:2px solid var(--amber-bright);border-radius:12px;padding:6px 14px;font-size:20px;line-height:1.6">
          <b style="color:#9a3412">2. Author</b> · ชื่อและอีเมลจาก <code>git config</code>
        </div>
        <div style="background:#eef3fa;border:2px solid #9cb4d6;border-radius:12px;padding:6px 14px;font-size:20px;line-height:1.6">
          <b style="color:var(--navy)">3. Date</b> · วันเวลาที่สั่ง <code>git commit</code>
        </div>
        <div style="background:#ffffff;border:2px solid #cfd8e6;border-radius:12px;padding:6px 14px;font-size:20px;line-height:1.6">
          <b style="color:var(--navy)">4. Message</b> · คำอธิบายสิ่งที่แก้และผลวัด
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <path d="M 900,224 L 946,174" stroke="#0f8f8c" stroke-width="3" fill="none"/>
        <circle cx="900" cy="224" r="5" fill="#0f8f8c"/>
        <path d="M 900,252 L 946,248" stroke="#e87f1c" stroke-width="3" fill="none"/>
        <circle cx="900" cy="252" r="5" fill="#e87f1c"/>
        <path d="M 900,282 L 946,322" stroke="#12305e" stroke-width="3" fill="none"/>
        <circle cx="900" cy="282" r="5" fill="#12305e"/>
        <path d="M 900,342 L 946,396" stroke="#64748b" stroke-width="3" fill="none"/>
        <circle cx="900" cy="342" r="5" fill="#64748b"/>
      </svg>

      <!-- Observation callout bottom (no forbidden commands) -->
      <div style="position:absolute;left:44px;top:460px;width:1368px;background:#f1ebfc;border:2.5px solid var(--purple);border-radius:14px;padding:14px 22px;font-size:20px;line-height:1.55;color:#2e1a5e">
        <b>ข้อสังเกตสำคัญ:</b> ภายในแต่ละ commit เก็บทั้งสภาพไฟล์ทั้งหมดและตัวชี้กลับไปหา <code>parent</code> — แม้ <b>C3</b> (<code>da3d5ae</code>) กับ <b>C5</b> (<code>35cc479</code>) จะมีไฟล์ทั้ง 5 ใบเหมือนกันทุกบรรทัด แต่ประวัติยังคงร่องรอยการทดลอง <b>C4</b> (<code>0.858</code>) ไว้ให้สืบย้อนได้ว่าเคยลองตัด <code>days_late</code> แล้ว
      </div>

      {render_stage_badges(has_bare=True, has_ai=True)}
    </div>
    """
