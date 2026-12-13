"""สไลด์หน้า 20–47: HEAD (20–24) · เปลี่ยนชื่อและลบ (25–29) · Fast-forward (30–35) · 3-way merge (36–41) · Conflict (42–47)."""
from assets_loader import canonical_cmd
from scene_common import (
    GRID_CX,
    GRID_NODE_CY,
    GRID_NODE_H,
    GRID_NODE_TOP,
    GRID_NODE_W,
    content_slide,
    dark_slide,
    guess_box_html,
    mini_term_html,
    render_commit_nodes_and_links,
    render_stage_badges,
)


def build_branch_and_merge_slides(reg):
    slides = []
    g_head = "4 · ตัวชี้ HEAD และการสลับกิ่ง (git switch)"
    g_ren = "5 · เปลี่ยนชื่อและลบ branch (-m / -d / -D)"
    g_ff = "6 · รวมงานแบบ Fast-forward"
    g_3w = "7 · รวมงานแบบ 3-way Merge"
    g_conf = "8 · การแก้ Merge Conflict"

    nodes5, links5 = render_commit_nodes_and_links(count=5, tip_idx=4)
    nodes6_tip5, links6 = render_commit_nodes_and_links(count=6, tip_idx=5)
    nodes6_tip4, _ = render_commit_nodes_and_links(count=6, tip_idx=4, extra_classes={5: "cn-purple"})
    tip5_x = GRID_CX[4]  # 974
    tip6_x = GRID_CX[5]  # 1190

    # ==================================================================
    # Scene C (Slides 20–24): HEAD & git switch (Fixed 5-commit grid)
    # ==================================================================
    # ------------------------------------------------------------------ 20. Scene C Frame 1 (HEAD -> main)
    st20 = f"""
    <div class="scene-stage" data-scene="C" data-step="head-main">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div class="sp sp-person-intern sp-abs" style="left:26px;top:26px;width:72px;height:72px"></div>
      <div style="position:absolute;left:108px;top:36px;z-index:8;background:#ffffff;border:2px solid #cbd5e1;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
        <code>HEAD</code> ชี้ไปที่ป้าย branch ปัจจุบัน (<code>HEAD → main</code>) แล้วป้าย <code>main</code> ชี้ไปที่ <code>22fb8b1</code>
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:928px;top:60px">main</div>

      <div class="sp sp-head-pin sp-abs" style="left:1106px;top:54px;width:48px;height:58px"></div>
      <div class="head-badge" style="left:1160px;top:60px">HEAD</div>

      {nodes5}
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1104" y1="84" x2="1032" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1022,84 1036,76 1036,92" fill="#d97706"/>
      </svg>

      <div class="vis-card vc-amber" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-head-pin" style="width:56px;height:64px;flex:none"></div>
        <div class="vc-body">
          <b>HEAD = เข็มหมุดบอกตำแหน่งยืนของคุณตอนนี้</b><br>
          เมื่อโฟลเดอร์งานสะอาด ไฟล์ที่ Git ติดตามจะตรงกับ commit ที่ <code>HEAD</code> ชี้
        </div>
      </div>
      {guess_box_html(
          'เมื่อเห็น <code>HEAD → main</code> แสดงว่าไฟล์ <code>train.py</code> และ <code>result.txt</code><br>ในโฟลเดอร์งานตอนนี้ตรงกับ commit ที่ป้ายใดชี้?',
          left=754, top=484, width=686, height=114, anchor="c-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_head, "HEAD ชี้ main", "ตอนที่ 2 · ตัวชี้ HEAD บอกกิ่งที่กำลังยืนอยู่",
        "<code>HEAD</code> ชี้ไปที่ป้าย <code>main</code> เพื่อบอกว่าเรากำลังทำงานอยู่บนกิ่ง <code>main</code>",
        st20,
        "ใน Git ปกติ <code>HEAD</code> จะชี้ที่ชื่อ branch (ไม่ใช่ชี้ commit ตรง ๆ) และเมื่อ commit ป้ายที่ <code>HEAD</code> ชี้จะเลื่อนตาม",
        has_ai=True,
        scene_group="C",
    ))

    # ------------------------------------------------------------------ 21. Scene C Frame 2 (git branch *)
    cmd_branch = canonical_cmd(99, "git branch")
    st21 = f"""
    <div class="scene-stage" data-scene="C" data-step="git-branch">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#ffffff;border:2px solid var(--navy);border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
        สั่ง <code>git branch</code> เพื่อขอดูรายชื่อกิ่งในเครื่อง — ดอกจัน <code>*</code> แสดงตำแหน่งที่ <code>HEAD</code> ชี้อยู่
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:860px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:910px;top:60px">* main</div>

      <div class="sp sp-head-pin sp-abs" style="left:1106px;top:54px;width:48px;height:58px"></div>
      <div class="head-badge" style="left:1160px;top:60px">HEAD</div>

      {nodes5}
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1104" y1="84" x2="1044" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1034,84 1048,76 1048,92" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git branch</div>'
          '<div class="mt-out"><span class="mt-hl">* main</span></div>',
          left=16, top=484, width=722, height=114, anchor="c-term"
      )}
      {guess_box_html(
          'เครื่องหมายดอกจัน <code>*</code> หน้าชื่อกิ่งในผลของ <code>git branch</code><br>แทนตำแหน่งของตัวชี้ใดในกราฟ?',
          left=754, top=484, width=686, height=114, anchor="c-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_head, "ดูดอกจัน *", "ตอนที่ 2 · เช็กกิ่งปัจจุบันด้วย git branch",
        "คำสั่ง <code>git branch</code> แสดงกิ่งทั้งหมดในเครื่องและใส่ดอกจัน <code>*</code> หน้ากิ่งที่ <code>HEAD</code> ชี้อยู่",
        st21,
        "ฝึกนิสัยพิมพ์ <code>git branch</code> ตรวจดอกจัน <code>*</code> ทุกครั้งก่อนแก้โค้ด เปลี่ยนชื่อกิ่ง หรือสั่ง merge",
        cmd=cmd_branch,
        cmd_tone="navy",
        has_ai=True,
        scene_group="C",
    ))

    # ------------------------------------------------------------------ 22. Scene C Frame 3 [EXPORT: w03-C-01.png]
    cmd_br_create = canonical_cmd(138, "git branch fix/model")
    st22 = f"""
    <div class="scene-stage" data-scene="C" data-step="create-branch">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#fff4e5;border:2px solid #e87f1c;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">
        <code>git branch fix/model</code> สร้างป้ายใหม่เท่านั้น — <b>ยังไม่สลับเข้าไป</b> ดอกจัน <code>*</code> จึงยังอยู่ที่ <code>main</code>
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:860px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:910px;top:60px">* main</div>

      <div class="sp sp-head-pin sp-abs" style="left:1106px;top:54px;width:48px;height:58px"></div>
      <div class="head-badge" style="left:1160px;top:60px">HEAD</div>

      {nodes5}

      <div class="sp sp-branch-tag sp-abs" style="left:842px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:894px;top:370px;opacity:0.9">fix/model</div>

      <div style="position:absolute;left:1110px;top:376px;z-index:9;background:#e3f5f4;border:2px solid var(--teal);color:#0b5d5b;font-size:20px;font-weight:700;padding:4px 16px;border-radius:10px;line-height:1.6">
        ป้ายใหม่ (ยังไม่มี *)
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1104" y1="84" x2="1044" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1034,84 1048,76 1048,92" fill="#d97706"/>
        <line x1="{tip5_x}" y1="368" x2="{tip5_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip5_x},305 {tip5_x - 8},318 {tip5_x + 8},318" fill="#0f8f8c"/>
      </svg>

      {mini_term_html(
          '<div style="display:flex;gap:22px">'
          '  <div style="flex:1.1"><div><span class="mt-p">$</span>git branch fix/model</div></div>'
          '  <div style="flex:0.9;border-left:1.5px solid #2b446b;padding-left:16px"><div><span class="mt-p">$</span>git branch</div><div class="mt-out">  fix/model\n<span class="mt-hl">* main</span></div></div>'
          '</div>',
          left=16, top=484, width=722, height=114, anchor="c-term"
      )}
      {guess_box_html(
          'หลังสั่ง <code>git branch fix/model</code> แล้วสั่ง <code>git branch</code><br>ดอกจัน <code>*</code> จะอยู่หน้าชื่อกิ่งใด?',
          left=754, top=484, width=686, height=114, anchor="c-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_head, "สร้าง fix/model", "ตอนที่ 2 · สร้าง branch ใหม่ด้วย git branch",
        "สั่ง <code>git branch fix/model</code> เกิดป้ายใหม่ที่ <code>22fb8b1</code> แต่ <code>HEAD</code> และ <code>*</code> ยังอยู่ที่ <code>main</code>",
        st22,
        "จุดที่พลาดบ่อย: สร้าง branch แล้วลืมสลับเข้าไป — ถ้ามีงานใน staging area และสร้าง commit ใหม่สำเร็จขณะดาวอยู่ที่ <code>main</code> ป้าย <code>main</code> จะเลื่อน",
        cmd=cmd_br_create,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-C-01.png",
        scene_group="C",
    ))

    # ------------------------------------------------------------------ 23. Scene C Frame 4 (git switch)
    cmd_switch_fix = canonical_cmd(144, "git switch fix/model")
    st23 = f"""
    <div class="scene-stage" data-scene="C" data-step="switch">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div class="sp sp-person-intern sp-abs" style="left:26px;top:26px;width:72px;height:72px"></div>
      <div style="position:absolute;left:108px;top:36px;z-index:8;background:#ffffff;border:2px solid #cbd5e1;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
        <code>git switch</code> ย้าย <code>HEAD</code> มาที่กิ่งใหม่ · <span style="color:var(--muted)">รุ่นเก่าใช้</span> <code style="font-family:var(--mono);background:#e6eef8;color:#0e3a75;padding:0 6px;border-radius:5px">git checkout</code>
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px;opacity:0.62"></div>
      <div class="btag btag-main is-muted" style="left:928px;top:60px">main</div>
      <div class="head-ghost" style="left:1078px;top:58px">HEAD (เดิม)</div>

      {nodes5}

      <div style="position:absolute;left:1126px;top:216px;z-index:10;background:var(--code-bg);color:#fde68a;border:2.5px solid #e87f1c;border-radius:12px;padding:6px 14px;font-family:var(--mono);font-size:20px;font-weight:700;white-space:nowrap;box-shadow:0 8px 18px rgba(17,32,53,0.22)">
        git switch fix/model
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:826px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:878px;top:370px">* fix/model</div>

      <div class="sp sp-head-pin sp-abs" style="left:1168px;top:364px;width:48px;height:58px"></div>
      <div class="head-badge" style="left:1222px;top:370px">HEAD</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#7c93b5" stroke-width="3.5" stroke-dasharray="6 4"/>
        <polygon points="{tip5_x},194 {tip5_x - 7},182 {tip5_x + 7},182" fill="#7c93b5"/>
        <line x1="1076" y1="84" x2="1032" y2="84" stroke="#d97706" stroke-width="3" stroke-dasharray="5 4" opacity="0.72"/>
        <polygon points="1024,84 1035,78 1035,90" fill="#d97706" opacity="0.72"/>
        <line x1="{tip5_x}" y1="368" x2="{tip5_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip5_x},305 {tip5_x - 8},318 {tip5_x + 8},318" fill="#0f8f8c"/>
        <line x1="1166" y1="395" x2="1086" y2="395" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1076,395 1090,387 1090,403" fill="#d97706"/>
        <path d="M 1246,84 C 1368,94 1396,294 1338,362" fill="none" stroke="#e87f1c" stroke-width="4.5" stroke-dasharray="8 5"/>
        <polygon points="1332,370 1346,364 1335,354" fill="#e87f1c"/>
      </svg>

      {mini_term_html(
          '<div style="display:flex;gap:22px">'
          '  <div style="flex:1.25"><div><span class="mt-p">$</span>git switch fix/model</div><div class="mt-out"><span class="mt-ok">Switched to branch \'fix/model\'</span></div></div>'
          '  <div style="flex:0.85;border-left:1.5px solid #2b446b;padding-left:16px"><div><span class="mt-p">$</span>git branch</div><div class="mt-out"><span class="mt-hl">* fix/model</span>\n  main</div></div>'
          '</div>',
          left=16, top=484, width=722, height=114, anchor="c-term"
      )}
      {guess_box_html(
          'ถ้าสร้าง commit ใหม่สำเร็จขณะที่ <code>HEAD</code> ชี้ <code>fix/model</code><br>ป้ายกิ่งใดจะเลื่อนตาม ระหว่าง <code>main</code> กับ <code>fix/model</code>?',
          left=754, top=484, width=686, height=114, anchor="c-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_head, "สลับเข้า fix/model", "ตอนที่ 2 · สลับกิ่งด้วย git switch",
        "สั่ง <code>git switch fix/model</code> — ป้าย <code>HEAD</code> ย้ายจาก <code>main</code> มาชี้ <code>fix/model</code>",
        st23,
        "ทั้ง <code>main</code> และ <code>fix/model</code> ยังชี้ <code>22fb8b1</code> เดียวกัน แต่ดอกจัน <code>*</code> (<code>HEAD</code>) ย้ายมาอยู่ที่ <code>fix/model</code> แล้ว",
        cmd=cmd_switch_fix,
        cmd_tone="amber",
        has_ai=True,
        scene_group="C",
    ))

    # ------------------------------------------------------------------ 24. Scene C Frame 5 [EXPORT: w03-C-02.png]
    st24 = f"""
    <div class="scene-stage" data-scene="C" data-step="switch-c">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:448px"></div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px;opacity:0.62"></div>
      <div class="btag btag-main is-muted" style="left:928px;top:60px">main</div>

      {nodes5}

      <div class="sp sp-branch-tag sp-abs" style="left:826px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:878px;top:370px">* fix/model</div>

      <div class="sp sp-head-pin sp-abs" style="left:1168px;top:364px;width:48px;height:58px"></div>
      <div class="head-badge" style="left:1222px;top:370px">HEAD</div>

      <!-- กรอบเทียบทางลัด switch -c และ checkout รุ่นเก่า -->
      <div class="vis-card vc-teal" style="left:28px;top:30px;width:812px;height:142px;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:10px 18px">
        <div style="flex:1">
          <div style="font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">ตัวอย่างทางลัด (ใช้ใน LAB 2–3 · ยังไม่รันใน LAB 1)</div>
          <div style="font-family:var(--mono);font-size:21px;font-weight:700;color:var(--navy);background:#ffffff;border:2px solid var(--teal);border-radius:10px;padding:4px 12px;margin-top:4px;line-height:1.62">git switch -c &lt;ชื่อกิ่ง&gt;</div>
        </div>
        <div style="width:2px;height:94px;background:#99d6d2"></div>
        <div style="flex:0.85;font-size:20px;font-weight:700;color:var(--muted);line-height:1.62">
          เท่ากับสั่ง 2 ขั้น:<br>
          <code>git branch</code> + <code>git switch</code><br>
          <span style="color:#53388d">รุ่นเก่าใช้ <code>git checkout</code></span>
        </div>
      </div>

      <!-- ป้ายกำกับตัวอย่าง LAB 2 อยู่นอกกรอบ Terminal -->
      <div style="position:absolute;left:16px;top:434px;z-index:9;background:#fff4e5;border:2px solid #e87f1c;color:#9a3412;font-size:20px;font-weight:700;padding:2px 16px;border-radius:10px;line-height:1.62">
        ตัวอย่างสำหรับ LAB 2 (หลังจบ LAB 1 แล้ว)
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#7c93b5" stroke-width="3.5" stroke-dasharray="6 4"/>
        <polygon points="{tip5_x},194 {tip5_x - 7},182 {tip5_x + 7},182" fill="#7c93b5"/>
        <line x1="{tip5_x}" y1="368" x2="{tip5_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip5_x},305 {tip5_x - 8},318 {tip5_x + 8},318" fill="#0f8f8c"/>
        <line x1="1166" y1="395" x2="1086" y2="395" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1076,395 1090,387 1090,403" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git switch -c metric/recall</div>'
          '<div class="mt-out"><span class="mt-ok">Switched to a new branch \'metric/recall\'</span></div>',
          left=16, top=484, width=722, height=114, anchor="c-term",
          body_style="padding:14px 16px;line-height:1.52"
      )}
      {guess_box_html(
          'หลังรันตัวอย่าง <code>git switch -c metric/recall</code> ใน LAB 2<br>ดอกจัน <code>*</code> (<code>HEAD</code>) จะอยู่ที่กิ่งใด?',
          left=754, top=484, width=686, height=114, anchor="c-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_head, "ทางลัด switch -c", "ตอนที่ 2 · ทางลัด git switch -c และ git checkout รุ่นเก่า",
        "เมื่อสร้าง commit ขณะ <code>HEAD</code> ชี้ <code>fix/model</code> เฉพาะป้าย <code>fix/model</code> จะเลื่อนตาม — และสร้าง+สลับทีเดียวได้ด้วย <code>git switch -c</code>",
        st24,
        "ใน LAB 1 เรายังเดินต่อบน <code>fix/model</code> ส่วนทางลัด <code>git switch -c</code> จะเริ่มใช้จริงใน LAB 2 (ใช้ <code>switch</code> แทน <code>checkout</code> รุ่นเก่า)",
        cmd=None,
        has_ai=True,
        export_name="w03-C-02.png",
        scene_group="C",
    ))

    # ==================================================================
    # Scene D (Slides 25–29): Rename (-m), commit 0e566e0, switch main, -d vs -D
    # ==================================================================
    # ------------------------------------------------------------------ 25. Scene D Frame 1 (Rename -m)
    cmd_rename = canonical_cmd(151, "git branch -m fix/scaling")
    st25 = f"""
    <div class="scene-stage" data-scene="D" data-step="rename">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;max-width:810px;z-index:8;background:#fff4e5;border:2px solid #e87f1c;border-radius:12px;padding:6px 16px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">
        ตรวจ <code>*</code> ก่อนเสมอ! <code>git branch -m</code> เปลี่ยนชื่อกิ่งที่ <code>HEAD</code> ยืนอยู่
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px;opacity:0.62"></div>
      <div class="btag btag-main is-muted" style="left:928px;top:60px">main</div>

      {nodes5}

      <!-- ป้ายเดิม (ขีดฆ่า) -> ป้ายใหม่ fix/scaling -->
      <div class="btag btag-ghost" style="left:584px;top:370px">fix/model</div>
      <div class="sp sp-branch-tag sp-abs" style="left:812px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:864px;top:370px">* fix/scaling</div>

      <div class="sp sp-head-pin sp-abs" style="left:1182px;top:364px;width:48px;height:58px"></div>
      <div class="head-badge" style="left:1236px;top:370px">HEAD</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links5}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#7c93b5" stroke-width="3.5" stroke-dasharray="6 4"/>
        <polygon points="{tip5_x},194 {tip5_x - 7},182 {tip5_x + 7},182" fill="#7c93b5"/>
        <line x1="744" y1="394" x2="796" y2="394" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="806,394 792,386 792,402" fill="#0f8f8c"/>
        <line x1="{tip5_x}" y1="368" x2="{tip5_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip5_x},305 {tip5_x - 8},318 {tip5_x + 8},318" fill="#0f8f8c"/>
        <line x1="1180" y1="395" x2="1102" y2="395" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1092,395 1106,387 1106,403" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div style="display:flex;gap:22px">'
          '  <div style="flex:1.15"><div><span class="mt-p">$</span>git branch -m fix/scaling</div></div>'
          '  <div style="flex:0.85;border-left:1.5px solid #2b446b;padding-left:16px"><div><span class="mt-p">$</span>git branch</div><div class="mt-out"><span class="mt-hl">* fix/scaling</span>\n  main</div></div>'
          '</div>',
          left=16, top=484, width=722, height=114, anchor="d-term"
      )}
      {guess_box_html(
          'ถ้าลืมสลับออกจาก <code>main</code> แล้วสั่ง <code>git branch -m fix/scaling</code><br>กิ่งใดจะถูกเปลี่ยนชื่อ?',
          left=754, top=484, width=686, height=114, anchor="d-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ren, "เปลี่ยนชื่อ branch", "ตอนที่ 2 · ยืนยันดาวก่อนเปลี่ยนชื่อด้วย git branch -m",
        "เมื่อดอกจัน <code>*</code> อยู่ที่ <code>fix/model</code> สั่ง <code>git branch -m fix/scaling</code> เพื่อเปลี่ยนชื่อให้สื่อถึงงาน",
        st25,
        "เฉพาะป้ายชื่อที่เปลี่ยน — ตัว commit <code>22fb8b1</code> และไฟล์ทุกใบยังคงเดิม (ถ้าเผลอเปลี่ยนชื่อ <code>main</code> ให้สั่ง <code>git branch -m main</code> คืนทันที)",
        cmd=cmd_rename,
        cmd_tone="teal",
        has_ai=True,
        scene_group="D",
    ))

    # ------------------------------------------------------------------ 26. Scene D Frame 2 [EXPORT: w03-D-01.png]
    cmd_commit_scale = canonical_cmd(171, 'git commit -m "Scale features to fix ConvergenceWarning"')
    st26 = f"""
    <div class="scene-stage" data-scene="D" data-step="commit-scaling">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;max-width:810px;z-index:8;background:#e3f5f4;border:2px solid var(--teal);border-radius:12px;padding:6px 16px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.6">
        <code>0e566e0</code> (<code>0.877</code>, ไร้คำเตือน) เกิดบน <code>fix/scaling</code> · <code>main</code> นิ่งที่ <code>22fb8b1</code>
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:878px;top:56px;width:44px;height:54px;opacity:0.75"></div>
      <div class="btag btag-main is-muted" style="left:928px;top:60px">main</div>

      {nodes6_tip5}

      <div class="sp sp-branch-tag sp-abs" style="left:1032px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-teal" style="left:1084px;top:370px">* fix/scaling</div>

      <div class="sp sp-head-pin sp-abs" style="left:1292px;top:54px;width:44px;height:54px"></div>
      <div class="head-badge" style="left:1340px;top:60px">HEAD</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#7c93b5" stroke-width="3.5" stroke-dasharray="6 4"/>
        <polygon points="{tip5_x},194 {tip5_x - 7},182 {tip5_x + 7},182" fill="#7c93b5"/>
        <line x1="{tip6_x}" y1="368" x2="{tip6_x}" y2="314" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="{tip6_x},305 {tip6_x - 8},318 {tip6_x + 8},318" fill="#0f8f8c"/>
        <path d="M 1388,112 L 1388,395 L 1326,395" fill="none" stroke="#d97706" stroke-width="4"/>
        <polygon points="1316,395 1330,387 1330,403" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git commit -m "Scale features to fix ConvergenceWarning"</div>'
          '<div class="mt-out">[fix/scaling <span class="mt-hl">0e566e0</span>] Scale features to fix ConvergenceWarning\n'
          ' 2 files changed, 4 insertions(+), 2 deletions(-)</div>',
          left=16, top=484, width=746, height=114, anchor="d-term",
          body_style="padding:8px 14px;line-height:1.42;letter-spacing:-0.045em"
      )}
      {guess_box_html(
          'หลังสร้าง commit <code>0e566e0</code> บน <code>fix/scaling</code> แล้ว<br>ป้าย <code>main</code> ยังชี้อยู่ที่ commit รหัสใด?',
          left=778, top=484, width=662, height=114, anchor="d-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ren, "commit บน fix/scaling", "ตอนที่ 2 · commit เดินเฉพาะกิ่งที่ HEAD ชี้",
        "commit <code>0e566e0</code> เพิ่ม <code>StandardScaler</code> บน <code>fix/scaling</code> โดยป้าย <code>main</code> ยังอยู่ที่ <code>22fb8b1</code>",
        st26,
        "ป้าย <code>fix/scaling</code> ขยับไปช่องขวาที่ <code>0e566e0</code> ตาม <code>HEAD</code> ส่วนรุ่น <code>0.880</code> บน <code>main</code> ปลอดภัยไม่เปลี่ยนแปลง",
        cmd=cmd_commit_scale,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-D-01.png",
        scene_group="D",
    ))

    # ------------------------------------------------------------------ 27. Scene D Frame 3 (Switch back to main)
    cmd_switch_main = canonical_cmd(192, "git switch main")
    st27 = f"""
    <div class="scene-stage" data-scene="D" data-step="switch-main-back">
      <div class="zone-wash wash-navy" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;max-width:810px;z-index:8;background:#ffffff;border:2px solid var(--navy);border-radius:12px;padding:6px 16px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
        สลับกลับ <code>main</code> → <code>0.880</code> และไม่พบ <code>StandardScaler</code> ใน <code>train.py</code>
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:860px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:910px;top:60px">* main</div>

      <div class="sp sp-head-pin sp-abs" style="left:1098px;top:54px;width:46px;height:56px"></div>
      <div class="head-badge" style="left:1150px;top:60px">HEAD</div>

      {nodes6_tip4}

      <div class="sp sp-branch-tag sp-abs" style="left:1046px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-purple" style="left:1098px;top:370px">fix/scaling</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1096" y1="84" x2="1044" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1034,84 1048,76 1048,92" fill="#d97706"/>
        <line x1="{tip6_x}" y1="368" x2="{tip6_x}" y2="314" stroke="#6d4bb3" stroke-width="4.5"/>
        <polygon points="{tip6_x},305 {tip6_x - 8},318 {tip6_x + 8},318" fill="#6d4bb3"/>
      </svg>

      {mini_term_html(
          '<div style="display:flex;gap:14px">'
          '  <div style="flex:0.78"><div><span class="mt-p">$</span>cat result.txt</div><div class="mt-out"><span class="mt-ok">accuracy = 0.880</span></div></div>'
          '  <div style="flex:1.58;border-left:1.5px solid #2b446b;padding-left:14px"><div><span class="mt-p">$</span>grep -c StandardScaler train.py</div><div class="mt-out"><span class="mt-hl">0</span></div></div>'
          '</div>',
          left=16, top=484, width=722, height=114, anchor="d-term",
          body_style="padding:10px 14px;letter-spacing:-0.03em"
      )}
      {guess_box_html(
          'ถ้าสั่ง <code>git branch -d fix/scaling</code> ตอนนี้ขณะที่ <code>0e566e0</code><br>ยังไม่ได้รวมเข้า <code>main</code> Git จะยอมลบหรือไม่?',
          left=754, top=484, width=686, height=114, anchor="d-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ren, "สลับกลับ main", "ตอนที่ 2 · สลับกลับ main และลองลบกิ่งที่ยังไม่รวม",
        "สั่ง <code>git switch main</code> ไฟล์ที่ติดตามกลับเป็นรุ่น <code>0.880</code> ทันที ส่วน <code>0e566e0</code> ยังรออยู่บน <code>fix/scaling</code>",
        st27,
        "ปิดแท็บไฟล์ใน JupyterLab ก่อนสั่ง <code>git switch main</code> เสมอ เพื่อให้ไฟล์ในตัวแก้โค้ดตรงกับดิสก์",
        cmd=cmd_switch_main,
        cmd_tone="amber",
        has_ai=True,
        scene_group="D",
    ))

    # ------------------------------------------------------------------ 28. Scene D Frame 4 (not fully merged — crop advice hint!)
    cmd_del_safe = canonical_cmd(204, "git branch -d fix/scaling")
    st28 = f"""
    <div class="scene-stage" data-scene="D" data-step="not-fully-merged">
      <div class="zone-wash wash-red" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div class="sp sp-shield-check sp-abs" style="left:26px;top:24px;width:74px;height:74px"></div>
      <div style="position:absolute;left:110px;top:36px;max-width:730px;z-index:8;background:#fdecec;border:2px solid #c92a2a;border-radius:12px;padding:6px 16px;font-size:20px;font-weight:700;color:#991b1b;line-height:1.6">
        Git ปฏิเสธการลบ! ป้องกันไม่ให้ทิ้ง <code>0e566e0</code> ที่ยังไม่รวม
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:860px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:910px;top:60px">* main</div>
      <div class="head-badge" style="left:1098px;top:60px">HEAD</div>

      {nodes6_tip4}

      <div class="sp sp-stop sp-abs" style="left:1032px;top:364px;width:54px;height:54px"></div>
      <div class="btag btag-red" style="left:1094px;top:370px">fix/scaling (ยังไม่รวม!)</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1096" y1="84" x2="1044" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1034,84 1048,76 1048,92" fill="#d97706"/>
        <line x1="{tip6_x}" y1="368" x2="{tip6_x}" y2="314" stroke="#c92a2a" stroke-width="4.5"/>
        <polygon points="{tip6_x},305 {tip6_x - 8},318 {tip6_x + 8},318" fill="#c92a2a"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git branch -d fix/scaling</div>'
          '<div class="mt-out"><span class="mt-err">error: the branch \'fix/scaling\' is not fully merged</span>\n'
          'hint: If you are sure you want to delete it, run \'git branch -D fix/scaling\'</div>',
          left=16, top=484, width=854, height=114, anchor="d-term",
          body_style="padding:8px 12px;line-height:1.42;letter-spacing:-0.06em"
      )}
      {guess_box_html(
          'เหตุใด Git จึงปฏิเสธ <code>git branch -d fix/scaling</code><br>ทั้งที่เรากลับมาอยู่บน <code>main</code> แล้ว?',
          left=884, top=484, width=556, height=114, anchor="d-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ren, "ป้องกันลบงานยังไม่รวม", "ตอนที่ 2 · git branch -d ป้องกันลบงานที่ยังไม่ merge",
        "<code>git branch -d fix/scaling</code> แจ้ง <code>not fully merged</code> เพราะ <code>0e566e0</code> ยังไม่ได้รวมเข้า <code>main</code>",
        st28,
        "ใน LAB 1 ขั้นที่ 6 เราลองสั่ง <code>-d</code> เพื่อเห็นระบบป้องกันนี้จริง — <b>ห้ามใช้ <code>-D</code> ใน LAB</b> เพราะเราต้องการรวม <code>fix/scaling</code>",
        cmd=cmd_del_safe,
        cmd_tone="red",
        has_ai=True,
        scene_group="D",
    ))

    # ------------------------------------------------------------------ 29. Scene D Frame 5 [EXPORT: w03-D-03.png]
    st29 = f"""
    <div class="scene-stage" data-scene="D" data-step="delete-D-explain">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:218px;border:2px solid #99d6d2"></div>
      <div class="zone-wash wash-red" style="left:16px;top:250px;width:1424px;height:212px;border:2px dashed #fca5a5"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <!-- แถวบน: กราฟจริงของ fix/scaling ที่ -d ป้องกันไว้ -->
        <line x1="168" y1="142" x2="366" y2="142" stroke="#12305e" stroke-width="5"/>
        <polygon points="156,142 170,134 170,150" fill="#12305e"/>
        <circle cx="136" cy="142" r="18" fill="#12305e"/>
        <circle cx="386" cy="142" r="18" fill="#0f8f8c"/>
        <!-- แถวล่าง: ตัวอย่างแยก exp/draft ที่ -D บังคับลบป้าย -->
        <line x1="168" y1="364" x2="366" y2="364" stroke="#94a3b8" stroke-width="4" stroke-dasharray="6 4"/>
        <circle cx="136" cy="364" r="18" fill="#12305e"/>
        <circle cx="386" cy="364" r="18" fill="#ffffff" stroke="#c92a2a" stroke-width="4" stroke-dasharray="5 4"/>
      </svg>

      <!-- แถวบน: git branch -d (ปลอดภัย · ใช้ใน LAB) -->
      <div style="position:absolute;left:34px;top:28px;width:546px;z-index:8;display:flex;align-items:center;gap:12px">
        <div class="sp sp-shield-check" style="width:50px;height:50px;flex:none"></div>
        <div class="vc-title" style="color:var(--teal-dark)"><code>git branch -d</code> (ปลอดภัย · ใช้ใน LAB)</div>
      </div>
      <div class="btag btag-main" style="left:46px;top:172px;font-size:20px;padding:1px 12px">main (22fb8b1)</div>
      <div class="btag btag-teal" style="left:256px;top:172px;font-size:20px;padding:1px 12px">fix/scaling (0e566e0)</div>

      <div style="position:absolute;left:604px;top:30px;width:812px;z-index:8;display:flex;flex-direction:column;gap:8px">
        <div class="vc-body" style="color:#0b5d5b;font-weight:700">
          ป้องกันลบเมื่อ commit ยังไม่รวมเข้ากิ่งปัจจุบัน (หรือ upstream ที่ผูกไว้) — หลัง PR ต้องตรวจผล+กราฟบน <code>main</code> ก่อนสั่ง <code>-d</code>
        </div>
        <div class="mini-term" style="position:static;width:100%;height:auto">
          <div class="mt-body" style="padding:8px 14px;line-height:1.42;letter-spacing:-0.03em">
            <div><span class="mt-p">$</span>git branch -d fix/scaling</div>
            <div class="mt-out-wrap"><span class="mt-err">error: the branch 'fix/scaling' is not fully merged</span>
