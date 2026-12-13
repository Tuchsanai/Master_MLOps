"""สไลด์หน้า 61–96: LAB 1 (61–70) · LAB 2 (71–84) · LAB 3 (85–96).

ทุกหน้าปฏิบัติ LAB:
- ใช้ภาพหน้าจอจริงเท่านั้น (PowerShell SSH / JupyterLab / GitHub) หนึ่งหน้าต่างต่อเฟรม ไม่มีภาพ AI
- ครอปเฉพาะช่วงบรรทัด/ช่องที่กำลังสอนให้อ่านชัดที่ 720p และคลิกเปิดภาพเต็มใน Lightbox ได้ทุกภาพ
- หนึ่งปุ่มคัดลอก = หนึ่งคำสั่ง (ไม่มี &&) และเลขขั้นตรงกับ labs/01_LAB1..03_LAB3/README.md
"""
from assets_loader import esc
from scene_common import content_slide, dark_slide, render_stage_badges


def single_shot_stage(reg, asset_key, alt, full_key=None, extra_pill=None, light_bg=False):
    reg.mark_used(asset_key)
    fk = full_key or asset_key
    reg.mark_used(fk)
    has_meta = bool(extra_pill)
    cls = "scene-stage media-stage" + ("" if has_meta else " has-no-meta")
    bg_st = ' style="background:#ffffff"' if light_bg else ""
    return f"""
    <div class="{cls}" data-full-asset="{esc(fk)}"{bg_st}>
      <img class="stage-img" data-asset="{esc(asset_key)}" alt="{esc(alt)}"/>
      {render_stage_badges(has_ai=False, extra_pill=extra_pill)}
    </div>
    """


def frame_switcher_stage(reg, frames, extra_pill=None):
    """เวทีแบบสลับเฟรมในหน้าเดิม (หนึ่งหน้าต่างเต็มความกว้างต่อเฟรม).

    frames: list of dicts:
      {
        "label": str,
        "tone": "" | "tone-jl" | "tone-gh",
        "cmd": optional str (legacy single-cmd),
        "ctx": optional str,
        "ctx_cls": optional str,
        "light": bool,
        "dark_stack": bool,
        "full": asset_key for Lightbox,
        # Either single image:
        "key": asset_key, "alt": str,
        # Or vertical stack of tight crops:
        "strips": [(asset_key, full_key, alt, flex_val), ...],
        # Or troubleshooting/checklist cards panel:
        "cards": [(border_color, title_html, body_html), ...],
      }
    """
    tabs_html = []
    panels_html = []
    for idx, fr in enumerate(frames):
        act = " active" if idx == 0 else ""
        tone = (" " + fr["tone"]) if fr.get("tone") else ""
        cmd_attr = f' data-cmd="{esc(fr["cmd"])}"' if fr.get("cmd") else ""
        ctx_attr = f' data-ctx="{esc(fr["ctx"])}"' if fr.get("ctx") else ""
        ctx_cls_attr = f' data-ctx-cls="{esc(fr["ctx_cls"])}"' if fr.get("ctx_cls") is not None else ""
        tabs_html.append(
            f'<button class="ftab{tone}{act}" type="button" data-frame="{idx}"{cmd_attr}{ctx_attr}{ctx_cls_attr}>{esc(fr["label"])}</button>'
        )
        lbg = " light-bg" if fr.get("light") else ""
        if fr.get("cards"):
            cards_parts = []
            for c_tone, title_html, body_html in fr["cards"]:
                cards_parts.append(
                    f'<div style="flex:1;min-width:0;background:#ffffff;border:2px solid {c_tone};border-top:7px solid {c_tone};border-radius:14px;padding:18px 20px;display:flex;flex-direction:column;gap:10px;justify-content:flex-start">'
                    f'  <div style="font-size:22px;font-weight:700;color:var(--navy);line-height:1.62">{title_html}</div>'
                    f'  <div style="font-size:20px;color:var(--ink);line-height:1.62">{body_html}</div>'
                    f'</div>'
                )
            panels_html.append(
                f'<div class="fpanel fpanel-cards{act}" data-frame="{idx}">{"".join(cards_parts)}</div>'
            )
        elif fr.get("strips"):
            dbg = " term-bg" if fr.get("dark_stack") else ""
            strip_parts = []
            for sk, sfk, salt, flx in fr["strips"]:
                reg.mark_used(sk)
                reg.mark_used(sfk)
                strip_parts.append(
                    f'<div class="fpanel-strip{dbg}" style="flex:{flx}" data-full-asset="{esc(sfk)}" title="คลิกเพื่อขยายภาพเต็ม">'
                    f'  <img data-asset="{esc(sk)}" alt="{esc(salt)}"/>'
                    f'</div>'
                )
            panels_html.append(
                f'<div class="fpanel fpanel-stack{dbg}{act}" data-frame="{idx}">{"".join(strip_parts)}</div>'
            )
        else:
            ak = fr["key"]
            fk = fr.get("full") or ak
            reg.mark_used(ak)
            reg.mark_used(fk)
            panels_html.append(
                f'<div class="fpanel{lbg}{act}" data-frame="{idx}" data-full-asset="{esc(fk)}" title="คลิกเพื่อขยายภาพเต็ม">'
                f'  <img data-asset="{esc(ak)}" alt="{esc(fr["alt"])}"/>'
                f'</div>'
            )
    return f"""
    <div class="scene-stage frame-stage">
      <div class="frame-tabs" role="tablist">{"".join(tabs_html)}</div>
      <div class="frame-panels">{"".join(panels_html)}</div>
      {render_stage_badges(has_ai=False, extra_pill=extra_pill)}
    </div>
    """


def troubleshoot_stage(reg, shot_key, full_key, shot_label, shot_tone, cards):
    """หน้าตรวจผลและอาการติดขัดท้ายแต่ละ LAB (ภาพกราฟเต็มความกว้างด้านบน + การ์ดอาการ 3 ใบด้านล่าง)."""
    reg.mark_used(shot_key)
    reg.mark_used(full_key)
    cards_html = []
    for tone, title_html, body_html in cards:
        cards_html.append(
            f'<div style="flex:1;min-width:0;background:#ffffff;border:2px solid {tone};border-top:6px solid {tone};border-radius:12px;padding:10px 14px;display:flex;flex-direction:column;gap:4px">'
            f'  <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.62">{title_html}</div>'
            f'  <div style="font-size:20px;color:var(--ink);line-height:1.62">{body_html}</div>'
            f'</div>'
        )
    return f"""
    <div class="scene-stage frame-stage" style="padding-bottom:12px;gap:10px">
      <div style="flex:1.45;min-height:0;display:flex;flex-direction:column;gap:6px;background:#ffffff;border:2px solid #cbd5e1;border-radius:12px;padding:6px 10px;cursor:zoom-in" data-full-asset="{esc(full_key)}" title="คลิกเพื่อขยายภาพเต็ม">
        <div class="pane-bar"><span class="pane-badge {shot_tone}">{esc(shot_label)}</span></div>
        <div class="pane-img-wrap"><img data-asset="{esc(shot_key)}" alt="{esc(shot_label)}"/></div>
      </div>
      <div style="flex:0.88;min-height:0;display:flex;align-items:stretch;gap:12px">
        {"".join(cards_html)}
      </div>
    </div>
    """


