"""สไลด์หน้า 48–60 (Remote & PR · MLOps/Leakage · สองหน้าต่าง) และหน้าปิดบท 97–100."""
from assets_loader import canonical_cmd
from scene_common import (
    content_slide,
    dark_slide,
    guess_box_html,
    mini_term_html,
    render_stage_badges,
)


def build_pr_and_ml_slides(reg):
    slides = []
    g_pr = "9 · Remote Branch และ Pull Request"
    g_ml = "10 · ตรวจคุณภาพงาน ML (Recall และ Data Leakage)"
    g_prep = "11 · เตรียมสองหน้าต่างก่อนลงมือทำ LAB"

    # ------------------------------------------------------------------ 48. PR Divider
    slides.append(dark_slide(
        reg, g_pr, "คั่นตอน · Pull Request", "w03_div_pr",
        "ตอนที่ 4 · Remote Branch และ Pull Request",
        "ส่งงานทดลองให้ทีมตรวจอย่างไร<br>ก่อนรับเข้า <code>main</code>?",
        "ผลักกิ่งขึ้น GitHub ด้วย <code>git push -u</code> เปิด <b>Pull Request</b> ชี้จุดผิดใน <code>Files changed</code> แก้ซ้ำในกิ่งเดิม แล้วรวมและ <code>git pull</code>",
        chips=[("git push -u origin ...", "teal"), ("base ← compare", "amber"), ("Review & Merge PR", "")],
        is_ai=True,
    ))

    # ==================================================================
    # Scene H (Slides 49–54): Fixed 2-lane Remote (top) + Local (bottom)
    # Fixed coordinates across ALL 6 frames (0 px drift by hash):
    #   1df5913 (base):  x=208 (Remote y=126, Local y=358), w=196, h=92
    #   a60c6b1 (exp1):  x=448 (Remote y=26,  Local y=256), w=214, h=90
    #   1bafb1e (exp2):  x=706 (Remote y=26,  Local y=256), w=218, h=90
    #   94261fb (merge): x=978 (Remote y=126, Local y=358), w=224, h=92
    # ==================================================================
    def h_lanes_shell(remote_inner, local_inner, svg_inner, bottom_left_html, guess_html, step_name):
        return f"""
    <div class="scene-stage" data-scene="H" data-step="{step_name}">
      <div class="zone-wash wash-purple" data-anchor="h-remote-lane" style="left:16px;top:14px;width:1424px;height:218px;border:2px solid #d7c7f5"></div>
      <div style="position:absolute;left:24px;top:88px;width:176px;z-index:8;display:flex;align-items:center;gap:8px">
        <div class="sp sp-vault" style="width:48px;height:48px;flex:none"></div>
        <div style="font-size:20px;font-weight:700;color:var(--purple);line-height:1.62">GitHub<br>(origin)</div>
      </div>
      {remote_inner}

      <div class="zone-wash wash-teal" data-anchor="h-local-lane" style="left:16px;top:242px;width:1424px;height:224px;border:2px solid #bfe6e3"></div>
      <div style="position:absolute;left:24px;top:324px;width:176px;z-index:8;display:flex;align-items:center;gap:8px">
        <div class="sp sp-laptop" style="width:48px;height:48px;flex:none"></div>
        <div style="font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">เครื่องเรา<br>(Local)</div>
      </div>
      {local_inner}

      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        {svg_inner}
      </svg>

      {bottom_left_html}
      {guess_box_html(guess_html, left=754, top=484, width=686, height=114, anchor="h-guess")}
      {render_stage_badges(has_ai=True)}
    </div>
        """

    H_REM_BASE = """
      <div class="cnode cn-base" data-anchor="h-rem-base" style="left:208px;top:126px;width:196px;height:92px;padding:4px 8px">
        <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">1df5913</span></div>
        <div class="cn-msg">ฐาน 25% · 0.627</div>
      </div>
    """
    H_LOC_BASE = """
      <div class="cnode cn-base" data-anchor="h-loc-base" style="left:208px;top:358px;width:196px;height:92px;padding:4px 8px">
        <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">1df5913</span></div>
        <div class="cn-msg">ฐาน 25% · 0.627</div>
      </div>
    """
    H_REM_EXP1 = """
      <div class="cnode cn-red" data-anchor="h-rem-exp" style="left:448px;top:26px;width:214px;height:90px;padding:4px 8px">
        <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">a60c6b1</span></div>
        <div class="cn-msg">oversample · 0.991</div>
      </div>
    """
    H_LOC_EXP1 = """
      <div class="cnode cn-red" data-anchor="h-loc-exp" style="left:448px;top:256px;width:214px;height:90px;padding:4px 8px">
        <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">a60c6b1</span></div>
        <div class="cn-msg">oversample · 0.991</div>
      </div>
    """
    H_REM_EXP2 = """
      <div class="cnode cn-tip" data-anchor="h-rem-fix" style="left:706px;top:26px;width:218px;height:90px;padding:4px 8px">
        <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">1bafb1e</span></div>
        <div class="cn-msg">balanced · 0.843</div>
      </div>
    """
    H_LOC_EXP2 = """
      <div class="cnode cn-tip" data-anchor="h-loc-fix" style="left:706px;top:256px;width:218px;height:90px;padding:4px 8px">
        <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">1bafb1e</span></div>
        <div class="cn-msg">balanced · 0.843</div>
      </div>
    """

    # Consistent parent arrows (child -> parent leftward!)
    SVG_REM_EXP1_TO_BASE = """
      <path d="M 446,72 C 414,72 414,154 414,154 L 406,154" fill="none" stroke="#6d4bb3" stroke-width="4.5"/>
      <polygon points="404,154 417,146 417,162" fill="#6d4bb3"/>
    """
    SVG_LOC_EXP1_TO_BASE = """
      <path d="M 446,302 C 414,302 414,386 414,386 L 406,386" fill="none" stroke="#12305e" stroke-width="4.5"/>
      <polygon points="404,386 417,378 417,394" fill="#12305e"/>
    """
    SVG_REM_EXP2_TO_EXP1 = """
      <line x1="704" y1="71" x2="672" y2="71" stroke="#0f8f8c" stroke-width="4.5"/>
      <polygon points="662,71 676,63 676,79" fill="#0f8f8c"/>
    """
    SVG_LOC_EXP2_TO_EXP1 = """
      <line x1="704" y1="301" x2="672" y2="301" stroke="#0f8f8c" stroke-width="4.5"/>
      <polygon points="662,301 676,293 676,309" fill="#0f8f8c"/>
    """

    # ------------------------------------------------------------------ 49. Scene H Frame 1 (Local-only branch)
    st49 = h_lanes_shell(
        remote_inner=H_REM_BASE + """
          <div class="btag btag-main" style="left:208px;top:62px;font-size:20px;padding:1px 14px">origin/main</div>
          <div class="vis-card" style="left:456px;top:76px;width:540px;height:96px;border-style:dashed;border-color:#94a3b8;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:20px;font-weight:700;line-height:1.62">
            ยังไม่มีกิ่ง exp/oversample บน GitHub
          </div>
        """,
        local_inner=H_LOC_BASE + H_LOC_EXP1 + """
          <div class="btag btag-main is-muted" style="left:208px;top:296px;font-size:20px;padding:1px 14px">main</div>
          <div class="btag btag-teal" style="left:702px;top:278px;font-size:20px;padding:1px 14px">* exp/oversample</div>
          <div class="head-badge" style="left:968px;top:278px;font-size:20px;padding:1px 14px">HEAD</div>
        """,
        svg_inner=SVG_LOC_EXP1_TO_BASE + """
          <line x1="700" y1="300" x2="672" y2="300" stroke="#0f8f8c" stroke-width="4"/>
          <polygon points="662,300 675,293 675,307" fill="#0f8f8c"/>
          <line x1="966" y1="300" x2="942" y2="300" stroke="#d97706" stroke-width="4"/>
          <polygon points="932,300 945,293 945,307" fill="#d97706"/>
        """,
        bottom_left_html=mini_term_html(
            '<div><span class="mt-p">$</span>git commit -m "Oversample urgent rows and use RandomForest"</div>'
            '<div class="mt-out-wrap">[exp/oversample <span class="mt-hl">a60c6b1</span>] Oversample urgent rows and use RandomForest\n'
            ' 2 files changed, 6 insertions(+), 6 deletions(-)</div>',
            left=16, top=474, width=722, height=130, anchor="h-term",
            body_style="padding:6px 12px;line-height:1.36;letter-spacing:-0.055em"
        ),
        guess_html='ก่อนสั่ง <code>git push -u origin exp/oversample</code><br>เพื่อนร่วมทีมบน GitHub มองเห็นกิ่ง <code>exp/oversample</code> หรือยัง?',
        step_name="local-only",
    )
    slides.append(content_slide(
        g_pr, "กิ่งยังอยู่แค่ในเครื่อง", "ตอนที่ 4 · กิ่งใหม่ที่เพิ่ง commit ยังไม่ถูกส่งขึ้น GitHub",
        "commit <code>a60c6b1</code> บน <code>exp/oversample</code> ยังอยู่เฉพาะในเครื่อง — บน GitHub ยังมีเพียง <code>main</code>",
        st49,
        "ใน LAB 3 ขั้นที่ 1–2 เราสร้างกิ่ง <code>exp/oversample</code> และ commit ผล <code>0.937 / 0.991</code> ก่อนส่งขึ้น GitHub ให้ทีมตรวจ",
        has_ai=True,
        scene_group="H",
    ))

    # ------------------------------------------------------------------ 50. Scene H Frame 2 (git push -u origin exp/oversample)
    cmd_push_u = canonical_cmd(614, "git push -u origin exp/oversample")
    st50 = h_lanes_shell(
        remote_inner=H_REM_BASE + H_REM_EXP1 + """
          <div class="btag btag-main" style="left:208px;top:62px;font-size:20px;padding:1px 14px">origin/main</div>
          <div class="btag btag-purple" style="left:702px;top:46px;font-size:20px;padding:1px 14px">origin/exp/oversample</div>
          <div class="vis-card vc-purple" style="left:996px;top:66px;width:420px;height:132px;display:flex;align-items:center;gap:12px;padding:10px 14px">
            <div class="sp sp-branch-tag" style="width:48px;height:48px;flex:none"></div>
            <div class="vc-body"><b>เกิด remote branch ใหม่!</b><br>ผูก tracking (<code>-u</code>) แล้ว ครั้งหน้าพิมพ์แค่ <code>git push</code></div>
          </div>
        """,
        local_inner=H_LOC_BASE + H_LOC_EXP1 + """
          <div class="btag btag-main is-muted" style="left:208px;top:296px;font-size:20px;padding:1px 14px">main</div>
          <div class="btag btag-teal" style="left:702px;top:278px;font-size:20px;padding:1px 14px">* exp/oversample</div>
          <div style="position:absolute;left:702px;top:358px;z-index:10;background:var(--code-bg);color:#5eead4;border:2.5px solid #0f8f8c;border-radius:12px;padding:8px 16px;font-family:var(--mono);font-size:20px;font-weight:700">
            git push -u origin exp/oversample
          </div>
        """,
        svg_inner=SVG_REM_EXP1_TO_BASE + SVG_LOC_EXP1_TO_BASE + """
          <line x1="555" y1="252" x2="555" y2="128" stroke="#e87f1c" stroke-width="5"/>
          <polygon points="555,117 546,132 564,132" fill="#e87f1c"/>
        """,
        bottom_left_html=mini_term_html(
            '<div class="mt-out-wrap">Enumerating objects: 7, done.\n'
            ' <span class="mt-ok">* [new branch]      exp/oversample -&gt; exp/oversample</span>\n'
            'branch \'exp/oversample\' set up to track \'origin/exp/oversample\'.</div>',
            left=16, top=472, width=722, height=134, anchor="h-term",
            body_style="padding:6px 12px;line-height:1.38;letter-spacing:-0.055em"
        ),
        guess_html='การใส่ <code>-u</code> ตอน push กิ่งใหม่ครั้งแรกมีประโยชน์อย่างไร<br>เมื่อเราต้องสั่ง push งานแก้ครั้งถัดไปบนกิ่งเดิม?',
        step_name="push-u",
    )
    slides.append(content_slide(
        g_pr, "ส่งกิ่งด้วย push -u", "ตอนที่ 4 · ส่งกิ่งทดลองขึ้น GitHub ด้วย git push -u",
        "สั่ง <code>git push -u origin exp/oversample</code> เพื่อสร้าง remote branch และผูก tracking ไว้ครั้งเดียว",
        st50,
        "ใน Terminal จริงจะเห็น <code>* [new branch]</code> และ <code>set up to track</code> — ครั้งต่อไปบนกิ่งนี้พิมพ์เพียง <code>git push</code>",
        cmd=cmd_push_u,
        cmd_tone="amber",
        has_ai=True,
        scene_group="H",
    ))

    # ------------------------------------------------------------------ 51. Scene H Frame 3 [EXPORT: w03-H-01.png]
    st51 = h_lanes_shell(
        remote_inner=H_REM_BASE + H_REM_EXP1 + """
          <div class="btag btag-main" style="left:208px;top:62px;font-size:20px;padding:1px 14px">base: main</div>
          <div class="vis-card vc-amber" style="left:706px;top:36px;width:710px;height:172px;display:flex;flex-direction:column;justify-content:center;gap:8px;padding:12px 18px;border-width:3px">
            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
              <span style="background:#15803d;color:#ffffff;font-size:20px;font-weight:700;padding:1px 14px;border-radius:999px;line-height:1.62">PR Open</span>
              <span style="font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy)">base: main ← compare: exp/oversample</span>
            </div>
            <div class="vc-body">คำขอให้ทีมช่วยตรวจโค้ดและผล <code>0.937 / 0.991</code> ก่อนตัดสินใจรวมเข้า <code>main</code></div>
          </div>
        """,
        local_inner=H_LOC_BASE + H_LOC_EXP1 + """
          <div class="btag btag-main is-muted" style="left:208px;top:296px;font-size:20px;padding:1px 14px">main</div>
          <div class="btag btag-teal" style="left:706px;top:266px;font-size:20px;padding:1px 14px">* exp/oversample</div>
          <div class="vis-card vc-navy" style="left:706px;top:324px;width:710px;height:122px;display:flex;align-items:center;gap:14px;padding:10px 18px">
            <div class="sp sp-person-intern" style="width:64px;height:64px;flex:none"></div>
            <div class="vc-body"><b>เขียนคำอธิบาย PR ให้ครบ:</b> บอกวิธีทำ + ตัวเลขที่วัดได้ เพื่อให้ผู้ตรวจจับผิดได้ทันที</div>
          </div>
        """,
        svg_inner=SVG_REM_EXP1_TO_BASE + SVG_LOC_EXP1_TO_BASE,
        bottom_left_html='<div class="vis-card vc-purple" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px"><div class="sp sp-magnifier-review" style="width:58px;height:58px;flex:none"></div><div class="vc-body"><b>Pull Request (PR)</b> คือหน้าตรวจงานบน GitHub ที่เทียบโค้ดระหว่าง <code>base</code> (ผู้รับ) กับ <code>compare</code> (งานเสนอ)</div></div>',
        guess_html='ในหน้าสร้าง Pull Request ช่อง <code>base:</code> กับ <code>compare:</code><br>ต้องเลือกกิ่งใดเป็นผู้รับและกิ่งใดเป็นกิ่งที่เสนอ?',
        step_name="open-pr",
    )
    slides.append(content_slide(
        g_pr, "เปิด PR (base ← compare)", "ตอนที่ 4 · เปิด Pull Request บน GitHub",
        "เปิด Pull Request กำหนดทิศทาง <code>base: main ← compare: exp/oversample</code> เพื่อขอให้ทีมตรวจก่อนรวม",
        st51,
        "ตรวจทิศทางลูกศรทุกครั้ง: <code>base</code> คือปลายทางที่รับงาน (<code>main</code>) และ <code>compare</code> คือกิ่งที่เสนอ (<code>exp/oversample</code>)",
        has_ai=True,
        export_name="w03-H-01.png",
        scene_group="H",
    ))

    # ------------------------------------------------------------------ 52. Scene H Frame 4 (Files changed + Comment on R12)
    st52 = h_lanes_shell(
        remote_inner=H_REM_BASE + H_REM_EXP1 + """
          <div class="btag btag-main" style="left:208px;top:62px;font-size:20px;padding:1px 14px">base: main</div>
          <div class="vis-card vc-red" style="left:706px;top:28px;width:710px;height:186px;display:flex;flex-direction:column;justify-content:center;gap:6px;padding:10px 16px;border-width:3px">
            <div style="display:flex;align-items:center;gap:10px">
              <div class="sp sp-magnifier-review" style="width:46px;height:46px;flex:none"></div>
              <div class="vc-title" style="font-size:20px;color:#991b1b">แท็บ Files changed · Comment บรรทัด R12</div>
            </div>
            <div style="font-family:var(--mono);font-size:20px;background:#112035;color:#fca5a5;border-radius:8px;padding:4px 10px">+ df = pd.concat([df, urgent_rows, ...])</div>
            <div class="vc-body" style="color:#991b1b">คัดลอกแถวก่อน <code>train_test_split</code> → data leakage!</div>
          </div>
        """,
        local_inner=H_LOC_BASE + H_LOC_EXP1 + """
          <div class="btag btag-main is-muted" style="left:208px;top:296px;font-size:20px;padding:1px 14px">main</div>
          <div class="btag btag-teal" style="left:706px;top:266px;font-size:20px;padding:1px 14px">* exp/oversample</div>
          <div class="vis-card vc-amber" style="left:706px;top:322px;width:710px;height:126px;display:flex;align-items:center;gap:14px;padding:10px 18px">
            <div class="sp sp-person-teammate" style="width:64px;height:64px;flex:none"></div>
            <div class="vc-body"><b>หยุดก่อนกด Merge!</b> ผู้ตรวจชี้บรรทัดที่ผิดและขอให้แก้บนกิ่งเดิม (ซ้อมด้วยปุ่ม <b>Comment</b> บนบัญชีเดียวได้)</div>
          </div>
        """,
        svg_inner=SVG_REM_EXP1_TO_BASE + SVG_LOC_EXP1_TO_BASE,
        bottom_left_html='<div class="vis-card vc-red" style="left:16px;top:484px;width:722px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px"><div class="sp sp-bell-alert" style="width:54px;height:54px;flex:none"></div><div class="vc-body">การตรวจโค้ดใน <code>Files changed</code> ดักจับ <code>pd.concat</code> ก่อนแบ่งข้อมูลได้ก่อนที่รุ่นนี้จะเข้า <code>main</code></div></div>',
        guess_html='เมื่อพบจุดผิดในหน้า <code>Files changed</code> ผู้ตรวจควรทำอย่างไร<br>แทนการกด Merge ทันที?',
        step_name="review-comment",
    )
    slides.append(content_slide(
        g_pr, "ตรวจ Files changed & Comment", "ตอนที่ 4 · ชี้จุดรั่วและเขียน Comment ใน Files changed",
        "ตรวจ diff ในแท็บ <code>Files changed</code> พบ <code>pd.concat</code> ก่อนแบ่งข้อมูล จึงเขียน <b>Comment</b> แนบบรรทัด R12",
        st52,
        "ใน LAB 3 ขั้นที่ 4 เราซ้อมบทบาทผู้ตรวจบนบัญชีตัวเองด้วยปุ่ม <b>Comment</b> เพื่อเก็บหลักฐานการตรวจโค้ดก่อนแก้",
        has_ai=True,
        scene_group="H",
    ))

    # ------------------------------------------------------------------ 53. Scene H Frame 5 [EXPORT: w03-H-02.png]
    cmd_push_again = canonical_cmd(657, "git push")
    st53 = h_lanes_shell(
        remote_inner=H_REM_BASE + H_REM_EXP1 + H_REM_EXP2 + """
          <div class="btag btag-main" style="left:208px;top:62px;font-size:20px;padding:1px 14px">origin/main</div>
          <div class="btag btag-purple" style="left:964px;top:28px;font-size:20px;padding:2px 14px">PR เดิมอัปเดตอัตโนมัติ ✓</div>
          <div style="position:absolute;left:964px;top:92px;width:452px;height:118px;background:#e7f8ed;border:2px solid #15803d;border-radius:12px;padding:10px 16px;font-size:20px;font-weight:700;color:#14532d;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;line-height:1.65;z-index:8">
            <div>ตรวจ diff ซ้ำ: ไร้ <code>pd.concat</code> แล้ว</div>
            <div>ผลใหม่ <span class="nowrap">0.854 / 0.843</span> · พร้อมรวม ✓</div>
          </div>
        """,
        local_inner=H_LOC_BASE + H_LOC_EXP1 + H_LOC_EXP2 + """
          <div class="btag btag-main is-muted" style="left:208px;top:296px;font-size:20px;padding:1px 14px">main</div>
          <div class="btag btag-teal" style="left:964px;top:266px;font-size:20px;padding:2px 14px">* exp/oversample</div>
          <div style="position:absolute;left:964px;top:340px;z-index:10;background:var(--code-bg);color:#5eead4;border:2px solid #0f8f8c;border-radius:10px;padding:6px 18px;font-family:var(--mono);font-size:20px;font-weight:700">
            git push
          </div>
        """,
        svg_inner=SVG_REM_EXP1_TO_BASE + SVG_LOC_EXP1_TO_BASE + SVG_REM_EXP2_TO_EXP1 + SVG_LOC_EXP2_TO_EXP1 + """
          <line x1="815" y1="252" x2="815" y2="128" stroke="#15803d" stroke-width="5"/>
          <polygon points="815,117 806,132 824,132" fill="#15803d"/>
        """,
        bottom_left_html=mini_term_html(
            '<div><span class="mt-p">$</span>git push</div>'
            '<div class="mt-out-wrap">Enumerating objects: 7, done.\n'
            '   <span class="mt-ok">a60c6b1..1bafb1e  exp/oversample -&gt; exp/oversample</span></div>',
            left=16, top=484, width=722, height=114, anchor="h-term"
        ),
        guess_html='หลังแก้โค้ดแล้วสั่ง <code>git push</code> บนกิ่ง <code>exp/oversample</code> เดิม<br>เราต้องเปิด Pull Request ใบใหม่หรือไม่?',
        step_name="push-fix",
    )
    slides.append(content_slide(
        g_pr, "แก้ในกิ่งเดิมแล้ว push", "ตอนที่ 4 · แก้บน exp/oversample แล้ว git push เข้า PR เดิม",
        "commit แก้ <code>1bafb1e</code> (<code>class_weight=\"balanced\"</code>) ไหลเข้า PR เดิมอัตโนมัติเมื่อ <code>git push</code> — ตรวจ diff ซ้ำก่อนรวม",
        st53,
        "เปิดแท็บ <code>Files changed</code> ซ้ำจะเห็นว่าไม่มี <code>pd.concat</code> แล้ว และโค้ดต่างจาก <code>main</code> เพียงการถ่วงน้ำหนักคลาสคู่กับผล <code>0.854 / 0.843</code>",
        cmd=cmd_push_again,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-H-02.png",
        scene_group="H",
    ))

    # ------------------------------------------------------------------ 54. Scene H Frame 6 [EXPORT: w03-H-03.png]
    # True 2-parent merge commit: 94261fb has parents 1df5913 (main) AND 1bafb1e (exp/oversample -> a60c6b1 -> 1df5913)!
    # All 3 earlier commits (1df5913, a60c6b1, 1bafb1e) stay PINNED at the exact same coordinates (0 px drift)!
    cmd_pull = canonical_cmd(690, "git pull")
    st54 = h_lanes_shell(
        remote_inner=H_REM_BASE + H_REM_EXP1 + H_REM_EXP2 + """
          <div class="cnode cn-merge" data-anchor="h-rem-merge" style="left:978px;top:126px;width:224px;height:92px;padding:4px 8px">
            <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">94261fb</span></div>
            <div class="cn-msg">Merge PR #1 ✓</div>
          </div>
          <div class="btag btag-main" style="left:1218px;top:148px;font-size:20px;padding:2px 12px">origin/main</div>
          <div class="btag btag-ghost" style="left:968px;top:36px;font-size:20px;padding:1px 12px">Delete branch (ลบเฉพาะป้าย)</div>
        """,
        local_inner=H_LOC_BASE + H_LOC_EXP1 + H_LOC_EXP2 + """
          <div class="head-ghost" style="left:208px;top:292px;font-size:20px;padding:1px 10px">main (ก่อน pull)</div>
          <div class="cnode cn-merge" data-anchor="h-loc-merge" style="left:978px;top:358px;width:224px;height:92px;padding:4px 8px">
            <div class="cn-top"><div class="sp sp-commit-node" style="width:26px;height:26px"></div><span class="cn-sha">94261fb</span></div>
            <div class="cn-msg"><span class="nowrap">0.854 / 0.843</span> ✓</div>
          </div>
          <div class="btag btag-main" style="left:1218px;top:356px;font-size:20px;padding:2px 12px">HEAD → main</div>
          <div style="position:absolute;left:1218px;top:410px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.62;z-index:8">(หลัง pull)</div>
          <div style="position:absolute;left:1148px;top:256px;width:274px;background:#e3f5f4;border:2px solid var(--teal);border-radius:12px;padding:6px 12px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.62;z-index:8">
            ตรวจกราฟ+ผลก่อน<br>ค่อย <code>git branch -d</code>
          </div>
        """,
        svg_inner=SVG_REM_EXP1_TO_BASE + SVG_LOC_EXP1_TO_BASE + SVG_REM_EXP2_TO_EXP1 + SVG_LOC_EXP2_TO_EXP1 + """
          <!-- Remote 94261fb -> parent 1 (1df5913) & parent 2 (1bafb1e) -->
          <line x1="976" y1="178" x2="416" y2="178" stroke="#12305e" stroke-width="4.5"/>
          <polygon points="406,178 420,170 420,186" fill="#12305e"/>
          <path d="M 976,154 C 950,154 950,74 934,74" fill="none" stroke="#e87f1c" stroke-width="4.5"/>
          <polygon points="924,74 938,66 938,82" fill="#e87f1c"/>

          <!-- Local 94261fb -> parent 1 (1df5913) & parent 2 (1bafb1e) -->
          <line x1="976" y1="410" x2="416" y2="410" stroke="#12305e" stroke-width="4.5"/>
          <polygon points="406,410 420,402 420,418" fill="#12305e"/>
          <path d="M 976,386 C 950,386 950,304 934,304" fill="none" stroke="#e87f1c" stroke-width="4.5"/>
          <polygon points="924,304 938,296 938,312" fill="#e87f1c"/>

          <!-- ลูกศร git pull ดึง 94261fb ลงมาที่ main ในเครื่อง -->
          <line x1="1090" y1="222" x2="1090" y2="346" stroke="#0f8f8c" stroke-width="5"/>
          <polygon points="1090,356 1081,342 1099,342" fill="#0f8f8c"/>
        """,
        bottom_left_html=mini_term_html(
            '<div><span class="mt-p">$</span>git pull</div>'
            '<div class="mt-out-wrap">Updating 1df5913..94261fb\n'
            '<span class="mt-ok">Fast-forward</span></div>',
            left=16, top=484, width=722, height=114, anchor="h-term"
        ),
        guess_html='หลังกด Merge และ Delete branch บนหน้าเว็บ GitHub แล้ว<br><code>main</code> ในเครื่องของเราอัปเดตเป็น <code>0.854 / 0.843</code> ทันทีหรือยัง?',
        step_name="merge-and-pull",
    )
    slides.append(content_slide(
        g_pr, "Merge บนเว็บแล้ว pull", "ตอนที่ 4 · Merge PR บน GitHub (2 parents) แล้วดึงลงเครื่องด้วย git pull",
        "Merge PR เกิด <code>94261fb</code> (parent <code>1df5913</code> + <code>1bafb1e</code>) — Delete branch ลบเฉพาะป้าย ส่วนเครื่องต้อง <code>git pull</code>",
        st54,
        "ในเครื่องต้อง <code>git switch main</code> → <code>git pull</code> → ตรวจกราฟครบ <code>1bafb1e → a60c6b1</code> และ <code>0.854 / 0.843</code> ก่อนสั่ง <code>git branch -d exp/oversample</code>",
        cmd=cmd_pull,
        cmd_tone="teal",
        has_ai=True,
        export_name="w03-H-03.png",
        scene_group="H",
    ))

    # ==================================================================
    # Scene I (Slides 55–59): MLOps (Imbalanced · Recall · Leakage · Balanced · Git vs ML)
    # ==================================================================
    # ------------------------------------------------------------------ 55. Scene I Frame 1 (400 complaints / 80 urgent)
    env_icons = []
    for idx in range(20):
        is_urg = idx >= 16
        bg = "#fff4e5" if is_urg else "#f1f5f9"
        bd = "#e87f1c" if is_urg else "#cbd5e1"
        lbl = "ด่วน" if is_urg else "ปกติ"
        clr = "#9a3412" if is_urg else "#475569"
        env_icons.append(
            f'<div style="width:94px;height:82px;background:{bg};border:2px solid {bd};border-radius:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0px">'
            f'  <div class="sp sp-envelope" style="width:36px;height:30px;opacity:{"1" if is_urg else "0.45"}"></div>'
            f'  <span style="font-size:20px;font-weight:700;color:{clr};line-height:1.62">{lbl}</span>'
            f'</div>'
        )
    st55 = f"""
    <div class="scene-stage" data-scene="I" data-step="imbalance">
      <div class="zone-wash wash-amber" style="left:16px;top:16px;width:1424px;height:448px"></div>

      <div class="vis-card" style="left:28px;top:30px;width:1024px;height:422px;display:flex;flex-direction:column;justify-content:space-between;padding:16px 20px">
        <div style="display:flex;align-items:center;justify-content:space-between">
          <div class="vc-title">ชุดทดสอบ Week 02 จำนวน 400 คำร้อง (1 ใบ = 20 เรื่อง)</div>
          <span class="leak-step-tag lst-amber" style="position:static">ไม่สมดุล 80% : 20%</span>
        </div>
        <div style="display:grid;grid-template-columns:repeat(10, 1fr);gap:6px">
          {"".join(env_icons)}
        </div>
        <div style="display:flex;gap:24px;font-size:20px;font-weight:700;line-height:1.62">
          <span style="color:#475569">□ ปกติ: 320 เรื่อง (80%)</span>
          <span style="color:#9a3412">■ เร่งด่วน: 80 เรื่อง (20%) — งานที่พลาดไม่ได้!</span>
        </div>
      </div>

      <div class="vis-card vc-navy" style="left:1070px;top:30px;width:356px;height:422px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 20px;text-align:center">
        <div class="sp sp-file-csv" style="width:92px;height:92px;margin:0 auto"></div>
        <div class="vc-title"><code>complaints.csv</code></div>
        <div style="background:#ffffff;border:2px solid #9cb4d6;border-radius:12px;padding:12px;font-family:var(--mono);font-size:20px;font-weight:700;color:var(--navy);line-height:1.65">
          ทั้งหมด 2,000 แถว<br>
          ด่วน 461 แถว (23.1%)<br>
          แบ่ง 20% = 400 แถว
        </div>
        <div class="vc-body" style="color:var(--muted)">ถ้าดูแค่ accuracy อาจมองไม่เห็นคลาสส่วนน้อย</div>
      </div>

      <div class="vis-card vc-amber" style="left:28px;top:484px;width:674px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-bell-alert" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          ในธุรกิจจริง คำร้องเร่งด่วนมีสัดส่วนน้อยกว่าคำร้องปกติมาก<br>
          แต่ <b>ต้นทุนของการพลาดคำร้องด่วน</b> สูงกว่ามาก
        </div>
      </div>
      {guess_box_html(
          'ถ้าโมเดลเดาว่า "ไม่เร่งด่วน" ทุกเรื่องบนชุดทดสอบ 400 เรื่องนี้<br>(มีปกติ 320 และด่วน 80) จะได้ <code>accuracy</code> เท่าไร?',
          left=718, top=484, width=708, height=114, anchor="i-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ml, "ข้อมูลไม่สมดุล 400/80", "ตอนที่ 5 · ปัญหาข้อมูลไม่สมดุลในงานคัดแยกคำร้อง",
        "ชุดทดสอบ 400 เรื่องมีคำร้องเร่งด่วนเพียง 80 เรื่อง (20%) — คลาสไม่สมดุลทำให้ <code>accuracy</code> หลอกตาได้",
        st55,
        "ลองคำนวณในใจ: หากตอบ 0 (ไม่เร่งด่วน) ทั้ง 400 เรื่อง โมเดลจะทายถูกทันที 320 จาก 400 เรื่อง!",
        has_ai=True,
        scene_group="I",
    ))

    # ------------------------------------------------------------------ 56. Scene I Frame 2 [EXPORT: w03-I-01.png]
    # Visual 80-urgent-complaints bar comparison across the 3 models (no 12-box card grid!)
    st56 = f"""
    <div class="scene-stage" data-scene="I" data-step="accuracy-trap">
      <div class="zone-wash wash-red" style="left:16px;top:16px;width:1424px;height:448px"></div>

      <div style="position:absolute;left:34px;top:30px;width:1388px;z-index:8;display:flex;flex-direction:column;gap:20px">
        <div style="display:flex;align-items:center;justify-content:space-between">
          <div style="display:flex;align-items:center;gap:12px">
            <div class="sp sp-envelope" style="width:52px;height:46px;flex:none"></div>
            <div class="vc-title">เทียบคำร้องเร่งด่วน 80 เรื่องเดียวกัน บนชุดทดสอบ 400 เรื่อง</div>
          </div>
          <div style="display:flex;gap:16px;font-size:20px;font-weight:700;line-height:1.62">
            <span style="color:var(--teal-dark)">■ จับได้ทัน (TP)</span>
            <span style="color:#c92a2a">■ พลาดหลุดคิว (FN)</span>
          </div>
        </div>

        <!-- แถว 1: ตอบ "ไม่เร่งด่วน" ทุกเรื่อง -->
        <div style="display:flex;align-items:center;gap:18px;background:#ffffff;border:2px solid #f87171;border-radius:14px;padding:12px 20px">
          <div style="width:316px;flex:none">
            <div style="font-size:20px;font-weight:700;color:#991b1b;line-height:1.62">1 · ตอบ "ไม่เร่งด่วน" ทุกเรื่อง</div>
            <div style="font-size:20px;color:var(--muted);line-height:1.62">ได้ 80% ทั้งที่ไม่ช่วยงานเลย</div>
          </div>
          <div style="flex:1;height:56px;border-radius:10px;overflow:hidden;display:flex;border:2px solid #991b1b">
            <div style="width:100%;background:linear-gradient(90deg,#dc2626,#b91c1c);display:flex;align-items:center;justify-content:center;color:#fde68a;font-size:21px;font-weight:700;line-height:1.62">
              จับได้ 0 · พลาดครบทั้ง 80 / 80 เรื่อง!
            </div>
          </div>
          <div style="width:276px;flex:none;font-family:var(--mono);font-size:21px;font-weight:700;text-align:right;line-height:1.62">
            <span style="color:var(--navy)">acc 0.800</span> · <span style="color:#c92a2a">rec 0.000</span>
          </div>
        </div>

        <!-- แถว 2: รุ่น Week 02 -->
        <div style="display:flex;align-items:center;gap:18px;background:#ffffff;border:2px solid #9cb4d6;border-radius:14px;padding:12px 20px">
          <div style="width:316px;flex:none">
            <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">2 · รุ่น Week 02 (ยังไม่ scale)</div>
            <div style="font-size:20px;color:#9a3412;line-height:1.62">มีคำเตือน ConvergenceWarning</div>
          </div>
          <div style="flex:1;height:56px;border-radius:10px;overflow:hidden;display:flex;border:2px solid var(--navy)">
            <div style="width:63.75%;background:#12305e;display:flex;align-items:center;justify-content:center;color:#ffffff;font-family:var(--mono);font-size:22px;font-weight:700;line-height:1.62">
              จับได้ 51
            </div>
            <div style="width:36.25%;background:#dc2626;display:flex;align-items:center;justify-content:center;color:#fde68a;font-family:var(--mono);font-size:22px;font-weight:700;line-height:1.62">
              พลาด 29
            </div>
          </div>
          <div style="width:276px;flex:none;font-family:var(--mono);font-size:21px;font-weight:700;text-align:right;line-height:1.62">
            <span style="color:var(--navy)">acc 0.880</span> · <span style="color:#d97706">rec 0.637</span>
          </div>
        </div>

        <!-- แถว 3: รุ่น Scaling (LAB 1-2) -->
        <div style="display:flex;align-items:center;gap:18px;background:#ffffff;border:2px solid var(--teal);border-radius:14px;padding:12px 20px">
          <div style="width:316px;flex:none">
            <div style="font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">3 · รุ่น Scaling (LAB 1–2)</div>
            <div style="font-size:20px;color:#15803d;line-height:1.62">ลู่เข้าปกติ ไร้คำเตือน ✓</div>
          </div>
          <div style="flex:1;height:56px;border-radius:10px;overflow:hidden;display:flex;border:2px solid var(--teal-dark)">
            <div style="width:62.5%;background:#0f8f8c;display:flex;align-items:center;justify-content:center;color:#ffffff;font-family:var(--mono);font-size:22px;font-weight:700;line-height:1.62">
              จับได้ 50
            </div>
            <div style="width:37.5%;background:#dc2626;display:flex;align-items:center;justify-content:center;color:#fde68a;font-family:var(--mono);font-size:22px;font-weight:700;line-height:1.62">
              พลาด 30
            </div>
          </div>
          <div style="width:276px;flex:none;font-family:var(--mono);font-size:21px;font-weight:700;text-align:right;line-height:1.62">
            <span style="color:var(--teal-dark)">acc 0.877</span> · <span style="color:#d97706">rec 0.625</span>
          </div>
        </div>
      </div>

      <div class="vis-card vc-navy" style="left:28px;top:484px;width:674px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-file-result" style="width:52px;height:58px;flex:none"></div>
        <div class="vc-body">
          <code>recall = TP / (TP + FN)</code> วัดว่าจับคำร้องเร่งด่วนจริงได้กี่ส่วน<br>
          จึงต้องรายงาน <code>recall</code> คู่กับ <code>accuracy</code> เสมอ
        </div>
      </div>
      {guess_box_html(
          'ทำไมค่า <code>accuracy = 0.800</code> ของโมเดลที่ตอบ "ไม่เร่งด่วน" ทุกเรื่อง<br>จึงไม่สามารถบอกได้ว่าโมเดลใช้งานได้จริง?',
          left=718, top=484, width=708, height=114, anchor="i-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ml, "accuracy หลอกกับ recall", "ตอนที่ 5 · เทียบรุ่น Week 02 กับการตอบศูนย์ทุกเรื่อง (ชุดทดสอบ 400 เรื่อง)",
        "ตอบ \"ไม่เร่งด่วน\" ทุกเรื่องได้ <code>accuracy = 0.800</code> แต่ <code>recall = 0.000</code> — พลาดคำร้องด่วนครบทั้ง 80 เรื่อง",
        st56,
        "รุ่น Week 02 (<code>0.880 / 0.637</code>) พลาด 29/80 ส่วนรุ่น scaling (<code>0.877 / 0.625</code>) แก้คำเตือนแล้วแต่ยังพลาด 30/80 — เราต้องเพิ่ม recall อย่างถูกวิธี",
        has_ai=True,
        export_name="w03-I-01.png",
        scene_group="I",
    ))

    # ------------------------------------------------------------------ 57. Scene I Frame 3 (Data Leakage)
    st57 = f"""
    <div class="scene-stage" data-scene="I" data-step="leakage">
      <div class="zone-wash wash-red" style="left:16px;top:16px;width:1424px;height:448px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="158" y1="168" x2="220" y2="168" stroke="#d97706" stroke-width="5"/>
        <polygon points="230,168 216,160 216,176" fill="#d97706"/>
        <line x1="484" y1="168" x2="546" y2="168" stroke="#c92a2a" stroke-width="5"/>
        <polygon points="556,168 542,160 542,176" fill="#c92a2a"/>
        <path d="M 754,156 C 804,136 820,118 854,114" fill="none" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="864,112 850,106 852,122" fill="#0f8f8c"/>
        <path d="M 754,196 C 804,228 820,270 854,280" fill="none" stroke="#c92a2a" stroke-width="4.5"/>
        <polygon points="864,282 852,272 849,288" fill="#c92a2a"/>
        <path d="M 1110,188 L 1110,218" fill="none" stroke="#c92a2a" stroke-width="4" stroke-dasharray="5 4"/>
      </svg>

      <div class="sp sp-envelope sp-abs" data-anchor="i-env" style="left:36px;top:114px;width:116px;height:102px"></div>
      <div style="position:absolute;left:44px;top:224px;z-index:8;background:#fff4e5;border:2px solid #e87f1c;color:#9a3412;font-size:20px;font-weight:700;padding:1px 14px;border-radius:8px;line-height:1.62">ซอง A</div>

      <div class="sp sp-copy-cards sp-abs" data-anchor="i-mid-action" style="left:272px;top:76px;width:166px;height:158px"></div>
      <div style="position:absolute;left:226px;top:244px;width:260px;z-index:8;text-align:center;background:#112035;color:#fde68a;border:2px solid #e87f1c;border-radius:10px;padding:3px 10px;font-family:var(--mono);font-size:20px;font-weight:700;line-height:1.62">
        pd.concat (×4) ก่อน!
      </div>
      <div style="position:absolute;left:226px;top:300px;width:260px;z-index:8;text-align:center;font-size:20px;font-weight:700;color:#9a3412;line-height:1.62">
        ซอง A เพิ่มเป็น 4 ใบ
      </div>

      <div class="sp sp-scissors-split sp-abs" data-anchor="i-scissors" style="left:564px;top:84px;width:184px;height:166px"></div>
      <div style="position:absolute;left:530px;top:256px;width:254px;z-index:8;text-align:center;background:#112035;color:#fca5a5;border:2px solid #c92a2a;border-radius:10px;padding:4px 10px;font-family:var(--mono);font-size:20px;font-weight:700;line-height:1.62">
        train_test_split
      </div>

      <div class="leak-bin bin-train" data-anchor="i-bin-train" style="left:868px;top:36px;width:546px;height:146px;flex-direction:row;justify-content:space-between;padding:12px 20px">
        <div>
          <div class="lb-hd">Train 75%</div>
          <div style="font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">โมเดลเห็นซอง A ซ้ำ 3 ใบ</div>
        </div>
        <div class="env-row">
          <span class="env-tag">A</span><span class="env-tag">A</span><span class="env-tag">A</span>
        </div>
      </div>

      <div class="leak-bin bin-test" data-anchor="i-bin-test" style="left:868px;top:218px;width:546px;height:146px;flex-direction:row;justify-content:space-between;padding:12px 20px">
        <div>
          <div class="lb-hd">Test 25% · ซอง A หลุดเข้าข้อสอบ!</div>
          <div style="font-size:20px;font-weight:700;color:#991b1b;line-height:1.62">ชุดทดสอบบวมจาก 500 → 846 แถว</div>
        </div>
        <div class="env-row">
          <span class="env-tag is-leak">A ซ้ำ!</span>
        </div>
      </div>

      <div style="position:absolute;left:36px;top:384px;width:1378px;height:66px;z-index:9;background:#102342;border:2.5px solid #f87171;border-radius:12px;padding:0 22px;display:flex;align-items:center;justify-content:space-between;color:#ffffff">
        <div style="display:flex;align-items:center;gap:14px">
          <div style="width:46px;height:46px;border-radius:50%;background:#fbfaf6;display:flex;align-items:center;justify-content:center;flex:none"><div class="sp sp-bell-alert" style="width:36px;height:36px"></div></div>
          <span style="font-family:var(--mono);font-size:22px;font-weight:700;color:#fde68a">accuracy 0.937 · recall 0.991</span>
          <span style="font-family:var(--mono);font-size:20px;color:#cbd5e1;line-height:1.62">(Test 846 แถว · ฐาน 0.882 / 0.627)</span>
        </div>
        <span style="font-size:20px;font-weight:700;color:#fca5a5;line-height:1.62">คำร้องซ้ำข้ามชุด จึงยังสรุปไม่ได้ว่าโมเดลดีขึ้น</span>
      </div>

      <div class="vis-card vc-amber" style="left:16px;top:484px;width:626px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-magnifier-review" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          ชี้จุดผิดที่ <code>pd.concat</code> ก่อน <code>train_test_split</code><br>
          (บรรทัด 11–12) แล้วขอให้วัดใหม่บนชุด 25% เดิม
        </div>
      </div>
      {guess_box_html(
          'ถ้า Git รวมโค้ดนี้ได้โดยไม่เกิด conflict<br>ใครควรตรวจว่าคำร้องเดียวกันหลุดไปอยู่ทั้งสองชุด?',
          left=658, top=484, width=782, height=114, anchor="i-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ml, "รอยรั่ว Data Leakage", "ตอนที่ 5 · ตามซองคำร้อง A เมื่อคัดลอกก่อนแบ่งชุด",
        "<code>pd.concat</code> ก่อน <code>train_test_split</code> ทำซอง A หลุดเข้าทั้ง Train และ Test — ได้ <code>0.937 / 0.991</code> ที่ใช้ตัดสินไม่ได้",
        st57,
        "ชุดทดสอบบวมจาก 500 เป็น 846 แถวและมีคำร้องซ้ำข้ามชุด จึงยังสรุปไม่ได้ว่าโมเดลดีขึ้น — ต้องตรวจจับใน Pull Request",
        has_ai=True,
        scene_group="I-flow",
    ))

    # ------------------------------------------------------------------ 58. Scene I Frame 4 [EXPORT: w03-I-02.png]
    st58 = f"""
    <div class="scene-stage" data-scene="I" data-step="balanced-fix">
      <div class="zone-wash wash-green" style="left:16px;top:16px;width:1424px;height:448px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="158" y1="168" x2="546" y2="168" stroke="#15803d" stroke-width="5"/>
        <polygon points="556,168 542,160 542,176" fill="#15803d"/>
        <path d="M 754,156 C 804,136 820,118 854,114" fill="none" stroke="#0f8f8c" stroke-width="4.5"/>
        <polygon points="864,112 850,106 852,122" fill="#0f8f8c"/>
        <path d="M 754,196 C 804,228 820,270 854,280" fill="none" stroke="#15803d" stroke-width="4.5"/>
        <polygon points="864,282 852,272 849,288" fill="#15803d"/>
      </svg>

      <div class="sp sp-envelope sp-abs" data-anchor="i-env" style="left:36px;top:114px;width:116px;height:102px"></div>
      <div style="position:absolute;left:44px;top:224px;z-index:8;background:#e7f8ed;border:2px solid #15803d;color:#14532d;font-size:20px;font-weight:700;padding:1px 14px;border-radius:8px;line-height:1.62">ซอง A (1 ใบ)</div>

      <div style="position:absolute;left:214px;top:102px;width:296px;z-index:8;text-align:center;background:#ffffff;border:2.5px solid #15803d;border-radius:12px;padding:6px 12px;font-size:20px;font-weight:700;color:#14532d;line-height:1.62">
        ไม่คัดลอกแถวก่อนแบ่ง!<br><span style="color:#991b1b;text-decoration:line-through;font-family:var(--mono)">pd.concat(...)</span>
      </div>
      <div style="position:absolute;left:214px;top:206px;width:296px;z-index:8;text-align:center;background:#fff4e5;border:1.5px solid #e87f1c;border-radius:10px;padding:4px 10px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.62">
        เทียบรอบรั่วเดิม: 0.991 (Test 846)
      </div>

      <div class="sp sp-scissors-split sp-abs" data-anchor="i-scissors" style="left:564px;top:84px;width:184px;height:166px"></div>
      <div style="position:absolute;left:530px;top:256px;width:254px;z-index:8;text-align:center;background:#112035;color:#86efac;border:2px solid #15803d;border-radius:10px;padding:3px 10px;font-family:var(--mono);font-size:20px;font-weight:700;line-height:1.62">
        แบ่งข้อมูลดิบ 25% ก่อน
      </div>

      <div class="leak-bin bin-train" data-anchor="i-bin-train" style="left:868px;top:36px;width:546px;height:146px;flex-direction:row;justify-content:space-between;padding:12px 20px">
        <div>
          <div class="lb-hd">Train 75% (1,500 แถว)</div>
          <div style="font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">ถ่วงน้ำหนัก <code>class_weight="balanced"</code></div>
        </div>
        <div class="env-row">
          <span class="env-tag is-ok">A</span>
        </div>
      </div>

      <div class="leak-bin bin-clean" data-anchor="i-bin-test" style="left:868px;top:218px;width:546px;height:146px;flex-direction:row;justify-content:space-between;padding:12px 20px">
        <div>
          <div class="lb-hd">Test 25% คงที่ 500 แถว ✓</div>
          <div style="font-size:20px;font-weight:700;color:#14532d;line-height:1.62">ไม่มีซองซ้ำจาก Train · วัดเปรียบเทียบได้จริง</div>
        </div>
        <div class="sp sp-shield-check" style="width:62px;height:62px;flex:none"></div>
      </div>

      <div style="position:absolute;left:36px;top:384px;width:1378px;height:66px;z-index:9;background:#14532d;border:2.5px solid #4ade80;border-radius:12px;padding:0 22px;display:flex;align-items:center;justify-content:space-between;color:#ffffff">
        <span style="font-family:var(--mono);font-size:22px;font-weight:700;color:#bbf7d0">accuracy 0.854 · recall 0.843</span>
        <span style="font-size:20px;font-weight:700;color:#ffffff;line-height:1.62">บน Test 500 แถวเดิม: พลาดลดจาก 38 → 16 เรื่อง · แจ้งเตือนเกิน 21 → 57 เรื่อง</span>
      </div>

      <div class="vis-card vc-teal" style="left:16px;top:484px;width:626px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 16px">
        <div class="sp sp-shield-check" style="width:54px;height:54px;flex:none"></div>
        <div class="vc-body">
          <code>LogisticRegression(class_weight="balanced")</code><br>
          เพิ่มน้ำหนักคลาสเร่งด่วนเฉพาะตอนฝึก ไม่แตะชุดทดสอบเลย
        </div>
      </div>
      {guess_box_html(
          'เมื่อเลิกคัดลอกแถวและแบ่งข้อมูลดิบ 2,000 แถวที่ 25%<br>ชุดทดสอบจะมีกี่แถว?',
          left=658, top=484, width=782, height=114, anchor="i-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ml, "แบ่งก่อนแล้วถ่วงน้ำหนัก", "ตอนที่ 5 · ทางแก้ที่ถูกต้อง: แบ่งข้อมูลดิบก่อน + class_weight=\"balanced\"",
        "แบ่งข้อมูลดิบ 25% ก่อนเสมอ แล้วถ่วงน้ำหนักคลาสเฉพาะตอนฝึก → ได้ <code>0.854 / 0.843</code> ที่วัดเทียบฐานเดิมได้จริง",
        st58,
        "ชุดทดสอบคงเดิม 500 แถว (คำร้องด่วน 102 เรื่อง) พลาดลดจาก 38 เหลือ 16 เรื่อง แลกแจ้งเตือนเกินเพิ่มจาก 21 เป็น 57 เรื่อง",
        has_ai=True,
        export_name="w03-I-02.png",
        scene_group="I-flow",
    ))

    # ------------------------------------------------------------------ 59. Scene I Frame 5 (Visual PR gate: Git passes -> Reviewer catches leakage)
    st59 = f"""
    <div class="scene-stage" data-scene="I" data-step="git-vs-human">
      <div class="zone-wash wash-navy" style="left:16px;top:16px;width:1424px;height:448px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="654" y1="238" x2="736" y2="238" stroke="#0f8f8c" stroke-width="6"/>
        <polygon points="750,238 732,226 732,250" fill="#0f8f8c"/>
      </svg>

      <!-- ด่าน 1: สิ่งที่ Git / GitHub ตรวจให้ -->
      <div class="vis-card vc-teal" style="left:32px;top:36px;width:620px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-shield-check" style="width:66px;height:66px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:var(--teal-dark)">ด่านที่ 1 · Git และ GitHub ช่วยได้</div>
            <div class="vc-body" style="color:var(--muted)">ตรวจโครงสร้างไฟล์ ประวัติ และเปิด diff ให้ดู</div>
          </div>
        </div>
        <div class="vc-body" style="display:flex;flex-direction:column;gap:8px">
          <div>✓ แยกการทดลองบน <code>branch</code> ไม่กระทบ <code>main</code></div>
          <div>✓ เก็บชื่อ <code>Author</code> และประวัติย้อนกลับได้ทุกจุด</div>
          <div>✓ หยุดแจ้ง <code>conflict</code> เมื่อแก้บรรทัดเดียวกัน <b>ต่างค่า</b></div>
          <div>✓ เปิดหน้า <code>Files changed</code> ให้ทีมอ่านโค้ดก่อนรวม</div>
        </div>
        <div style="background:#e3f5f4;border:1.5px solid var(--teal);border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.62">
          หมายเหตุ: <code>pd.concat</code> ไม่ชนกับใคร Git จึงแจ้ง Able to merge!
        </div>
      </div>

      <!-- ด่าน 2: ผู้ตรวจ ML ชี้จุดรั่ว -->
      <div class="vis-card vc-amber" style="left:754px;top:36px;width:670px;height:404px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-magnifier-review" style="width:66px;height:66px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:#9a3412">ด่านที่ 2 · ผู้ตรวจ ML ต้องตัดสินเองใน PR</div>
            <div class="vc-body" style="color:var(--muted)">จับความผิดพลาดทางสถิติและธุรกิจที่ Git มองไม่เห็น</div>
          </div>
        </div>
        <div style="font-family:var(--mono);font-size:20px;background:#112035;color:#fca5a5;border-radius:10px;padding:8px 12px;line-height:1.62;letter-spacing:-0.03em">
          + df = pd.concat([df, urgent_rows, ...]) # รั่ว!
        </div>
        <div class="vc-body" style="display:flex;flex-direction:column;gap:6px">
          <div>! ตรวจ <b>data leakage</b> และฐานชุดทดสอบเดียวกัน</div>
          <div>! เลือกตัววัดให้ตรงโจทย์ (<code>recall</code> คู่ <code>accuracy</code>)</div>
          <div>! ประเมิน <b>trade-off</b> ว่าทีมรับคิวแจ้งเตือนเพิ่มไหวไหม</div>
        </div>
      </div>

      <div class="vis-card vc-navy" style="left:32px;top:484px;width:672px;height:114px;display:flex;align-items:center;gap:14px;padding:10px 18px">
        <div class="sp sp-person-mentor" style="width:58px;height:58px;flex:none"></div>
        <div class="vc-body">
          <b>สรุปหลัก MLOps:</b> Git สร้างเวทีให้ตรวจง่าย (PR + diff)<br>
          แต่ <b>ความถูกต้องทาง ML</b> ต้องอาศัยคนอ่านโค้ดและตัวเลขจริง
        </div>
      </div>
      {guess_box_html(
          'ในขั้นตอน Pull Request คำสั่งใดของ Git ที่ช่วยตรวจจับ<br>data leakage ให้เราอัตโนมัติ (มีหรือไม่มี)?',
          left=720, top=484, width=704, height=114, anchor="i-guess"
      )}
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_ml, "Git ช่วย vs คนตรวจ", "ตอนที่ 5 · แยกขอบเขตระหว่าง Git กับผู้ตรวจงาน ML",
        "Git จัดการประวัติและเปิดเวทีตรวจใน PR ให้ได้ แต่การจับ data leakage และชั่ง trade-off เป็นหน้าที่ของผู้ตรวจ ML",
        st59,
        "จบภาคทฤษฎีครบทั้ง 5 ตอนแล้ว — หน้าถัดไปเตรียมเปิดสองหน้าต่างคู่กันเพื่อลงมือทำ LAB 1, LAB 2 และ LAB 3",
        has_ai=True,
        scene_group="I",
    ))

    # ------------------------------------------------------------------ 60. Two Windows Setup
    # PowerShell + JupyterLab positioned ABOVE ONE shared local folder; GitHub separated on the right as Remote!
    st60 = f"""
    <div class="scene-stage" data-scene="prep-two-windows">
      <div class="zone-wash wash-teal" style="left:16px;top:16px;width:944px;height:574px;border:2px solid #99d6d2"></div>
      <div class="zone-wash wash-purple" style="left:1022px;top:16px;width:418px;height:574px;border:2px dashed #b79de8"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <!-- PowerShell และ JupyterLab ชี้ลงหาโฟลเดอร์เดียวกัน -->
        <line x1="256" y1="342" x2="256" y2="414" stroke="#0f8f8c" stroke-width="5"/>
        <polygon points="256,426 248,412 264,412" fill="#0f8f8c"/>
        <line x1="716" y1="342" x2="716" y2="414" stroke="#e87f1c" stroke-width="5"/>
        <polygon points="716,426 708,412 724,412" fill="#e87f1c"/>
        <!-- ลูกศรเชื่อมเครื่อง <-> GitHub Remote (push / pull) -->
        <line x1="964" y1="286" x2="1014" y2="286" stroke="#6d4bb3" stroke-width="5"/>
        <polygon points="1024,286 1010,278 1010,294" fill="#6d4bb3"/>
        <line x1="1018" y1="322" x2="968" y2="322" stroke="#0f8f8c" stroke-width="5"/>
        <polygon points="958,322 972,314 972,330" fill="#0f8f8c"/>
      </svg>

      <!-- ป้ายโซนเครื่องของเรา -->
      <div style="position:absolute;left:36px;top:24px;z-index:8;font-size:20px;font-weight:700;color:var(--teal-dark);line-height:1.62">
        บนเครื่องฝึก (Container <code>devtools</code> · ใช้ 2 หน้าต่างคู่กัน)
      </div>

      <!-- หน้าต่าง 1: PowerShell (SSH) -->
      <div class="vis-card vc-dark" style="left:36px;top:64px;width:440px;height:276px;display:flex;flex-direction:column;justify-content:space-between;padding:14px 20px;border-color:#5eead4">
        <div style="display:flex;align-items:center;gap:12px">
          <div style="width:52px;height:52px;border-radius:12px;background:#fbfaf6;display:flex;align-items:center;justify-content:center;flex:none"><div class="sp sp-laptop" style="width:40px;height:40px"></div></div>
          <div>
            <div class="vc-title" style="color:#5eead4">1 · PowerShell (SSH)</div>
            <div class="vc-body">พิมพ์คำสั่งทั้งหมดในบทนี้</div>
          </div>
        </div>
        <div style="font-family:var(--mono);font-size:20px;background:#0a1628;border:1.5px solid #2b446b;border-radius:10px;padding:6px 12px;color:#f1f5f9;line-height:1.62">
          ssh root@localhost -p 2222
        </div>
        <div style="background:rgba(251,191,36,0.16);border:1.5px solid #fbbf24;border-radius:9px;padding:4px 12px;font-size:20px;font-weight:700;color:#fde68a;line-height:1.62">
          รหัสผ่าน SSH (เมื่อถาม): <code style="background:rgba(0,0,0,0.35);color:#ffffff">passwd</code>
        </div>
        <div class="vc-body"><code>git ...</code> · <code>python train.py</code> · <code>cat</code></div>
      </div>

      <!-- หน้าต่าง 2: JupyterLab Editor -->
      <div class="vis-card vc-amber" style="left:496px;top:64px;width:444px;height:276px;display:flex;flex-direction:column;justify-content:space-between;padding:16px 20px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-file-py" style="width:54px;height:54px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:#9a3412">2 · ตัวแก้ไฟล์ JupyterLab</div>
            <div class="vc-body"><code>localhost:8885/lab</code></div>
          </div>
        </div>
        <div class="vc-body">
          แก้ <code>train.py</code> และ <code>README.md</code> · กด <code>Ctrl+S</code> รอ <b>Saving completed</b>
        </div>
        <div style="background:#fdecec;border:2px solid #c92a2a;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#991b1b;line-height:1.65">
          กฎเหล็ก: ปิดแท็บก่อน switch / merge / pull
        </div>
      </div>

      <!-- โฟลเดอร์ร่วมด้านล่าง (PowerShell + JupyterLab ชี้ลงมาที่เดียวกัน!) -->
      <div class="vis-card vc-navy" style="left:36px;top:428px;width:904px;height:142px;display:flex;align-items:center;gap:18px;padding:12px 22px;border-width:3px">
        <div class="sp sp-shield-check" style="width:72px;height:72px;flex:none"></div>
        <div>
          <div class="vc-title">โฟลเดอร์งานเดียวกัน: <code>/workspace/complaint-urgency</code></div>
          <div class="vc-body">ถ้ายังไม่มีโฟลเดอร์ ให้ <code>git clone</code> ตาม Week 02 แล้ว <code>cd /workspace/complaint-urgency</code> · ขาด CSV ให้รัน <code>python make_data.py</code></div>
        </div>
      </div>

      <!-- โซนขวา: GitHub Remote (แยกชัดเจนบนเว็บ!) -->
      <div style="position:absolute;left:1042px;top:24px;z-index:8;font-size:20px;font-weight:700;color:var(--purple);line-height:1.62">
        Remote บนเว็บ (<code>origin</code>)
      </div>
      <div class="vis-card vc-purple" style="left:1042px;top:64px;width:378px;height:506px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 20px;border-width:3px">
        <div style="display:flex;align-items:center;gap:12px">
          <div class="sp sp-vault" style="width:58px;height:58px;flex:none"></div>
          <div>
            <div class="vc-title" style="color:var(--purple)">GitHub (เบราว์เซอร์)</div>
            <div class="vc-body">สื่อสารผ่าน <code>push / pull</code></div>
          </div>
        </div>
        <div class="vc-body" style="display:flex;flex-direction:column;gap:10px">
          <div>• เปิด PR ใน <b>LAB 3</b></div>
          <div>• ตรวจ <b>Files changed</b> + เขียน <b>Comment</b></div>
          <div>• กด <b>Create a merge commit</b> + <b>Delete branch</b></div>
        </div>
        <div style="background:#ffffff;border:2px solid var(--purple);border-radius:12px;padding:10px 14px;font-size:20px;font-weight:700;color:#53388d;line-height:1.65">
          PAT ใช้เฉพาะตอน GitHub ถามสิทธิ์ HTTPS (คนละชุดกับ <code>passwd</code>)
        </div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_prep, "สองหน้าต่างคู่กัน", "เตรียมเครื่องก่อนเริ่ม LAB 1–3",
        "เปิด PowerShell (SSH) คู่กับ JupyterLab เหนือโฟลเดอร์งานเดียวกัน และแยก GitHub เป็น remote",
        st60,
        "ตั้งแต่หน้าถัดไปเป็นขั้นตอน LAB จริงทั้งหมด ใช้ภาพหน้าจอจริงจาก PowerShell, JupyterLab และ GitHub พร้อมป้ายระบุหน้าต่างและ branch",
        cmd="ssh root@localhost -p 2222",
        cmd_tone="navy",
        has_ai=True,
    ))

    return slides