hint: If you are sure you want to delete it, run 'git branch -D fix/scaling'</div>
          </div>
        </div>
      </div>

      <!-- แถวล่าง: git branch -D (บังคับลบ · ไม่ใช้ใน LAB) -->
      <div style="position:absolute;left:34px;top:262px;width:546px;z-index:8;display:flex;align-items:center;gap:12px">
        <div class="sp sp-stop" style="width:50px;height:50px;flex:none"></div>
        <div class="vc-title" style="color:#991b1b"><code>git branch -D</code> (บังคับลบ · ไม่ใช้ใน LAB)</div>
      </div>
      <div class="btag btag-main is-muted" style="left:94px;top:392px;font-size:20px;padding:1px 12px">main</div>
      <div class="btag btag-ghost" style="left:256px;top:392px;font-size:20px;padding:1px 12px">exp/draft (ลบป้ายแล้ว)</div>

      <div style="position:absolute;left:604px;top:272px;width:812px;z-index:8;display:flex;flex-direction:column;gap:10px">
        <div style="background:#ffffff;border:2px solid #c92a2a;border-radius:12px;padding:10px 16px;font-size:20px;font-weight:700;color:#7f1d1d;line-height:1.65">
          <code>git branch -D exp/draft</code> → <span style="color:#991b1b">บังคับลบป้ายแม้ยังไม่รวม commit ที่ยังไม่รวมจะหลุดจากกราฟปกติ</span>
        </div>
        <div class="vc-body" style="color:#991b1b;font-weight:700">
          ใน LAB 1–3 <b>ห้ามใช้ <code>-D</code></b> — หาก <code>-d</code> ถูกปฏิเสธให้หยุดตรวจกราฟและถามผู้สอนก่อนเสมอ
        </div>
      </div>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:686px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-branch-tag" style="width:52px;height:52px;flex:none"></div>
        <div class="vc-body">
          <b>หลักจำง่าย:</b> <code>-d</code> ตัวเล็ก = ลบแบบตรวจความปลอดภัย · <code>-D</code> ตัวใหญ่ = บังคับลบ (ใช้เฉพาะงานที่ตั้งใจทิ้ง)
        </div>
      </div>
      {guess_box_html(
          'ระหว่าง <code>git branch -d</code> กับ <code>git branch -D</code><br>คำสั่งใดปลอดภัยกว่าสำหรับลบ branch หลังตรวจว่า merge ครบแล้ว?',
          left=718, top=484, width=722, height=114, anchor="d-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ren, "เทียบ -d กับ -D", "ตอนที่ 2 · อธิบายความเสี่ยงของ git branch -D (ไม่ใช้ใน LAB)",
        "<code>git branch -D</code> บังคับลบป้ายที่ยังไม่รวม ใช้เฉพาะงานทดลองที่ตั้งใจทิ้ง (เช่น <code>exp/draft</code>)",
        st29,
        "ในกราฟหลักเรายังคง <code>fix/scaling</code> ไว้ครบถ้วน เพื่อเตรียมรวมเข้า <code>main</code> ด้วย <code>git merge</code> ในตอนถัดไป",
        has_ai=True,
        export_name="w03-D-03.png",
        scene_group="D",
    ))

    # ==================================================================
    # Scene E (Slides 30–35): Merge Divider + Fast-forward
    # ==================================================================
    # ------------------------------------------------------------------ 30. Merge Divider
    slides.append(dark_slide(
        reg, g_ff, "คั่นตอน · Merge", "w03_div_merge",
        "ตอนที่ 3 · การรวมงานกลับเข้า main (git merge)",
        "รวมงานหลายกิ่งกลับเข้า<br><code>main</code> ได้อย่างไร?",
        "จาก <b>Fast-forward</b> เมื่อเลื่อนป้ายตามได้ สู่ <b>3-way merge</b> เมื่อทั้งสองกิ่งมี commit เพิ่มจากฐานร่วม และวิธีแก้เมื่อ <b>conflict</b> ชนบรรทัดเดียวกัน",
        chips=[("Fast-forward", "teal"), ("3-way merge", "teal"), ("Merge conflict", "amber")],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 31. Scene E Frame 1 [EXPORT: w03-E-01.png]
    st31 = f"""
    <div class="scene-stage" data-scene="E" data-step="before-ff">
      <div class="zone-wash wash-teal" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;max-width:810px;z-index:8;background:#e9eff8;border:2px solid var(--navy);border-radius:12px;padding:6px 16px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
        ยืนบนกิ่งปลายทาง (<code>main</code>) เสมอ · <code>fix/scaling</code> นำหน้า 1 commit
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:860px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:910px;top:60px">* main</div>
      <div class="sp sp-head-pin sp-abs" style="left:1098px;top:54px;width:46px;height:56px"></div>
      <div class="head-badge" style="left:1150px;top:60px">HEAD</div>

      {nodes6_tip4}

      <div class="sp sp-branch-tag sp-abs" style="left:1046px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-purple" style="left:1098px;top:370px">fix/scaling</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1096" y1="84" x2="1044" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1034,84 1048,76 1048,92" fill="#d97706"/>
        <line x1="{tip6_x}" y1="368" x2="{tip6_x}" y2="314" stroke="#6d4bb3" stroke-width="4.5"/>
        <polygon points="{tip6_x},305 {tip6_x - 8},318 {tip6_x + 8},318" fill="#6d4bb3"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-merge-join" style="width:62px;height:62px;flex:none"></div>
        <div class="vc-body">
          <code>main</code> ยังอยู่ที่ <code>22fb8b1</code> ไม่มี commit ใหม่แทรก<br>
          <code>fix/scaling</code> อยู่ที่ <code>0e566e0</code> ต่อตรงจาก <code>22fb8b1</code>
        </div>
      </div>
      {guess_box_html(
          'ก่อนสั่ง <code>git merge fix/scaling</code> เราต้องสลับ <code>HEAD</code><br>มาอยู่ที่กิ่งใด (<code>main</code> หรือ <code>fix/scaling</code>)?',
          left=754, top=484, width=686, height=114, anchor="e-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ff, "ก่อนรวมแบบ FF", "ตอนที่ 3 · สถานะก่อนรวม fix/scaling เข้า main",
        "<code>HEAD → main</code> อยู่ที่ <code>22fb8b1</code> และ <code>fix/scaling</code> นำหน้าอยู่ 1 commit บนสายตรงเดียวกัน",
        st31,
        "ตรวจด้วย <code>git branch</code> ให้ดอกจัน <code>*</code> อยู่หน้า <code>main</code> เสมอก่อนสั่ง <code>git merge fix/scaling</code>",
        has_ai=True,
        export_name="w03-E-01.png",
        scene_group="E",
    ))

    # ------------------------------------------------------------------ 32. Scene E Frame 2 [EXPORT: w03-D-02.png]
    st32 = f"""
    <div class="scene-stage" data-scene="E" data-step="three-files">
      <div class="zone-wash wash-amber" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:34px;z-index:8;background:#ffffff;border:2px solid var(--navy);border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
        เมื่ออยู่บน <code>main</code> (<code>22fb8b1</code>) ก่อน merge: เทียบ 3 ไฟล์บนดิสก์ — <b>ติดตาม (กรอบทึบ)</b> vs <b>ignore (กรอบประ)</b>
      </div>

      <!-- ไฟล์ 1: train.py (tracked) -->
      <div class="vis-card vc-teal" style="left:36px;top:114px;width:430px;height:326px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:18px;border-width:3px;text-align:center">
        <span class="leak-step-tag lst-teal" style="position:static">Git ติดตาม (Tracked)</span>
        <div class="sp sp-file-py" style="width:94px;height:94px"></div>
        <div class="vc-title"><code>train.py</code></div>
        <div class="vc-body">ย้อนกลับเป็นรุ่น Week 02<br><code>grep -c StandardScaler train.py</code> → <b>0</b></div>
      </div>

      <!-- ไฟล์ 2: result.txt (tracked) -->
      <div class="vis-card vc-teal" style="left:513px;top:114px;width:430px;height:326px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:18px;border-width:3px;text-align:center">
        <span class="leak-step-tag lst-teal" style="position:static">Git ติดตาม (Tracked)</span>
        <div class="sp sp-file-result" style="width:94px;height:94px"></div>
        <div class="vc-title"><code>result.txt</code></div>
        <div class="vc-body">ย้อนกลับเป็นรุ่น Week 02<br><code>accuracy = 0.880</code></div>
      </div>

      <!-- ไฟล์ 3: model.pkl (ignored!) -->
      <div class="vis-card vc-amber" style="left:990px;top:114px;width:430px;height:326px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:18px;border-width:3px;border-style:dashed;text-align:center">
        <span class="leak-step-tag lst-amber" style="position:static">อยู่ใน .gitignore (Ignored)</span>
        <div class="sp sp-file-pkl" style="width:94px;height:94px"></div>
        <div class="vc-title"><code>model.pkl</code></div>
        <div class="vc-body" style="color:#9a3412"><b>Git ไม่ย้อนไฟล์นี้!</b><br>ยังค้างเป็นโมเดลที่มี Scaler จากรอบรันล่าสุด</div>
      </div>

      <div class="vis-card vc-navy" style="left:36px;top:484px;width:674px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-file-gitignore" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          ถ้าต้องการใช้ไฟล์ <code>model.pkl</code> ให้ตรงกับโค้ดของกิ่งปัจจุบัน<br>
          ให้สั่ง <code>python train.py</code> เทรนสร้างโมเดลใหม่เสมอ
        </div>
      </div>
      {guess_box_html(
          'ไฟล์ใดในสามไฟล์นี้ (<code>train.py</code>, <code>result.txt</code>, <code>model.pkl</code>)<br>ที่ Git ไม่ย้อนกลับตอนสั่ง <code>git switch main</code>?',
          left=728, top=484, width=692, height=114, anchor="e-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ff, "ไฟล์ Tracked vs Ignored", "ตอนที่ 3 · สลับกิ่งแล้วไฟล์ทั้งสามเปลี่ยนต่างกันอย่างไร",
        "<code>git switch main</code> ย้อนเฉพาะไฟล์ที่ Git ติดตาม (<code>train.py</code>, <code>result.txt</code>) ส่วน <code>model.pkl</code> ที่ ignore ยังค้างอยู่",
        st32,
        "ในงาน ML จึงไม่ไว้ใจไฟล์โมเดลค้างบนดิสก์ — หลังสลับกิ่งหรือรวมงานให้รัน <code>python train.py</code> ใหม่เมื่อต้องใช้งานจริง",
        has_ai=True,
        export_name="w03-D-02.png",
        scene_group="E-files",
    ))

    # ------------------------------------------------------------------ 33. Scene E Frame 3 (Guess FF commit count — single question only)
    st33 = f"""
    <div class="scene-stage" data-scene="E" data-step="guess-ff">
      <div class="zone-wash wash-amber" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;max-width:810px;z-index:8;background:#fff4e5;border:2px solid #e87f1c;border-radius:12px;padding:6px 16px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.62">
        สภาพก่อนสั่ง <code>git merge fix/scaling</code>: เส้นทางจาก <code>22fb8b1</code> ไป <code>0e566e0</code> เป็นเส้นตรงไม่มีทางแยก
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:860px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:910px;top:60px">* main</div>
      <div class="sp sp-head-pin sp-abs" style="left:1098px;top:54px;width:46px;height:56px"></div>
      <div class="head-badge" style="left:1150px;top:60px">HEAD</div>

      {nodes6_tip4}

      <div class="sp sp-branch-tag sp-abs" style="left:1046px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-purple" style="left:1098px;top:370px">fix/scaling</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="{tip5_x}" y1="110" x2="{tip5_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip5_x},195 {tip5_x - 8},182 {tip5_x + 8},182" fill="#12305e"/>
        <line x1="1096" y1="84" x2="1044" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1034,84 1048,76 1048,92" fill="#d97706"/>
        <line x1="{tip6_x}" y1="368" x2="{tip6_x}" y2="314" stroke="#6d4bb3" stroke-width="4.5"/>
        <polygon points="{tip6_x},305 {tip6_x - 8},318 {tip6_x + 8},318" fill="#6d4bb3"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-merge-join" style="width:62px;height:62px;flex:none"></div>
        <div class="vc-body">
          สภาพก่อนรวม: <code>HEAD → main</code> อยู่ที่ <code>22fb8b1</code> ไม่มี commit แทรก<br>
          ส่วน <code>fix/scaling</code> นำหน้าอยู่ 1 commit ที่ <code>0e566e0</code>
        </div>
      </div>
      {guess_box_html(
          'เมื่อสั่ง <code>git merge fix/scaling</code> บน <code>main</code> ในสภาพเส้นตรงนี้<br>การรวมครั้งนี้สร้าง commit ใหม่กี่ตัว?',
          left=754, top=484, width=686, height=114, anchor="e-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ff, "ทายผล Fast-forward", "ตอนที่ 3 · สภาพเส้นตรงก่อนรวม fix/scaling เข้า main",
        "สภาพก่อนรวม: <code>main</code> อยู่ที่ <code>22fb8b1</code> และ <code>fix/scaling</code> นำหน้าตรงไปที่ <code>0e566e0</code>",
        st33,
        "ลองทายคำตอบในกรอบขวาว่าสร้าง commit ใหม่กี่ตัว แล้วกดหน้าถัดไปเพื่อดูเฉลยและวิธีที่ป้าย <code>main</code> ขยับ",
        has_ai=True,
        scene_group="E",
    ))

    # ------------------------------------------------------------------ 34. Scene E Frame 4 (Fast-forward result!)
    cmd_merge_ff = canonical_cmd(211, "git merge fix/scaling")
    st34 = f"""
    <div class="scene-stage" data-scene="E" data-step="after-ff">
      <div class="zone-wash wash-green" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#e7f8ed;border:2px solid #15803d;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:#14532d;line-height:1.6">
        <b>Fast-forward!</b> สร้าง <b>0 commit ใหม่</b> — แค่เลื่อนป้าย <code>HEAD → main</code> ไปชี้ <code>0e566e0</code> (<code>0.877</code>)
      </div>

      <div class="head-ghost" style="left:892px;top:58px">main (เดิม)</div>
      <div class="sp sp-branch-tag sp-abs" style="left:1084px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:1132px;top:60px">* main</div>
      <div class="head-badge" style="left:1304px;top:60px">HEAD</div>

      {nodes6_tip5}

      <div class="sp sp-branch-tag sp-abs" style="left:1046px;top:368px;width:46px;height:56px"></div>
      <div class="btag btag-purple" style="left:1098px;top:370px">fix/scaling</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="1038" y1="84" x2="1076" y2="84" stroke="#15803d" stroke-width="4.5" stroke-dasharray="6 4"/>
        <polygon points="1084,84 1071,76 1071,92" fill="#15803d"/>
        <line x1="{tip6_x}" y1="110" x2="{tip6_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip6_x},195 {tip6_x - 8},182 {tip6_x + 8},182" fill="#12305e"/>
        <line x1="1302" y1="84" x2="1264" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1254,84 1268,76 1268,92" fill="#d97706"/>
        <line x1="{tip6_x}" y1="368" x2="{tip6_x}" y2="314" stroke="#6d4bb3" stroke-width="4.5"/>
        <polygon points="{tip6_x},305 {tip6_x - 8},318 {tip6_x + 8},318" fill="#6d4bb3"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git merge fix/scaling</div>'
          '<div class="mt-out">Updating 22fb8b1..0e566e0\n'
          '<span class="mt-ok">Fast-forward</span></div>',
          left=16, top=484, width=722, height=114, anchor="e-term",
          body_style="padding:8px 16px;line-height:1.45"
      )}
      {guess_box_html(
          'หลัง Fast-forward แล้ว ป้าย <code>main</code> และ <code>fix/scaling</code><br>ชี้ที่ commit เดียวกัน (<code>0e566e0</code>) หรือไม่?',
          left=754, top=484, width=686, height=114, anchor="e-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ff, "เฉลย Fast-forward", "ตอนที่ 3 · รวมแบบ Fast-forward (0 commit ใหม่)",
        "<code>git merge fix/scaling</code> เลื่อนป้าย <code>main</code> ไปชี้ <code>0e566e0</code> (<code>0.877</code>) โดยไม่สร้าง commit ใหม่",
        st34,
        "สังเกตคำว่า <code>Fast-forward</code> ในผลคำสั่ง — เมื่อทั้งสองป้ายชี้จุดเดียวกันแล้ว ขั้นต่อไปจึงลบป้าย <code>fix/scaling</code> ได้อย่างปลอดภัย",
        cmd=cmd_merge_ff,
        cmd_tone="teal",
        has_ai=True,
        scene_group="E",
    ))

    # ------------------------------------------------------------------ 35. Scene E Frame 5 [EXPORT: w03-E-02.png]
    cmd_del_after_ff = canonical_cmd(218, "git branch -d fix/scaling")
    st35 = f"""
    <div class="scene-stage" data-scene="E" data-step="delete-ff-tag">
      <div class="zone-wash wash-green" style="left:16px;top:18px;width:1424px;height:448px"></div>
      <div style="position:absolute;left:28px;top:36px;z-index:8;background:#e7f8ed;border:2px solid #15803d;border-radius:12px;padding:6px 18px;font-size:20px;font-weight:700;color:#14532d;line-height:1.6">
        ลบเฉพาะป้าย <code>fix/scaling</code> สำเร็จ! commit <code>0e566e0</code> ยังอยู่บน <code>main</code> ครบทั้ง 6 commit
      </div>

      <div class="sp sp-branch-tag sp-abs" style="left:1084px;top:56px;width:44px;height:54px"></div>
      <div class="btag btag-main" style="left:1132px;top:60px">* main</div>
      <div class="head-badge" style="left:1304px;top:60px">HEAD</div>

      {nodes6_tip5}

      <div class="btag btag-ghost" style="left:1098px;top:370px">fix/scaling (ลบป้ายแล้ว)</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {links6}
        <line x1="{tip6_x}" y1="110" x2="{tip6_x}" y2="186" stroke="#12305e" stroke-width="4.5"/>
        <polygon points="{tip6_x},195 {tip6_x - 8},182 {tip6_x + 8},182" fill="#12305e"/>
        <line x1="1302" y1="84" x2="1264" y2="84" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1254,84 1268,76 1268,92" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git branch -d fix/scaling</div>'
          '<div class="mt-out"><span class="mt-ok">Deleted branch fix/scaling (was 0e566e0).</span></div>',
          left=16, top=484, width=722, height=114, anchor="e-term"
      )}
      {guess_box_html(
          'หลังสั่ง <code>git branch -d fix/scaling</code> แล้ว commit <code>0e566e0</code><br>หายไปจากประวัติของ <code>main</code> หรือไม่?',
          left=754, top=484, width=686, height=114, anchor="e-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ff, "ลบป้ายหลัง FF", "ตอนที่ 3 · ลบป้าย branch ที่รวมแล้วด้วย git branch -d",
        "หลัง Fast-forward แล้ว <code>git branch -d fix/scaling</code> ลบเฉพาะป้ายออก โดยประวัติ <code>0e566e0</code> ยังอยู่บน <code>main</code>",
        st35,
        "จากนั้นสั่ง <code>git push</code> เพื่ออัปเดต <code>origin/main</code> บน GitHub เป็นอันจบภารกิจ LAB 1",
        cmd=cmd_del_after_ff,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-E-02.png",
        scene_group="E",
    ))

    # ==================================================================
    # Scene F (Slides 36–41): 3-way Merge
    # Fixed coordinates across ALL 6 frames (parent arrows always point leftward)
    # ==================================================================
    def scene_f_base_nodes(highlight_3way=False):
        base_badge = (
            '<div style="position:absolute;left:24px;top:138px;z-index:8;background:#12305e;border:2px solid var(--navy);color:#ffffff;font-size:20px;font-weight:700;padding:1px 16px;border-radius:999px;line-height:1.6">1 · ฐานร่วม (Base)</div>'
            if highlight_3way
            else '<div style="position:absolute;left:24px;top:138px;z-index:8;background:#e9eff8;border:2px solid var(--navy);color:var(--navy);font-size:20px;font-weight:700;padding:1px 16px;border-radius:999px;line-height:1.6">ฐานร่วม (Base)</div>'
        )
        return f"""
      {base_badge}
      <div class="cnode cn-base" data-anchor="f-base" style="left:24px;top:188px;width:224px;height:128px">
        <div class="cn-top">
          <div class="sp sp-commit-node" style="width:32px;height:32px;flex:none"></div>
          <span class="cn-sha">0e566e0</span>
        </div>
        <div class="cn-msg">แก้ scaling</div>
        <div class="cn-sub">acc = 0.877</div>
      </div>

      <div class="sp sp-person-intern sp-abs" data-anchor="f-intern" style="left:316px;top:22px;width:56px;height:56px"></div>
      <div style="position:absolute;left:380px;top:28px;z-index:9;display:inline-flex;align-items:center;gap:10px">
        <span class="btag btag-teal" data-anchor="f-tag-recall" style="position:static;padding:3px 14px;font-size:20px">metric/recall</span>
        <span style="font-size:20px;font-weight:700;color:var(--teal-dark);white-space:nowrap;line-height:1.6">ผู้เรียน</span>
      </div>

      <div class="cnode cn-tip" data-anchor="f-recall" style="left:318px;top:88px;width:338px;height:134px">
        <div class="cn-top">
          <div class="sp sp-commit-node" style="width:32px;height:32px;flex:none"></div>
          <span class="cn-sha">bf3ee40</span>
          <span style="margin-left:auto;font-family:var(--mono);font-size:20px;font-weight:700;color:#15803d">0.625</span>
        </div>
        <div class="cn-msg">เพิ่มค่าวัด recall</div>
        <div style="display:flex;gap:6px;align-items:center;margin-top:2px">
          <span class="file-chip teal"><span class="sp sp-file-py" style="width:20px;height:20px;display:inline-block;flex:none"></span>train.py</span>
          <span class="file-chip teal"><span class="sp sp-file-result" style="width:20px;height:20px;display:inline-block;flex:none"></span>result.txt</span>
        </div>
      </div>

      <div class="cnode cn-purple" data-anchor="f-docs" style="left:318px;top:276px;width:338px;height:132px">
        <div class="cn-top">
          <div class="sp sp-commit-node" style="width:32px;height:32px;flex:none"></div>
          <span class="cn-sha">7c4bf40</span>
          <span style="margin-left:auto;font-size:20px;font-weight:700;color:var(--purple);line-height:1.62">Nida</span>
        </div>
        <div class="cn-msg">อธิบายคอลัมน์ข้อมูล</div>
        <div style="display:flex;gap:8px;align-items:center;margin-top:2px">
          <span class="file-chip purple"><span class="sp sp-file-readme" style="width:20px;height:20px;display:inline-block;flex:none"></span>README.md</span>
        </div>
      </div>
      <div class="sp sp-person-teammate sp-abs" data-anchor="f-nida" style="left:316px;top:412px;width:54px;height:54px"></div>
      <div class="btag btag-purple" data-anchor="f-tag-docs" style="left:380px;top:418px;padding:3px 14px;font-size:20px">docs/data-columns</div>
        """

    # Consistent parent arrows (child -> parent leftward!) from bf3ee40 -> 0e566e0 and 7c4bf40 -> 0e566e0
    f_parent_links_svg = """
      <path d="M 316,154 C 282,154 282,246 258,246" fill="none" stroke="#0f8f8c" stroke-width="5" stroke-linecap="round"/>
      <polygon points="248,246 262,238 262,254" fill="#0f8f8c"/>
      <path d="M 316,342 C 282,342 282,258 258,258" fill="none" stroke="#6d4bb3" stroke-width="5" stroke-linecap="round"/>
      <polygon points="248,258 262,250 262,266" fill="#6d4bb3"/>
    """

    # ------------------------------------------------------------------ 36. Scene F Frame 1 (Two branches from same base)
    cmd_log_graph = canonical_cmd(321, "git log --oneline --graph --all")
    st36 = f"""
    <div class="scene-stage" data-scene="F" data-step="two-branches">
      <div class="zone-wash wash-teal" style="left:14px;top:14px;width:1428px;height:458px"></div>
      {scene_f_base_nodes()}

      <!-- main ยังอยู่ที่ฐาน 0e566e0 -->
      <div class="btag btag-main" style="left:82px;top:350px">main</div>

      <!-- คำอธิบายฝั่งขวา -->
      <div class="vis-card vc-navy" style="left:726px;top:102px;width:696px;height:282px;display:flex;flex-direction:column;justify-content:center;gap:14px;padding:20px 24px">
        <div class="vc-title">งานจริงใน LAB 2: สองกิ่งแตกจากฐาน <code>0e566e0</code> เดียวกัน</div>
        <div class="vc-body">
          • <b>ผู้เรียน</b> แตก <code>metric/recall</code> → commit <code>bf3ee40</code> (เพิ่มค่าวัด recall)<br>
          • <b>Nida</b> สลับกลับ <code>main</code> แล้วแตก <code>docs/data-columns</code> → commit <code>7c4bf40</code> (เพิ่มคำอธิบายคอลัมน์ใน <code>README.md</code>)
        </div>
        <div style="background:#e9eff8;border-radius:10px;padding:8px 14px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
          ลูกศรชี้ซ้ายแสดงว่าทั้ง <code>bf3ee40</code> และ <code>7c4bf40</code> มี parent คือ <code>0e566e0</code>
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {f_parent_links_svg}
        <line x1="136" y1="348" x2="136" y2="326" stroke="#12305e" stroke-width="4"/>
        <polygon points="136,318 128,330 144,330" fill="#12305e"/>
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git log --oneline --graph --all</div>'
          '<div class="mt-out-wrap">* <span class="mt-pur">7c4bf40</span> (HEAD -&gt; docs/data-columns) Describe data columns in README\n'
          '| * <span class="mt-ok">bf3ee40</span> (metric/recall) Report recall next to accuracy</div>',
          left=16, top=474, width=746, height=130, anchor="f-term",
          body_style="padding:6px 12px;line-height:1.36;letter-spacing:-0.055em"
      )}
      {guess_box_html(
          'ทั้ง <code>metric/recall</code> (<code>bf3ee40</code>) และ <code>docs/data-columns</code> (<code>7c4bf40</code>)<br>แตกออกจาก commit ฐานรหัสใด?',
          left=778, top=484, width=662, height=114, anchor="f-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_3w, "สองกิ่งจากฐานร่วม", "ตอนที่ 3 · สองงานแตกจากฐาน 0e566e0 เดียวกัน (LAB 2)",
        "ผู้เรียนทำ <code>metric/recall</code> และ Nida ทำ <code>docs/data-columns</code> ออกจากฐาน <code>0e566e0</code> เดียวกัน",
        st36,
        "ใน LAB 2 คุณลงมือทำทั้งสองกิ่งนี้เองจริง เพื่อฝึกเห็นทั้ง Fast-forward และ 3-way merge ต่อเนื่องกัน",
        cmd=cmd_log_graph,
        cmd_tone="navy",
        has_ai=True,
        scene_group="F",
    ))

    # ------------------------------------------------------------------ 37. Scene F Frame 2 (Switch main + FF metric/recall first)
    cmd_switch_main_f = canonical_cmd(334, "git switch main")
    cmd_merge_recall = canonical_cmd(338, "git merge metric/recall")
    st37 = f"""
    <div class="scene-stage" data-scene="F" data-step="ff-recall">
      <div class="zone-wash wash-teal" style="left:14px;top:14px;width:1428px;height:458px"></div>
      {scene_f_base_nodes()}

      <div class="head-badge" style="left:698px;top:124px;font-size:20px">HEAD <span class="arr">→</span> main</div>

      <div class="vis-card vc-teal" style="left:726px;top:216px;width:696px;height:210px;display:flex;flex-direction:column;justify-content:center;gap:12px;padding:18px 22px">
        <div class="vc-title" style="color:var(--teal-dark)">สลับกลับ <code>main</code> ก่อน แล้วรวม <code>metric/recall</code> → Fast-forward!</div>
        <div class="vc-body">
          เพราะตอนนั้น <code>main</code> ยังอยู่ที่ <code>0e566e0</code> Git จึงเลื่อนป้าย <code>main</code> ไปชี้ <code>bf3ee40</code> ได้ทันที<br>
          <b>ต่อไปเหลือ <code>docs/data-columns</code> (<code>7c4bf40</code>) ที่แยกอยู่อีกทาง</b>
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {f_parent_links_svg}
        <line x1="696" y1="146" x2="668" y2="146" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="658,146 672,138 672,154" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div style="display:flex;gap:18px">'
          '  <div style="flex:0.85"><div><span class="mt-p">$</span>git switch main</div><div class="mt-out">Switched to branch \'main\'</div></div>'
          '  <div style="flex:1.15;border-left:1.5px solid #2b446b;padding-left:14px"><div><span class="mt-p">$</span>git merge metric/recall</div><div class="mt-out">Updating 0e566e0..bf3ee40\n<span class="mt-ok">Fast-forward</span></div></div>'
          '</div>',
          left=16, top=484, width=722, height=114, anchor="f-term",
          body_style="padding:8px 14px;line-height:1.42;letter-spacing:-0.03em"
      )}
      {guess_box_html(
          'ตอนนี้ <code>main</code> เดินไปที่ <code>bf3ee40</code> แล้ว ส่วน <code>docs/data-columns</code> แยกไปที่ <code>7c4bf40</code><br>กิ่งทั้งสองยังอยู่บนเส้นตรงเดียวกันหรือไม่?',
          left=754, top=484, width=686, height=114, anchor="f-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_3w, "FF กิ่ง recall ก่อน", "ตอนที่ 3 · สลับกลับ main แล้วรวม metric/recall แบบ Fast-forward",
        "สลับกลับ <code>main</code> ก่อนแล้วรวม <code>metric/recall</code> ได้แบบ Fast-forward — ตอนนี้ <code>HEAD → main</code> อยู่ที่ <code>bf3ee40</code>",
        st37,
        "ต้องสั่ง <code>git switch main</code> ก่อนทุกครั้ง! เมื่อเห็น <code>Fast-forward</code> แล้วจึงรวม <code>docs/data-columns</code> ในขั้นถัดไป",
        cmds=[(cmd_switch_main_f, "amber"), (cmd_merge_recall, "teal")],
        has_ai=True,
        scene_group="F",
    ))

    # ------------------------------------------------------------------ 38. Scene F Frame 3 [EXPORT: w03-F-01.png]
    st38 = f"""
    <div class="scene-stage" data-scene="F" data-step="three-points">
      <div class="zone-wash wash-navy" style="left:14px;top:14px;width:1428px;height:458px"></div>
      {scene_f_base_nodes(highlight_3way=True)}

      <!-- ป้าย 3 จุดของ 3-way merge -->
      <div class="head-badge" style="left:698px;top:124px;font-size:20px">2 · HEAD <span class="arr">→</span> main</div>
      <div class="btag btag-purple" style="left:698px;top:314px;font-size:20px">3 · ปลายกิ่งที่นำเข้า</div>

      <div class="vis-card vc-amber" style="left:996px;top:88px;width:426px;height:320px;display:flex;flex-direction:column;justify-content:center;gap:12px;padding:18px 20px;border-width:3px">
        <div class="vc-title" style="color:#9a3412">3 จุดที่ Git ใช้เทียบ (3-way)</div>
        <div class="vc-body">
          <b>1. ฐานร่วม:</b> <code>0e566e0</code><br>
          <b>2. ปลาย main:</b> <code>bf3ee40</code><br>
          <b>3. ปลาย docs:</b> <code>7c4bf40</code>
        </div>
        <div style="background:#ffffff;border:1.5px solid #e87f1c;border-radius:10px;padding:8px 12px;font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">
          Git เทียบแต่ละปลายกับฐานร่วม เพื่อดูว่าใครแก้อะไรบ้าง
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {f_parent_links_svg}
        <line x1="696" y1="146" x2="668" y2="146" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="658,146 672,138 672,154" fill="#d97706"/>
        <line x1="696" y1="336" x2="668" y2="336" stroke="#6d4bb3" stroke-width="4.5"/>
        <polygon points="658,336 672,328 672,344" fill="#6d4bb3"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-merge-join" style="width:62px;height:62px;flex:none"></div>
        <div class="vc-body">
          ทั้ง <code>main</code> และ <code>docs/data-columns</code> ต่างมี commit ใหม่<br>
          ออกจากฐานร่วม <code>0e566e0</code> — จึงต้องใช้ <b>3-way merge</b>
        </div>
      </div>
      {guess_box_html(
          'เหตุใดวิธีรวมงานนี้จึงเรียกว่า <b>3-way merge</b><br>— Git ต้องเทียบจุดใดบ้าง?',
          left=754, top=484, width=686, height=114, anchor="f-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_3w, "ชี้ 3 จุดของ 3-way", "ตอนที่ 3 · โครงสร้าง 3 จุดของ 3-way merge",
        "Git เทียบ 3 จุด: ฐานร่วม <code>0e566e0</code> + ปลาย <code>main</code> (<code>bf3ee40</code>) + ปลาย <code>docs/data-columns</code> (<code>7c4bf40</code>)",
        st38,
        "วิธี 3-way merge เกิดขึ้นเมื่อทั้งสองกิ่งมี commit ใหม่เพิ่มจากฐานร่วมเดียวกัน ไม่ใช่เพราะจำนวนคน",
        has_ai=True,
        export_name="w03-F-01.png",
        scene_group="F",
    ))

    # ------------------------------------------------------------------ 39. Scene F Frame 4 (Why FF is impossible)
    st39 = f"""
    <div class="scene-stage" data-scene="F" data-step="why-no-ff">
      <div class="zone-wash wash-red" style="left:14px;top:14px;width:1428px;height:458px"></div>
      {scene_f_base_nodes()}

      <div class="head-badge" style="left:698px;top:124px;font-size:20px">HEAD <span class="arr">→</span> main</div>

      <div class="vis-card vc-red" style="left:726px;top:216px;width:696px;height:216px;display:flex;flex-direction:column;justify-content:center;gap:12px;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-stop" style="width:56px;height:56px;flex:none"></div>
          <div class="vc-title" style="color:#991b1b">เลื่อนป้าย <code>main</code> ตรงไป <code>7c4bf40</code> ไม่ได้!</div>
        </div>
        <div class="vc-body">
          ถ้าเลื่อนป้าย <code>main</code> จาก <code>bf3ee40</code> ข้ามไป <code>7c4bf40</code> ตรง ๆ<br>
          งานเพิ่ม <code>recall</code> (<code>bf3ee40</code>) จะหลุดออกจากสาย <code>main</code> ทันที!
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {f_parent_links_svg}
        <line x1="696" y1="146" x2="668" y2="146" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="658,146 672,138 672,154" fill="#d97706"/>
        <!-- เส้นกากบาทแดงแสดงว่าข้ามตรงไม่ได้ -->
        <path d="M 660,188 C 708,224 708,274 662,312" fill="none" stroke="#c92a2a" stroke-width="4" stroke-dasharray="6 4"/>
        <line x1="680" y1="234" x2="706" y2="262" stroke="#c92a2a" stroke-width="5"/>
        <line x1="706" y1="234" x2="680" y2="262" stroke="#c92a2a" stroke-width="5"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-commit-node" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          วิธีเก็บงานทั้งสองปลายไว้ด้วยกันคือสร้าง <b>merge commit ใหม่</b><br>
          ที่มีลูกศร parent ชี้กลับไปหาทั้ง <code>bf3ee40</code> และ <code>7c4bf40</code>
        </div>
      </div>
      {guess_box_html(
          'ถ้า Git เลื่อนป้าย <code>main</code> จาก <code>bf3ee40</code> ไปชี้ <code>7c4bf40</code> ตรง ๆ<br>งานใดจะหลุดออกจากสาย <code>main</code>?',
          left=754, top=484, width=686, height=114, anchor="f-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_3w, "ทำไม FF ไม่ได้", "ตอนที่ 3 · เหตุใดจึงทำ Fast-forward ไม่ได้",
        "เลื่อนป้าย <code>main</code> ตรงไปที่ <code>7c4bf40</code> ไม่ได้ เพราะจะทิ้งงาน <code>bf3ee40</code> — Git จึงต้องสร้าง merge commit ใหม่",
        st39,
        "merge commit คือจุดรวมที่มี parent 2 ตัว เพื่อเชื่อมประวัติของทั้งสองกิ่งเข้าด้วยกันโดยไม่สูญเสียงานฝั่งใด",
        has_ai=True,
        scene_group="F",
    ))

    # ------------------------------------------------------------------ 40. Scene F Frame 5 (Compare files across 3 points)
    st40 = f"""
    <div class="scene-stage" data-scene="F" data-step="compare-files">
      <div class="zone-wash wash-green" style="left:14px;top:14px;width:1428px;height:458px"></div>
      {scene_f_base_nodes()}

      <div class="head-badge" style="left:698px;top:124px;font-size:20px">HEAD <span class="arr">→</span> main</div>

      <div class="vis-card vc-green" style="left:726px;top:198px;width:696px;height:244px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div class="vc-title" style="color:#14532d">เทียบไฟล์ที่เปลี่ยนจากฐาน <code>0e566e0</code></div>
        <div style="display:flex;flex-direction:column;gap:8px;font-size:20px;font-weight:700;line-height:1.6">
          <div style="color:var(--teal-dark)">• ฝั่ง <code>bf3ee40</code>: แก้ <code>train.py</code> + <code>result.txt</code> (ไม่แตะ <code>README.md</code>)</div>
          <div style="color:var(--purple)">• ฝั่ง <code>7c4bf40</code>: แก้ <code>README.md</code> (ไม่แตะ <code>train.py</code> / <code>result.txt</code>)</div>
        </div>
        <div style="background:#ffffff;border:2px solid #15803d;border-radius:10px;padding:6px 14px;font-size:20px;font-weight:700;color:#14532d;line-height:1.6">
          แก้คนละไฟล์ ไม่ทับกัน → Git รวมให้ได้อัตโนมัติ (ไม่มี conflict)
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {f_parent_links_svg}
        <line x1="696" y1="146" x2="668" y2="146" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="658,146 672,138 672,154" fill="#d97706"/>
      </svg>

      <div class="vis-card vc-navy" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-shield-check" style="width:56px;height:56px;flex:none"></div>
        <div class="vc-body">
          ผลรวมจะได้ไฟล์ครบทั้ง 3 ใบ: <code>train.py</code> + <code>result.txt</code> รุ่น recall<br>
          และ <code>README.md</code> รุ่นที่มีคำอธิบายคอลัมน์จาก Nida
        </div>
      </div>
      {guess_box_html(
          'เมื่อฝั่งหนึ่งแก้ <code>train.py</code> กับ <code>result.txt</code> และอีกฝั่งแก้ <code>README.md</code><br>จะเกิดไฟล์ชนกัน (conflict) หรือไม่?',
          left=754, top=484, width=686, height=114, anchor="f-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_3w, "เทียบไฟล์ทั้งสามจุด", "ตอนที่ 3 · แก้คนละไฟล์ Git รวมอัตโนมัติได้",
        "ฝั่ง <code>bf3ee40</code> แก้โค้ดกับผล และฝั่ง <code>7c4bf40</code> แก้เอกสาร — คนละไฟล์กันจึงรวมอัตโนมัติได้",
        st40,
        "ใน LAB 2 เราใส่ <code>-m \"Merge branch docs/data-columns\"</code> ต่อท้ายคำสั่ง merge เพื่อกำหนดข้อความทันทีโดยไม่ต้องเปิดโปรแกรมแก้ข้อความ",
        has_ai=True,
        scene_group="F",
    ))

    # ------------------------------------------------------------------ 41. Scene F Frame 6 [EXPORT: w03-F-02.png]
    cmd_merge_docs = canonical_cmd(345, 'git merge docs/data-columns -m "Merge branch docs/data-columns"')
    st41 = f"""
    <div class="scene-stage" data-scene="F" data-step="threeway-done">
      <div class="zone-wash wash-teal" style="left:14px;top:14px;width:1428px;height:458px"></div>
      {scene_f_base_nodes()}

      <div class="head-ghost" style="left:674px;top:32px;font-size:20px">main (เดิมที่ bf3ee40)</div>

      <div class="merge-cmd-pill" data-anchor="f-cmd-pill" style="left:670px;top:186px;width:420px;padding:7px 10px;white-space:nowrap">
        git merge docs/data-columns<br>
        <span class="mc-flag">-m "Merge branch docs/data-columns"</span>
      </div>
      <div style="position:absolute;left:722px;top:376px;z-index:9;background:#e7f8ed;border:2px solid #15803d;color:#14532d;font-size:20px;font-weight:700;padding:2px 16px;border-radius:999px;white-space:nowrap;line-height:1.62">
        แก้คนละไฟล์ → รวมอัตโนมัติ ✓
      </div>

      <div class="sp sp-head-pin sp-abs" data-anchor="f-head-pin" style="left:1126px;top:38px;width:46px;height:56px"></div>
      <div class="head-badge" data-anchor="f-head" style="left:1178px;top:46px;font-size:21px">HEAD <span class="arr">→</span> main</div>

      <div class="cnode cn-merge" data-anchor="f-merge-node" style="left:1106px;top:138px;width:328px;height:242px;gap:8px;padding:12px 14px">
        <div class="cn-top">
          <div class="sp sp-commit-node" style="width:34px;height:34px;flex:none"></div>
          <span class="cn-sha">e687f43</span>
          <span style="margin-left:auto;background:#ffedd5;color:#9a3412;border:1.5px solid #e87f1c;border-radius:999px;padding:1px 10px;font-size:20px;font-weight:700;line-height:1.62">2 parents</span>
        </div>
        <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">
          Merge branch docs/data-columns
        </div>
        <div style="display:flex;align-items:center;gap:8px;background:#f5f7fb;border-radius:10px;padding:6px 10px">
          <div class="sp sp-file-py" style="width:26px;height:26px;flex:none"></div>
          <div class="sp sp-file-result" style="width:26px;height:26px;flex:none"></div>
          <div class="sp sp-file-readme" style="width:26px;height:26px;flex:none"></div>
          <span style="font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">ครบทั้ง 3 ไฟล์</span>
        </div>
        <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#53388d;background:#f3eefc;border-radius:8px;padding:3px 10px;text-align:center">
          bf3ee40 + 7c4bf40
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {f_parent_links_svg}
        <path d="M 1104,166 C 980,126 780,126 668,146" fill="none" stroke="#0f8f8c" stroke-width="5" stroke-linecap="round"/>
        <polygon points="658,148 674,137 676,154" fill="#0f8f8c"/>

        <path d="M 1104,334 C 980,356 780,356 668,342" fill="none" stroke="#6d4bb3" stroke-width="5" stroke-linecap="round"/>
        <polygon points="658,340 676,334 674,351" fill="#6d4bb3"/>

        <line x1="1270" y1="98" x2="1270" y2="128" stroke="#d97706" stroke-width="4.5"/>
        <polygon points="1270,137 1262,124 1278,124" fill="#d97706"/>
      </svg>

      {mini_term_html(
          '<div class="mt-out"><span class="mt-ok">Merge made by the \'ort\' strategy.</span>\n'
          ' README.md | 8 <span class="mt-ok">++++++++</span>\n'
          ' 1 file changed, 8 insertions(+)</div>',
          left=16, top=484, width=668, height=114, anchor="f-term",
          body_style="padding:10px 16px;line-height:1.45"
      )}
      {guess_box_html(
          'ถ้ากิ่งหนึ่งแก้บรรทัดเดียวกันเป็น <code>0.25</code> อีกกิ่งแก้เป็น <code>0.3</code><br>Git จะรวมให้เองได้ไหม?',
          left=700, top=484, width=740, height=114, anchor="f-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_3w, "เฉลย 3-way merge", "ตอนที่ 3 · เกิด merge commit e687f43 (2 parents)",
        "งานผู้เรียน (<code>bf3ee40</code>) กับ Nida (<code>7c4bf40</code>) แก้คนละไฟล์ — รวมเกิด <code>e687f43</code> อัตโนมัติ",
        st41,
        "<code>e687f43</code> มี parent สองตัว (<code>bf3ee40</code> และ <code>7c4bf40</code>) และ <code>HEAD → main</code> เลื่อนมารับไฟล์ครบทั้ง 3 ใบ",
        cmd=cmd_merge_docs,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-F-02.png",
        scene_group="F",
    ))

    # ==================================================================
    # Scene G (Slides 42–47): Merge Conflict (Fixed top branch pills!)
    # ==================================================================
    def scene_g_top_banners(center_pill_text="ชนบรรทัดเดียวกันใน 2 ไฟล์!", pill_bg="#c92a2a"):
        return f"""
      <div class="conf-side-pill side-head" data-anchor="g-side-head" style="left:22px;top:16px;width:472px;height:142px;justify-content:center">
        <div style="display:flex;align-items:center;gap:10px">
          <div class="sp sp-head-pin" style="width:42px;height:48px;flex:none"></div>
          <div>
            <div class="conf-side-hd">ฝั่งบน · HEAD (main · f623d3b)</div>
            <div class="conf-side-sub">ข้อตกลงทีม: <code style="font-family:var(--mono);color:#0b5d5b">test_size=0.25</code></div>
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#15803d">acc 0.882 · recall 0.627</div>
          </div>
        </div>
      </div>

      <div class="sp sp-conflict-paper sp-abs" data-anchor="g-paper" style="left:552px;top:4px;width:352px;height:130px"></div>
      <div style="position:absolute;left:590px;top:120px;z-index:9;background:{pill_bg};color:#ffffff;font-size:20px;font-weight:700;padding:1px 18px;border-radius:999px;box-shadow:0 4px 12px rgba(201,42,42,0.28);white-space:nowrap;line-height:1.6">
        {center_pill_text}
      </div>

      <div class="conf-side-pill side-in" data-anchor="g-side-in" style="left:962px;top:16px;width:472px;height:142px;justify-content:center">
        <div style="display:flex;align-items:center;gap:10px">
          <div class="sp sp-branch-tag" style="width:42px;height:48px;flex:none"></div>
          <div>
            <div class="conf-side-hd">ฝั่งล่าง · exp/test-size-30</div>
            <div class="conf-side-sub">กิ่งทดลอง (<code>21b9e5f</code>): <code style="font-family:var(--mono);color:#53388d">test_size=0.3</code></div>
            <div style="font-family:var(--mono);font-size:20px;font-weight:700;color:#6d4bb3">acc 0.882 · recall 0.636</div>
          </div>
        </div>
      </div>
        """

    g_top_arrows_svg = """
      <line x1="494" y1="86" x2="540" y2="86" stroke="#0f8f8c" stroke-width="5"/>
      <polygon points="550,86 536,78 536,94" fill="#0f8f8c"/>
      <line x1="962" y1="86" x2="916" y2="86" stroke="#6d4bb3" stroke-width="5"/>
      <polygon points="906,86 920,78 920,94" fill="#6d4bb3"/>
    """

    # ------------------------------------------------------------------ 42. Scene G Frame 1 (Conflict in 2 files)
    cmd_merge_conf = canonical_cmd(458, "git merge exp/test-size-30")
    st42 = f"""
    <div class="scene-stage" data-scene="G" data-step="conflict-hit">
      {scene_g_top_banners("ชนกัน 2 ไฟล์: result.txt และ train.py")}

      <div class="mini-term" data-anchor="g-main-panel" style="left:22px;top:178px;width:730px;height:286px">
        <div class="mt-body" style="padding:14px 18px;line-height:1.52">
          <div><span class="mt-p">$</span>git merge exp/test-size-30</div>
          <div class="mt-out">Auto-merging result.txt