def build_lab_slides(reg):
    slides = []
    g_l1 = "12 · LAB 1: ตั้งค่าและ Fast-forward"
    g_l2 = "13 · LAB 2: 3-way Merge และ Conflict"
    g_l3 = "14 · LAB 3: Pull Request ดักจับ Data Leakage"

    # ==================================================================
    # LAB 1 (Slides 61–70 · ตรงกับ labs/01_LAB1/README.md ขั้น 1–8)
    # ==================================================================
    # ------------------------------------------------------------------ 61. LAB 1 Divider
    slides.append(dark_slide(
        reg, g_l1, "คั่นตอน · LAB 1", "w03_div_labs",
        "ปฏิบัติการ LAB 1 · 8 ขั้นตอน",
        "ตั้งค่า Git และทดลองบน branch<br>แล้วรวมแบบ Fast-forward",
        "แก้คำเตือน <code>ConvergenceWarning</code> ด้วย <code>StandardScaler</code> บน <code>fix/scaling</code> ตรวจกลไกป้องกัน <code>-d</code> แล้วรวมเข้า <code>main</code>",
        chips=[("PowerShell (SSH)", "teal"), ("JupyterLab Editor", "amber"), ("ผลจบ: main 6 commit · 0.877", "")],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 62. LAB 1 Step 1 (+ .ipynb_checkpoints/ handling before branching + pager q note)
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 1", "LAB 1 ขั้นที่ 1 · เชื่อมต่อ SSH ตรวจจุดเริ่ม และจัดการ .ipynb_checkpoints/",
        "เข้า <code>complaint-urgency</code> ตรวจ <code>main</code> (ถ้ามี <code>.ipynb_checkpoints/</code> ใน <code>Untracked files:</code> ให้แก้ก่อนตรวจ clean)",
        single_shot_stage(
            reg, "l1_01_ssh",
            "หน้าต่าง PowerShell ตรวจ git status, git log --oneline และ cat result.txt",
            full_key="l1_01_ssh_full",
            extra_pill="ถ้าอยู่บน main และมีเพียง .ipynb_checkpoints/ ใน Untracked files: ให้เพิ่มลง .gitignore + commit + push ก่อน (main จะมากกว่าภาพ 1 commit)",
        ),
        "ตรวจ 5 commit และ <code>0.880</code> (หากผลคำสั่งยาวอย่าง <code>git diff</code> / <code>git log</code> หยุดที่ <code>:</code> หรือ <code>(END)</code> ให้กด <code>q</code> เพื่อกลับ)",
        cmds=[("cd /workspace/complaint-urgency", "navy"), ("git status", "teal")],
        ctx_pill="PowerShell (SSH) · main",
        has_ai=False,
        asset_note="source/capture/lab1-01-start-ssh.png",
    ))

    # ------------------------------------------------------------------ 63. LAB 1 Step 2
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 2", "LAB 1 ขั้นที่ 2 · ตรวจค่า git config และตั้งค่า pull.rebase",
        "ตรวจ <code>user.name</code>, <code>user.email</code>, <code>init.defaultBranch</code> แล้วตั้ง <code>pull.rebase false</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · อ่านค่าตั้งต้นทั้งหมด (git config --list)",
                    "key": "l1_02_top",
                    "full": "l1_02_ssh_full",
                    "alt": "PowerShell แสดง git config --list ตรวจชื่อ อีเมล และ defaultBranch",
                },
                {
                    "label": "2 · ตรวจทีละคีย์และตั้ง pull.rebase false",
                    "key": "l1_02_bot",
                    "full": "l1_02_ssh_full",
                    "alt": "PowerShell ตรวจ user.name, user.email, init.defaultBranch และตั้ง pull.rebase false",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · สลับแท็บดูทีละช่วง · คลิกภาพเพื่อขยายเต็ม",
        ),
        "ตั้ง <code>git config --global pull.rebase false</code> แล้วตรวจด้วย <code>git config pull.rebase</code> ให้ได้ <code>false</code> (ตั้งกันไว้สำหรับงานทีมเมื่อประวัติแตกทาง)",
        tab_cmds={
            0: [("git config --list", "teal")],
            1: [("git config --global pull.rebase false", "amber"), ("git config pull.rebase", "navy")],
        },
        ctx_pill="PowerShell (SSH) · main",
        has_ai=False,
        asset_note="source/capture/lab1-02-config-ssh.png",
    ))

    # ------------------------------------------------------------------ 64. LAB 1 Step 3
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 3", "LAB 1 ขั้นที่ 3 · สร้าง branch ทายดาว * สลับเข้า แล้วเปลี่ยนชื่อ",
        "สร้าง <code>fix/model</code> → ตรวจ <code>git branch</code> (ทายดาว <code>*</code>) → <code>git switch fix/model</code> → <code>git branch -m fix/scaling</code>",
        single_shot_stage(
            reg, "l1_03_ssh",
            "หน้าต่าง PowerShell สร้าง branch fix/model ตรวจดาว สลับเข้า และเปลี่ยนชื่อเป็น fix/scaling",
            full_key="l1_03_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · พิมพ์ทีละขั้นและตรวจดาว * ก่อนสั่ง -m",
        ),
        "แยกทำ 3 จังหวะตามคู่มือ: (1) <code>git branch fix/model</code> + ทาย <code>*</code> (2) <code>git switch fix/model</code> + ตรวจ <code>*</code> (3) <code>git branch -m fix/scaling</code>",
        cmds=[("git branch fix/model", "navy"), ("git switch fix/model", "amber")],
        ctx_pill="PowerShell (SSH) · main → fix/scaling",
        has_ai=False,
        asset_note="source/capture/lab1-03-branch-switch-rename-ssh.png",
    ))

    # ------------------------------------------------------------------ 65. LAB 1 Step 4
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 4", "LAB 1 ขั้นที่ 4 · เพิ่ม StandardScaler ใน JupyterLab แล้วรันและดู git diff",
        "วางโค้ด <code>make_pipeline(StandardScaler(), LogisticRegression())</code> บันทึก+ปิดแท็บ แล้วรันได้ <code>0.877</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "4.1 JupyterLab · train.py (บรรทัด 4–19)",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l1_04_jl",
                    "full": "l1_04_jl_full",
                    "alt": "JupyterLab เพิ่ม make_pipeline และ StandardScaler ใน train.py",
                    "ctx": "JupyterLab · fix/scaling",
                    "ctx_cls": "win-jl",
                },
                {
                    "label": "4.2 PowerShell · python train.py + diff (ส่วนบน)",
                    "key": "l1_04_ssh_top",
                    "full": "l1_04_ssh_full",
                    "alt": "PowerShell รัน python train.py ได้ 0.877 และดู git diff ของ result.txt",
                    "ctx": "PowerShell (SSH) · fix/scaling",
                    "ctx_cls": "",
                },
                {
                    "label": "4.2 PowerShell · git diff (make_pipeline)",
                    "key": "l1_04_ssh_bot",
                    "full": "l1_04_ssh_full",
                    "alt": "PowerShell แสดง git diff บรรทัดที่เพิ่ม make_pipeline และ StandardScaler",
                    "ctx": "PowerShell (SSH) · fix/scaling",
                    "ctx_cls": "",
                },
            ],
            extra_pill="หนึ่งหน้าต่างต่อเฟรม · กด Ctrl+S รอ Saving completed แล้วปิดแท็บก่อนสลับมา PowerShell",
        ),
        "คำเตือน <code>ConvergenceWarning</code> หายหมดแล้ว! หาก <code>git diff</code> หยุดที่ <code>:</code> หรือ <code>(END)</code> ให้กด <code>q</code> เพื่อออก",
        tab_cmds={
            0: [],
            1: [("python train.py", "teal")],
            2: [("git diff", "navy")],
        },
        ctx_pill="JupyterLab · fix/scaling",
        ctx_cls="win-jl",
        has_ai=False,
        asset_note="lab1-04-jl-scaling.png + lab1-04-run-diff-ssh.png",
    ))

    # ------------------------------------------------------------------ 66. LAB 1 Step 5
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 5", "LAB 1 ขั้นที่ 5 · บันทึก commit บน fix/scaling และตรวจ Author",
        "สั่ง <code>git add</code> → <code>git commit -m</code> → ตรวจ <code>Author</code> ด้วย <code>git log -1</code> และดูกราฟ",
        single_shot_stage(
            reg, "l1_05_ssh",
            "หน้าต่าง PowerShell สั่ง git add, git commit -m, git log -1 และ git log --oneline --graph --all",
            full_key="l1_05_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · คลิกภาพเพื่อขยายเต็ม",
        ),
        "หลัง <code>git add train.py result.txt</code> แล้วจึง commit — ตรวจ <code>git log -1</code> เห็น Author และกราฟเห็น <code>HEAD → fix/scaling</code> นำหน้า 1 commit",
        cmd='git commit -m "Scale features to fix ConvergenceWarning"',
        cmd_tone="teal",
        ctx_pill="PowerShell (SSH) · fix/scaling",
        has_ai=False,
        asset_note="source/capture/lab1-05-commit-log-ssh.png",
    ))

    # ------------------------------------------------------------------ 67. LAB 1 Step 6
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 6", "LAB 1 ขั้นที่ 6 · สลับกลับ main ตรวจ 0.880 และลองลบ branch ก่อนรวม",
        "<code>git switch main</code> → ตรวจ <code>0.880</code> และ <code>grep -c</code> ได้ <code>0</code> แล้วลอง <code>git branch -d fix/scaling</code> แยก",
        single_shot_stage(
            reg, "l1_06_ssh",
            "หน้าต่าง PowerShell สลับกลับ main ตรวจ 0.880, grep -c ได้ 0 และลอง git branch -d fix/scaling ได้ not fully merged",
            full_key="l1_06_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · พิมพ์ทีละคำสั่ง (ห้ามใช้ -D · ข้ามบรรทัดคำแนะนำต่อท้าย)",
        ),
        "พิมพ์แยกทีละคำสั่ง: <code>git switch main</code> → <code>cat result.txt</code> → <code>grep -c StandardScaler train.py</code> (เห็น <code>0</code>) แล้วค่อยลอง <code>git branch -d fix/scaling</code>",
        cmds=[("grep -c StandardScaler train.py", "amber"), ("git branch -d fix/scaling", "red")],
        ctx_pill="PowerShell (SSH) · fix/scaling → main",
        has_ai=False,
        asset_note="source/capture/lab1-06-switch-main-ssh.png",
    ))

    # ------------------------------------------------------------------ 68. LAB 1 Step 7
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 7", "LAB 1 ขั้นที่ 7 · รวมงานแบบ Fast-forward แล้วลบป้าย fix/scaling",
        "อยู่บน <code>main</code> สั่ง <code>git merge fix/scaling</code> เห็น <code>Fast-forward</code> ก่อน แล้วค่อยสั่ง <code>git branch -d fix/scaling</code>",
        single_shot_stage(
            reg, "l1_07_ssh",
            "หน้าต่าง PowerShell สั่ง git merge fix/scaling แบบ Fast-forward และลบ branch สำเร็จ",
            full_key="l1_07_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · รอเห็น Fast-forward แล้วค่อยลบป้าย",
        ),
        "เมื่อรวมเข้า <code>main</code> แบบ Fast-forward แล้ว <code>git branch -d fix/scaling</code> ลบเฉพาะป้ายได้สำเร็จโดยประวัติ commit ยังอยู่ครบ",
        cmds=[("git merge fix/scaling", "teal"), ("git branch -d fix/scaling", "navy")],
        ctx_pill="PowerShell (SSH) · main",
        has_ai=False,
        asset_note="source/capture/lab1-07-merge-ff-ssh.png",
    ))

    # ------------------------------------------------------------------ 69. LAB 1 Step 8
    slides.append(content_slide(
        g_l1, "LAB 1 · ขั้นที่ 8", "LAB 1 ขั้นที่ 8 · ส่งขึ้น GitHub และตรวจผลจบ LAB 1",
        "สั่ง <code>git push</code> แล้วตรวจกราฟครบ 6 หรือ 7 commit, <code>working tree clean</code> และ <code>accuracy = 0.877</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · ส่งขึ้น GitHub (git push)",
                    "key": "l1_08_top",
                    "full": "l1_08_ssh_full",
                    "alt": "PowerShell สั่ง git push ส่ง main ขึ้น GitHub สำเร็จ",
                },
                {
                    "label": "2 · ตัวอย่างกราฟ 6 commit + status + result.txt",
                    "key": "l1_08_bot",
                    "full": "l1_08_ssh_full",
                    "alt": "PowerShell แสดงตัวอย่างกราฟ 6 commit, git status สะอาด และ accuracy = 0.877",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · ภาพคือตัวอย่าง 6 commit (หรือ 7 commit ถ้าเพิ่ม .gitignore ในขั้นที่ 1)",
        ),
        "ตรวจ 3 จุดก่อนขึ้น LAB 2: <code>main</code> มี 6 หรือ 7 commit (ตามการเพิ่ม <code>.gitignore</code> ขั้นที่ 1), <code>working tree clean</code> และ <code>result.txt</code> เป็น <code>0.877</code>",
        tab_cmds={
            0: [("git push", "navy")],
            1: [("git log --oneline --graph --all", "teal"), ("cat result.txt", "navy")],
        },
        ctx_pill="PowerShell (SSH) · main",
        has_ai=False,
        asset_note="source/capture/lab1-08-push-graph-ssh.png",
    ))

    # ------------------------------------------------------------------ 70. LAB 1 Verify & Troubleshooting (Full-width PowerShell + tab for troubleshooting)
    slides.append(content_slide(
        g_l1, "LAB 1 · ตรวจผล & แก้ปัญหา", "LAB 1 · จุดตรวจผลและวิธีแก้ปัญหาที่พบบ่อย",
        "ตรวจจุดจบ LAB 1 ให้ครบ (รับ 6 หรือ 7 commit) — สลับแท็บดูวิธีแก้ปัญหาที่พบบ่อยก่อนขึ้น LAB 2",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · PowerShell (SSH) · ตัวอย่าง 6 commit · accuracy = 0.877",
                    "key": "l1_08_bot",
                    "full": "l1_08_ssh_full",
                    "alt": "PowerShell (SSH) แสดงตัวอย่างผลจบ LAB 1 มี 6 commit, working tree clean และ accuracy = 0.877",
                },
                {
                    "label": "2 · จุดตรวจผ่าน (6 หรือ 7 commit) & วิธีแก้ปัญหา",
                    "tone": "tone-jl",
                    "cards": [
                        ("#15803d", "จุดตรวจผ่าน LAB 1", "<code>main</code> ครบ <b>6 หรือ 7 commit</b> (7 เมื่อเพิ่ม <code>.gitignore</code> ในขั้นที่ 1) · <code>result.txt</code> = <code>0.877</code> ไร้คำเตือน · <code>working tree clean</code>"),
                        ("#e87f1c", "JupyterLab ขึ้นกล่อง File Changed", "ลืมปิดแท็บก่อน <code>switch/merge</code> → กด <b>Revert</b> โหลดจากดิสก์แล้ว<span class=\"nowrap\">ปิดแท็บ</span>ทุกครั้ง"),
                        ("#c92a2a", "เผลอเปลี่ยนชื่อ main / ถามรหัส push", "คืนชื่อด้วย <code>git branch -m main</code> · ตอน <code>push</code> ใช้ <b>PAT</b> (ไม่ใช่ <code>passwd</code>) · เจอ <code>.ipynb_checkpoints/</code> กลางทางให้หยุดถามผู้สอน"),
                    ],
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · ภาพคือตัวอย่าง 6 commit (ผู้ที่เพิ่ม .gitignore ในขั้นที่ 1 จะมี 7 commit)",
        ),
        "พร้อมแล้วไปต่อ LAB 2 เพื่อแตก 2 กิ่งพร้อมกัน ฝึก 3-way merge และแก้ conflict ค่า <code>test_size</code>",
        ctx_pill="PowerShell (SSH) · ตรวจผล & แก้ปัญหา LAB 1",
        has_ai=False,
        asset_note="source/capture/lab1-08-push-graph-ssh.png",
    ))

    # ==================================================================
    # LAB 2 (Slides 71–84 · ตรงกับ labs/02_LAB2/README.md ขั้น 1–13)
    # ==================================================================
    # ------------------------------------------------------------------ 71. LAB 2 Divider
    slides.append(dark_slide(
        reg, g_l2, "คั่นตอน · LAB 2", "w03_team_two",
        "ปฏิบัติการ LAB 2 · 13 ขั้นตอน",
        "สองคนทำพร้อมกัน:<br>3-way Merge และแก้ Conflict",
        "แตก <code>metric/recall</code> (ผู้เรียน) และ <code>docs/data-columns</code> (Nida) จากฐานเดียวกัน รวมแบบ FF + 3-way แล้วฝึกแก้ conflict ค่า <code>test_size</code>",
        chips=[("บทบาท: ผู้เรียน + Nida (--local)", "teal"), ("FF → 3-way merge", ""), ("Abort & Resolve Conflict", "amber")],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 72. LAB 2 Step 1 (metric/recall branch + editor)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 1", "LAB 2 ขั้นที่ 1 · สร้าง metric/recall และเพิ่มการคำนวณ recall",
        "สร้างกิ่งด้วย <code>git switch -c metric/recall</code> แล้วแก้ <code>train.py</code> ใน JupyterLab ให้คำนวณและบันทึก <code>recall</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1.1 PowerShell · git switch -c metric/recall",
                    "key": "l2_01_ssh",
                    "full": "l2_01_ssh_full",
                    "alt": "PowerShell สั่ง git switch -c metric/recall",
                    "ctx": "PowerShell (SSH) · main → metric/recall · ผู้เรียน",
                    "ctx_cls": "",
                },
                {
                    "label": "1.2 JupyterLab · train.py (เพิ่ม recall_score บรรทัด 18–31)",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l2_01_jl",
                    "full": "l2_01_jl_full",
                    "alt": "JupyterLab เพิ่ม recall_score และเขียนผลสองบรรทัดลง result.txt",
                    "ctx": "JupyterLab · metric/recall · ผู้เรียน",
                    "ctx_cls": "win-jl",
                },
            ],
            extra_pill="หนึ่งหน้าต่างต่อเฟรม · บันทึก Ctrl+S รอ Saving completed แล้วปิดแท็บ train.py",
        ),
        "เพิ่ม <code>recall_score</code> ใน <code>train.py</code> ตามโค้ดเต็มในคู่มือ LAB 2 ขั้นที่ 1.2 กด <code>Ctrl+S</code> แล้วปิดแท็บก่อนกลับไป PowerShell",
        tab_cmds={
            0: [("git switch -c metric/recall", "teal")],
            1: [],
        },
        ctx_pill="PowerShell (SSH) · main → metric/recall · ผู้เรียน",
        has_ai=False,
        asset_note="lab2-01-branch-recall-ssh.png + lab2-01-jl-recall.png",
    ))

    # ------------------------------------------------------------------ 73. LAB 2 Step 2 (commit recall)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 2", "LAB 2 ขั้นที่ 2 · รันเทรนและ commit ผล recall บน metric/recall",
        "รัน <code>python train.py</code> ได้ <code>0.877 / 0.625</code> (จับได้ 50 พลาด 30/80 เรื่อง) → <code>git add</code> → <code>git commit -m</code>",
        single_shot_stage(
            reg, "l2_02_ssh",
            "PowerShell รัน python train.py ได้ 0.877 / 0.625 และ commit -m บน metric/recall",
            full_key="l2_02_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · พิมพ์ทีละบรรทัด: python train.py → git add → git commit -m",
        ),
        "แม้ accuracy จะเป็น <code>0.877</code> แต่ <code>recall = 0.625</code> คือจับคำร้องด่วนได้ 50 จึงพลาดถึง 30 จาก 80 เรื่อง (จดชื่อ+อีเมลเดิมไว้ก่อนขั้นที่ 3)",
        cmds=[("python train.py", "navy"), ('git commit -m "Report recall next to accuracy"', "teal")],
        ctx_pill="PowerShell (SSH) · metric/recall · ผู้เรียน",
        has_ai=False,
        asset_note="source/capture/lab2-02-commit-recall-ssh.png",
    ))

    # ------------------------------------------------------------------ 74. LAB 2 Step 3 (Nida --local BOTH name & email)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 3", "LAB 2 ขั้นที่ 3 · แตก docs/data-columns และตั้ง --local",
        "สลับกลับ <code>main</code> ก่อนแตก <code>docs/data-columns</code> แล้วตั้ง <code>--local</code> ทั้ง <code>user.name</code> และ <code>user.email</code> เป็น Nida",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · สลับ main + แตก docs/data-columns",
                    "key": "l2_03_top",
                    "full": "l2_03_ssh_full",
                    "alt": "PowerShell สลับกลับ main และแตก branch docs/data-columns",
                },
                {
                    "label": "2 · ตั้ง --local user.name (Nida)",
                    "key": "l2_03_bot",
                    "full": "l2_03_ssh_full",
                    "alt": "PowerShell ตั้ง --local user.name และ user.email เป็น Nida และตรวจเทียบกับ --global",
                },
                {
                    "label": "3 · ตั้ง --local user.email (Nida)",
                    "key": "l2_03_bot",
                    "full": "l2_03_ssh_full",
                    "alt": "PowerShell ตั้ง --local user.email เป็น nida@example.com และตรวจ git config --global user.name",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · จดชื่อและอีเมลเดิมจาก LAB 1 ไว้ก่อนเปลี่ยน · ตั้งทั้ง name และ email!",
        ),
        "ทำตามลำดับ: <code>git switch main</code> → <code>git switch -c docs/data-columns</code> → ตั้ง <code>--local</code> ทั้งชื่อและอีเมลของ Nida (ดู <code>--global</code> ยังเป็นชื่อเดิม)",
        tab_cmds={
            0: [("git switch main", "navy"), ("git switch -c docs/data-columns", "purple")],
            1: [('git config --local user.name "Nida Teammate"', "purple")],
            2: [("git config --local user.email nida@example.com", "purple")],
        },
        ctx_pill="PowerShell (SSH) · docs/data-columns · Nida",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="source/capture/lab2-03-nida-config-ssh.png",
    ))

    # ------------------------------------------------------------------ 75. LAB 2 Step 4.1 (JupyterLab README — dedicated full-width slide!)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 4.1", "LAB 2 ขั้นที่ 4.1 · เพิ่มตารางคอลัมน์ใน README.md (Nida)",
        "เปิด <code>README.md</code> ใน JupyterLab ต่อท้ายคำอธิบายและตารางคอลัมน์ บันทึก <code>Ctrl+S</code> แล้วปิดแท็บ",
        single_shot_stage(
            reg, "l2_04_jl",
            "JupyterLab ต่อท้ายคำอธิบายคอลัมน์ order_value, days_late, urgent ใน README.md",
            full_key="l2_04_jl_full",
            extra_pill="ภาพจริง JupyterLab (ครอปขยาย) · บันทึก Ctrl+S รอ Saving completed แล้วปิดแท็บ README.md",
            light_bg=True,
        ),
        "คงบรรทัดแรก <code># complaint-urgency</code> ไว้ เว้น 1 บรรทัดว่าง แล้ววางตารางคอลัมน์ตามคู่มือ LAB 2 ขั้นที่ 4.1",
        ctx_pill="JupyterLab · docs/data-columns · Nida",
        ctx_cls="win-jl",
        has_ai=False,
        asset_note="source/capture/lab2-04-jl-readme.png",
    ))

    # ------------------------------------------------------------------ 76. LAB 2 Step 4.2 (PowerShell commit Nida + restore BOTH name/email + 2-branch graph)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 4.2", "LAB 2 ขั้นที่ 4.2 · commit ชื่อ Nida และคืน --local",
        "<code>git commit -m</code> → ตรวจ <code>Author: Nida Teammate</code> → คืน <code>--local</code> ทั้งชื่อและอีเมล → ดูกราฟ 2 กิ่ง",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · commit ในชื่อ Nida และตรวจ Author ด้วย git log -1",
                    "key": "l2_04_top",
                    "full": "l2_04_ssh_full",
                    "alt": "PowerShell commit README.md ด้วย git commit -m และตรวจ Author: Nida Teammate ด้วย git log -1",
                },
                {
                    "label": "2 · คืน --local ทั้งชื่อ+อีเมล และดูกราฟ 2 กิ่ง (ทายก่อนขั้นที่ 5)",
                    "key": "l2_04_bot",
                    "full": "l2_04_ssh_full",
                    "alt": "PowerShell คืน --local user.name และ user.email กลับเป็นชื่อเดิมแล้วดูกราฟ 2 กิ่ง",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · คืนทั้ง --local user.name และ --local user.email ก่อนไปขั้นที่ 5!",
        ),
        "คืนค่าด้วย <code>git config --local user.name \"ชื่อของคุณ\"</code> และ <code>git config --local user.email \"อีเมลของคุณ\"</code> แล้วดูกราฟ 2 กิ่งพร้อมทายว่ารวมแต่ละกิ่งแบบใด",
        tab_cmds={
            0: [("git add README.md", "navy"), ('git commit -m "Describe data columns in README"', "purple"), ("git log -1", "teal")],
            1: [("git log --oneline --graph --all", "teal")],
        },
        ctx_pill="PowerShell (SSH) · docs/data-columns · Nida → ผู้เรียน",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="source/capture/lab2-04-commit-nida-ssh.png",
    ))

    # ------------------------------------------------------------------ 77. LAB 2 Step 5 (FF recall + 3-way docs)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 5", "LAB 2 ขั้นที่ 5 · สลับกลับ main รวม recall (FF) แล้วรวม docs (3-way)",
        "<code>git switch main</code> → รวม <code>metric/recall</code> (รอเห็น FF) → รวม <code>docs/data-columns -m</code> (3-way) + ดูกราฟ",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · สลับกลับ main แล้วรวม metric/recall (Fast-forward)",
                    "key": "l2_05_top",
                    "full": "l2_05_ssh_full",
                    "alt": "PowerShell สลับกลับ main และรวม metric/recall แบบ Fast-forward",
                },
                {
                    "label": "2 · รวม docs/data-columns -m (3-way) และตรวจกราฟ",
                    "key": "l2_05_bot",
                    "full": "l2_05_ssh_full",
                    "alt": "PowerShell รวม docs/data-columns แบบ 3-way merge และดูกราฟ merge commit แรก",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · ต้องสั่ง git switch main ก่อนแล้วรอเห็น Fast-forward จึงรวม docs",
        ),
        "พิมพ์แยกทีละขั้น: <code>git switch main</code> → <code>git merge metric/recall</code> (เห็น FF) → <code>git merge docs/data-columns -m \"Merge branch docs/data-columns\"</code>",
        tab_cmds={
            0: [("git switch main", "navy"), ("git merge metric/recall", "teal")],
            1: [('git merge docs/data-columns -m "Merge branch docs/data-columns"', "purple")],
        },
        ctx_pill="PowerShell (SSH) · main · ผู้เรียน",
        has_ai=False,
        asset_note="source/capture/lab2-05-merge-ff-3way-ssh.png",
    ))

    # ------------------------------------------------------------------ 78. LAB 2 Step 6 (Delete 2 branches + push)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 6", "LAB 2 ขั้นที่ 6 · ลบ branch ที่รวมแล้วทั้งสองกิ่งและส่งขึ้น GitHub",
        "สั่ง <code>git branch -d metric/recall</code> และ <code>git branch -d docs/data-columns</code> แล้ว <code>git push</code>",
        single_shot_stage(
            reg, "l2_06_ssh",
            "PowerShell ลบทั้งสอง branch ด้วย -d แล้ว git push",
            full_key="l2_06_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · พิมพ์ทีละคำสั่งตามลำดับ",
        ),
        "ลบเฉพาะป้าย branch ที่รวมเสร็จแล้วทั้งสองใบ แล้วสั่ง <code>git push</code> ส่ง merge commit แรกขึ้น <code>origin/main</code>",
        cmds=[("git branch -d metric/recall", "navy"), ("git branch -d docs/data-columns", "teal")],
        ctx_pill="PowerShell (SSH) · main · ผู้เรียน",
        has_ai=False,
        asset_note="source/capture/lab2-06-delete-push-ssh.png",
    ))

    # ------------------------------------------------------------------ 79. LAB 2 Steps 7–8 (exp/test-size-30)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 7–8", "LAB 2 ขั้นที่ 7–8 · ทดลอง test_size=0.3 แล้วกลับ main",
        "แตก <code>exp/test-size-30</code> แก้บรรทัด 16 เป็น <code>0.3</code> รันได้ <code>0.882 / 0.636</code> commit แล้วสลับกลับ <code>main</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "7.1 PowerShell · แตก exp/test-size-30",
                    "key": "l2_07_ssh",
                    "full": "l2_07_ssh_full",
                    "alt": "PowerShell สั่ง git switch -c exp/test-size-30",
                    "ctx": "PowerShell (SSH) · main → exp/test-size-30",
                    "ctx_cls": "",
                },
                {
                    "label": "7.2 JupyterLab · บรรทัด 16 test_size=0.3",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l2_07_jl",
                    "full": "l2_07_jl_full",
                    "alt": "JupyterLab แก้ train.py บรรทัด 16 เป็น test_size=0.3",
                    "ctx": "JupyterLab · exp/test-size-30",
                    "ctx_cls": "win-jl",
                },
                {
                    "label": "8 PowerShell · รัน 0.882/0.636 + commit -m + switch main",
                    "key": "l2_08_ssh",
                    "full": "l2_08_ssh_full",
                    "alt": "PowerShell รัน python train.py, git add, git commit -m และสลับกลับ main",
                    "ctx": "PowerShell (SSH) · exp/test-size-30 → main",
                    "ctx_cls": "",
                },
            ],
            extra_pill="หนึ่งหน้าต่างต่อเฟรม · ปิดแท็บ train.py หลัง Ctrl+S ก่อนสลับกลับ main",
        ),
        "ขั้นที่ 7.1 แตกกิ่ง → 7.2 แก้บรรทัด 16 เป็น <code>0.3</code> → ขั้นที่ 8 รัน <code>python train.py</code> → <code>git add</code> → <code>git commit -m</code> → <code>git switch main</code>",
        tab_cmds={
            0: [("git switch -c exp/test-size-30", "amber")],
            1: [],
            2: [("python train.py", "navy"), ('git commit -m "Try test_size 0.3"', "teal"), ("git switch main", "amber")],
        },
        ctx_pill="PowerShell (SSH) · main → exp/test-size-30",
        has_ai=False,
        asset_note="lab2-07-branch-test30-ssh.png + lab2-07-jl-split30.png + lab2-08-commit-test30-ssh.png",
    ))

    # ------------------------------------------------------------------ 80. LAB 2 Step 9 (main test_size=0.25)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 9", "LAB 2 ขั้นที่ 9 · บันทึกข้อตกลงทีม test_size=0.25 บน main",
        "อยู่บน <code>main</code> แก้บรรทัด 16 เป็น <code>0.25</code> รันได้ <code>0.882 / 0.627</code> commit แล้วดูกราฟแยก 2 กิ่ง",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "9.1 JupyterLab · main · บรรทัด 16 test_size=0.25",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l2_09_jl",
                    "full": "l2_09_jl_full",
                    "alt": "JupyterLab แก้ train.py บรรทัด 16 เป็น test_size=0.25 บน main",
                    "ctx": "JupyterLab · main",
                    "ctx_cls": "win-jl",
                },
                {
                    "label": "9.2 PowerShell · 0.882/0.627 + commit -m + กราฟ 2 กิ่ง",
                    "key": "l2_09_ssh",
                    "full": "l2_09_ssh_full",
                    "alt": "PowerShell commit test_size=0.25 ด้วย git commit -m บน main และดูกราฟแยก 2 กิ่ง",
                    "ctx": "PowerShell (SSH) · main",
                    "ctx_cls": "",
                },
            ],
            extra_pill="ตรวจชื่อ branch main ที่แถบล่างสุดของหน้าต่าง JupyterLab หรือรัน git branch ใน PowerShell แทน · ทายก่อนขั้นที่ 10 ว่าจะชนกี่ไฟล์",
        ),
        "ขั้นที่ 9.1 แก้บรรทัด 16 เป็น <code>0.25</code> บันทึก+ปิดแท็บ → 9.2 <code>python train.py</code> → <code>git add</code> → <code>git commit -m</code> → ดูกราฟแยก 2 กิ่ง",
        tab_cmds={
            0: [],
            1: [("python train.py", "navy"), ('git commit -m "Use test_size 0.25 as agreed by the team"', "teal")],
        },
        ctx_pill="JupyterLab · main",
        ctx_cls="win-jl",
        has_ai=False,
        asset_note="lab2-09-jl-split25.png + lab2-09-commit-test25-ssh.png",
    ))

    # ------------------------------------------------------------------ 81. LAB 2 Step 10 (Conflict + abort from clean GIF frame crops!)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 10", "LAB 2 ขั้นที่ 10 · ชน conflict สองไฟล์ ดู status/result และถอยด้วย --abort",
        "สั่ง <code>git merge exp/test-size-30</code> ชน 2 ไฟล์ → ดู <code>both modified</code> และ <code>cat result.txt</code> → ถอยด้วย <code>git merge --abort</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · สั่ง merge แล้วเห็น CONFLICT + both modified (2 ไฟล์)",
                    "dark_stack": True,
                    "strips": [
                        ("l2_10_merge", "l2_10_merge", "PowerShell สั่ง git merge exp/test-size-30 เกิด CONFLICT ใน result.txt และ train.py", "1.45"),
                        ("l2_10_unmerged", "l2_10_unmerged", "PowerShell แสดง Unmerged paths ทั้ง result.txt และ train.py (both modified)", "1"),
                    ],
                },
                {
                    "label": "2 · ดู cat result.txt แล้วถอยด้วย git merge --abort",
                    "key": "l2_10_gif_bot",
                    "full": "l2_10_gif_bot",
                    "alt": "PowerShell แสดง cat result.txt มี conflict marker แล้วถอยด้วย git merge --abort กลับมา working tree clean",
                },
            ],
            extra_pill="ภาพจริง PowerShell จาก GIF รอบจับภาพ · ครอปเฉพาะช่วง conflict และผล --abort (ข้ามบรรทัดคำแนะนำในวงเล็บของ Git)",
        ),
        "หลัง <code>git merge --abort</code> (เมื่อเริ่มจากสภาพสะอาด) ไฟล์กลับเป็น <code>working tree clean</code> ถอยตั้งหลักได้อย่างปลอดภัยทุกเมื่อ",
        tab_cmds={
            0: [("git merge exp/test-size-30", "red"), ("git status", "navy")],
            1: [("cat result.txt", "amber"), ("git merge --abort", "teal")],
        },
        ctx_pill="PowerShell (SSH) · main",
        has_ai=False,
        asset_note="source/capture/lab2-10-conflict-abort-ssh.gif (frames 35 & 58 cropped)",
    ))

    # ------------------------------------------------------------------ 82. LAB 2 Step 11 (Re-merge + resolve in JupyterLab)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 11", "LAB 2 ขั้นที่ 11 · สั่ง merge ซ้ำและลบ marker ใน train.py",
        "สั่ง <code>git merge exp/test-size-30</code> ซ้ำ แล้วเปิด <code>train.py</code> ใน JupyterLab เหลือเฉพาะบรรทัด <code>test_size=0.25</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "11.1 PowerShell · สั่ง merge ซ้ำเข้าสู่โหมดแก้ conflict",
                    "key": "l2_11_ssh",
                    "full": "l2_11_ssh_full",
                    "alt": "PowerShell สั่ง git merge exp/test-size-30 ซ้ำ",
                    "ctx": "PowerShell (SSH) · main (กำลัง merging)",
                    "ctx_cls": "",
                },
                {
                    "label": "11.2 JupyterLab · train.py หลังลบ marker เหลือ 0.25 บรรทัดเดียว",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l2_11_jl",
                    "full": "l2_11_jl_full",
                    "alt": "JupyterLab แก้ train.py เหลือบรรทัด test_size=0.25 บรรทัดเดียว",
                    "ctx": "JupyterLab · main (กำลัง merging)",
                    "ctx_cls": "win-jl",
                },
            ],
            extra_pill="หนึ่งหน้าต่างต่อเฟรม · ไม่ต้องแก้ result.txt ด้วยมือ (รัน python train.py สร้างใหม่ในขั้นที่ 12)",
        ),
        "ลบ marker 3 บรรทัดและบรรทัด <code>0.3</code> อีก 1 บรรทัด (รวม 4 บรรทัด) ให้เหลือเฉพาะ <code>test_size=0.25</code> กด <code>Ctrl+S</code> แล้วปิดแท็บ",
        tab_cmds={
            0: [("git merge exp/test-size-30", "red")],
            1: [],
        },
        ctx_pill="PowerShell (SSH) · main (กำลัง merging)",
        has_ai=False,
        asset_note="lab2-11-merge-again-ssh.png + lab2-11-jl-resolve.png",
    ))

    # ------------------------------------------------------------------ 83. LAB 2 Step 12 (Run + add + still merging + commit + log -1)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 12", "LAB 2 ขั้นที่ 12 · รันใหม่ ตรวจ still merging และปิด merge",
        "รัน <code>python train.py</code> → <code>git add</code> → <code>git status</code> (<code>still merging</code>) → <code>git commit -m</code> → <code>git log -1</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · รัน python train.py + git add + ตรวจ still merging",
                    "key": "l2_12_top",
                    "full": "l2_12_top",
                    "alt": "PowerShell รัน python train.py ได้ 0.882/0.627 สั่ง git add และ git status แสดง All conflicts fixed but you are still merging",
                },
                {
                    "label": "2 · ปิด merge ด้วย git commit -m และตรวจ Merge: 2 parents",
                    "key": "l2_12_bot",
                    "full": "l2_12_bot",
                    "alt": "PowerShell สั่ง git commit -m ปิด merge และ git log -1 แสดง Merge: 2 parents",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · จบที่ still merging แล้วปิด merge ด้วย git commit -m เสมอ",
        ),
        "พิมพ์แยกทีละขั้น: <code>python train.py</code> → <code>git add train.py result.txt</code> → <code>git status</code> (เห็น <code>still merging</code>) → <code>git commit -m \"...\"</code> → <code>git log -1</code>",
        tab_cmds={
            0: [("python train.py", "navy"), ("git add train.py result.txt", "teal"), ("git status", "amber")],
            1: [('git commit -m "Merge exp/test-size-30: keep test_size 0.25"', "teal"), ("git log -1", "navy")],
        },
        ctx_pill="PowerShell (SSH) · main (merging → ปิด merge)",
        has_ai=False,
        asset_note="source/capture/lab2-12-run-commit-merge-ssh.png",
    ))

    # ------------------------------------------------------------------ 84. LAB 2 Step 13 (Delete branch + push + 2-merge graph)
    slides.append(content_slide(
        g_l2, "LAB 2 · ขั้นที่ 13", "LAB 2 ขั้นที่ 13 · ลบ branch ทดลอง ส่งขึ้น GitHub และตรวจกราฟ 2 จุดรวม",
        "สั่ง <code>git branch -d exp/test-size-30</code> → <code>git push</code> → <code>git log --oneline --graph --all</code> เห็น 2 merge commits",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · ลบ branch และส่งขึ้น GitHub (git push)",
                    "key": "l2_13_top",
                    "full": "l2_13_ssh_full",
                    "alt": "PowerShell ลบ exp/test-size-30 และส่ง main ขึ้น GitHub ด้วย git push",
                },
                {
                    "label": "2 · ตรวจกราฟจบ LAB 2 (2 จุดรวม · 0.882 / 0.627)",
                    "key": "l2_13_bot",
                    "full": "l2_13_ssh_full",
                    "alt": "PowerShell แสดงกราฟประวัติที่มี merge commit 2 จุดครบถ้วน",
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · จบ LAB 2 · ถ้าพบ .ipynb_checkpoints/ กลางทางให้หยุดและถามผู้สอน",
        ),
        "ตรวจจบ LAB 2: มี merge commit 2 จุด, <code>cat result.txt</code> เป็น <code>0.882 / 0.627</code> และส่งขึ้น GitHub แล้ว (พร้อมเริ่ม LAB 3)",
        tab_cmds={
            0: [("git branch -d exp/test-size-30", "navy"), ("git push", "teal")],
            1: [("git log --oneline --graph --all", "teal")],
        },
        ctx_pill="PowerShell (SSH) · main",
        has_ai=False,
        asset_note="source/capture/lab2-13-delete-push-graph-ssh.png",
    ))

    # ==================================================================
    # LAB 3 (Slides 85–96 · ตรงกับ labs/03_LAB3/README.md ขั้น 1–7)
    # ==================================================================
    # ------------------------------------------------------------------ 85. LAB 3 Divider
    slides.append(dark_slide(
        reg, g_l3, "คั่นตอน · LAB 3", "w03_leak",
        "ปฏิบัติการ LAB 3 · 7 ขั้นตอน",
        "Pull Request บน GitHub<br>ดักจับ Data Leakage",
        "ส่งกิ่ง <code>exp/oversample</code> ขึ้น GitHub เปิด PR ชี้จุดรั่วใน <code>Files changed</code> แก้เป็น <code>class_weight=\"balanced\"</code> แล้วรวมและ <code>git pull</code>",
        chips=[("PowerShell + JupyterLab", "teal"), ("GitHub Web PR", "amber"), ("ผลจบ: 0.854 / recall 0.843", "")],
        is_ai=True,
    ))

    # ------------------------------------------------------------------ 86. LAB 3 Step 1 (exp/oversample + v6 leak)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 1", "LAB 3 ขั้นที่ 1 · ตรวจสถานะ main และแตก exp/oversample",
        "รัน <code>git status</code> ให้เห็น <code>main</code> สะอาดและ <code>cat result.txt</code> เป็น <code>0.882 / 0.627</code> ก่อน แล้วแตก <code>exp/oversample</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1.1 PowerShell · git switch -c exp/oversample",
                    "key": "l3_01_ssh",
                    "full": "l3_01_ssh_full",
                    "alt": "PowerShell สั่ง git switch -c exp/oversample",
                    "ctx": "PowerShell (SSH) · main → exp/oversample",
                    "ctx_cls": "",
                },
                {
                    "label": "1.2 JupyterLab · train.py (ดูบรรทัด 11–12 vs 16)",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l3_01_jl",
                    "full": "l3_01_jl_full",
                    "alt": "JupyterLab วางโค้ดที่มี pd.concat บรรทัด 11-12 ก่อน train_test_split บรรทัด 16",
                    "ctx": "JupyterLab · exp/oversample",
                    "ctx_cls": "win-jl",
                },
            ],
            extra_pill="หนึ่งหน้าต่างต่อเฟรม · สังเกต pd.concat บรรทัด 11–12 ก่อน train_test_split บรรทัด 16 (หากสถานะไม่สะอาดให้หยุดก่อนวางโค้ด)",
        ),
        "รัน <code>git status</code> ให้เห็น <code>On branch main</code> และ <code>working tree clean</code> ก่อน ใช้ <code>cat result.txt</code> ตรวจ <code>0.882 / 0.627</code> แล้วจึงสร้างกิ่ง",
        tab_cmds={
            0: [("git status", "navy"), ("cat result.txt", "teal"), ("git switch -c exp/oversample", "amber")],
            1: [],
        },
        ctx_pill="PowerShell (SSH) · main → exp/oversample",
        has_ai=False,
        asset_note="lab3-01-branch-oversample-ssh.png + lab3-01-jl-oversample.png",
    ))

    # ------------------------------------------------------------------ 87. LAB 3 Step 2 (Run 0.937/0.991 + commit + push -u)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 2", "LAB 3 ขั้นที่ 2 · รันเทรน commit และ push branch ขึ้น GitHub",
        "รันได้ <code>0.937 / 0.991</code> (สูงผิดปกติ!) → <code>git add</code> → <code>git commit -m</code> → <code>git push -u origin exp/oversample</code>",
        single_shot_stage(
            reg, "l3_02_ssh",
            "PowerShell รันได้ 0.937 / 0.991 แล้ว git commit -m และ git push -u origin exp/oversample",
            full_key="l3_02_ssh_full",
            extra_pill="ภาพจริง PowerShell (SSH) · แถบคัดลอกคือคำสั่ง push (รัน python train.py + git add + commit -m ก่อนตามคู่มือขั้นที่ 2)",
        ),
        "ตัวเลขที่ดีเกินคาดต้องส่งผ่าน Pull Request ให้ทีมตรวจโค้ดก่อนเสมอ — การใส่ <code>-u</code> ผูก upstream ไว้สำหรับขั้นที่ 5",
        cmd="git push -u origin exp/oversample",
        cmd_tone="amber",
        ctx_pill="PowerShell (SSH) · exp/oversample",
        has_ai=False,
        asset_note="source/capture/lab3-02-commit-push-ssh.png",
    ))

    # ------------------------------------------------------------------ 88. LAB 3 Step 3 (Open PR · chronological order 3.1 -> 3.2 -> 3.3!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 3", "LAB 3 ขั้นที่ 3 · เปิด Pull Request บน GitHub",
        'กด Compare &amp; pull request → ตรวจ <code>base: main <span class="arr">←</span> compare: exp/oversample</code> → เขียนผลและวิธีทำ → กด Create',
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "3.1 กดปุ่ม Compare & pull request",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_01_crop",
                    "full": "pr_01_full",
                    "alt": "แถบสีเหลืองและปุ่ม Compare & pull request บนหน้า repository",
                },
                {
                    "label": "3.2 ฟอร์ม PR: ตรวจ base/compare + คำอธิบาย",
                    "tone": "tone-gh",
                    "strips": [
                        ("pr_02_base_title", "pr_02_full", "แถบ base: main <- compare: exp/oversample และช่อง Add a title", "1.18"),
                        ("pr_02_desc", "pr_02_full", "ช่อง Add a description แสดงผล recall 0.991, accuracy 0.937 และวิธีทำ", "1"),
                    ],
                },
                {
                    "label": "3.2–3.3 กด Create → สถานะ Open & Files changed",
                    "tone": "tone-gh",
                    "strips": [
                        ("pr_02_btn", "pr_02_full", "ปุ่มสีเขียว Create pull request (วงเลข 3)", "0.85"),
                        ("pr_03_crop", "pr_03_full", "หน้า PR สถานะ Open (วงเลข 1) และแท็บ Files changed (วงเลข 2)", "1.4"),
                    ],
                },
            ],
            extra_pill="ภาพ GitHub จริง (เรียงตามลำดับ 3.1 → 3.2 → 3.3) · เลข PR และจำนวน commit อาจต่างกัน · คลิกเพื่อดูภาพเต็ม",
        ),
        "ระบุผล <code>0.937 / 0.991</code> และวิธีคัดลอกแถวลงในคำอธิบายให้ครบ จากนั้นเปิดแท็บ <b>Files changed</b> ในหน้า PR สถานะ <b>Open</b>",
        ctx_pill="GitHub (เบราว์เซอร์) · exp/oversample → main",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="lab2-pr-01..03 (เรียงลำดับ 3.1 → 3.2 → 3.3)",
    ))

    # ------------------------------------------------------------------ 89. LAB 3 Step 4.1 (Files changed — dedicated full-width slide!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 4.1", "LAB 3 ขั้นที่ 4.1 · ตรวจแท็บ Files changed และชี้จุดรั่วบรรทัด 11–12",
        "ในแท็บ <b>Files changed</b> ชี้ <code>pd.concat</code> (บรรทัด 11–12) ที่รันก่อน <code>train_test_split</code> (บรรทัด 16)",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · train.py diff (บรรทัด 10–17 · จุดรั่วก่อน split)",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_04_code",
                    "full": "pr_04_full",
                    "alt": "diff ของ train.py กรอบแดงชี้บรรทัด 11-12 ที่ทำ pd.concat ก่อน train_test_split บรรทัด 16",
                },
                {
                    "label": "2 · result.txt diff (0.882/0.627 → 0.937/0.991)",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_04_res",
                    "full": "pr_04_full",
                    "alt": "diff ของ result.txt จาก 0.882/0.627 เป็น 0.937/0.991",
                },
            ],
            extra_pill="ภาพ GitHub จริง (ครอปขยาย) · บทบาทผู้ตรวจโค้ด (ซ้อมบนบัญชีเดียว) · คลิกดูภาพเต็ม",
        ),
        "สีแดงคือบรรทัดที่ลบ สีเขียวคือบรรทัดที่เพิ่ม — เมื่อคัดลอกแถวก่อนแบ่งชุด แถวเดียวกันหลุดเข้าทั้ง train และ test (data leakage)",
        ctx_pill="GitHub (เบราว์เซอร์) · Files changed · ผู้ตรวจ",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="lab2-pr-04-files.png (ครอปขยาย)",
    ))

    # ------------------------------------------------------------------ 90. LAB 3 Step 4.2–4.3 (Comment on R12 + Posted evidence — dedicated full-width slide!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 4.2–4.3", "LAB 3 ขั้นที่ 4.2–4.3 · เขียน Comment ที่ R12",
        "กด <code>+</code> ที่บรรทัด <code>12</code> → พิมพ์เหตุผล data leakage → กดปุ่ม <b>Comment</b> (ไม่ใช้ Start a review) แล้วเก็บภาพก่อนแก้",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "4.2 กล่อง Add a comment on line R12 + ปุ่ม Comment",
                    "tone": "tone-gh",
                    "strips": [
                        ("pr_05_top", "pr_05_full", "บรรทัด 11-12 และกล่องพิมพ์ข้อความอธิบาย data leakage ใน Add a comment on line R12", "2.5"),
                        ("pr_05_btn", "pr_05_full", "ปุ่ม Comment (วงเลข 2) ใช้แทน Start a review บนบัญชีเดียว", "1"),
                    ],
                },
                {
                    "label": "4.3 หลักฐาน Comment ติดใต้บรรทัด R12 (เก็บภาพก่อนแก้!)",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_06_top",
                    "full": "pr_06_full",
                    "alt": "ความเห็นที่โพสต์ติดใต้บรรทัด R12 พร้อมปุ่ม Resolve comment",
                },
            ],
            extra_pill="ภาพ GitHub จริง (ครอปขยาย) · เก็บภาพ Comment ใต้ R12 ทันทีเป็นหลักฐานก่อนแก้โค้ด",
        ),
        "ซ้อมบทบาทผู้ตรวจด้วยปุ่ม <b>Comment</b> เพื่อเก็บหลักฐานการชี้จุดรั่วก่อนแก้ แล้วสลับกลับเป็นบทบาทเจ้าของกิ่งในขั้นที่ 5",
        ctx_pill="GitHub (เบราว์เซอร์) · Comment R12 · ผู้ตรวจ",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="lab2-pr-05-comment.png + lab2-pr-06-posted.png (ครอปขยาย)",
    ))

    # ------------------------------------------------------------------ 91. LAB 3 Step 5 (Strictly ordered 5.1 -> 5.2 -> 5.3a -> 5.3b!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 5", "LAB 3 ขั้นที่ 5 · ตรวจกิ่ง แก้เป็น balanced รันตรวจผล แล้ว push",
        "ตรวจ <code>* exp/oversample</code> (5.1) → แก้ <code>balanced</code> (5.2) → รันตรวจ <code>0.854 / 0.843</code> ก่อน add/commit/push (5.3)",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "5.1 PowerShell · ตรวจกิ่ง (*)",
                    "key": "l3_05_chk",
                    "full": "l3_05_chk_full",
                    "alt": "PowerShell สั่ง git branch ยืนยันว่าดอกจันอยู่ที่ exp/oversample",
                    "ctx": "PowerShell (SSH) · exp/oversample · เจ้าของกิ่ง",
                    "ctx_cls": "",
                },
                {
                    "label": "5.2 JupyterLab · balanced",
                    "tone": "tone-jl",
                    "light": True,
                    "key": "l3_05_jl",
                    "full": "l3_05_jl_full",
                    "alt": "JupyterLab วางโค้ด LogisticRegression class_weight balanced ใน train.py",
                    "ctx": "JupyterLab · exp/oversample · เจ้าของกิ่ง",
                    "ctx_cls": "win-jl",
                },
                {
                    "label": "5.3a PowerShell · รัน 0.854/0.843",
                    "key": "l3_05_run",
                    "full": "l3_05_ssh_full",
                    "alt": "PowerShell รัน python train.py ตรวจผล accuracy 0.854 และ recall 0.843 ก่อนสั่ง git add",
                    "ctx": "PowerShell (SSH) · exp/oversample · เจ้าของกิ่ง",
                    "ctx_cls": "",
                },
                {
                    "label": "5.3b PowerShell · commit -m & push",
                    "key": "l3_05_push",
                    "full": "l3_05_ssh_full",
                    "alt": "PowerShell สั่ง git add, git commit -m และ git push ส่ง commit แก้ไขเข้า PR เดิม",
                    "ctx": "PowerShell (SSH) · exp/oversample · เจ้าของกิ่ง",
                    "ctx_cls": "",
                },
            ],
            extra_pill="เรียงตามขั้น 5.1 → 5.2 (บันทึก+ปิดแท็บ) → 5.3a ตรวจ 0.854/0.843 ก่อน add → 5.3b commit -m แล้ว push",
        ),
        "ขั้น 5.1 หยุดดู <code>* exp/oversample</code> · 5.2 วางโค้ดแล้วปิดแท็บ · 5.3 รัน <code>python train.py</code> ตรวจ <code>0.854 / 0.843</code> ก่อน <code>git add</code>, <code>git commit -m</code> และ <code>git push</code>",
        tab_cmds={
            0: [("git branch", "teal")],
            1: [],
            2: [("python train.py", "navy"), ("git add train.py result.txt", "teal")],
            3: [('git commit -m "Remove leakage: use class_weight balanced instead of oversampling"', "teal"), ("git push", "amber")],
        },
        ctx_pill="PowerShell (SSH) · exp/oversample · เจ้าของกิ่ง",
        has_ai=False,
        asset_note="lab3-05-check-branch-ssh.png + lab3-05-jl-balanced.png + lab3-05-commit-push-ssh.png",
    ))

    # ------------------------------------------------------------------ 92. LAB 3 Step 6.1 (Inspect new commits/diff FIRST -> then Merge PR!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 6.1", "LAB 3 ขั้นที่ 6.1 · ตรวจ commit และ diff ซ้ำแล้วค่อยกด Merge",
        "ตรวจ commit ใหม่ + <b>Files changed</b> (เก็บภาพหลังแก้) → เลือก <b>Create a merge commit</b> → กด <b>Merge</b>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · ตรวจ commit แก้ไขใหม่ + Files changed ซ้ำ (ก่อนรวม)",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_07_commits",
                    "full": "pr_07_full",
                    "alt": "รายการ commit ใหม่ที่ไหลเข้ามาใน PR เดิม (วงเลข 1) แสดง Remove leakage และผล 0.854 / 0.843",
                },
                {
                    "label": "2 · เลือก Create a merge commit แล้วกด Merge pull request",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_07_merge",
                    "full": "pr_07_full",
                    "alt": "No conflicts with base branch และปุ่มเขียว Merge pull request (วงเลข 2)",
                },
            ],
            extra_pill="ภาพ GitHub จริง (เรียงตามลำดับตรวจก่อนกดรวม) · เก็บภาพ Files changed หลังแก้ก่อนกด Merge · เลข PR และจำนวน commit อาจต่างกัน",
        ),
        "ตรวจ 3 จุดก่อนกดรวม: (1) เปิด <b>Files changed</b> ซ้ำและเก็บภาพหลังแก้ (2) ตอบ/Resolve comment (3) เมนูลูกศรเลือก <b>Create a merge commit</b>",
        ctx_pill="GitHub (เบราว์เซอร์) · ตรวจซ้ำ & Merge · ผู้ตรวจ",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="lab2-pr-07-updated.png (ครอปขยาย · เรียงลำดับตรวจก่อนกดรวม)",
    ))

    # ------------------------------------------------------------------ 93. LAB 3 Step 6.2–6.3 (Confirm merge + Merged + Delete branch)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 6.2–6.3", "LAB 3 ขั้นที่ 6.2–6.3 · Confirm merge & Delete branch",
        "กด <b>Confirm merge</b> → ตรวจสถานะสีม่วง <b>Pull request successfully merged and closed</b> → กด <b>Delete branch</b>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "6.2 ตรวจ Commit message แล้วกด Confirm merge",
                    "tone": "tone-gh",
                    "strips": [
                        ("pr_08_msg", "pr_08_full", "ช่อง Commit message ของการรวม PR (Merge pull request #1 from ...)", "1.1"),
                        ("pr_08_btn", "pr_08_full", "ปุ่มสีเขียว Confirm merge (วงเลข 1)", "1"),
                    ],
                },
                {
                    "label": "6.3 สถานะ Merged สีม่วง และกด Delete branch บน GitHub",
                    "tone": "tone-gh",
                    "light": True,
                    "key": "pr_09_strip",
                    "full": "pr_09_full",
                    "alt": "สถานะ Pull request successfully merged and closed (วงเลข 1) และปุ่ม Delete branch (วงเลข 2)",
                },
            ],
            extra_pill="ภาพ GitHub จริง (ครอปขยาย) · Delete branch ลบเฉพาะบน GitHub ต้องกลับเครื่องสั่ง git pull ต่อ",
        ),
        "สามารถแก้ข้อความ Extended description ให้ระบุรุ่น <code>class_weight=\"balanced\"</code> ได้ — หลังลบป้ายบนเว็บให้กลับเครื่องทำขั้นที่ 7",
        ctx_pill="GitHub (เบราว์เซอร์) · Merge & Delete branch",
        ctx_cls="win-gh",
        has_ai=False,
        asset_note="lab2-pr-08-confirm.png + lab2-pr-09-merged.png (ครอปขยาย)",
    ))

    # ------------------------------------------------------------------ 94. LAB 3 Step 7.1 (Switch main, pull, verify result + 3-merge graph BEFORE delete!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 7.1", "LAB 3 ขั้นที่ 7.1 · กลับ main, pull และตรวจกราฟก่อนลบ",
        "<code>git switch main</code> → <code>git pull</code> → <code>cat result.txt</code> (<code>0.854 / 0.843</code>) → <code>git log --oneline --graph --all</code>",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · สลับ main + git pull (Fast-forward) + cat result.txt",
                    "key": "l3_07_gif_pull",
                    "full": "l3_07_gif_pull_full",
                    "alt": "PowerShell สั่ง git switch main, git pull ได้ Fast-forward และ cat result.txt ได้ 0.854 / 0.843",
                },
                {
                    "label": "2 · ตรวจกราฟ 3 จุดรวม (มี Merge PR + 2 commit ของ exp/oversample)",
                    "key": "l3_07_gif_graph",
                    "full": "l3_07_gif_graph_full",
                    "alt": "PowerShell แสดง git log --oneline --graph --all เห็นจุดรวม PR และประวัติ 2 commit ของ exp/oversample",
                },
            ],
            extra_pill="ภาพจริง PowerShell จาก GIF · ห้ามลบกิ่งก่อนตรวจกราฟ! ขาดจุดรวมหรือเลือก Squash ให้เก็บกิ่งและถามผู้สอนทันที",
        ),
        "จุดตรวจบังคับก่อนลบ: อยู่บน <code>main</code>, มีจุดรวม PR และ 2 commit ของ <code>exp/oversample</code>, ผล <code>0.854 / 0.843</code> (รัน <code>python train.py</code> ยืนยันซ้ำได้)",
        tab_cmds={
            0: [("git switch main", "navy"), ("git pull", "teal"), ("cat result.txt", "amber")],
            1: [("git log --oneline --graph --all", "teal")],
        },
        ctx_pill="PowerShell (SSH) · exp/oversample → main",
        has_ai=False,
        asset_note="source/capture/lab3-07-pull-graph-ssh.gif (frames 36 & 44)",
    ))

    # ------------------------------------------------------------------ 95. LAB 3 Step 7.2 (Delete local branch ONLY AFTER verification!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ขั้นที่ 7.2", "LAB 3 ขั้นที่ 7.2 · ลบกิ่งในเครื่องหลังตรวจผลผ่านแล้ว",
        "ตรวจกราฟ 3 จุดรวมและ <code>0.854 / 0.843</code> ครบแล้ว ค่อยสั่ง <code>git branch -d exp/oversample</code> → <code>status</code>",
        single_shot_stage(
            reg, "l3_07_gif_del",
            "PowerShell สั่ง git branch -d exp/oversample, git branch เหลือเฉพาะ * main และ git status สะอาด",
            full_key="l3_07_gif_del_full",
            extra_pill="ภาพจริง PowerShell จาก GIF · ลบเฉพาะเมื่อขั้นที่ 7.1 ผ่านครบ (ห้ามใช้ -D แม้ Git ไม่ปฏิเสธหากมี upstream)",
        ),
        "หลังลบป้ายในเครื่องแล้ว ตรวจ <code>git branch</code> ให้เหลือเฉพาะ <code>* main</code> และ <code>git status</code> เป็น <code>working tree clean</code>",
        cmds=[("git branch -d exp/oversample", "teal"), ("git status", "navy")],
        ctx_pill="PowerShell (SSH) · main (หลังตรวจผ่าน)",
        has_ai=False,
        asset_note="source/capture/lab3-07-pull-graph-ssh.gif (frame 70)",
    ))

    # ------------------------------------------------------------------ 96. LAB 3 Verify & Troubleshooting (Full-width graph + score tab + troubleshooting tab!)
    slides.append(content_slide(
        g_l3, "LAB 3 · ตรวจผล & แก้ปัญหา", "LAB 3 · กราฟขั้น 7.1 ผลคะแนน และวิธีแก้ปัญหา",
        "ตรวจกราฟขั้น 7.1 ให้ครบ 3 จุดรวมกับ 2 commit ของ PR (ดู <code>* main</code> หลังลบที่หน้า 95) และสลับแท็บดูวิธีแก้ปัญหา",
        frame_switcher_stage(
            reg,
            [
                {
                    "label": "1 · PowerShell (SSH) · กราฟขั้น 7.1 (ก่อนลบในเครื่อง)",
                    "key": "l3_07_gif_graph",
                    "full": "l3_07_gif_graph_full",
                    "alt": "PowerShell (SSH) แสดงกราฟตรวจขั้น 7.1 ก่อนลบกิ่งในเครื่อง เห็นจุดรวม PR fd0acef และสอง commit b569843, 8a0b5c8 ครบ 3 จุดรวม",
                },
                {
                    "label": "2 · PowerShell (SSH) · cat result.txt (0.854 / 0.843)",
                    "key": "l3_07_res_only",
                    "full": "l3_07_res_only",
                    "alt": "PowerShell (SSH) แสดงผล cat result.txt ได้ accuracy = 0.854 และ recall = 0.843",
                },
                {
                    "label": "3 · จุดตรวจจบ Week 03 & แก้ปัญหา",
                    "tone": "tone-jl",
                    "cards": [
                        ("#15803d", "จุดตรวจจบ Week 03", "กราฟขั้น 7.1 มี 3 จุดรวม + 2 commit ของ PR · <code>result.txt</code> = <code>0.854 / 0.843</code> · หลังลบขั้น 7.2 (หน้า 95) เหลือ <code>* main</code> สะอาด (ป้าย <code>origin/exp/oversample</code> เป็นป้ายติดตาม remote)"),
                        ("#c92a2a", "ขาดจุดรวม PR หรือเผลอเลือก Squash", "แม้ Git อาจยอมลบเมื่อมี upstream แต่ให้ <b>เก็บ branch ไว้</b> (ห้ามใช้ <code>-D</code>) และปรึกษาผู้สอนทันที"),
                        ("#6d4bb3", "กด Approve เองไม่ได้ / File Changed / checkpoints", "ซ้อมบัญชีเดียวให้ใช้ปุ่ม <b>Comment</b> · File Changed กด <b>Revert</b> · เจอ <code>.ipynb_checkpoints/</code> ให้หยุดถามผู้สอน"),
                    ],
                },
            ],
            extra_pill="ภาพจริง PowerShell (SSH) · กราฟตรวจขั้น 7.1 ก่อนลบในเครื่อง (ดูผล git branch เหลือ * main หลังลบที่หน้า 95)",
        ),
        "กราฟขั้น 7.1 ยังมีป้าย <code>exp/oversample</code> (ก่อนลบ) คู่กับป้ายติดตาม remote <code>origin/exp/oversample</code> — ดูผลหลังลบที่หน้า 95 แล้วไปตอบพี่เลี้ยงหน้าถัดไป",
        ctx_pill="PowerShell (SSH) · ตรวจผล & แก้ปัญหา LAB 3",
        has_ai=False,
        asset_note="source/capture/lab3-07-pull-graph-ssh.gif (frame 44)",
    ))

    return slides