def build_closing_slides(reg):
    """สไลด์หน้า 97–100: กลับหาพี่เลี้ยง (Trade-off) · สรุปคำสั่ง · สิ่งที่ต้องส่ง · ปิดบท."""
    slides = []
    g_end = "15 · กลับหาพี่เลี้ยงและสรุปบท"

    # ------------------------------------------------------------------ 97. Trade-off Answer Mentor [EXPORT: w03-I-03.png]
    st97 = f"""
    <div class="scene-stage" data-scene="closing-tradeoff">
      <div class="zone-wash wash-amber" style="left:16px;top:16px;width:1424px;height:574px"></div>
      <svg class="stage-svg" viewBox="0 0 1456 648" width="1456" height="648" aria-hidden="true">
        <line x1="658" y1="224" x2="770" y2="224" stroke="#e87f1c" stroke-width="6"/>
        <polygon points="782,224 766,214 766,234" fill="#e87f1c"/>
      </svg>

      <div class="vis-card vc-navy" style="left:36px;top:34px;width:620px;height:386px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;justify-content:space-between">
          <div class="vc-title">ฐาน 25% เดิม (<code>0.882 / 0.627</code>)</div>
          <span class="leak-step-tag lst-navy" style="position:static">คิวแจ้งด่วน 85 เรื่อง</span>
        </div>
        <div style="display:flex;align-items:center;justify-content:space-around;gap:14px">
          <div class="sp sp-tray" style="width:148px;height:132px;flex:none"></div>
          <div style="display:flex;flex-direction:column;gap:8px;font-size:20px;font-weight:700;line-height:1.62">
            <div style="color:#15803d">✓ ด่วนจริงที่จับได้ (TP): <b>64 เรื่อง</b></div>
            <div style="color:#9a3412">! แจ้งเตือนเกิน (FP): <b>21 เรื่อง</b></div>
            <div style="color:#c92a2a">✗ ด่วนจริงที่พลาด (FN): <b>38 เรื่อง</b></div>
          </div>
        </div>
        <div style="background:#fdecec;border:2px solid #f87171;border-radius:10px;padding:6px 14px;font-size:20px;font-weight:700;color:#991b1b;line-height:1.62">
          ชุดทดสอบ 500 เรื่อง (ด่วนจริง 102) — พลาดถึง 38 เรื่อง
        </div>
      </div>

      <div style="position:absolute;left:664px;top:156px;z-index:10;background:#e87f1c;color:#ffffff;font-family:var(--mono);font-size:22px;font-weight:700;padding:4px 14px;border-radius:10px;box-shadow:0 6px 14px rgba(217,119,6,0.28);line-height:1.62">
        +58 เรื่อง
      </div>

      <div class="vis-card vc-teal" style="left:786px;top:34px;width:634px;height:386px;display:flex;flex-direction:column;justify-content:space-between;padding:18px 22px;border-width:3px">
        <div style="display:flex;align-items:center;justify-content:space-between">
          <div class="vc-title" style="color:var(--teal-dark)">รุ่น <code>balanced</code> (<code>0.854 / 0.843</code>)</div>
          <span class="leak-step-tag lst-amber" style="position:static">คิวแจ้งด่วน 143 เรื่อง</span>
        </div>
        <div style="display:flex;align-items:center;justify-content:space-around;gap:14px">
          <div class="sp sp-tray" style="width:148px;height:132px;flex:none"></div>
          <div style="display:flex;flex-direction:column;gap:8px;font-size:20px;font-weight:700;line-height:1.62">
            <div style="color:#15803d">✓ ด่วนจริงที่จับได้ (TP): <b>86 เรื่อง (+22)</b></div>
            <div style="color:#9a3412">! แจ้งเตือนเกิน (FP): <b>57 เรื่อง (+36)</b></div>
            <div style="color:var(--teal-dark)">✓ ด่วนจริงที่พลาด (FN): <b>16 เรื่อง (−22)</b></div>
          </div>
        </div>
        <div style="background:#e7f8ed;border:2px solid #15803d;border-radius:10px;padding:6px 14px;font-size:20px;font-weight:700;color:#14532d;line-height:1.62">
          พลาดลดจาก <b>38 → 16</b> · แลกแจ้งเตือนเกินเพิ่ม <b>21 → 57</b>
        </div>
      </div>

      <div class="vis-card vc-dark" style="left:36px;top:444px;width:1384px;height:134px;display:flex;align-items:center;gap:20px;padding:12px 24px;border-color:#fbbf24">
        <div style="width:82px;height:82px;border-radius:50%;background:#fbfaf6;display:flex;align-items:center;justify-content:center;flex:none">
          <div class="sp sp-person-mentor" style="width:68px;height:68px"></div>
        </div>
        <div style="font-size:21px;font-weight:600;color:#f1f5f9;line-height:1.62">
          <b style="color:#fde68a">คำตอบถึงพี่เลี้ยง:</b> รุ่น Week 02 พลาด 29/80 เรื่องด่วน · บนชุด 25% เดียวกัน รุ่น <code>balanced</code> ลดเรื่องด่วนที่พลาดจาก <b>38 เหลือ 16</b> (จับเพิ่ม 22) แต่แจ้งเตือนเกินเพิ่มจาก <b>21 เป็น 57</b> (+36) รวมคิวตรวจเพิ่ม <b>58 เรื่อง</b> ต่อ 500 คำร้อง ควรประเมินกำลังคนก่อนใช้จริง
        </div>
      </div>
      {render_stage_badges(has_ai=True)}
    </div>
    """
    slides.append(content_slide(
        g_end, "คำตอบถึงพี่เลี้ยง", "สรุปผล ML · เปรียบเทียบ trade-off บนชุดทดสอบ 25% เดียวกัน (500 เรื่อง)",
        "ลดคำร้องด่วนที่พลาดจาก 38 เหลือ 16 เรื่อง แลกกับแจ้งเตือนเกินเพิ่มจาก 21 เป็น 57 เรื่อง (คิวเพิ่ม 58 เรื่อง)",
        st97,
        "ลองสรุปเป็นคำแนะนำสั้น 1 ประโยคส่งพี่เลี้ยงโดยใช้ตัวเลขทั้งสองฝั่ง (จับเพิ่ม 22 เรื่อง vs ตรวจเกินเพิ่ม 36 เรื่อง)",
        has_ai=True,
        export_name="w03-I-03.png",
    ))

    # ------------------------------------------------------------------ 98. Command Summary Table
    st98 = """
    <div class="scene-stage" data-scene="closing-commands" style="background:var(--paper)">
      <div class="cmd-tbl-wrap">
        <table class="cmd-tbl">
          <thead>
            <tr><th style="width:62%">คำสั่ง Git (ตั้งค่า &amp; กิ่ง)</th><th>หน้าที่ในบทนี้</th></tr>
          </thead>
          <tbody>
            <tr><td><code>git config --list</code></td><td>ดูค่าตั้งต้นที่มีผล</td></tr>
            <tr><td><code>git config --local user.name "..."</code></td><td>ตั้งชื่อเฉพาะ repo นี้</td></tr>
            <tr><td><code>git config --global init.defaultBranch main</code></td><td>ตั้งกิ่งเริ่มต้นเป็น <code>main</code></td></tr>
            <tr><td><code>git config --global pull.rebase false</code></td><td>ให้ <code>pull</code> รวมแบบ merge</td></tr>
            <tr><td><code>git branch</code></td><td>ดูรายชื่อกิ่งและดาว <code>*</code></td></tr>
            <tr><td><code>git branch &lt;ชื่อ&gt;</code></td><td>สร้างป้ายกิ่ง (ยังไม่สลับ)</td></tr>
            <tr><td><code>git switch &lt;ชื่อ&gt;</code></td><td>สลับ <code>HEAD</code> ไปกิ่งที่เลือก</td></tr>
            <tr><td><code>git switch -c &lt;ชื่อ&gt;</code></td><td>สร้างและสลับกิ่งทันที</td></tr>
            <tr><td><code>git branch -m &lt;ชื่อใหม่&gt;</code></td><td>เปลี่ยนชื่อกิ่งปัจจุบัน (<code>*</code>)</td></tr>
          </tbody>
        </table>

        <table class="cmd-tbl">
          <thead>
            <tr><th style="width:52%">คำสั่ง Git (รวมงาน &amp; PR)</th><th>หน้าที่ในบทนี้</th></tr>
          </thead>
          <tbody>
            <tr><td><code>git branch -d &lt;ชื่อ&gt;</code></td><td>ลบป้ายที่รวมแล้วอย่างปลอดภัย</td></tr>
            <tr><td><code>git merge &lt;กิ่ง&gt;</code></td><td>รวมงานเข้ากิ่งปัจจุบัน</td></tr>
            <tr><td><code>git merge &lt;กิ่ง&gt; -m "..."</code></td><td>รวม 3-way พร้อมข้อความ</td></tr>
            <tr><td><code>git merge --abort</code></td><td>ถอยออกจาก conflict</td></tr>
            <tr><td><code>git add</code> + <code>git commit -m</code></td><td>ปิด merge หลังรันโค้ด</td></tr>
            <tr><td><code>git log -1</code></td><td>ตรวจ Author (และ <code>Merge:</code> เมื่อเป็นจุดรวม)</td></tr>
            <tr><td><code>git log --oneline --graph --all</code></td><td>ดูกราฟทุกกิ่งและจุดรวม</td></tr>
            <tr><td><code>git push -u origin &lt;กิ่ง&gt;</code></td><td>ส่งกิ่งใหม่ขึ้น GitHub</td></tr>
            <tr><td><code>git pull</code></td><td>ดึงผล merge PR ลงเครื่อง</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    """
    slides.append(content_slide(
        g_end, "ตารางสรุปคำสั่ง", "สรุปคำสั่ง Git ทั้งหมดใน Week 03 (ชุดที่ใช้งานจริง)",
        "คำสั่งหลักสำหรับตั้งค่า แยกกิ่ง รวมงาน แก้ conflict และทำงานร่วมกับ Pull Request",
        st98,
        "ในคู่มือรุ่นเก่าอาจเห็น <code>git checkout</code> ซึ่งสลับกิ่งได้คล้าย <code>git switch</code> · ไม่ใช้ <code>git branch -D</code> ในงาน LAB นี้",
        has_ai=False,
        asset_note="ตารางสรุปคำสั่ง (HTML)",
    ))

    # ------------------------------------------------------------------ 99. Deliverables (One piece of evidence at a time via frame switcher!)
    reg.mark_used("pr_09_strip")
    reg.mark_used("pr_09_full")
    reg.mark_used("l3_07_gif_graph")
    reg.mark_used("l3_07_gif_graph_full")
    reg.mark_used("l3_07_res_only")
    st99 = f"""
    <div class="scene-stage frame-stage" data-scene="closing-deliverables" style="padding-bottom:10px">
      <!-- แถบเตือนความเป็นส่วนตัวแสดงตลอดทุกแท็บ -->
      <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;background:#102342;border:2px solid #5eead4;border-radius:12px;padding:6px 18px;color:#ffffff;flex:none">
        <div style="font-size:20px;font-weight:700;color:#fde68a;line-height:1.62">
          ตรวจความเป็นส่วนตัวก่อนส่งทุกภาพ: <span style="font-weight:600;color:#e2e8f0">ปิดชื่อบัญชี อีเมล URL ส่วนตัว และห้ามมี PAT ติดในภาพ</span>
        </div>
        <span style="font-size:20px;font-weight:700;color:#5eead4;line-height:1.62;white-space:nowrap">สลับดูทีละชิ้น (1–4)</span>
      </div>

      <div class="frame-tabs" role="tablist">
        <button class="ftab tone-gh active" type="button" data-frame="0">1 · ลิงก์ PR ที่ Merged</button>
        <button class="ftab" type="button" data-frame="1">2 · ภาพกราฟสุดท้าย</button>
        <button class="ftab" type="button" data-frame="2">3 · ผล cat result.txt</button>
        <button class="ftab tone-jl" type="button" data-frame="3">4 · คำตอบสั้น 3 ข้อ</button>
      </div>

      <div class="frame-panels">
        <!-- ชิ้น 1: PR ที่ Merged -->
        <div class="fpanel fpanel-evidence active" data-frame="0">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex:none">
            <span class="pane-badge pb-gh">GitHub (เบราว์เซอร์) · ตัวอย่าง PR ที่ Merged (ปิดชื่อบัญชีแล้ว)</span>
            <span style="font-size:20px;font-weight:700;color:#53388d;line-height:1.62">เชิญผู้สอนดู repo Private หรือแนบภาพ Conversation + Files changed ก่อน/หลังแก้</span>
          </div>
          <div class="fpanel-ev-shot light-bg" data-full-asset="pr_09_full" title="คลิกเพื่อขยายภาพเต็ม">
            <img data-asset="pr_09_strip" alt="ตัวอย่างสถานะ Pull request successfully merged and closed บน GitHub ที่ปิดชื่อบัญชีแล้ว"/>
          </div>
        </div>

        <!-- ชิ้น 2: ภาพกราฟสุดท้าย -->
        <div class="fpanel fpanel-evidence" data-frame="1">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex:none">
            <span class="pane-badge pb-ssh">PowerShell (SSH) · ภาพกราฟบน main หลัง git pull</span>
            <span style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">รัน <code class="nowrap">git log --oneline --graph --all</code> ให้เห็นครบทั้ง 3 จุดรวม</span>
          </div>
          <div class="fpanel-ev-shot" data-full-asset="l3_07_gif_graph_full" title="คลิกเพื่อขยายภาพเต็ม">
            <img data-asset="l3_07_gif_graph" alt="ตัวอย่างกราฟ git log --oneline --graph --all ที่เห็นจุดรวมครบทั้ง 3 ช่วง"/>
          </div>
        </div>

        <!-- ชิ้น 3: ผล cat result.txt -->
        <div class="fpanel fpanel-evidence" data-frame="2">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex:none">
            <span class="pane-badge pb-ssh">PowerShell (SSH) · ภาพผลสุดท้ายบน main</span>
            <span style="font-size:20px;font-weight:700;color:#14532d;line-height:1.62">รัน <code class="nowrap">cat result.txt</code> บน <code>main</code> แสดง <code>accuracy = 0.854</code> และ <code>recall = 0.843</code></span>
          </div>
          <div class="fpanel-ev-shot" data-full-asset="l3_07_res_only" title="คลิกเพื่อขยายภาพเต็ม">
            <img data-asset="l3_07_res_only" alt="ตัวอย่างผล cat result.txt บน main แสดง accuracy 0.854 และ recall 0.843"/>
          </div>
        </div>

        <!-- ชิ้น 4: คำตอบสั้น 3 ข้อ -->
        <div class="fpanel fpanel-cards" data-frame="3" style="flex-direction:column;justify-content:center">
          <div style="background:#ffffff;border:2px solid var(--purple);border-left:8px solid var(--purple);border-radius:12px;padding:12px 20px;font-size:21px;line-height:1.62;color:var(--ink)">
            <b style="color:var(--purple)">(ก)</b> การตั้งค่าด้วย <code class="nowrap">git config --local</code> ต่างจาก <code class="nowrap">--global</code> อย่างไร ส่งผลต่อช่อง <code>Author</code> ของ commit อย่างไร และเปลี่ยนบัญชีหรือสิทธิ์บน GitHub หรือไม่
          </div>
          <div style="background:#ffffff;border:2px solid var(--teal);border-left:8px solid var(--teal);border-radius:12px;padding:12px 20px;font-size:21px;line-height:1.62;color:var(--ink)">
            <b style="color:var(--teal-dark)">(ข)</b> เหตุใดผล <code>recall = 0.991</code> จากรอบแรกจึงนำไปใช้ตัดสินใจเลือกโมเดลไม่ได้ และเมื่อเกิด conflict ในไฟล์ <code>result.txt</code> ควรแก้ด้วยวิธีใด
          </div>
          <div style="background:#ffffff;border:2px solid #e87f1c;border-left:8px solid #e87f1c;border-radius:12px;padding:12px 20px;font-size:21px;line-height:1.62;color:var(--ink)">
            <b style="color:#9a3412">(ค)</b> คำตอบถึงพี่เลี้ยง: บนชุดทดสอบ 25% เดียวกัน รุ่น <code>class_weight="balanced"</code> ลดเรื่องด่วนที่พลาดจากกี่เรื่องเหลือกี่เรื่อง แลกกับการแจ้งเตือนเกินที่เพิ่มจากกี่เรื่องเป็นกี่เรื่อง และทีมควรพิจารณาอะไรก่อนใช้งานจริง
          </div>
        </div>
      </div>
    </div>
    """
    slides.append(content_slide(
        g_end, "สิ่งที่ต้องส่ง", "รายการส่งงานท้ายสัปดาห์ที่ 3 (ดูตัวอย่างหลักฐานทีละชิ้น · กดเลข 1–4 หรือคลิกแท็บ)",
        "เตรียมหลักฐานครบ 4 ชิ้นพร้อมตรวจความเป็นส่วนตัว (ตรวจจากข้อความ commit และรูปกราฟเป็นหลัก)",
        st99,
        "รหัส commit ของแต่ละเครื่องต่างกันได้ — ยืนยันว่าภาพกราฟเห็นครบ 3 จุดรวม ผล <code>0.854 / 0.843</code> บน <code>main</code> และปิดข้อมูลส่วนตัวครบ",
        has_ai=False,
        asset_note="lab2-pr-09-merged.png + lab3-07-pull-graph-ssh.gif",
    ))

    # ------------------------------------------------------------------ 100. Closing Dark Slide
    slides.append(dark_slide(
        reg, g_end, "ปิดบท · เชื่อม Week 04", "w03_closing",
        "จบสัปดาห์ที่ 3 · เตรียมพร้อมสู่ Week 04",
        "ทีมพร้อมรับคิวแจ้งเตือนเพิ่ม<br>58 เรื่องต่อ 500 คำร้องหรือยัง?",
        "วันนี้เราคุมโค้ดและตรวจโค้ดด้วย <b>branch, merge และ Pull Request</b> แล้ว — สัปดาห์หน้า (Week 04) เราจะเรียนเรื่อง<b>ย้อนการเปลี่ยนแปลง และตั้งชื่อรุ่นของโมเดล</b>",
        chips=[
            ("main สะอาด · 0.854 / 0.843", "teal"),
            ("3 จุดรวม · ผ่านการตรวจ PR", ""),
            ("Week 04: ย้อนการเปลี่ยนแปลง & ตั้งชื่อรุ่นโมเดล", "amber"),
        ],
        kicker_tone="amber",
        is_ai=True,
    ))

    return slides