<span class="mt-err">CONFLICT (content): Merge conflict in result.txt</span>
Auto-merging train.py
<span class="mt-err">CONFLICT (content): Merge conflict in train.py</span>
Automatic merge failed; fix conflicts and
then commit the result.</div>
        </div>
      </div>

      <div class="mini-term" style="left:770px;top:178px;width:664px;height:286px">
        <div class="mt-body" style="padding:14px 18px;line-height:1.52">
          <div><span class="mt-p">$</span>git status</div>
          <div class="mt-out">On branch main
You have unmerged paths.
  (use "git merge --abort" to abort the merge)
Unmerged paths:
  <span class="mt-err">both modified:   result.txt</span>
  <span class="mt-err">both modified:   train.py</span></div>
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {g_top_arrows_svg}
      </svg>

      <div class="vis-card vc-red" style="left:22px;top:484px;width:628px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-bell-alert" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          Conflict <b>ไม่ใช่ข้อผิดพลาดของเครื่อง</b> — Git หยุดรอคน<span class="nowrap">ตัดสินใจ</span><br>
          เพราะทั้งสองฝั่งแก้บรรทัดเดียวกันคนละค่า
        </div>
      </div>
      {guess_box_html(
          'เมื่อเกิด conflict จากการรวม <code>exp/test-size-30</code><br><code>git status</code> แสดงคำว่า <code>both modified</code> กี่ไฟล์?',
          left=666, top=484, width=768, height=114, anchor="g-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_conf, "ชน 2 ไฟล์", "ตอนที่ 3 · เกิด Merge Conflict เมื่อสองกิ่งแก้บรรทัดเดียวกัน",
        "สองกิ่งแก้ <code>test_size</code> คนละค่า — <code>git merge</code> หยุดและแจ้ง conflict ใน <code>result.txt</code> และ <code>train.py</code>",
        st42,
        "ตรวจรายการไฟล์ที่ชนด้วย <code>git status</code> จะเห็น <code>both modified</code> ทั้งสองไฟล์ และมีคำแนะนำให้แก้หรือ <code>--abort</code>",
        cmd=cmd_merge_conf,
        cmd_tone="red",
        has_ai=True,
        scene_group="G",
    ))

    # ------------------------------------------------------------------ 43. Scene G Frame 2 [EXPORT: w03-G-01.png]
    cmd_abort = canonical_cmd(489, "git merge --abort")
    st43 = f"""
    <div class="scene-stage" data-scene="G" data-step="abort">
      {scene_g_top_banners("ถอยกลับอย่างปลอดภัยด้วย --abort", "#0f8f8c")}

      <div class="vis-card vc-teal" data-anchor="g-main-panel" style="left:22px;top:178px;width:684px;height:286px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:14px">
          <div class="sp sp-shield-check" style="width:68px;height:68px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:var(--teal-dark)">ปุ่มถอยปลอดภัย: <code>git merge --abort</code></div>
            <div class="vc-body">ยกเลิกการรวมที่ค้างอยู่และลบ marker ทั้งหมดออก</div>
          </div>
        </div>
        <div class="vc-body" style="background:#ffffff;border:2px solid var(--teal);border-radius:12px;padding:12px 16px">
          • <code>train.py</code> และ <code>result.txt</code> กลับเป็นรุ่น <code>0.25</code> (<code>f623d3b</code>)<br>
          • กิ่ง <code>exp/test-size-30</code> (<code>21b9e5f</code>) ยังอยู่ครบไม่เสียหาย<br>
          • ใช้เมื่อต้องการหยุดตั้งหลักหรือปรึกษาทีมก่อนแก้
        </div>
      </div>

      <div class="mini-term" style="left:724px;top:178px;width:710px;height:286px">
        <div class="mt-body" style="padding:14px 18px;line-height:1.55">
          <div><span class="mt-p">$</span>git merge --abort</div>
          <div><span class="mt-p">$</span>git status</div>
          <div class="mt-out">On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

<span class="mt-ok">nothing to commit, working tree clean</span></div>
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {g_top_arrows_svg}
      </svg>

      <div class="vis-card vc-navy" style="left:22px;top:484px;width:628px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-file-py" style="width:52px;height:52px;flex:none"></div>
        <div class="vc-body">
          เริ่มสะอาด → หลัง <code>--abort</code> กลับเป็น <code>working tree clean</code><br>
          <code>main</code> ยังนำหน้า <code>origin/main</code> 1 commit (<code>f623d3b</code>)
        </div>
      </div>
      {guess_box_html(
          'หลังสั่ง <code>git merge --abort</code> แล้ว commit <code>f623d3b</code> บน <code>main</code><br>และ <code>21b9e5f</code> บน <code>exp/test-size-30</code> ยังอยู่ครบหรือไม่?',
          left=666, top=484, width=768, height=114, anchor="g-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_conf, "ถอยด้วย --abort", "ตอนที่ 3 · ถอยกลับสภาพสะอาดด้วย git merge --abort",
        "ยังไม่พร้อมแก้ conflict? สั่ง <code>git merge --abort</code> เพื่อล้าง marker และถอยกลับสภาพสะอาดทันที",
        st43,
        "จำคำสั่งนี้ไว้เป็นทางหนีทีไล่ — ปิดแท็บใน JupyterLab ก่อนสั่ง <code>git merge --abort</code> แล้วเปิดดูใหม่เมื่อพร้อม",
        cmd=cmd_abort,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-G-01.png",
        scene_group="G",
    ))

    # ------------------------------------------------------------------ 44. Scene G Frame 3 (Re-merge + inspect result.txt)
    cmd_remerge = canonical_cmd(500, "git merge exp/test-size-30")
    st44 = f"""
    <div class="scene-stage" data-scene="G" data-step="remerge-result">
      {scene_g_top_banners("merge ซ้ำและดู marker ใน result.txt")}

      <div class="conf-editor" data-anchor="g-main-panel" style="left:22px;top:170px;width:760px;height:302px">
        <div class="conf-ed-bar">
          <div style="width:32px;height:32px;background:#fbfaf6;border-radius:7px;display:flex;align-items:center;justify-content:center;flex:none">
            <div class="sp sp-file-result" style="width:24px;height:24px"></div>
          </div>
          <span class="conf-ed-title">result.txt · มุมมองไฟล์ (ดูจุดชน)</span>
          <span class="conf-ed-badge">ชนเฉพาะ recall</span>
        </div>
        <div class="conf-ed-lines">
          <div class="conf-line cl-clean">
            <span class="conf-lno">1</span>
            <span class="conf-code">accuracy = 0.882</span>
          </div>
          <div class="conf-line cl-mk-head">
            <span class="conf-lno">2</span>
            <span class="conf-code">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</span>
          </div>
          <div class="conf-line cl-head">
            <span class="conf-lno">3</span>
            <span class="conf-code">recall = <span class="hl-keep">0.627</span></span>
          </div>
          <div class="conf-line cl-sep">
            <span class="conf-lno">4</span>
            <span class="conf-code">=======</span>
          </div>
          <div class="conf-line cl-in">
            <span class="conf-lno">5</span>
            <span class="conf-code">recall = <span class="hl-drop">0.636</span></span>
          </div>
          <div class="conf-line cl-mk-in">
            <span class="conf-lno">6</span>
            <span class="conf-code">&gt;&gt;&gt;&gt;&gt;&gt;&gt; exp/test-size-30</span>
          </div>
        </div>
      </div>

      <div class="vis-card vc-amber" style="left:800px;top:170px;width:634px;height:302px;display:flex;flex-direction:column;justify-content:space-between;padding:12px 18px;border-width:3px">
        <div class="vc-title" style="color:#9a3412">อ่านหลักฐานจาก <code>result.txt</code></div>
        <div class="vc-body">
          1. สั่ง <code>git merge exp/test-size-30</code> ซ้ำ<br>
          2. บรรทัด <code>accuracy = 0.882</code> ตรงกันจึงไม่ชน<br>
          3. บรรทัด <code>recall</code> ต่างกัน (<code>0.627</code> vs <code>0.636</code>) จึงมี marker
        </div>
        <div style="background:#ffffff;border:2px solid #e87f1c;border-radius:10px;padding:4px 12px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">
          อย่าแก้เลขเอง — แก้ <code>train.py</code> แล้วรันใหม่!
        </div>
      </div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {g_top_arrows_svg}
      </svg>

      {mini_term_html(
          '<div><span class="mt-p">$</span>git merge exp/test-size-30</div>'
          '<div class="mt-out"><span class="mt-err">CONFLICT (content): Merge conflict in result.txt</span>\n'
          '<span class="mt-err">CONFLICT (content): Merge conflict in train.py</span></div>',
          left=22, top=484, width=628, height=114, anchor="g-term",
          body_style="padding:8px 14px;line-height:1.42;letter-spacing:-0.04em"
      )}
      {guess_box_html(
          'ในไฟล์ <code>result.txt</code> ทำไมบรรทัด <code>accuracy = 0.882</code> จึงไม่เกิด conflict<br>แต่บรรทัด <code>recall</code> ชนกัน?',
          left=666, top=484, width=768, height=114, anchor="g-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_conf, "merge ซ้ำและดู result.txt", "ตอนที่ 3 · สั่ง merge ซ้ำแล้วตรวจ marker ใน result.txt",
        "หลัง <code>git merge exp/test-size-30</code> ซ้ำ บรรทัดที่ตรงกันไม่ชน แต่บรรทัด <code>recall</code> ชนกัน (<code>0.627</code> vs <code>0.636</code>)",
        st44,
        "Git ใส่ conflict marker เฉพาะช่วงบรรทัดที่สองฝั่งเปลี่ยนต่างกันเท่านั้น ต่อไปเราจะเปิดดูโครงสร้าง marker ใน <code>train.py</code>",
        cmd=cmd_remerge,
        cmd_tone="red",
        has_ai=True,
        scene_group="G",
    ))

    # ------------------------------------------------------------------ 45. Scene G Frame 4 [EXPORT: w03-G-02.png]
    st45 = f"""
    <div class="scene-stage" data-scene="G" data-step="markers">
      {scene_g_top_banners("ชนบรรทัดเดียวกันใน train.py!")}

      <div class="conf-editor" data-anchor="g-main-panel" style="left:22px;top:178px;width:1126px;height:286px">
        <div class="conf-ed-bar">
          <div style="width:32px;height:32px;background:#fbfaf6;border-radius:7px;display:flex;align-items:center;justify-content:center;flex:none">
            <div class="sp sp-file-py" style="width:24px;height:24px"></div>
          </div>
          <span class="conf-ed-title">train.py · บรรทัด 16–20 (เปิดแก้ใน JupyterLab)</span>
          <span class="conf-ed-badge">both modified</span>
        </div>
        <div class="conf-ed-lines">
          <div class="conf-line cl-mk-head">
            <span class="conf-lno">16</span>
            <span class="conf-code">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</span>
          </div>
          <div class="conf-line cl-head">
            <span class="conf-lno">17</span>
            <span class="conf-code">X_train, X_test, y_train, y_test = train_test_split(X, y, <span class="hl-keep">test_size=0.25</span>, random_state=42)</span>
          </div>
          <div class="conf-line cl-sep">
            <span class="conf-lno">18</span>
            <span class="conf-code">=======</span>
          </div>
          <div class="conf-line cl-in">
            <span class="conf-lno">19</span>
            <span class="conf-code">X_train, X_test, y_train, y_test = train_test_split(X, y, <span class="hl-drop">test_size=0.3</span>, random_state=42)</span>
          </div>
          <div class="conf-line cl-mk-in">
            <span class="conf-lno">20</span>
            <span class="conf-code">&gt;&gt;&gt;&gt;&gt;&gt;&gt; exp/test-size-30</span>
          </div>
        </div>
      </div>

      <div class="conf-callout cc-teal"   style="left:1188px;top:270px;width:246px">เก็บฝั่ง 0.25 ไว้ ✓</div>
      <div class="conf-callout cc-amber"  style="left:1188px;top:322px;width:246px">เส้นคั่น (ลบออก)</div>
      <div class="conf-callout cc-purple" style="left:1188px;top:374px;width:246px">ตัดฝั่ง 0.3 ออก</div>

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {g_top_arrows_svg}
        <line x1="1148" y1="292" x2="1178" y2="292" stroke="#0f8f8c" stroke-width="4"/>
        <polygon points="1186,292 1174,285 1174,299" fill="#0f8f8c"/>
        <line x1="1148" y1="344" x2="1178" y2="344" stroke="#d97706" stroke-width="4"/>
        <polygon points="1186,344 1174,337 1174,351" fill="#d97706"/>
        <line x1="1148" y1="396" x2="1178" y2="396" stroke="#6d4bb3" stroke-width="4"/>
        <polygon points="1186,396 1174,389 1174,403" fill="#6d4bb3"/>
      </svg>

      <div class="vis-card" style="left:22px;top:484px;width:628px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-file-result" style="width:52px;height:60px;flex:none"></div>
        <div class="vc-body">
          <code>result.txt</code> ชนด้วย (<code>0.627</code> vs <code>0.636</code>)<br>
          <span style="color:var(--teal-dark);font-weight:700">ห้ามแก้เลขเอง — รัน <code>python train.py</code> สร้างใหม่</span>
        </div>
      </div>
      {guess_box_html(
          'ถ้าลืมลบเครื่องหมาย <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</code> หรือ <code>=======</code> ใน <code>train.py</code><br>แล้วสั่ง <code>python train.py</code> จะเกิดอะไรขึ้น?',
          left=666, top=484, width=768, height=114, anchor="g-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_conf, "โครงสร้าง conflict marker", "ตอนที่ 3 · อ่าน conflict marker ใน train.py (บรรทัด 16–20)",
        "<code>train.py</code> ชนกันระหว่างฝั่งบน <code>0.25</code> (<code>HEAD</code>) กับฝั่งล่าง <code>0.3</code> (<code>exp/test-size-30</code>)",
        st45,
        "ลบ 4 บรรทัดออก (<code>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</code>, <code>=======</code>, บรรทัด <code>0.3</code>, <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</code>) ให้เหลือเพียงบรรทัด <code>test_size=0.25</code>",
        has_ai=True,
        export_name="w03-G-02.png",
        scene_group="G",
    ))

    # ------------------------------------------------------------------ 46. Scene G Frame 5 (Resolve + re-run python train.py)
    cmd_py_train = canonical_cmd(514, "python train.py")
    st46 = f"""
    <div class="scene-stage" data-scene="G" data-step="resolve-rerun">
      {scene_g_top_banners("แก้ train.py เสร็จ → รันสร้าง result.txt ใหม่", "#15803d")}

      <div class="conf-editor" data-anchor="g-main-panel" style="left:22px;top:178px;width:1076px;height:152px;border-color:#15803d">
        <div class="conf-ed-bar" style="background:#14532d">
          <span class="conf-ed-title">train.py หลังลบ marker 3 บรรทัด + บรรทัด 0.3 อีก 1 บรรทัด</span>
          <span class="conf-ed-badge ok">สะอาด ✓</span>
        </div>
        <div class="conf-ed-lines">
          <div class="conf-line cl-clean" style="letter-spacing:-0.05em">
            <span class="conf-lno">16</span>
            <span class="conf-code">X_train, X_test, y_train, y_test = train_test_split(X, y, <span class="hl-keep">test_size=0.25</span>, random_state=42)</span>
          </div>
        </div>
      </div>

      <div class="vis-card vc-green" style="left:1112px;top:178px;width:322px;height:286px;display:flex;flex-direction:column;justify-content:space-between;padding:14px 16px;border-width:3px">
        <div style="display:flex;align-items:center;gap:10px">
          <div class="sp sp-file-result" style="width:46px;height:46px;flex:none"></div>
          <div class="vc-title" style="font-size:20px;color:#14532d">ทำไมต้องรันใหม่?</div>
        </div>
        <div class="vc-body">
          1. ยืนยันว่าไร้ <code>SyntaxError</code><br>
          2. เขียนทับ <code>result.txt</code> เป็น <code>0.882 / 0.627</code> จากโค้ดจริง
        </div>
      </div>

      {mini_term_html(
          '<div><span class="mt-p">$</span>python train.py</div>'
          '<div class="mt-out"><span class="mt-ok">accuracy = 0.882</span>\n'
          '<span class="mt-ok">recall = 0.627</span></div>',
          left=22, top=346, width=1076, height=118, anchor="g-run-term"
      )}

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {g_top_arrows_svg}
      </svg>

      <div class="vis-card vc-navy" style="left:22px;top:484px;width:628px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-shield-check" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          กฎงาน MLOps: <b>ไฟล์ผลลัพธ์ต้องมาจากโค้ดที่รันจริงเสมอ</b><br>
          ห้ามพิมพ์แก้ตัวเลขใน <code>result.txt</code> ด้วยมือ
        </div>
      </div>
      {guess_box_html(
          'เหตุใดเราจึงควรรัน <code>python train.py</code> เพื่อสร้าง <code>result.txt</code> ใหม่<br>แทนการพิมพ์ตัวเลขแก้ใน <code>result.txt</code> เอง?',
          left=666, top=484, width=768, height=114, anchor="g-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_conf, "แก้โค้ดและเทรนใหม่", "ตอนที่ 3 · แก้ train.py แล้วรัน python train.py สร้าง result.txt ใหม่",
        "ลบ marker ใน <code>train.py</code> เหลือ <code>test_size=0.25</code> แล้วรัน <code>python train.py</code> เขียน <code>result.txt</code> ใหม่",
        st46,
        "ถ้ายังมี marker หลงเหลือ Python จะฟ้อง <code>SyntaxError</code> ทันที — เมื่อรันได้ <code>0.882 / 0.627</code> แล้วจึงไปขั้น <code>git add</code> และปิด merge",
        cmd=cmd_py_train,
        cmd_tone="teal",
        has_ai=True,
        scene_group="G",
    ))

    # ------------------------------------------------------------------ 47. Scene G Frame 6 [EXPORT: w03-G-03.png]
    cmd_commit_conf = canonical_cmd(529, 'git commit -m "Merge exp/test-size-30: keep test_size 0.25"')
    st47 = f"""
    <div class="scene-stage" data-scene="G" data-step="close-conflict">
      <div class="zone-wash wash-green" style="left:16px;top:16px;width:1424px;height:452px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="342" y1="100" x2="386" y2="100" stroke="#0f8f8c" stroke-width="5"/>
        <polygon points="396,100 382,92 382,108" fill="#0f8f8c"/>
        <line x1="712" y1="100" x2="756" y2="100" stroke="#e87f1c" stroke-width="5"/>
        <polygon points="766,100 752,92 752,108" fill="#e87f1c"/>
        <line x1="1082" y1="100" x2="1126" y2="100" stroke="#15803d" stroke-width="5"/>
        <polygon points="1136,100 1122,92 1122,108" fill="#15803d"/>
      </svg>

      <!-- ลำดับ 4 ขั้นปิด conflict -->
      <div class="vis-card vc-teal" style="left:28px;top:36px;width:312px;height:128px;display:flex;flex-direction:column;justify-content:center;gap:4px">
        <div class="vc-title" style="font-size:20px;color:var(--teal-dark)">1 · แก้โค้ด + เทรน</div>
        <div class="vc-body">เก็บ <code>0.25</code> · รัน <code>python train.py</code></div>
      </div>
      <div class="vis-card vc-navy" style="left:400px;top:36px;width:310px;height:128px;display:flex;flex-direction:column;justify-content:center;gap:4px">
        <div class="vc-title" style="font-size:20px">2 · แจ้งว่าแก้แล้ว</div>
        <div class="vc-body"><code>git add train.py result.txt</code></div>
      </div>
      <div class="vis-card vc-amber" style="left:770px;top:36px;width:310px;height:128px;display:flex;flex-direction:column;justify-content:center;gap:4px">
        <div class="vc-title" style="font-size:20px;color:#9a3412">3 · ปิด merge commit</div>
        <div class="vc-body"><code>git commit -m "..."</code></div>
      </div>
      <div class="vis-card vc-green" style="left:1140px;top:36px;width:288px;height:128px;display:flex;flex-direction:column;justify-content:center;gap:4px">
        <div class="vc-title" style="font-size:20px;color:#14532d">4 · ตรวจ 2 parents</div>
        <div class="vc-body"><code>git log -1</code> → <code>1df5913</code></div>
      </div>

      <div class="mini-term" style="left:28px;top:190px;width:664px;height:264px">
        <div class="mt-body" style="padding:14px 18px;line-height:1.52">
          <div><span class="mt-p">$</span>git add train.py result.txt</div>
          <div><span class="mt-p">$</span>git status</div>
          <div class="mt-out-wrap">On branch main
Your branch is ahead of 'origin/main' by 1 commit.

<span class="mt-hl">All conflicts fixed but you are still merging.</span></div>
        </div>
      </div>

      <div class="mini-term" style="left:710px;top:190px;width:718px;height:264px">
        <div class="mt-body" style="padding:10px 14px;line-height:1.40;letter-spacing:-0.03em">
          <div><span class="mt-p">$</span>git log -1</div>
          <div class="mt-out-wrap">commit <span class="mt-hl">1df59132d9b195fc088583a91ae4e2ec97a530ce</span> (HEAD -&gt; main)
<span class="mt-ok">Merge: f623d3b 21b9e5f</span>
Author: Somchai Student &lt;student@example.com&gt;
Date:   Wed Dec 9 10:12:00 2026 +0700

    Merge exp/test-size-30: keep test_size 0.25</div>
        </div>
      </div>

      <div class="vis-card vc-green" style="left:28px;top:484px;width:628px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-merge-join" style="width:58px;height:58px;flex:none"></div>
        <div class="vc-body">
          หลังปิด merge แล้วสั่ง <code>git branch -d exp/test-size-30</code><br>
          และ <code>git push</code> เพื่อส่งฐาน 25% ขึ้น GitHub
        </div>
      </div>
      {guess_box_html(
          'บรรทัด <code>Merge: f623d3b 21b9e5f</code> ในผลของ <code>git log -1</code><br>บอกว่า commit <code>1df5913</code> มี parent กี่ตัว?',
          left=672, top=484, width=756, height=114, anchor="g-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_conf, "ปิด merge และตรวจ parent", "ตอนที่ 3 · ปิด conflict ด้วย git add → git commit -m → git log -1",
        "หลัง <code>git add</code> สถานะยัง <code>still merging</code> จนกว่าจะสั่ง <code>git commit -m</code> ได้ <code>1df5913</code> ที่มี 2 parents",
        st47,
        "ตรวจ <code>git log -1</code> จะเห็นบรรทัด <code>Merge: f623d3b 21b9e5f</code> ยืนยันว่าปิด merge สมบูรณ์แล้ว",
        cmd=cmd_commit_conf,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-G-03.png",
        scene_group="G",
    ))

    return slides
