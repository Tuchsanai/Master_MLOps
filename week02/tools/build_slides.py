#!/usr/bin/env python3
"""สร้างเด็คสไลด์ทั้งบท Week02_Git_Slides.html

คุณสมบัติหลัก:
  - อ่านภาพใหม่จาก site/assets/ (w02-*.jpg, lab*-ssh.gif และ sprites/*.png) และสื่อ LAB
  - ฝังภาพและ sprite แบบ base64 ครั้งเดียวต่อไฟล์ต้นทางแล้วอ้างซ้ำ · re-encode ภาพหน้าจอ LAB ใหญ่เป็น WebP กว้าง <= 1600 px
  - ดึงคำสั่งภาคทฤษฎีตรงตัวจาก canonical_output.txt (เก็บเลขบรรทัดอ้างอิงเฉพาะในโค้ด/manifest ไม่ฉายขึ้นจอผู้เรียน)
  - ตรวจ I6 บน HTML สุดท้ายว่าภาพและ sprite ทุกชิ้นฝังครบ 1 ครั้งและไม่เรียกเครือข่ายภายนอก
"""
import html as _html
import json
import os
import re
import sys

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from assets_loader import (
    SITE_DIR,
    ROOT_DIR,
    esc,
    canonical_cmd,
    build_sprite_css,
    build_font_css,
    ImageRegistry,
    verify_final_html_i6,
)
import presenter
import first_git, git_sequence, git_basics, git_motion, dev_cases
from styles import BASE_CSS, APP_JS
from scenes_fb import (
    render_stage_badges,
    build_dataset_stage,
    build_scene_f_stage,
    build_w_run_stage,
    build_scene_a_stage,
    build_scene_b_stage,
    build_read_commit_stage,
)
from scenes_dec import (
    build_scene_d_stage,
    build_scene_e_stage,
    build_scene_c_stage,
    build_w_sort_stage,
    build_lab1_exp_stage,
    build_lab2_push_stage,
    build_lab3_step9_stage,
    build_lab3_verify_stage,
    build_lab3_submit_stage,
    build_lab3_cleanup_stage,
    build_closing_answer1_stage,
    build_closing_answer23_stage,
)

OUT_HTML = os.path.join(SITE_DIR, "Week02_Git_Slides.html")
MANIFEST_PATH = os.path.join(TOOLS_DIR, "manifest.json")


# ------------------------------------------------------------------ 1. ลงทะเบียนภาพทั้งหมด (I6)
def register_all_images():
    reg = ImageRegistry()
    # ภาพใหม่จาก image gen ใน site/assets/ (รวม w02-story-problem และ w02-three-problems ที่สร้างแทนภาพตัวเลขเก่า)
    ai_imgs = [
        ("w02_cover",            "git-flow.png"),
        ("w02_div_basics",       "w02-div-basics.jpg"),
        ("w02_div_repro",        "w02-div-repro.jpg"),
        ("w02_div_flow",         "w02-div-flow.jpg"),
        ("w02_div_pointers",     "w02-div-pointers.jpg"),
        ("w02_div_pipeline",     "w02-div-pipeline.jpg"),
        ("w02_div_init",         "w02-div-init.jpg"),
        ("w02_div_labs",         "w02-div-labs.jpg"),
        ("w02_closing",          "w02-closing.jpg"),
        ("w02_story_triage",     "w02-story-triage.jpg"),
        ("w02_story_problem",    "w02-story-problem.jpg"),
        ("w02_three_problems",   "w02-three-problems.jpg"),
        ("w02_distributed_ml",   "w02-distributed-ml.jpg"),
        ("w02_four_factors",     "w02-four-factors.jpg"),
        ("w02_gitignore_filter", "w02-gitignore-filter.jpg"),
    ]
    for k, rel in ai_imgs:
        reg.register(k, rel, max_width=1600, is_ai=True)

    # ภาพ AI เดิมที่ใช้ต่อ (ต้องติดเครดิต "ภาพประกอบสร้างด้วย AI" ทุกหน้า!)
    existing_ai_imgs = [
        ("story_02", "assets/story-02.jpg"),
        ("git_01",   "assets/git-01-pain.jpg"),
        ("git_05",   "assets/git-05-centralized-vs-distributed.jpg"),
        ("git_06",   "assets/git-06-git-origin-timeline.jpg"),
        ("git_07",   "assets/git-07-git-vs-github.jpg"),
        ("git_12",   "assets/git-12-pat-divider.jpg"),
        ("git_13",   "assets/git-13-pat-why.jpg"),
        ("git_14",   "assets/git-14-pat-fine-grained.jpg"),
        ("git_15",   "assets/git-15-pat-dont.jpg"),
    ]
    for k, rel in existing_ai_imgs:
        reg.register(k, rel, max_width=1600, is_ai=True)

    # สื่อ LAB 1-3 (GIF ขั้นคำสั่งจาก PowerShell SSH จริง + ขั้นแก้โค้ดจาก JupyterLab จริงใน capture/ -> site/assets/)
    lab_media = [
        ("lab1_07b_code",  "00_LAB1/images/07b-code.png", False),
        ("lab1_classic",   "00_LAB1/images/classic-story.png", True),
        ("lab1_classic_g", "00_LAB1/images/classic-walkthrough.gif", False),
        ("lab1_a_gif",     "assets/lab1-a-create-repo.gif", False),
        ("lab1_ssh_gif",   "lab1-ssh-login.gif", False),
        ("lab1_e_gif",     "lab1-e-git-config-ssh.gif", False),
        ("lab1_f_gif",     "lab1-f-clone-check-ssh.gif", False),
        ("lab1_x_gif",     "lab1-x-experiments-ssh.gif", False),
        ("lab2_a1_gif",    "lab2-a1-make-data-ssh.gif", False),
        ("lab2_jl_create", "lab2-jl-create-train.gif", False),
        ("lab2_a2_gif",    "lab2-a2-not-reproducible-ssh.gif", False),
        ("lab2_jl_seed",   "lab2-jl-add-seed.gif", False),
        ("lab2_b_gif",     "lab2-b-fixed-seed-ssh.gif", False),
        ("lab2_c_gif",     "lab2-c-status-add-ssh.gif", False),
        ("lab2_d_gif",     "lab2-d-commit-push-ssh.gif", False),
        ("lab3_a_gif",     "lab3-a-gitignore-ssh.gif", False),
        ("lab3_jl_cut",    "lab3-jl-cut-days-late.gif", False),
        ("lab3_b_gif",     "lab3-b-status-diff-ssh.gif", False),
        ("lab3_c_gif",     "lab3-c-diff-log-ssh.gif", False),
        ("lab3_jl_put",    "lab3-jl-put-back.gif", False),
        ("lab3_d_gif",     "lab3-d-commit-push-ssh.gif", False),
    ]
    for k, rel, is_ai in lab_media:
        reg.register(k, rel, max_width=1600, is_ai=is_ai)

    return reg


# ------------------------------------------------------------------ 2. ตัวช่วยสร้างเวทีภาพเต็มจอ / ภาพคู่ / หน้าคั่นเข้ม
def full_img_stage(reg, asset_key, alt, overlays_html="", is_ai=None, has_bare=False, extra_pill=None, clean_white=False, fill_cover=False):
    reg.mark_used(asset_key)
    ai_flag = reg.items[asset_key]["is_ai"] if is_ai is None else is_ai
    cls = "media-stage clean-white" if clean_white else "media-stage"
    img_cls = "stage-img fill-cover" if fill_cover else "stage-img"
    return f"""
    <div class="scene-stage {cls}">
      <img class="{img_cls}" data-asset="{esc(asset_key)}" alt="{esc(alt)}"/>
      {overlays_html}
      {render_stage_badges(has_bare=has_bare, has_ai=ai_flag, extra_pill=extra_pill)}
    </div>
    """


def split_media_stage(reg, left_cfg, right_cfg, extra_pill=None, has_bare=False):
    """วางสื่อ 2 ชิ้นคู่กันบนเวที — คลิกแต่ละกรอบเพื่อขยายเดี่ยวได้"""
    lk, ltitle, ltag, ltag_cls, lwide = left_cfg
    rk, rtitle, rtag, rtag_cls, rwide = right_cfg
    reg.mark_used(lk)
    reg.mark_used(rk)
    l_ai = reg.items[lk]["is_ai"]
    r_ai = reg.items[rk]["is_ai"]
    any_ai = l_ai or r_ai
    l_tag_h = f'<span class="mp-tag {ltag_cls}">{esc(ltag)}</span>' if ltag else ""
    r_tag_h = f'<span class="mp-tag {rtag_cls}">{esc(rtag)}</span>' if rtag else ""
    l_cls = "pane-wide" if lwide else ("pane-narrow" if rwide else "")
    r_cls = "pane-wide" if rwide else ("pane-narrow" if lwide else "")
    return f"""
    <div class="scene-stage media-split">
      <div class="media-pane {l_cls}" data-ai="{"1" if l_ai else "0"}" title="คลิกเพื่อขยายภาพนี้เดี่ยว">
        <div class="mp-hdr"><span>{esc(ltitle)}</span>{l_tag_h}</div>
        <div class="mp-img-box"><img data-asset="{esc(lk)}" alt="{esc(ltitle)}"/></div>
      </div>
      <div class="media-pane {r_cls}" data-ai="{"1" if r_ai else "0"}" title="คลิกเพื่อขยายภาพนี้เดี่ยว">
        <div class="mp-hdr"><span>{esc(rtitle)}</span>{r_tag_h}</div>
        <div class="mp-img-box"><img data-asset="{esc(rk)}" alt="{esc(rtitle)}"/></div>
      </div>
      {render_stage_badges(has_bare=has_bare, has_ai=any_ai, extra_pill=extra_pill)}
    </div>
    """


def media_plus_panel_stage(reg, asset_key, pane_title, pane_tag, panel_html, extra_pill=None, has_bare=False, wide_left=True):
    """วาง GIF/ภาพทางซ้าย (คลิกขยายเดี่ยวได้) คู่แผงคำสั่ง/จุดตรวจทางขวา"""
    reg.mark_used(asset_key)
    is_ai = reg.items[asset_key]["is_ai"]
    tag_h = f'<span class="mp-tag teal">{esc(pane_tag)}</span>' if pane_tag else ""
    l_cls = "pane-wide" if wide_left else ""
    r_cls = "pane-narrow" if wide_left else ""
    return f"""
    <div class="scene-stage media-split">
      <div class="media-pane {l_cls}" data-ai="{"1" if is_ai else "0"}" title="คลิกเพื่อขยายภาพนี้เดี่ยว">
        <div class="mp-hdr"><span>{esc(pane_title)}</span>{tag_h}</div>
        <div class="mp-img-box"><img data-asset="{esc(asset_key)}" alt="{esc(pane_title)}"/></div>
      </div>
      <div class="{r_cls}" style="flex:{'0.88' if wide_left else '1'} 1 0;min-width:0;display:flex;flex-direction:column;gap:12px">
        {panel_html}
      </div>
      {render_stage_badges(has_bare=has_bare, has_ai=is_ai, extra_pill=extra_pill)}
    </div>
    """


def dark_slide(reg, sid, group, badge, asset_key, kicker, title, subtitle, chips=None, is_ai=None, kicker_amber=False, l_ref="-"):
    reg.mark_used(asset_key)
    ai_flag = reg.items[asset_key]["is_ai"] if is_ai is None else is_ai
    chips_html = ""
    if chips:
        chips_html = '<div class="dark-meta">' + "".join(
            f'<span class="dark-chip{" warn" if is_warn else ""}">{txt}</span>' for txt, is_warn in chips
        ) + "</div>"
    ai_html = '<div class="dark-ai-pill">ภาพประกอบสร้างด้วย AI</div>' if ai_flag else ""
    k_cls = "dark-kicker amber" if kicker_amber else "dark-kicker"
    return {
        "kind": "dark",
        "id": sid,
        "group": group,
        "badge": badge,
        "title_plain": _html.unescape(re.sub(r"<[^>]+>", "", title)),
        "images": [reg.items[asset_key]["rel"]],
        "l_ref": l_ref,
        "html_inner": f"""
          <img class="dark-bg" data-asset="{esc(asset_key)}" alt="{esc(badge)}"/>
          <div class="dark-scrim"></div>
          <div class="dark-content">
            <span class="{k_cls}">{esc(kicker)}</span>
            <h1 class="dark-title">{title}</h1>
            <p class="dark-sub">{subtitle}</p>
            {chips_html}
          </div>
          {ai_html}
        """,
    }


def content_slide(sid, group, badge, kicker, title, stage_html, caption,
                  cmd=None, cmd_tone="teal", allow_copy=True, demo_tag=None,
                  lab_link=None, no_zoom=False, images=None, l_ref="-", scene_step=""):
    return {
        "kind": "content",
        "id": sid,
        "group": group,
        "badge": badge,
        "kicker": kicker,
        "title": title,
        "title_plain": _html.unescape(re.sub(r"<[^>]+>", "", title)),
        "stage_html": stage_html,
        "caption": caption,
        "cmd": cmd,
        "cmd_tone": cmd_tone,
        "allow_copy": allow_copy,
        "demo_tag": demo_tag,
        "lab_link": lab_link,
        "no_zoom": no_zoom,
        "images": images or [],
        "l_ref": l_ref,
        "scene_step": scene_step,
    }


# ------------------------------------------------------------------ 3. สร้างรายการสไลด์ทั้งเด็ค
def build_all_slides(reg):
    # ดึงคำสั่งภาคทฤษฎีตรงตัวจาก canonical_output.txt (เฉพาะคำสั่งใน whitelist เท่านั้น!)
    CMD_MAKE_DATA   = canonical_cmd(107, "python make_data.py")   # L107
    CMD_TRAIN_1     = canonical_cmd(110, "python train.py")       # L110
    CMD_TRAIN_2     = canonical_cmd(122, "python train.py")       # L122
    CMD_TRAIN_SEED1 = canonical_cmd(137, "python train.py")       # L137
    CMD_TRAIN_SEED2 = canonical_cmd(148, "python train.py")       # L148
    CMD_STATUS      = canonical_cmd(58,  "git status")            # L58
    CMD_DIFF_STAGED = canonical_cmd(185, "git diff --staged")     # L185
    CMD_ADD_B04     = canonical_cmd(186, "git add ")              # L186
    CMD_COMMIT_C2   = canonical_cmd(219, "git commit ")           # L219
    CMD_PUSH_1      = canonical_cmd(253, "git push")              # L253
    CMD_ADD_B09     = canonical_cmd(329, "git add ")              # L329
    CMD_COMMIT_C3   = canonical_cmd(340, "git commit ")           # L340
    CMD_DIFF_B11    = canonical_cmd(389, "git diff")              # L389
    CMD_ADD_B12     = canonical_cmd(410, "git add ")              # L410
    CMD_COMMIT_C4   = canonical_cmd(439, "git commit ")           # L439
    CMD_TRAIN_B14   = canonical_cmd(465, "python train.py")       # L465
    CMD_ADD_B15     = canonical_cmd(476, "git add ")              # L476
    CMD_COMMIT_C5   = canonical_cmd(477, "git commit ")           # L477
    CMD_PUSH_2      = canonical_cmd(517, "git push")              # L517
    CMD_LOG_ONELINE = "git log --oneline"
    CMD_LOG_1       = canonical_cmd(449, "git log -1")            # L449
    CMD_REMOTE_V    = canonical_cmd(73,  "git remote -v")         # L73
    CMD_PEER_STAT   = canonical_cmd(570, "git status")            # L570
    CMD_FETCH       = canonical_cmd(591, "git fetch")             # L591
    CMD_PULL        = canonical_cmd(622, "git pull")              # L622
    CMD_INIT_DEMO   = "git init"
    CMD_C01_ADD     = canonical_cmd(708, "git add ")              # L708
    CMD_C02_COMMIT  = canonical_cmd(709, "git commit ")           # L709
    CMD_C05_RENAME  = canonical_cmd(731, "git remote rename ")    # L731
    CMD_C06_REMOVE  = canonical_cmd(737, "git remote remove ")    # L737
    CMD_C07_PUSH    = canonical_cmd(746, "git push -u origin main")  # L746
    CMD_C08_BRANCH  = canonical_cmd(750, "git branch -M main")    # L750
    CMD_C09_PUSH    = canonical_cmd(753, "git push -u origin main")  # L753
    CMD_DIFF_H1     = canonical_cmd(488, "git diff HEAD~1 HEAD -- result.txt")  # L488

    slides = []

    # ==============================================================
    # 1. เปิดบท (4 หน้า)
    # ==============================================================
    g_open = "1 · เปิดบทและกรณีศึกษา complaint-urgency"
    slides.append(dark_slide(
        reg, "S01", g_open, "ปก", "w02_cover",
        "06048208 MLOps · Week 02 (Git สัปดาห์ที่ 1 จาก 3)",
        "Git และ GitHub<br>สำหรับงาน ML",
        "จากการเก็บประวัติโค้ดในเครื่อง<br>สู่การส่งงานให้ทีมบน GitHub",
        chips=[
            ("ผศ. ดร.ทัศนัย พลอยสุวรรณ", False),
            ("คณะเทคโนโลยีสารสนเทศ<br>สถาบันเทคโนโลยีพระจอมเกล้าเจ้าคุณทหารลาดกระบัง (KMITL)", False),
        ],
        is_ai=False, l_ref="L4–21",
    ))

    # S02: โจทย์ทีม ML
    ov_triage = (
        '<div class="ov-chip amber" style="left:64px;top:44px">คำร้องเข้าวันละหลายพันเรื่อง (<code>complaints.csv</code>)</div>'
        '<div class="ov-chip navy" style="left:516px;top:520px">โมเดลคัดแยก <code>LogisticRegression</code></div>'
        '<div class="ov-chip red" style="right:68px;top:44px">เคสเร่งด่วน · <code>urgent = 1</code> (23.1%)</div>'
        '<div class="ov-chip teal" style="right:68px;bottom:68px">คิวปกติ · <code>urgent = 0</code></div>'
    )
    slides.append(content_slide(
        "S02", g_open, "โจทย์ ML", "กรณีศึกษาต่อเนื่องทั้งวิชา · complaint-urgency",
        "ทีม ML ต้องสร้างโมเดลคัดแยกคำร้องลูกค้าที่เร่งด่วนให้เจ้าหน้าที่ดูแลก่อน",
        full_img_stage(reg, "w02_story_triage", "ระบบคัดแยกคำร้องเร่งด่วน", overlays_html=ov_triage, is_ai=True, clean_white=True),
        "คุณรับบทนักศึกษาฝึกงานในทีม ML ของร้านค้าออนไลน์ สร้างโมเดลต้นแบบ <code>train.py</code> บน container <code>devtools</code>",
        images=["w02-story-triage.jpg"], l_ref="L107–108",
    ))

    # S03: คำถามพี่เลี้ยง 3 ข้อ (ภาพใหม่ w02-story-problem.jpg ไม่มีตัวเลขเก่า + HTML 0.890 / 0.885)
    ov_prob = (
        '<div class="ov-chip teal"  style="left:416px;top:14px">รอบที่ 1: <code>accuracy = 0.890</code></div>'
        '<div class="ov-chip amber" style="left:724px;top:14px">รอบที่ 2: <code>accuracy = 0.885</code></div>'
        '<div class="ov-chip navy"  style="right:36px;top:116px">1) ตัวเลขไหนคือของจริง?</div>'
        '<div class="ov-chip navy"  style="right:36px;top:186px">2) โค้ดอยู่ที่ไหนนอกจากเครื่องนี้?</div>'
        '<div class="ov-chip red"   style="right:36px;top:256px">3) ถ้า container ถูกลบ เหลืออะไร?</div>'
    )
    slides.append(content_slide(
        "S03", g_open, "คำถาม 3 ข้อ", "ปัญหาตั้งต้นของสัปดาห์นี้ · งานอยู่ในเครื่องเดียว",
        "รันโค้ดเดิมสองครั้งได้ 0.890 กับ 0.885 — พี่เลี้ยงถาม 3 ข้อก่อนนำโมเดลไปใช้ต่อ",
        full_img_stage(reg, "w02_story_problem", "สถานการณ์คำถามพี่เลี้ยง 3 ข้อ", overlays_html=ov_prob, is_ai=True, clean_white=True,
                       extra_pill="ผลรันจริงใน devtools: 0.890 และ 0.885"),
        "(1) <b>ตัวเลขไหนคือของจริง</b> · (2) <b>โค้ดอยู่นอกเครื่องที่ไหน</b> · (3) <b>ถ้าเสีย container จะกู้อะไรคืนได้บ้าง</b>",
        images=["w02-story-problem.jpg"], l_ref="L120, L132",
    ))

    # S04: ข้อมูล complaints.csv (Visual pipeline with envelope + csv + stop sprites)
    slides.append(content_slide(
        "S04", g_open, "ข้อมูล ML", "โครงสร้างข้อมูลกรณีศึกษา · complaints.csv",
        "ข้อมูลคำร้อง <code>complaints.csv</code> มี 2,000 แถวและ 6 feature หลัก (<code>urgent</code> 23.1%)",
        build_dataset_stage(),
        "สร้างจาก <code>make_data.py</code> (seed 2569) เพื่อจำลองการสอน · คอลัมน์ <code>refund_approved</code> ยังไม่ใช้สัปดาห์นี้",
        images=["sprites/envelope.png", "sprites/file_csv.png", "sprites/stop.png"], l_ref="L107–108",
    ))

    # ==============================================================
    # 2. พื้นฐาน Git, GitHub และ PAT (11 หน้า)
    # ==============================================================
    g_basics = "2 · พื้นฐาน Git, GitHub และ PAT"
    slides.append(dark_slide(
        reg, "S05", g_basics, "ตอนที่ 1", "w02_div_basics",
        "ตอนที่ 1 · พื้นฐาน Version Control และความปลอดภัย",
        "พื้นฐาน Git, GitHub และ Personal Access Token",
        "ทำไมต้องเลิกตั้งชื่อไฟล์แบบ <code>train_final_v2.py</code> · Git กับ GitHub ต่างกันอย่างไร · และทำไมต้องใช้ token แทนรหัสผ่าน",
        is_ai=True, l_ref="-",
    ))

    # S06: git-01-pain.jpg (is_ai=True!)
    slides.append(content_slide(
        "S06", g_basics, "พื้นฐาน 1", "ตอนที่ 1 · พื้นฐาน Git และ GitHub",
        "การเก็บรุ่นด้วยชื่อไฟล์ทำให้โฟลเดอร์งาน ML สับสนอย่างรวดเร็ว",
        full_img_stage(reg, "git_01", "ปัญหาการตั้งชื่อไฟล์หลายรุ่น", is_ai=True),
        "<code>train.py</code> → <code>train_v2_fix.py</code> → <code>train_final.py</code> บอกไม่ได้ว่ารุ่นไหนตรงกับตัวเลขที่รายงานพี่เลี้ยง",
        images=["assets/git-01-pain.jpg"], l_ref="-",
    ))

    # S07: 3 ปัญหา (ภาพใหม่ w02-three-problems.jpg ไม่มี 0.905 + HTML labels)
    ov_3p = (
        '<div class="ov-chip navy"  style="left:192px;top:66px">1. ไฟล์ไหนคือรุ่นในรายงาน?</div>'
        '<div class="ov-chip teal"  style="left:584px;top:66px">2. ต่างกันตรงบรรทัดไหน?</div>'
        '<div class="ov-chip amber" style="left:996px;top:66px">3. งานอยู่ในเครื่องเดียว</div>'
    )
    slides.append(content_slide(
        "S07", g_basics, "พื้นฐาน 2", "ตอนที่ 1 · พื้นฐาน Git และ GitHub",
        "3 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์ — และแนวคิดจุดบันทึก (Save Point)",
        full_img_stage(reg, "w02_three_problems", "3 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์", overlays_html=ov_3p, is_ai=True, clean_white=True),
        "Git เก็บประวัติให้เราคง <code>train.py</code> เพียงไฟล์เดียวในโฟลเดอร์ แต่ย้อนเทียบและกู้คืนได้ทุกรุ่น",
        images=["w02-three-problems.jpg"], l_ref="-",
    ))

    basics_existing = [
        ("S08", "พื้นฐาน 3", "git_05", "assets/git-05-centralized-vs-distributed.jpg",
         "Distributed VCS ให้ทุกเครื่องมีประวัติครบและบันทึกงานแบบออฟไลน์ได้",
         "ต่างจากระบบรวมศูนย์ที่การ commit ต้องติดต่อเซิร์ฟเวอร์กลาง (แม้แก้ไฟล์ในเครื่องได้) — Git จึง commit บนเครื่องฝึกได้ทันที"),
        ("S09", "พื้นฐาน 4", "git_06", "assets/git-06-git-origin-timeline.jpg",
         "Linus Torvalds สร้าง Git ในปี 2005 และ GitHub เกิดขึ้นในปี 2008",
         "จากโจทย์พัฒนา Linux kernel สู่เครื่องมือมาตรฐานของระบบนิเวศ DevOps และ MLOps ในปัจจุบัน"),
        ("S10", "พื้นฐาน 5", "git_07", "assets/git-07-git-vs-github.jpg",
         "Git ทำงานในเครื่อง (<code>devtools</code>) ส่วน GitHub คือที่เก็บ repository ปลายทาง",
         "แยกให้ชัด: <b>local</b> อยู่ในเครื่องเรา · <b>remote (<code>origin</code>)</b> คือ repository ปลายทางแบบ private ที่ทีมใช้ร่วมกัน"),
    ]
    for sid, bdg, key, rel, ttl, cap in basics_existing:
        slides.append(content_slide(
            sid, g_basics, bdg, "ตอนที่ 1 · พื้นฐาน Git และ GitHub", ttl,
            full_img_stage(reg, key, ttl, is_ai=True), cap, images=[rel], l_ref="-",
        ))

    # S11: Distributed ML (SHOULD #8: ขยับป้ายล่างทั้ง 3 ลงให้พ้นจุดสาย commit และฐาน GPU และพ้นเครดิต AI)
    ov_dist = (
        '<div class="ov-chip navy"  style="left:542px;top:14px">GitHub · Remote Repository (<code>origin</code>)</div>'
        '<div class="ov-chip teal"  style="left:108px;bottom:14px">แล็ปท็อปนักศึกษา</div>'
        '<div class="ov-chip amber" style="left:548px;bottom:14px">Container <code>devtools</code></div>'
        '<div class="ov-chip navy"  style="left:878px;bottom:14px">เครื่องเทรน GPU ของเพื่อนทีม ML</div>'
    )
    slides.append(content_slide(
        "S11", g_basics, "พื้นฐาน 6", "ตอนที่ 1 · Git ในสภาพแวดล้อม MLOps",
        "งาน ML เทรนข้ามหลายเครื่อง: Git แบบ distributed จึงตอบโจทย์การทำงานเป็นทีม",
        full_img_stage(reg, "w02_distributed_ml", "การทำงานแบบ distributed ในงาน ML", overlays_html=ov_dist, is_ai=True, clean_white=True),
        "ทุกเครื่องเก็บประวัติ commit ได้เองแบบออฟไลน์ แล้วค่อยใช้ <code>git push</code> / <code>git pull</code> แลกเปลี่ยนผ่าน <code>origin</code>",
        images=["w02-distributed-ml.jpg"], l_ref="-",
    ))

    # S12: PAT Sub-divider (is_ai=True!)
    slides.append(dark_slide(
        reg, "S12", g_basics, "PAT", "git_12",
        "ตอนที่ 1 (ต่อ) · การยืนยันตัวตนกับ GitHub",
        "Personal Access Token (PAT)",
        "กุญแจดิจิทัลสำหรับยืนยันตัวตนผ่าน HTTPS แทนรหัสผ่านบัญชี — แยกสิทธิ์และเพิกถอนเฉพาะใบได้",
        is_ai=True, kicker_amber=True, l_ref="-",
    ))

    pat_slides = [
        ("S13", "PAT 1", "git_13", "assets/git-13-pat-why.jpg",
         "ใน LAB นี้ เราใช้ PAT แทนรหัสผ่านบัญชีเมื่อ Git ถาม Password ผ่าน HTTPS",
         "หาก token หลุด เราเพิกถอนเฉพาะใบนั้นได้ทันทีโดยไม่ต้องเปลี่ยนรหัสผ่านหลักของบัญชี GitHub"),
        ("S14", "PAT 2", "git_14", "assets/git-14-pat-fine-grained.jpg",
         "PAT กำหนดขอบเขตความเสี่ยงได้: Fine-grained สำหรับงานจริง vs Classic ใน LAB 1",
         "LAB 1 ใช้ Classic token (<code>devtools-mlops</code>, 30 วัน, สิทธิ์ <code>repo</code>) เพื่อความกระชับ · งานจริงแนะนำ Fine-grained"),
        ("S15", "PAT 3", "git_15", "assets/git-15-pat-dont.jpg",
         "Token มีค่าเท่ารหัสผ่าน — ห้ามทำ 3 อย่างนี้เด็ดขาด",
         "ห้ามแปะใน URL · ห้ามเขียนลงโค้ดหรือ <code>.env</code> · ห้ามเปิดโชว์ระหว่างแชร์หน้าจอ (หลุดให้เพิกถอนทันที)"),
    ]
    for sid, bdg, key, rel, ttl, cap in pat_slides:
        slides.append(content_slide(
            sid, g_basics, bdg, "ตอนที่ 1 · ความปลอดภัยของ PAT", ttl,
            full_img_stage(reg, key, ttl, is_ai=True), cap, images=[rel], l_ref="-",
        ))

    # ==============================================================
    # 3. การเทรนซ้ำให้ได้ผลเดิม (Reproducibility · 8 หน้า)
    # ==============================================================
    g_f = "3 · การเทรนซ้ำให้ได้ผลเดิม (Reproducibility)"
    slides.append(dark_slide(
        reg, "S16", g_f, "ตอนที่ 2", "w02_div_repro",
        "ตอนที่ 2 · Reproducibility ในงาน ML",
        "ทำไมรันโค้ดเดิมแล้ว accuracy เปลี่ยน และล็อกอย่างไร?",
        "ติดตามผลรันจริง <code>0.890</code> → <code>0.885</code> จนล็อกได้ <code>0.880</code> เท่ากันทุกครั้งด้วย <code>random_state=42</code>",
        is_ai=True, l_ref="L106–160",
    ))

    # S17: 4 ปัจจัย
    ov_4f = (
        '<div class="ov-chip navy"  style="left:368px;top:64px">1. โค้ด (<code>train.py</code>) → เก็บด้วย <b>Git</b></div>'
        '<div class="ov-chip teal"  style="left:368px;top:210px">2. ค่าตั้ง / feature → เก็บด้วย <b>Git</b></div>'
        '<div class="ov-chip amber" style="left:368px;top:358px">3. ข้อมูล → <b>DVC</b> (ท้ายเทอม)</div>'
        '<div class="ov-chip green" style="left:368px;top:504px">4. การสุ่ม → ล็อกด้วย <code>random_state=42</code></div>'
        '<div class="ov-chip navy"  style="left:670px;top:118px">โมเดล ML</div>'
        '<div class="ov-chip green" style="right:150px;top:492px">accuracy ที่ทำซ้ำได้</div>'
    )
    slides.append(content_slide(
        "S17", g_f, "4 ปัจจัย", "ตอนที่ 2 · ปัจจัยของผลลัพธ์ในงาน ML",
        "ในงาน ML โค้ดอย่างเดียวไม่พอ — ค่า accuracy ขึ้นอยู่กับ 4 ปัจจัยร่วมกัน",
        full_img_stage(reg, "w02_four_factors", "4 ปัจจัยที่มีผลต่อผลลัพธ์โมเดล ML", overlays_html=ov_4f, is_ai=True, clean_white=True),
        "หากข้อมูล โค้ด ค่าตั้ง หรือการสุ่มเปลี่ยนไปแม้ข้อเดียว ผลวัดอาจต่างกัน — Git ดูแลโค้ดและค่าตั้ง ส่วน <code>random_state</code> ล็อกการสุ่ม",
        images=["w02-four-factors.jpg"], l_ref="-",
    ))

    f_specs = [
        ("S18", "เทรนซ้ำ 1/5", "F01", CMD_MAKE_DATA, "teal",
         "สร้างตารางคำร้องจำลอง 2,000 แถวด้วย <code>python make_data.py</code> (seed 2569)",
         "ได้ <code>complaints.csv</code> ที่มีเคส <code>urgent = 23.1%</code> เหมือนกันทุกเครื่อง · <b class=\"q-ask\">ทาย: ถ้าเพื่อนรัน make_data.py จะได้ข้อมูลชุดเดียวกันไหม</b>",
         "L106–108"),
        ("S19", "เทรนซ้ำ 2/5", "F02", CMD_TRAIN_1, "amber",
         "รัน <code>python train.py</code> รอบแรกโดยยังไม่ตั้ง <code>random_state</code> ได้ <code>0.890</code>",
         "แบ่ง Train 80% / Test 20% แบบสุ่ม ได้ <code>0.890</code> (คำเตือนเก็บไว้แก้ Week 03) · <b class=\"q-ask\">ทาย: รันคำสั่งเดิมอีกครั้งจะได้ 0.890 เท่าเดิมไหม</b>",
         "L109–120"),
        ("S20", "เทรนซ้ำ 3/5", "F03", CMD_TRAIN_2, "amber",
         "รันโค้ดเดิมรอบที่สองได้ <code>0.885</code> — อะไรเปลี่ยนทั้งที่โค้ดและข้อมูลเดิม?",
         "ชุดทดสอบ 400 แถวถูกสุ่มใหม่ในรอบที่สอง คะแนนจึงแกว่งจาก <code>0.890</code> เป็น <code>0.885</code> · <b class=\"q-ask\">ทาย: ต้องแก้ตรงไหนเพื่อให้เทียบโมเดลบนข้อสอบชุดเดียวกันได้</b>",
         "L121–132"),
        ("S21", "เทรนซ้ำ 4/5", "F04", CMD_TRAIN_SEED1, "teal",
         "เพิ่ม <code>random_state=42</code> ใน <code>train_test_split</code> — รอบแรกได้ <code>0.880</code>",
         "เลข <code>42</code> ไม่ได้ทำให้โมเดลเก่งขึ้น แต่ล็อกขอบเขตชุดทดสอบ 400 แถวให้คงที่ · <b class=\"q-ask\">ทาย: ถ้ารันคำสั่งเดิมซ้ำอีกครั้งจะได้ค่าเท่าไร</b>",
         "L134–147"),
        ("S22", "เทรนซ้ำ 5/5", "F05", CMD_TRAIN_SEED2, "teal",
         "รันซ้ำได้ <code>0.880</code> เท่าเดิมและตรวจตรงกับ <code>result.txt</code>",
         "ภายใต้ข้อมูล โค้ด ค่าตั้ง และสภาพแวดล้อมเดิม ผลวัดคงที่พร้อมเก็บลง Git · <b class=\"q-ask\">ทาย: ตอนนี้โค้ดกับผลนี้อยู่ที่ไหนบ้างนอกจากเครื่องเรา</b>",
         "L148–160"),
    ]
    for sid, bdg, fstep, cmd, tone, ttl, cap, lref in f_specs:
        slides.append(content_slide(
            sid, g_f, bdg, f"ตอนที่ 2 · การทำซ้ำได้ของโมเดล ({bdg})", ttl,
            build_scene_f_stage(fstep), cap, cmd=cmd, cmd_tone=tone,
            images=["sprites/laptop.png", "sprites/file_py.png", "sprites/file_csv.png"], l_ref=lref, scene_step=fstep,
        ))

    # S23: Interactive w_run (no internal codes, stops after 2 runs per mode)
    slides.append(content_slide(
        "S23", g_f, "ลองเล่นผลรัน", "กิจกรรมแบบโต้ตอบ · เล่นผลที่บันทึกไว้จริงใน devtools",
        "ลองกดเล่นผลที่บันทึกไว้: เทียบก่อนเปิดและหลังเปิด <code>random_state=42</code>",
        build_w_run_stage(),
        "ปุ่มนี้เล่นค่าจริงจากการรันใน <code>devtools</code> (<code>0.890</code>, <code>0.885</code> และ <code>0.880</code>) ไม่ใช่การสุ่มปลอม",
        no_zoom=True, images=[], l_ref="L120, L132, L147, L158",
    ))

    # ==============================================================
    # 4. สองเส้นทางเริ่ม Repository (init กับ clone · 5 หน้า)
    # ==============================================================
    g_a = "4 · สองเส้นทางเริ่ม Repository (git init กับ git clone)"
    slides.append(dark_slide(
        reg, "S24", g_a, "ตอนที่ 3", "w02_div_flow",
        "ตอนที่ 3 · วงจร 4 พื้นที่ของ Git",
        "ไฟล์ไหนจะตามเราไปอีกเครื่อง?",
        "เริ่มจากสองเส้นทางตั้งต้น (<code>git init</code> vs <code>git clone</code>) แล้วติดตามทุกไฟล์ผ่าน Working Directory → Staging → Local → Remote",
        is_ai=True, l_ref="L26–83",
    ))

    a_specs = [
        ("S25", "เริ่ม repo 1/4", "A01", None, "amber", False, "สาธิตแยก",
         "เส้นทางที่ 1 (สาธิตแยก): มีโค้ด <code>make_data.py</code> และ <code>train.py</code> ในเครื่องอยู่แล้ว",
         "มีตู้ปลายทางว่างรออยู่แต่ยังไม่มีสายเชื่อม · <b class=\"q-ask\">ทาย: ตอนนี้โฟลเดอร์โค้ดในเครื่องเป็น Git repository แล้วหรือยัง</b>",
         "L692–694, L702–705"),
        ("S26", "เริ่ม repo 2/4", "A02", CMD_INIT_DEMO, "amber", True, "สาธิตแยก",
         "สั่ง <code>git init</code> เกิดโฟลเดอร์ <code>.git</code> (จำลองค่าเดิม <code>master</code>) ขึ้น <code>No commits yet</code> และยังไม่ผูก remote",
         "พักตัวอย่างนี้ไว้เชื่อมปลายทางและเปลี่ยนชื่อเป็น <code>main</code> ในตอนสาธิต init · <b class=\"q-ask\">ทาย: หลัง init มีอะไรเพิ่มในโฟลเดอร์ และมีประวัติแล้วหรือยัง</b>",
         "L695–707"),
        ("S27", "เริ่ม repo 3/4", "A03", None, "teal", False, None,
         "เส้นทางที่ 2 (งาน LAB): สร้าง repository บน GitHub พร้อม <code>README.md</code> (C1) ไว้ก่อน",
         "เป็นอีก repository คนละตัวกับตัวอย่างบน ไม่มีสคริปต์ติดมาด้วย · <b class=\"q-ask\">ทาย: ใช้คำสั่งใดดึงทั้งไฟล์และประวัติ C1 ลงเครื่อง</b>",
         "L26–41, L69–72"),
        ("S28", "เริ่ม repo 4/4", "A04", "git clone <url>", "teal", False, None,
         "คำสั่ง <code>git clone</code> ดึง <code>README.md</code>, ประวัติ C1 และผูกชื่อ <code>origin</code> ให้พร้อมอัตโนมัติ",
         "LAB 1 ใช้เส้นทางนี้จึงไม่ต้องสั่ง <code>git init</code> ซ้ำ · <b class=\"q-ask\">ทาย: หลัง clone แล้วในถาด index มีไฟล์อะไรอยู่บ้าง</b>",
         "L43–79"),
    ]
    for sid, bdg, astep, cmd, tone, copy_ok, dtag, ttl, cap, lref in a_specs:
        slides.append(content_slide(
            sid, g_a, bdg, f"ตอนที่ 3 · สองเส้นทางเริ่มต้น ({bdg})", ttl,
            build_scene_a_stage(astep), cap, cmd=cmd, cmd_tone=tone, allow_copy=copy_ok, demo_tag=dtag,
            images=["sprites/laptop.png", "sprites/vault.png", "sprites/file_py.png", "sprites/file_readme.png"], l_ref=lref, scene_step=astep,
        ))

    # ==============================================================
    # 5. ไฟล์เดินทางผ่าน 4 พื้นที่ (17 หน้า — พิกัดคงที่ 0 px)
    # ==============================================================
    g_b = "5 · ไฟล์เดินทางผ่าน 4 พื้นที่ของ Git"
    b_imgs = ["sprites/laptop.png", "sprites/tray.png", "sprites/camera.png", "sprites/album.png", "sprites/vault.png"]
    b_specs = [
        ("S29", "4 พื้นที่ 1/17", "B01", CMD_STATUS, "teal",
         "หลัง <code>git clone</code> เปิดโต๊ะทำงาน: <code>README.md</code> อยู่ในโฟลเดอร์ ถาด index และ C1 ตรงกัน",
         "ทั้ง 4 พื้นที่เริ่มที่ <b>C1</b> (<code>0a2f7fc</code>) สะอาดพร้อมทำงาน · <b class=\"q-ask\">ทาย: ถ้าสร้างไฟล์เทรนเพิ่มในโฟลเดอร์ Git จะเก็บให้อัตโนมัติไหม</b>",
         "L49–66"),
        ("S30", "4 พื้นที่ 2/17", "B02", CMD_STATUS, "amber",
         "หลังรัน <code>make_data.py</code> และ <code>train.py</code> เกิดไฟล์ใหม่ 5 ชื่อใน Working Directory",
         "เกิด <code>make_data.py</code>, <code>train.py</code>, <code>complaints.csv</code>, <code>model.pkl</code>, <code>result.txt</code> · <b class=\"q-ask\">ทาย: ควรส่งทั้ง 5 ไฟล์นี้เข้า Git เลยไหม</b>",
         "L159–175"),
        ("S31", "4 พื้นที่ 3/17", "B03", CMD_DIFF_STAGED, "navy",
         "ส่องถาด Staging Area (index) ก่อนเลือก: มี <code>README.md</code> เดิมอยู่แล้วและ <code>git diff --staged</code> ว่าง",
         "index ไม่ได้ว่างเปล่าหลัง commit — มันถือรายชื่อไฟล์ของรุ่นปัจจุบันรอเราคัดไฟล์ใหม่เพิ่ม · <b class=\"q-ask\">ทาย: รอบแรกควรเลือกไฟล์ใดเข้าถาด</b>",
         "L185–186"),
        ("S32", "4 พื้นที่ 4/17", "B04", CMD_ADD_B04, "teal",
         "เราเลือกสองสคริปต์เข้า index ด้วย <code>git add</code> โดยไม่แตะไฟล์อื่น",
         "สองสคริปต์ถูกคัดลอกเข้าถาด (<code>A</code>) ร่วมกับ <code>README.md</code> เดิม · <b class=\"q-ask\">ทาย: ถ้า commit ตอนนี้ ภาพถ่ายจะมีไฟล์ใดบ้าง รวม README.md ด้วยไหม</b>",
         "L186–201"),
        ("S33", "4 พื้นที่ 5/17", "B05", CMD_COMMIT_C2, "amber",
         "คำสั่ง <code>git commit</code> ถ่ายภาพชุดไฟล์ในถาดเป็นรุ่น <code>c71c7b3</code> ในเครื่อง",
         "เกิดภาพถ่าย <b>C2</b> (<code>c71c7b3</code>) นำ <code>origin/main</code> 1 commit และถาดยังครบ 3 ไฟล์ · <b class=\"q-ask\">ทาย: ถ้าเพื่อน clone ตอนนี้ จะได้ไฟล์อะไรบ้าง</b>",
         "L219–252"),
        ("S34", "4 พื้นที่ 6/17", "B06", CMD_PUSH_1, "teal",
         "คำสั่ง <code>git push</code> ส่งรุ่น <code>c71c7b3</code> ขึ้นปลายทางให้ตรงกับเครื่อง",
         "ปลายทางรับ <b>C2</b> ครบ 3 ไฟล์ และ <code>origin/main</code> เลื่อนตามมาทัน · <b class=\"q-ask\">ทาย: อีก 3 ไฟล์ที่ยังเป็น ?? หายไปหรือขึ้นปลายทางไหม</b>",
         "L253–276"),
        ("S35", "4 พื้นที่ 7/17", "B07", "git clone <url>", "teal",
         "เพื่อนทีม ML บนเครื่อง GPU ใช้ <code>git clone</code> ตอน C2 ได้เฉพาะ 3 ไฟล์ที่ส่งไว้",
         "เพื่อนได้ <code>README.md</code>, <code>make_data.py</code>, <code>train.py</code> โต๊ะนักศึกษายังอยู่ที่เดิม · <b class=\"q-ask\">ทาย: เพื่อนมี complaints.csv หรือ result.txt ไหม</b>",
         "L278–298"),
        ("S36", "4 พื้นที่ 8/17", "B08", CMD_STATUS, "navy",
         "สร้าง <code>.gitignore</code> — <code>git status</code> ซ่อน <code>complaints.csv</code> กับ <code>model.pkl</code> ออกจากรายการทันที",
         "ไฟล์ข้อมูลและโมเดลยังอยู่ในโฟลเดอร์เครื่องเราแต่ถูกกันไม่ให้เข้า Git · <b class=\"q-ask\">ทาย: กฎ .gitignore กับ result.txt ที่ยังเป็น ?? ควร add เข้า Git ไหม</b>",
         "L305–318"),
        ("S37", "4 พื้นที่ 9/17", "B09", CMD_ADD_B09, "teal",
         "คำสั่ง <code>git add .gitignore result.txt</code> เพิ่มสองไฟล์ใหม่เข้าถาดรวมเป็น 5 ไฟล์",
         "ในถาดมี <code>.gitignore</code> และ <code>result.txt</code> (<code>A</code>) รวมกับ 3 ไฟล์เดิม · <b class=\"q-ask\">ทาย: เมื่อ commit รอบนี้ CSV กับโมเดลจะติดเข้าภาพถ่ายไหม</b>",
         "L329–339"),
        ("S38", "4 พื้นที่ 10/17", "B10", CMD_COMMIT_C3, "amber",
         "คำสั่ง <code>git commit</code> สร้าง <b>C3</b> (<code>da3d5ae</code>) เก็บกฎกันไฟล์คู่ผลฐาน <code>0.880</code>",
         "ตอนนี้ขึ้น <code>ahead by 1 commit</code> และ working tree สะอาด (ยังไม่ push) · <b class=\"q-ask\">ทาย: บนปลายทางมี .gitignore กับ result.txt แล้วหรือยัง</b>",
         "L340–363"),
        ("S39", "4 พื้นที่ 11/17", "B11", CMD_DIFF_B11, "amber",
         "ตัด <code>days_late</code> แล้วเทรนได้ <code>0.858</code> — <code>git diff</code> ชี้บรรทัดที่เปลี่ยนทั้ง 2 ไฟล์ทันที",
         "ที่ <code>HEAD=C3</code> คำสั่ง <code>git diff</code> เทียบถาด index กับโฟลเดอร์งาน (<code> M</code>) · <b class=\"q-ask\">ทาย: หลังสั่ง git add แล้ว git diff เฉย ๆ จะยังแสดงอะไรไหม</b>",
         "L365–376, L382–409"),
        ("S40", "4 พื้นที่ 12/17", "B12", CMD_ADD_B12, "teal",
         "สั่ง <code>git add train.py result.txt</code> — <code>git diff</code> ว่าง แต่ <code>git diff --staged</code> เห็นส่วนต่าง",
         "รุ่นที่แก้ (<code>M </code>) เข้าไปรอในถาด index แล้ว · <b class=\"q-ask\">ทาย: ถ้า commit รอบนี้โดยยังไม่ push จะนำ origin/main กี่ commit</b>",
         "L410–438"),
        ("S41", "4 พื้นที่ 13/17", "B13", CMD_COMMIT_C4, "amber",
         "คำสั่ง <code>git commit</code> บันทึกการทดลอง <b>C4</b> (<code>ef030d6</code>) นำ <code>origin/main</code> 2 commits",
         "ตรวจ <code>git log -1</code> ยืนยัน <code>HEAD=C4</code> แล้วเทียบ <code>HEAD~1 HEAD</code> · <b class=\"q-ask\">ทาย: ทำไมจึงควรเก็บการทดลองที่ผลลดลงไว้ในประวัติ</b>",
         "L439–462"),
        ("S42", "4 พื้นที่ 14/17", "B14", CMD_TRAIN_B14, "amber",
         "ใส่ <code>days_late</code> กลับแล้วเทรนใหม่ได้ <code>0.880</code> — <code>HEAD</code> ยังอยู่ที่ C4 จนกว่าจะ commit",
         "ไฟล์ในโฟลเดอร์เปลี่ยนเป็น <code> M</code> อีกรอบแต่ประวัติยังหยุดที่ C4 · <b class=\"q-ask\">ทาย: ตอนนี้ค่าใน result.txt บนโต๊ะกับใน C4 ตรงกันไหม</b>",
         "L464–475"),
        ("S43", "4 พื้นที่ 15/17", "B15", CMD_ADD_B15, "teal",
         "สั่ง <code>git add train.py result.txt</code> เตรียมบันทึกการคืนค่าฐาน <code>0.880</code>",
         "สองไฟล์ที่คืนค่าเข้าถาด index (<code>M </code>) พร้อมถ่ายภาพรุ่นใหม่ · <b class=\"q-ask\">ทาย: หลัง commit รอบนี้จะนำ origin/main กี่ commit</b>",
         "L476"),
        ("S44", "4 พื้นที่ 16/17", "B16", CMD_COMMIT_C5, "amber",
         "คำสั่ง <code>git commit</code> สร้าง <b>C5</b> (<code>35cc479</code>) นำ <code>origin/main</code> 3 commits และผลกลับเป็น <code>0.880</code>",
         "คราวนี้ <code>git diff HEAD~1 HEAD -- result.txt</code> แสดง <code>0.858 → 0.880</code> · <b class=\"q-ask\">ทาย: ถ้าสั่ง git push ตอนนี้จะส่งกี่ commit ขึ้นปลายทาง</b>",
         "L477–495"),
        ("S45", "4 พื้นที่ 17/17", "B17", CMD_PUSH_2, "teal",
         "คำสั่ง <code>git push</code> ครั้งที่สองส่ง C3–C5 ขึ้นปลายทางครบ 5 commit 5 ไฟล์",
         "ปลายทางอัปเดตเป็น <b>C5</b> (<code>35cc479</code>) ครบ 5 ไฟล์ ส่วนไฟล์ <code>!!</code> ยังอยู่ในเครื่อง · <b class=\"q-ask\">ทาย: เพื่อนที่ดึงรุ่น C5 ไปจะรัน train.py ได้ทันทีไหม</b>",
         "L517–527"),
    ]
    for sid, bdg, bstep, cmd, tone, ttl, cap, lref in b_specs:
        allow_cp = not ("<" in cmd)
        imgs = b_imgs + (["sprites/gpu.png"] if bstep == "B07" else [])
        slides.append(content_slide(
            sid, g_b, bdg, f"ตอนที่ 3 · การเดินทางของไฟล์ ({bdg})", ttl,
            build_scene_b_stage(bstep), cap, cmd=cmd, cmd_tone=tone, allow_copy=allow_cp,
            images=imgs, l_ref=lref, scene_step=bstep,
        ))

    # ==============================================================
    # 6. อ่านโครงสร้าง Commit (2 หน้า)
    # ==============================================================
    g_rc = "6 · อ่านสายประวัติและโครงสร้าง Commit"
    slides.append(content_slide(
        "S46", g_rc, "อ่าน Commit 1", "โครงสร้างประวัติใน Local Repo (.git)",
        "ประวัติสายเดียวในบทนี้ไล่จากลูกกลับไปหา <code>parent</code> จนถึง commit แรก",
        build_read_commit_stage("RC01"),
        "อ่านย้อนจาก <code>HEAD</code> (C5 <code>35cc479</code>) ลงถึง C1 (<code>0a2f7fc</code>) ด้วย <code>git log --oneline</code> · <b class=\"q-ask\">ทาย: ทำไม C1 จึงไม่มี commit ก่อนหน้า</b>",
        cmd=CMD_LOG_ONELINE, cmd_tone="navy", images=["sprites/album.png"], l_ref="L522–527", scene_step="RC01",
    ))
    slides.append(content_slide(
        "S47", g_rc, "อ่าน Commit 2", "อ่านรายละเอียดของ 1 Commit ด้วย git log -1",
        "เปิดดูรายละเอียด 1 commit ด้วย <code>git log -1</code> เห็นรหัส SHA-1, ผู้บันทึก, เวลา และข้อความ",
        build_read_commit_stage("RC02"),
        "C3 และ C5 มีไฟล์ทั้ง 5 ใบเหมือนกัน แต่ประวัติยังเก็บร่องรอยการทดลอง C4 (<code>0.858</code>) ไว้ให้สืบย้อนสาเหตุได้เสมอ",
        cmd=CMD_LOG_1, cmd_tone="navy", images=["sprites/camera.png"], l_ref="L449–454", scene_step="RC02",
    ))

    # ==============================================================
    # 7. จับตาป้าย main กับ origin/main (10 หน้า)
    # ==============================================================
    g_d = "7 · จับตาป้าย main กับ origin/main"
    slides.append(dark_slide(
        reg, "S48", g_d, "ตอนที่ 4", "w02_div_pointers",
        "ตอนที่ 4 · ดูเหตุการณ์เดิมตั้งแต่จบ LAB 2 ผ่านป้ายชี้",
        "จับตาป้าย <code>main</code> กับที่คั่น <code>origin/main</code>",
        "เทียบ 3 ตำแหน่งพร้อมกันทุกจังหวะ: <b>main ในเครื่อง / origin/main ในเครื่อง / main ปลายทาง</b> — แล้วสลับไปดูเครื่องเพื่อนทีม ML",
        is_ai=True, l_ref="L256–651",
    ))

    d_specs = [
        ("S49", "ป้ายชี้ 1/9", "D01", CMD_LOG_ONELINE, "navy", False,
         "ดูเหตุการณ์เดิมตั้งแต่จบ LAB 2: ทั้งสองเครื่องเริ่มตรงกันที่ <b>C2</b> (2 / 2 / 2)",
         "แยกธง <code>HEAD → main</code> ออกจากที่คั่น <code>origin/main</code> (นักศึกษายังมีไฟล์ untracked 3 ไฟล์) · <b class=\"q-ask\">ทาย: ถ้า commit ใหม่ ป้ายตัวไหนจะขยับ</b>",
         "L224–265"),
        ("S50", "ป้ายชี้ 2/9", "D02", CMD_COMMIT_C3, "amber", False,
         "นักศึกษา commit <b>C3</b> (<code>da3d5ae</code>) — <code>git status</code> ขึ้น <code>ahead by 1 commit</code>",
         "เก็บ <code>.gitignore</code> และผลฐาน <code>0.880</code> ในเครื่องแล้ว · <b class=\"q-ask\">ทาย: ทำไมที่คั่น origin/main จึงยังไม่เลื่อนตามไป C3</b>",
         "L340–356"),
        ("S51", "ป้ายชี้ 3/9", "D03", CMD_COMMIT_C4, "navy", False,
         "เมื่อ commit ใหม่ในเครื่อง ป้าย <code>main</code> ขยับไป C4 แต่ที่คั่น <code>origin/main</code> อยู่ที่เดิม",
         "ตอนนี้ <b>main</b> อยู่ C4 นำ <code>origin/main</code> ที่ C2 อยู่ 2 commit จึงเห็น <code>ahead by 2 commits</code> · <b class=\"q-ask\">ทาย: ถ้า commit C5 เพิ่มก่อน push ค่านี้จะเป็นเท่าไร</b>",
         "L439–448"),
        ("S52", "ป้ายชี้ 4/9", "D04", CMD_COMMIT_C5, "amber", False,
         "นักศึกษา commit <b>C5</b> คืน <code>days_late</code> — <code>git status</code> ขึ้น <code>ahead by 3 commits</code>",
         "ทั้ง C3–C5 ยังอยู่เฉพาะในเครื่องนักศึกษา ที่คั่นและปลายทางยังอยู่ที่ C2 · <b class=\"q-ask\">ทาย: ต้องใช้คำสั่งใดส่งทั้ง 3 commit ขึ้นปลายทาง</b>",
         "L477–487"),
        ("S53", "ป้ายชี้ 5/9", "D05", CMD_PUSH_2, "teal", False,
         "หลัง <code>git push</code> ครั้งที่สอง ที่คั่น <code>origin/main</code> เลื่อนตามมาทัน C5",
         "หลัง push ป้ายทั้งสามชี้ C5 จึงขึ้น <code>up to date</code> แล้ว ส่วนเครื่องเพื่อนยังอยู่ C2",
         "L517–527"),
        ("S54", "ป้ายชี้ 6/9", "D06", CMD_PEER_STAT, "amber", True,
         "สลับมุมมองไปเครื่องเพื่อนทีม ML (GPU) โดยยังไม่ออกคำสั่งรับงาน: ป้ายเป็น 2 / 2 / 5",
         "ปลายทางไป C5 แล้วแต่เครื่องเพื่อนยังไม่เคยติดต่อเพิ่ม · <b class=\"q-ask\">ทาย: ถ้ารัน git status บนเครื่องเพื่อนตอนนี้ จะขึ้น behind 3 หรือ up to date</b>",
         "L568–575"),
        ("S55", "ป้ายชี้ 7/9", "D07", CMD_PEER_STAT, "navy", True,
         "เฉลย: เพื่อนเห็น <code>up to date</code> เพราะ <code>git status</code> เทียบกับที่คั่นในเครื่อง ไม่ได้ต่อเน็ต",
         "<code>origin/main</code> เก็บค่าจากครั้งที่อัปเดตล่าสุด (ทำงานในเครื่องแบบออฟไลน์) · <b class=\"q-ask\">ทาย: ถ้า git fetch แล้วไฟล์ใหม่จะมาเลยไหม</b>",
         "L570–574"),
        ("S56", "ป้ายชี้ 8/9", "D08", CMD_FETCH, "teal", True,
         "หลัง <code>git fetch</code> ป้ายเป็น 2 / 5 / 5 ขึ้น <code>behind by 3 commits</code> โดยโฟลเดอร์งานยัง 3 ไฟล์เดิม",
         "<code>git fetch</code> อัปเดตเฉพาะที่คั่น <code>origin/main</code> ใน <code>.git</code> โดยยังไม่แตะไฟล์ในโฟลเดอร์งาน · <b class=\"q-ask\">ทาย: ใช้คำสั่งใดนำไฟล์ใหม่มาใช้</b>",
         "L590–600"),
        ("S57", "ป้ายชี้ 9/9", "D09", CMD_PULL, "teal", True,
         "หลัง <code>git pull</code> แบบ Fast-forward ป้ายเป็น 5 / 5 / 5 และได้ <code>.gitignore</code> กับ <code>result.txt</code>",
         "เลื่อน <code>main</code> ตามมา C5 โดยไม่มี commit ที่ 6 และเพิ่ม 2 ไฟล์ในโฟลเดอร์ · <b class=\"q-ask\">ทาย: ตอนนี้เพื่อนรัน python train.py ได้ทันทีเลยไหม</b>",
         "L621–651"),
    ]
    for sid, bdg, dstep, cmd, tone, peer, ttl, cap, lref in d_specs:
        imgs = ["sprites/vault.png", "sprites/gpu.png" if peer else "sprites/laptop.png", "sprites/flag.png", "sprites/bookmark.png"]
        slides.append(content_slide(
            sid, g_d, bdg, f"ตอนที่ 4 · จับตาป้าย main กับ origin/main ({bdg})", ttl,
            build_scene_d_stage(dstep), cap, cmd=cmd, cmd_tone=tone, images=imgs, l_ref=lref, scene_step=dstep,
        ))

    # ==============================================================
    # 8. ท่อ 4 พื้นที่และสูตร git pull (9 หน้า — ตัด E.09 แล้ว)
    # ==============================================================
    g_e = "8 · ท่อ 4 พื้นที่และสูตร git pull"
    slides.append(dark_slide(
        reg, "S58", g_e, "ตอนที่ 5", "w02_div_pipeline",
        "ตอนที่ 5 · ทบทวนขอบเขตคำสั่งบนภาพท่อเดียว",
        "ท่อ 4 พื้นที่: <code>add</code>, <code>commit</code>, <code>push</code>, <code>fetch</code> และ <code>pull</code>",
        "เห็นชัดว่าแต่ละคำสั่งวิ่งผ่านพื้นที่ไหน หยุดตรงไหน และทำไม <code>git pull</code> จึงแยกเป็น 2 ขั้นตอน",
        is_ai=True, l_ref="L163–651",
    ))

    e_imgs = ["sprites/laptop.png", "sprites/tray.png", "sprites/camera.png", "sprites/album.png", "sprites/vault.png"]
    e_specs = [
        ("S59", "ท่อ 4 พื้นที่ 1/8", "E01", CMD_STATUS, "amber", None,
         "เปิดพื้นที่ที่ 1 — Working Directory: ก่อน add ที่ C1 มีไฟล์ใหม่ 5 ไฟล์",
         "การเปิดทีละพื้นที่คือการเผยส่วนของภาพ — พื้นที่ทั้งสี่มีอยู่แล้วใน repo · <b class=\"q-ask\">ทาย: ถ้ายังไม่ add/commit ประวัติใน .git เปลี่ยนไหม</b>",
         "L163–175"),
        ("S60", "ท่อ 4 พื้นที่ 2/8", "E02", CMD_ADD_B04, "teal", None,
         "เปิดพื้นที่ที่ 2 — Staging Area (index) และท่อ <code>git add</code> คัดสองสคริปต์เข้าถาด",
         "<code>git add</code> ทำงานระหว่าง Working Directory → Staging Area เท่านั้น · <b class=\"q-ask\">ทาย: ไฟล์ที่ add แล้วถูกบันทึกเป็น commit หรือยัง</b>",
         "L186–201"),
        ("S61", "ท่อ 4 พื้นที่ 3/8", "E03", CMD_COMMIT_C2, "amber", None,
         "เปิดพื้นที่ที่ 3 — Local Repository และท่อ <code>git commit</code> ถ่ายภาพเกิด C2",
         "ได้ 2 สคริปต์ใน C2 ส่วน 3 ไฟล์ที่เหลือยัง <code>??</code> ในโฟลเดอร์งาน · <b class=\"q-ask\">ทาย: ขั้นตอนนี้ต้องเชื่อมต่ออินเทอร์เน็ตไหม</b>",
         "L219–235"),
        ("S62", "ท่อ 4 พื้นที่ 4/8", "E04", CMD_REMOTE_V, "navy", None,
         "เปิดพื้นที่ที่ 4 — Remote (<code>origin</code>) ที่ยังอยู่ที่ C1 ก่อนเปิดท่อส่งออก",
         "แม้ในเครื่องจะมี C2 แล้ว แต่ปลายทางยังเป็น C1 จนกว่าจะสั่งส่ง · <b class=\"q-ask\">ทาย: คำสั่งใดเชื่อมท่อจาก Local Repo ออกไป Remote</b>",
         "L73–75"),
        ("S63", "ท่อ 4 พื้นที่ 5/8", "E05", CMD_PUSH_1, "teal", None,
         "เปิดท่อบน <code>git push</code> ส่งประวัติ C1 → C2 จากเครื่องขึ้น Remote",
         "ครบขาส่งออกทั้ง 3 ท่อ: <code>add</code> → <code>commit</code> → <code>push</code> · <b class=\"q-ask\">ทาย: แล้วขากลับ ถ้าเพื่อนอยากดูประวัติใหม่โดยไม่แตะไฟล์งานใช้คำสั่งใด</b>",
         "L253–263"),
        ("S64", "ท่อ 4 พื้นที่ 6/8", "E06", CMD_FETCH, "navy", None,
         "เปิดท่อล่างฝั่งเพื่อน — <code>git fetch</code> ดึง C3–C5 มาหยุดแค่ Local Repository",
         "อัปเดตเฉพาะที่คั่น <code>origin/main</code> ปลอดภัย ไม่แตะ index หรือโฟลเดอร์งาน · <b class=\"q-ask\">ทาย: ถ้าอยากให้ไฟล์ใหม่มาโผล่ในโฟลเดอร์ต้องใช้ท่อไหน</b>",
         "L591–600"),
        ("S65", "ท่อ 4 พื้นที่ 7/8", "E07", CMD_PULL, "teal", None,
         "เปิดท่อล่าง <code>git pull</code> สองช่วง: Remote → ที่คั่น แล้วเลื่อน main → index → โฟลเดอร์งาน",
         "ทวนตั้งแต่ก่อน <code>fetch</code> แล้วรวมเข้า <code>main</code> แบบ Fast-forward เพิ่ม <code>.gitignore</code> และ <code>result.txt</code> · <b class=\"q-ask\">ทาย: git pull ประกอบด้วย 2 คำสั่งย่อยใด</b>",
         "L622–651"),
        ("S66", "ท่อ 4 พื้นที่ 8/8", "E08", None, "teal", None,
         "สูตรสำคัญ: <code>git pull = git fetch</code> + รวมเข้า <code>main</code> แบบ Fast-forward",
         "สัปดาห์นี้ทำงานบนสายเดียวจึงรวมเข้า <code>main</code> แบบ Fast-forward อัตโนมัติ (การแตกสาขาและรวมแบบ 3-way เรียน Week 03)",
         "L596–629"),
    ]
    for sid, bdg, estep, cmd, tone, dtag, ttl, cap, lref in e_specs:
        imgs = [] if estep == "E08" else (e_imgs + (["sprites/gpu.png"] if estep in ("E06", "E07") else []))
        slides.append(content_slide(
            sid, g_e, bdg, f"ตอนที่ 5 · ท่อ 4 พื้นที่ ({bdg})", ttl,
            build_scene_e_stage(estep), cap, cmd=cmd, cmd_tone=tone, demo_tag=dtag,
            images=imgs, l_ref=lref, scene_step=estep,
        ))

    # ==============================================================
    # 9. สาธิตแยก: git init และคำสั่ง remote (10 หน้า)
    # ==============================================================
    g_c = "9 · สาธิตแยก: git init และคำสั่ง remote"
    slides.append(dark_slide(
        reg, "S67", g_c, "ตอนที่ 6", "w02_div_init",
        "ตอนที่ 6 · สาธิตแยก (ไม่ทำใน LAB)",
        "ถ้าเริ่มจากโค้ดในเครื่องก่อน จะส่งขึ้นปลายทางอย่างไร?",
        "กลับสู่โฟลเดอร์สาธิตแยกที่เริ่มจาก <code>git init</code> — ฝึกผูกชื่อ remote, เปลี่ยน <code>master</code> → <code>main</code> และ <code>push -u</code>",
        chips=[("สาธิตแยก · ไม่ทำใน LAB", True), ("ตัวอย่างแยกจากสายงาน LAB", False)],
        is_ai=True, kicker_amber=True, l_ref="L695–764",
    ))

    c_imgs = ["sprites/laptop.png", "sprites/album.png", "sprites/vault.png"]
    c_specs = [
        ("S68", "สาธิต init 1/9", "C01", CMD_C01_ADD, "teal", True,
         "ต่อจากขั้น <code>git init</code>: เลือก <code>make_data.py</code> และ <code>train.py</code> เข้าถาด",
         "โฟลเดอร์นี้มีเพียงสองสคริปต์และยังขึ้น <code>No commits yet</code> · <b class=\"q-ask\">ทาย: ตอนนี้มี commit แรกเกิดขึ้นหรือยัง</b>",
         "L697–708"),
        ("S69", "สาธิต init 2/9", "C02", CMD_C02_COMMIT, "amber", True,
         "สร้าง commit แรก <code>10b193c</code> แล้วตรวจ <code>git remote -v</code> พบว่ายังว่างเปล่า",
         "repo ที่เริ่มจาก <code>git init</code> ยังไม่รู้จักปลายทางใด ๆ · <b class=\"q-ask\">ทาย: ต้องใช้คำสั่งใดเพื่อตั้งชื่อเล่น origin ชี้ไปปลายทาง</b>",
         "L709–720"),
        ("S70", "สาธิต init 3/9", "C03", "git remote add origin <url>", "teal", False,
         "ผูกปลายทางด้วย <code>git remote add origin &lt;url&gt;</code> — <code>remote -v</code> เห็นทั้ง fetch และ push",
         "เป็นการบันทึกค่าตั้งในเครื่องเท่านั้น (ไม่ได้ต่อเน็ต) · <b class=\"q-ask\">ทาย: คำสั่งนี้ส่ง commit 10b193c ขึ้นปลายทางแล้วหรือยัง</b>",
         "L721–724"),
        ("S71", "สาธิต init 4/9", "C04", CMD_REMOTE_V, "navy", True,
         "สภาพตัวอย่างมีป้ายชื่อเสริม <code>backup</code> ผูกไว้คู่กับ <code>origin</code> — ตรวจด้วย <code>git remote -v</code>",
         "ชื่อ remote เป็นเพียงป้ายชื่อเล่นในเครื่องที่เสียบกับ URL ปลายทาง · <b class=\"q-ask\">ทาย: ตอนนี้มีตู้ปลายทางกี่ตู้ และมีป้ายชื่อในเครื่องกี่ชื่อ</b>",
         "L726–730"),
        ("S72", "สาธิต init 5/9", "C05", CMD_C05_RENAME, "navy", True,
         "เปลี่ยนชื่อป้ายเสริมด้วย <code>git remote rename backup upstream</code> โดย <code>origin</code> คงเดิม",
         "คำสั่ง <code>rename</code> แก้เฉพาะชื่อเรียกในเครื่อง · <b class=\"q-ask\">ทาย: การเปลี่ยนชื่อนี้ไปแก้ชื่อ repository บน GitHub ด้วยไหม</b>",
         "L731–736"),
        ("S73", "สาธิต init 6/9", "C06", CMD_C06_REMOVE, "navy", True,
         "ถอดป้ายเสริมด้วย <code>git remote remove upstream</code> — เหลือเฉพาะ <code>origin</code> และสาขา <code>master</code>",
         "ในเครื่องมีสาขา <code>master</code> (<code>10b193c</code>) และปลายทางยังว่าง · <b class=\"q-ask\">ทาย: ถ้าสั่ง git push -u origin main ตอนนี้จะสำเร็จไหม</b>",
         "L737–740"),
        ("S74", "สาธิต init 7/9", "C07", CMD_C07_PUSH, "red", True,
         "ส่งไม่ผ่าน! <code>error: src refspec main does not match any</code> เพราะในเครื่องไม่มี <code>main</code>",
         "ในเครื่องมีเฉพาะสาขา <code>master</code> จึงส่งชื่อ <code>main</code> ไม่ได้ · <b class=\"q-ask\">ทาย: ต้องเปลี่ยนชื่อสาขาในเครื่องด้วยคำสั่งใด</b>",
         "L745–749"),
        ("S75", "สาธิต init 8/9", "C08", CMD_C08_BRANCH, "amber", True,
         "เปลี่ยนชื่อสาขาในเครื่องจาก <code>master</code> เป็น <code>main</code> ด้วย <code>git branch -M main</code>",
         "ในรีโปสาธิตทราบว่ามีเพียง <code>master</code> (<code>git status</code> ดูสาขาปัจจุบัน) · ระวัง <code>-M</code> บังคับแทนที่ <code>main</code> เดิมได้ ไม่แน่ใจให้หยุด · <code>clone</code> ข้ามได้",
         "L750–752"),
        ("S76", "สาธิต init 9/9", "C09", CMD_C09_PUSH, "teal", True,
         "ส่งสำเร็จด้วย <code>git push -u origin main</code> — ผูกติดตาม <code>origin/main</code> เรียบร้อย",
         "ยืนยันชื่อสาขาปลายทางด้วย <code>git branch -r</code> และ <code>git log --oneline</code> · <b class=\"q-ask\">ทาย: ครั้งต่อไปต้องพิมพ์ -u origin main ซ้ำอีกไหม</b>",
         "L753–764"),
    ]
    for sid, bdg, cstep, cmd, tone, copy_ok, ttl, cap, lref in c_specs:
        imgs = c_imgs + (["sprites/stop.png"] if cstep == "C07" else [])
        slides.append(content_slide(
            sid, g_c, bdg, f"ตอนที่ 6 · เส้นทาง git init + remote ({bdg})", ttl,
            build_scene_c_stage(cstep), cap, cmd=cmd, cmd_tone=tone, allow_copy=copy_ok,
            demo_tag="สาธิตแยก · ไม่ทำใน LAB", images=imgs, l_ref=lref, scene_step=cstep,
        ))

    # ==============================================================
    # 10. .gitignore และคัดแยกไฟล์ในงาน ML (3 หน้า)
    # ==============================================================
    g_ign = "10 · คัดแยกไฟล์และ .gitignore ในงาน ML"
    slides.append(content_slide(
        "S77", g_ign, "คัดไฟล์", "LAB 3 · แนวทางเลือกไฟล์เข้า Git ในงาน ML",
        "อะไรควรอยู่ใน Git, อะไรไม่ควร และอะไรห้ามเข้าเด็ดขาด",
        full_img_stage(reg, "story_02", "คัดแยกไฟล์ที่ควร ไม่ควร และห้ามอยู่ใน Git", is_ai=True),
        "<b>ควรเก็บ:</b> โค้ด, กฎ <code>.gitignore</code>, <code>result.txt</code> · <b>ไม่ควร:</b> ข้อมูลใหญ่/โมเดล · <b>ห้ามเด็ดขาด:</b> token / <code>.env</code>",
        images=["assets/story-02.jpg"], l_ref="-",
    ))

    # S78: w02-gitignore-filter.jpg (4-line .gitignore matching LAB 3!)
    ov_ign = (
        '<div class="ov-chip amber" style="left:46px;top:36px">กันไว้ในเครื่อง: <code>complaints.csv</code> · <code>model.pkl</code> · <code>__pycache__/</code> · <code>.ipynb_checkpoints/</code></div>'
        '<div class="ov-chip teal"  style="right:46px;top:36px">ผ่านเข้า Git: โค้ด · <code>result.txt</code> · <code>.gitignore</code></div>'
        '<div class="ov-code-card" style="right:48px;top:116px;width:320px">'
        '  <div class="oc-hd">.gitignore ใน LAB 3</div>'
        '  <pre>complaints.csv\nmodel.pkl\n__pycache__/\n.ipynb_checkpoints/</pre>'
        '</div>'
        '<div class="ov-chip red" style="left:46px;bottom:52px">คำเตือนแยก: ความลับ (<code>.env</code> / PAT) ห้ามอยู่ใน repo — กฎ 4 บรรทัดนี้ไม่ได้กัน <code>.env</code></div>'
    )
    slides.append(content_slide(
        "S78", g_ign, ".gitignore", "LAB 3 · ขอบเขตของ .gitignore และ DVC",
        "<code>.gitignore</code> กรองเฉพาะไฟล์ที่ยังไม่ถูกติดตาม — ส่วนข้อมูลใหญ่เก็บด้วย DVC ท้ายเทอม",
        full_img_stage(reg, "w02_gitignore_filter", "ตะแกรง .gitignore กรองข้อมูลและโมเดล", overlays_html=ov_ign, is_ai=True, clean_white=True),
        "หากไฟล์เคยถูก <code>git add</code>/<code>commit</code> ไปแล้ว <code>.gitignore</code> จะไม่หยุดการติดตามไฟล์นั้น",
        images=["w02-gitignore-filter.jpg"], l_ref="L305–318",
    ))

    # S79: Interactive w_sort (8 รายการ + dynamic icons + 41,557 ไบต์)
    slides.append(content_slide(
        "S79", g_ign, "ลองคัดแยก", "กิจกรรมโต้ตอบ · ฝึกคัดแยกรายการของกรณีศึกษา complaint-urgency",
        "ลองคัดแยก 8 รายการงาน ML: ควรอยู่ / ไม่ควรอยู่ / ห้ามอยู่ใน Git",
        build_w_sort_stage(),
        "คลิกจัดหมวดหมู่ทีละรายการเพื่อทบทวนหลักเกณฑ์ก่อนลงมือเขียน <code>.gitignore</code> จริงใน LAB 3",
        no_zoom=True, images=["sprites/file_py.png", "sprites/stop.png"], l_ref="L305–318",
    ))

    # ==============================================================
    # 11. ลงมือปฏิบัติ LAB 1–3 (PowerShell SSH + JupyterLab · 19 หน้า)
    # ==============================================================
    g_lab = "11 · ลงมือปฏิบัติ LAB 1 → LAB 2 → LAB 3 (PowerShell SSH + JupyterLab)"
    slides.append(dark_slide(
        reg, "S80", g_lab, "LAB 1–3", "w02_div_labs",
        "เตรียมเครื่องมือสำหรับ LAB 1–3",
        "เส้นทางลงมือทำ: LAB 1 → LAB 2 → LAB 3",
        "<b>PowerShell / Terminal (SSH)</b> สำหรับพิมพ์คำสั่งทั้งหมด · <b>JupyterLab</b> (<code>http://localhost:8885/lab</code>) สำหรับสร้างและแก้โค้ด <code>train.py</code>",
        chips=[
            ("กด Ctrl+S ใน JupyterLab ก่อนกลับไปรันใน PowerShell", True),
            ("รหัสผ่าน SSH (passwd) คนละชุดกับ GitHub PAT", True),
            ("หยุดแชร์จอก่อนสร้างและวาง token!", True),
        ],
        is_ai=True, l_ref="LAB1–3",
    ))

    # S81: หน้าเข้า LAB ผ่าน SSH + แบ่ง 2 หน้าต่างคู่กัน (ใช้ lab1-ssh-login.gif ใหม่ที่จบที่ root@devtools:~# ไม่มี hostname / ssh-keygen!)
    ssh_panel = """
      <div style="background:#ffffff;border:2.5px solid var(--navy);border-radius:12px;padding:10px 14px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:6px">
        <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">เปิดสองหน้าต่างคู่กันตลอด LAB 1–3</div>
        <div style="font-size:20px;line-height:1.55;color:var(--ink)">
          <b>1. PowerShell (SSH):</b> <code>ssh root@localhost -p 2222</code> → รหัส <code>passwd</code> เห็น <code>root@devtools:~#</code> แล้วพิมพ์ <code>cd /workspace</code> และ <code>pwd</code> เอง (ต้องได้ <code>/workspace</code>)<br>
          <b>2. JupyterLab:</b> <code>http://localhost:8885/lab</code> แก้โค้ด <code>train.py</code> (กด <b>Ctrl+S</b> ก่อนกลับไปรัน)
        </div>
        <div style="background:#fff4e5;border:2px solid #e87f1c;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.5">
          รหัสผ่าน SSH (<code>passwd</code>) คนละชุดกับ <b>GitHub PAT</b> ตอน <code>clone</code>/<code>push</code>
        </div>
        <div style="background:#fdf1f1;border:1.5px solid #c92a2a;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#991b1b;line-height:1.5">
          แก้ปัญหา SSH: <code>Connection refused</code> (ตรวจ Docker) · <code>Permission denied</code> (พิมพ์ <code>passwd</code>) · host key เปลี่ยน → หยุดและถามผู้สอนตาม Week 01
        </div>
      </div>
    """
    slides.append(content_slide(
        "S81", g_lab, "เข้า LAB (SSH)", "LAB 1–3 · เชื่อมต่อ devtools ผ่าน PowerShell / Terminal คู่กับ JupyterLab",
        "เข้า <code>devtools</code> ด้วย <code>ssh root@localhost -p 2222</code> — รหัสผ่าน <code>passwd</code> (ไม่ขึ้นบนจอ)",
        media_plus_panel_stage(
            reg, "lab1_ssh_gif", "ภาพจริงจาก PowerShell ที่ SSH เข้า devtools", "คลิกภาพเพื่อขยายเดี่ยว", ssh_panel,
        ),
        "คำสั่งล้วนรันใน PowerShell SSH · แก้โค้ดทำในตัวแก้ไฟล์ JupyterLab (ไม่ใช้เทอร์มินัลในเบราว์เซอร์) · ติดขัดดูตารางแก้ปัญหาใน LAB 1",
        cmd="ssh root@localhost -p 2222", cmd_tone="teal",
        lab_link=("00_LAB1/README.md#help", "00_LAB1/README.md#help"),
        images=["lab1-ssh-login.gif"], l_ref="LAB1 SSH",
    ))

    # S82: LAB 1 ก — lab1-a-create-repo.gif + 07b-code.png
    slides.append(content_slide(
        "S82", g_lab, "LAB 1 ก", "LAB 1 · สร้าง Private Repository บน GitHub",
        "LAB 1 ก: สร้าง <code>complaint-urgency</code> แบบ Private เปิด Add README และคัดลอก HTTPS URL",
        split_media_stage(
            reg,
            ("lab1_a_gif", "ขั้นตอนสร้าง Private Repo", "Add README · No .gitignore", "teal", True),
            ("lab1_07b_code", "กด Code → Local → HTTPS", "ภาพชี้ตำแหน่งปุ่ม ถ่ายตอนมี 8 commits", "", False),
            extra_pill="รหัส commit ของแต่ละคนต่างกันได้",
        ),
        "คงค่า <b>No .gitignore</b> และ <b>No license</b> เพื่อเขียนเองใน LAB 3 · เปิดแท็บปุ่ม <code>Code → HTTPS</code> ค้างไว้รอขั้น <code>clone</code>",
        lab_link=("00_LAB1/README.md#repo", "00_LAB1/README.md#repo"),
        images=["assets/lab1-a-create-repo.gif", "00_LAB1/images/07b-code.png"], l_ref="LAB1",
    ))

    # S83: LAB 1 ข — classic-story.png (AI!) + classic-walkthrough.gif
    slides.append(content_slide(
        "S83", g_lab, "LAB 1 ข", "LAB 1 · สร้าง Personal Access Token (classic)",
        "LAB 1 ข: สร้าง Classic PAT ชื่อ <code>devtools-mlops</code> อายุ 30 วัน เลือกสิทธิ์ <code>repo</code>",
        split_media_stage(
            reg,
            ("lab1_classic", "ภาพรวมการตั้งค่า Classic PAT", "Note: devtools-mlops · 30 days", "teal", False),
            ("lab1_classic_g", "7 จังหวะสร้างใน Developer settings", "หยุดแชร์จอก่อน Generate!", "", True),
            extra_pill="หยุดแชร์และปิดบันทึกหน้าจอก่อนกด Generate token",
        ),
        "เตือนสิทธิ์ <code>repo</code> ค่อนข้างกว้าง — ใช้เฉพาะบัญชีฝึก · คัดลอกเก็บในที่ส่วนตัวแล้วปิดหน้าที่มีรหัสก่อนกลับมาแชร์จอ",
        lab_link=("00_LAB1/README.md#pat", "00_LAB1/README.md#pat"),
        images=["00_LAB1/images/classic-story.png", "00_LAB1/images/classic-walkthrough.gif"], l_ref="LAB1",
    ))

    # S84: LAB 1 ค1 — lab1-e-git-config-ssh.gif + credential.helper check
    cfg_panel = """
      <div style="background:#ffffff;border:2.5px solid var(--teal);border-radius:12px;padding:10px 14px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:6px">
        <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">ตรวจค่า credential.helper โดยไม่ฉายอีเมล</div>
        <div class="f-code-box" style="font-size:20px;line-height:1.42;padding:8px 12px;letter-spacing:-0.04em">
          <div style="color:#7ee3dc">$ git config --global credential.helper "cache --timeout=14400"</div>
          <div style="color:#7ee3dc;margin-top:4px">$ git config --global --get credential.helper</div>
          <div style="color:#86efac;font-weight:700">cache --timeout=14400</div>
        </div>
        <div style="font-size:20px;line-height:1.52;color:var(--ink)">
          • สาธิตตรวจเฉพาะค่านี้ <b>หลีกเลี่ยง</b> <code>--list</code> ที่แสดงอีเมลส่วนตัว<br>
          • ตั้ง <code>user.name</code>, <code>user.email</code> และ <code>init.defaultBranch main</code>
        </div>
        <div style="background:#e3f5f4;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#0b5d5b;line-height:1.55">
          แยกอายุ <b>cache 4 ชม.</b> ออกจาก <b>PAT 30 วัน</b> (คนละชุดกับรหัส SSH)
        </div>
      </div>
    """
    slides.append(content_slide(
        "S84", g_lab, "LAB 1 ค1", "LAB 1 · ตั้งค่า Git และ credential.helper ในหน้าต่าง PowerShell SSH",
        "ทบทวนการตั้งค่า Git และตรวจ <code>credential.helper</code> ก่อน clone",
        media_plus_panel_stage(
            reg, "lab1_e_gif", "ภาพจริงจาก PowerShell (SSH) · git config", "คลิกภาพเพื่อขยายเดี่ยว", cfg_panel,
        ),
        "พิมพ์คำสั่งในหน้าต่าง SSH ที่ขึ้น <code>root@devtools:/workspace#</code> · แทนชื่อและอีเมลตัวอย่างด้วยข้อมูลของคุณเอง",
        cmd='git config --global credential.helper "cache --timeout=14400"', cmd_tone="teal",
        lab_link=("00_LAB1/README.md#clone", "00_LAB1/README.md#clone"),
        images=["lab1-e-git-config-ssh.gif"], l_ref="LAB1 SSH",
    ))

    # S85: LAB 1 ค2 — lab1-f-clone-check-ssh.gif (MUST 4: consistent <username>, 3 separate lines, explain student example; MUST 5: has_bare=True!)
    clone_panel = """
      <div style="background:#ffffff;border:2.5px solid var(--navy);border-radius:12px;padding:10px 14px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:6px">
        <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">ลำดับคำสั่งใน PowerShell SSH (<code>student</code> ในภาพคือตัวอย่าง)</div>
        <div class="f-code-box" style="font-size:20px;line-height:1.38;padding:8px 12px;letter-spacing:-0.04em">
          <div><span style="color:#5eead4">$</span> cd /workspace</div>
          <div><span style="color:#5eead4">$</span> git clone https://github.com/&lt;username&gt;/complaint-urgency.git</div>
          <div><span style="color:#5eead4">$</span> cd /workspace/complaint-urgency</div>
          <div><span style="color:#5eead4">$</span> pwd</div>
          <div><span style="color:#5eead4">$</span> git status</div>
          <div><span style="color:#5eead4">$</span> git log --oneline</div>
        </div>
        <div style="background:#fff4e5;border:2px solid #e87f1c;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.5">
          วาง URL/PAT ด้วย <b>คลิกขวา</b> หรือ <b>Ctrl+V</b> · ช่อง <code>Password:</code> วาง <b>GitHub PAT</b> (ไม่ใช่ <code>passwd</code>)
        </div>
      </div>
    """
    slides.append(content_slide(
        "S85", g_lab, "LAB 1 ค2", "LAB 1 · คัดลอก repository ลง /workspace/complaint-urgency",
        "LAB 1 ค: <code>cd /workspace</code> → <code>git clone</code> → <code>cd /workspace/complaint-urgency</code>",
        media_plus_panel_stage(
            reg, "lab1_f_gif", "ภาพจริงจาก PowerShell (SSH) · git clone และตรวจสถานะ", "คลิกภาพเพื่อขยายเดี่ยว", clone_panel,
            has_bare=True, extra_pill="รหัส commit ของแต่ละคนต่างกัน",
        ),
        "หยุดแชร์จอก่อนวาง PAT ตอน Git ถาม <code>Password:</code> · ตรวจ <code>pwd</code>, <code>git status</code> และ <code>git log --oneline</code> แยก 3 คำสั่ง",
        cmd="git clone https://github.com/<username>/complaint-urgency.git", cmd_tone="navy", allow_copy=False,
        lab_link=("00_LAB1/README.md#https-clone", "00_LAB1/README.md#https-clone"),
        images=["lab1-f-clone-check-ssh.gif"], l_ref="LAB1 SSH",
    ))

    # S86: LAB 1 ง — 4 basic experiments (whitelist only!) + lab1-x-experiments-ssh.gif
    reg.mark_used("lab1_x_gif")
    slides.append(content_slide(
        "S86", g_lab, "LAB 1 ง", "LAB 1 · ทดลอง 4 ชุดก่อนเริ่ม LAB 2 (คลิกเปิดทีละชุด)",
        "LAB 1 ง: ทดลอง 4 ชุดพื้นฐาน — <code>ls -a</code>, <code>git log --oneline</code>, <code>git remote -v</code> และไฟล์ <code>notes.txt</code>",
        build_lab1_exp_stage(),
        "ภาพจริงจาก PowerShell ที่ SSH เข้า <code>devtools</code> · จบทั้ง 4 ชุดแล้วลบ <code>notes.txt</code> ให้ <code>git status</code> สะอาดพร้อมเริ่ม LAB 2",
        no_zoom=True,
        lab_link=("00_LAB1/README.md#experiments", "00_LAB1/README.md#experiments"),
        images=["lab1-x-experiments-ssh.gif"], l_ref="LAB1 SSH",
    ))

    # S87: LAB 2 ขั้น 1–2 — PowerShell SSH (curl -fO + make_data.py) + JupyterLab (สร้าง train.py); MUST 4: separate scp on host!
    slides.append(content_slide(
        "S87", g_lab, "LAB 2 · 1–2", "LAB 2 · PowerShell SSH สร้างข้อมูล → JupyterLab สร้าง train.py",
        "LAB 2 ขั้น 1–2: ดึง <code>make_data.py</code> สร้างข้อมูลใน PowerShell แล้วสร้าง <code>train.py</code> ใน JupyterLab",
        split_media_stage(
            reg,
            ("lab2_a1_gif", "ขั้น 1 · PowerShell (SSH): curl -fO + make_data.py", "ได้ complaints.csv 2,000 แถว", "teal", False),
            ("lab2_jl_create", "ขั้น 2 · JupyterLab: Launcher → Python File", "วางโค้ด → Ctrl+S → train.py", "", False),
            extra_pill="ภาพจริงจาก PowerShell SSH และ JupyterLab · กด Ctrl+S ก่อนกลับไปรัน",
        ),
        "ใน SSH ใช้ <code>curl -fO</code> (กรณี ZIP ใช้ <code>scp -P 2222</code> จาก PowerShell ฝั่งเครื่องผู้เรียน แล้วกลับ SSH รัน) · สร้าง <code>train.py</code> ใน JupyterLab → <code>Ctrl+S</code>",
        cmd=CMD_MAKE_DATA, cmd_tone="teal",
        lab_link=("01_LAB2/README.md#train", "01_LAB2/README.md#train"),
        images=["lab2-a1-make-data-ssh.gif", "lab2-jl-create-train.gif"], l_ref="LAB2",
    ))

    # S88: LAB 2 ขั้น 3 — lab2-a2-not-reproducible-ssh.gif (MUST 3: separate command & output + label คัดย่อ; MUST 6: >=20px!)
    lab2_a2_panel = """
      <div style="background:#ffffff;border:2.5px solid #e87f1c;border-radius:12px;padding:10px 14px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:6px">
        <div style="font-size:20px;font-weight:700;color:#9a3412;line-height:1.6">รันโค้ดเดิมสองครั้ง ได้ผลไม่เท่ากัน! (คัดย่อจาก GIF)</div>
        <div class="f-code-box" style="font-size:20px;line-height:1.38;padding:8px 12px">
          <div><span style="color:#5eead4">$</span> python train.py</div>
          <div style="color:#fde68a">accuracy = 0.902</div>
          <div style="margin-top:4px"><span style="color:#5eead4">$</span> python train.py</div>
          <div style="color:#fde68a">accuracy = 0.850</div>
        </div>
        <div style="font-size:20px;line-height:1.5;color:var(--ink)">
          • <code>train_test_split</code> สุ่มชุดทดสอบใหม่ทุกรอบ<br>
          • ผล GIF (<code>0.902 / 0.850</code>) ต่างจากภาคทฤษฎี (<code>0.890 / 0.885</code>) และของแต่ละคนได้<br>
          • คำเตือน <code>ConvergenceWarning</code> แก้ใน Week 03
        </div>
      </div>
    """
    slides.append(content_slide(
        "S88", g_lab, "LAB 2 · 3", "LAB 2 · รัน python train.py สองรอบก่อนตั้ง random_state",
        "LAB 2 ขั้น 3: กลับไปที่ PowerShell SSH รัน <code>python train.py</code> สองครั้งแล้วจดค่า accuracy",
        media_plus_panel_stage(
            reg, "lab2_a2_gif", "ภาพจริงจาก PowerShell (SSH) · รันสองครั้งได้ 0.902 และ 0.850", "คลิกภาพเพื่อขยายเดี่ยว", lab2_a2_panel,
            extra_pill="ภาพจริงจาก PowerShell ที่ SSH เข้า devtools · ค่าสุ่มของแต่ละคนต่างกันได้",
        ),
        "หากยังเห็นไฟล์ไม่ครบ ให้ตรวจว่ากด <code>Ctrl+S</code> และตั้งชื่อ <code>train.py</code> ใน JupyterLab แล้ว",
        cmd=CMD_TRAIN_1, cmd_tone="amber",
        lab_link=("01_LAB2/README.md#train", "01_LAB2/README.md#train"),
        images=["lab2-a2-not-reproducible-ssh.gif"], l_ref="LAB2 SSH",
    ))

    # S89: LAB 2 ขั้น 4 — JupyterLab (add seed) + PowerShell SSH (fixed 0.880)
    slides.append(content_slide(
        "S89", g_lab, "LAB 2 · 4", "LAB 2 · JupyterLab เพิ่ม random_state=42 → PowerShell SSH รันซ้ำได้ 0.880",
        "LAB 2 ขั้น 4: แก้ <code>train.py</code> ใน JupyterLab กด <code>Ctrl+S</code> แล้วกลับมารันสองรอบใน PowerShell",
        split_media_stage(
            reg,
            ("lab2_jl_seed", "ขั้น 4.1 · JupyterLab: เพิ่ม random_state=42", "แก้บรรทัด 14 → กด Ctrl+S", "", False),
            ("lab2_b_gif", "ขั้น 4.2 · PowerShell (SSH): รันสองรอบ", "ได้ accuracy = 0.880 เท่ากัน", "teal", False),
            extra_pill="ภาพจริงจาก JupyterLab และ PowerShell SSH ใน devtools",
        ),
        "ต้องกด <code>Ctrl+S</code> ก่อนกลับมารัน · <b class=\"q-ask\">ทาย: ได้ 0.880 ตรงกันแล้ว แปลว่าทดสอบกับคำร้องชุดเดียวกันหรือยัง</b> (คิดจาก 4 ปัจจัย)",
        cmd=CMD_TRAIN_SEED1, cmd_tone="teal",
        lab_link=("01_LAB2/README.md#seed", "01_LAB2/README.md#seed"),
        images=["lab2-jl-add-seed.gif", "lab2-b-fixed-seed-ssh.gif"], l_ref="LAB2",
    ))

    # S90: LAB 2 ขั้น 5–9 — lab2-c-status-add-ssh + lab2-d-commit-push-ssh (MUST 1 note + MUST 5 has_bare=True!)
    slides.append(content_slide(
        "S90", g_lab, "LAB 2 · 5–9", "LAB 2 · เลือกไฟล์ด้วย git add, สร้าง commit และส่งด้วย git push",
        "LAB 2 ขั้น 5–9: <code>git status</code> → <code>git add</code> สองสคริปต์ → <code>commit</code> C2 → <code>git push</code>",
        split_media_stage(
            reg,
            ("lab2_c_gif", "ขั้น 5–6 · git status และ git add ระบุชื่อ", "เห็น .ipynb_checkpoints/ ด้วย", "teal", False),
            ("lab2_d_gif", "ขั้น 7–9 · commit C2, log และ git push", "ahead 1 → push → up to date", "", False),
            has_bare=True, extra_pill="รหัส commit ของแต่ละคนต่างกัน",
        ),
        "เลือกเฉพาะ <code>train.py</code>, <code>make_data.py</code> (ไม่ต้อง add <code>.ipynb_checkpoints/</code>) · บรรทัดในวงเล็บ (use \"git ...\") เป็นคำแนะนำที่ Git พิมพ์เอง สัปดาห์นี้ยังไม่ใช้",
        cmd=CMD_ADD_B04, cmd_tone="teal",
        lab_link=("01_LAB2/README.md#commit", "01_LAB2/README.md#commit"),
        images=["lab2-c-status-add-ssh.gif", "lab2-d-commit-push-ssh.gif"], l_ref="LAB2 SSH",
    ))

    # S91: LAB 2 ขั้น 10 — git push & verify 3 files on GitHub
    slides.append(content_slide(
        "S91", g_lab, "LAB 2 · 10", "LAB 2 · ตรวจผลหลังส่งขึ้น GitHub",
        "LAB 2 ขั้น 10: รีเฟรชหน้า GitHub — ต้องเห็น 3 ไฟล์เท่านั้น (ไม่มี CSV, โมเดล หรือ checkpoints)",
        build_lab2_push_stage(),
        "ถ้า Git ถามรหัสให้หยุดแชร์จอก่อนวาง PAT · คง <code>complaints.csv</code>, <code>model.pkl</code> และ <code>result.txt</code> ไว้ในเครื่องเพื่อทำ LAB 3 ต่อ",
        cmd=CMD_PUSH_1, cmd_tone="teal",
        lab_link=("01_LAB2/README.md#push", "01_LAB2/README.md#push"),
        images=["sprites/laptop.png", "sprites/vault.png"], l_ref="LAB2 SSH",
    ))

    # S92: LAB 3 ขั้น 1–3 — lab3-a-gitignore-ssh.gif (4 lines including .ipynb_checkpoints/)
    slides.append(content_slide(
        "S92", g_lab, "LAB 3 · 1–3", "LAB 3 · เขียน .gitignore 4 บรรทัดใน PowerShell SSH และบันทึกผลฐาน",
        "LAB 3 ขั้น 1–3: สร้าง <code>.gitignore</code> 4 บรรทัด ตรวจ <code>git status</code> แล้ว commit คู่ <code>result.txt</code> (C3)",
        full_img_stage(reg, "lab3_a_gif", "ภาพจริงจาก PowerShell (SSH) · สร้าง .gitignore และ commit C3", is_ai=False,
                       extra_pill="ภาพจริงจาก PowerShell ที่ SSH เข้า devtools · รหัส commit ของแต่ละคนต่างกัน"),
        "ใส่ <code>complaints.csv</code>, <code>model.pkl</code>, <code>__pycache__/</code> และ <code>.ipynb_checkpoints/</code> ลง <code>.gitignore</code> แล้ว commit คู่ <code>result.txt</code>",
        cmd=CMD_ADD_B09, cmd_tone="teal",
        lab_link=("03_LAB3/README.md#ignore", "03_LAB3/README.md#ignore"),
        images=["lab3-a-gitignore-ssh.gif"], l_ref="LAB3 SSH",
    ))

    # S93: LAB 3 ขั้น 4–5 — JupyterLab (cut days_late) + PowerShell SSH (status + diff) (MUST 1 note!)
    slides.append(content_slide(
        "S93", g_lab, "LAB 3 · 4–5", "LAB 3 · JupyterLab ตัด days_late → PowerShell SSH รันและดู git diff",
        "LAB 3 ขั้น 4–5: ตัด <code>days_late</code> ใน JupyterLab กด <code>Ctrl+S</code> รันได้ <code>0.858</code> แล้วใช้ <code>git diff</code>",
        split_media_stage(
            reg,
            ("lab3_jl_cut", "ขั้น 4 · JupyterLab: ลบ \"days_late\",", "แก้ FEATURES → กด Ctrl+S", "", False),
            ("lab3_b_gif", "ขั้น 5 · PowerShell (SSH): รัน 0.858 และ diff", "เห็นทั้ง train.py และ result.txt", "teal", False),
            extra_pill="ภาพจริงจาก JupyterLab และ PowerShell SSH ใน devtools",
        ),
        "<code>HEAD=C3</code> · <code>git diff</code> ชี้ <code>FEATURES</code> และผลวัด · บรรทัดในวงเล็บ (use \"git ...\") เป็นคำแนะนำที่ Git พิมพ์เอง สัปดาห์นี้ยังไม่ใช้",
        cmd=CMD_DIFF_B11, cmd_tone="amber",
        lab_link=("03_LAB3/README.md#diff", "03_LAB3/README.md#diff"),
        images=["lab3-jl-cut-days-late.gif", "lab3-b-status-diff-ssh.gif"], l_ref="LAB3",
    ))

    # S94: LAB 3 ขั้น 6–8 — lab3-c-diff-log-ssh.gif (MUST 1: full command in title & O; MUST 6: >=20px!)
    staged_panel = """
      <div style="background:#ffffff;border:2.5px solid var(--navy);border-radius:12px;padding:10px 14px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:6px">
        <div style="font-size:20px;font-weight:700;color:var(--navy);line-height:1.6">ลำดับขั้น 6–8 (ตรวจ <code>--staged</code> ก่อน commit!)</div>
        <div class="f-code-box" style="font-size:20px;line-height:1.38;padding:8px 12px;letter-spacing:-0.045em">
          <div><span style="color:#5eead4">1. $</span> git add train.py result.txt</div>
          <div style="background:rgba(251,191,36,0.18);border-radius:6px;padding:1px 6px;margin:2px -6px"><span style="color:#fbbf24">2. $</span> <b>git diff --staged</b></div>
          <div><span style="color:#5eead4">3. $</span> git commit -m "Experiment: train without days_late"</div>
          <div><span style="color:#5eead4">4. $</span> git log --oneline</div>
          <div><span style="color:#5eead4">5. $</span> git diff HEAD~1 HEAD -- result.txt</div>
        </div>
        <div style="background:#fff4e5;border:2px solid #e87f1c;border-radius:10px;padding:6px 12px;font-size:20px;font-weight:700;color:#9a3412;line-height:1.5">
          สั่ง <code>git diff --staged</code> ก่อน commit เพื่อตรวจสิ่งเข้า C4 · หลัง commit ส่วนต่างในถาดว่าง และเทียบ C3→C4 เห็น <code>-0.880 / +0.858</code>
        </div>
      </div>
    """
    slides.append(content_slide(
        "S94", g_lab, "LAB 3 · 6–8", "LAB 3 · ตรวจ git diff --staged, บันทึก C4 และเทียบเฉพาะ result.txt",
        "LAB 3 (6–8): <code>add</code> → <code>diff --staged</code> → C4 → <code>git diff HEAD~1 HEAD -- result.txt</code>",
        media_plus_panel_stage(
            reg, "lab3_c_gif", "ภาพจริงจาก PowerShell (SSH) · diff --staged, commit C4, log", "คลิกภาพเพื่อขยายเดี่ยว", staged_panel,
            extra_pill="ภาพจริงจาก PowerShell ที่ SSH เข้า devtools · รหัส commit ของแต่ละคนต่างกัน",
        ),
        "ตอนนี้ <code>HEAD</code> อยู่ที่ C4 · เห็นชัดเจนว่าผลตกจาก <code>0.880</code> เหลือ <code>0.858</code> เมื่อเทียบกับ C3 (<code>HEAD~1</code>)",
        cmd="git diff HEAD~1 HEAD -- result.txt", cmd_tone="navy",
        lab_link=("03_LAB3/README.md#compare", "03_LAB3/README.md#compare"),
        images=["lab3-c-diff-log-ssh.gif"], l_ref="LAB3 SSH",
    ))

    # S95: LAB 3 ขั้น 9 — JupyterLab (put days_late back) + PowerShell SSH (MUST 5: has_bare=True!)
    slides.append(content_slide(
        "S95", g_lab, "LAB 3 · 9", "LAB 3 · JupyterLab คืน feature เดิม → PowerShell SSH รันและส่งงานรอบสอง",
        "LAB 3 ขั้น 9: ใส่ <code>days_late</code> กลับใน JupyterLab กด <code>Ctrl+S</code> รันได้ <code>0.880</code> แล้ว commit C5 และ <code>git push</code>",
        split_media_stage(
            reg,
            ("lab3_jl_put", "ขั้น 9.1 · JupyterLab: ใส่ \"days_late\", กลับ", "แก้ FEATURES → กด Ctrl+S", "", False),
            ("lab3_d_gif", "ขั้น 9.2 · PowerShell (SSH): เทรน, commit C5, push", "ส่งครบ 5 commits", "teal", False),
            has_bare=True, extra_pill="รหัส commit ของแต่ละคนต่างกัน",
        ),
        "ตรวจให้แน่ใจว่า <code>python train.py</code> กลับเป็น <code>0.880</code> ก่อน add/commit และส่งทั้ง C3–C5 ขึ้น GitHub",
        cmd=CMD_PUSH_2, cmd_tone="teal",
        lab_link=("03_LAB3/README.md#restore", "03_LAB3/README.md#restore"),
        images=["lab3-jl-put-back.gif", "lab3-d-commit-push-ssh.gif"], l_ref="LAB3",
    ))

    # S96: LAB 3 ขั้น 10 — visual vault + 5 file sprites + commit chain
    slides.append(content_slide(
        "S96", g_lab, "LAB 3 · 10", "LAB 3 · ตรวจผลงานบน GitHub ด้วยตนเอง",
        "LAB 3 ขั้น 10: ตรวจบน GitHub ต้องมีครบ 5 ไฟล์และ 5 commits ตรงกับ <code>git log --oneline</code>",
        build_lab3_verify_stage(),
        "ตรวจชื่อไฟล์ทั้ง 5 ชื่อและต้องไม่มี <code>complaints.csv</code>, <code>model.pkl</code> หรือ <code>.ipynb_checkpoints/</code> · รหัส commit ต่างกันได้",
        cmd="git log --oneline", cmd_tone="navy",
        lab_link=("03_LAB3/README.md#restore", "03_LAB3/README.md#restore"),
        images=["sprites/vault.png", "sprites/album.png", "sprites/stop.png"], l_ref="LAB3 SSH",
    ))

    # S97: LAB 3 Submission
    slides.append(content_slide(
        "S97", g_lab, "ส่งงาน LAB 3", "LAB 3 · รายการส่งงานท้ายสัปดาห์",
        "สิ่งที่ต้องส่งท้าย LAB 3: ครบ 3 รายการ (ปิดข้อมูลส่วนตัวก่อนแคป)",
        build_lab3_submit_stage(),
        "ส่งตามลำดับ 1–3 ในคู่มือ LAB 3 · ตรวจความเรียบร้อยของภาพหน้าจอก่อนส่งทุกครั้ง",
        lab_link=("03_LAB3/README.md#สิ่งที่ต้องส่ง", "03_LAB3/README.md#สิ่งที่ต้องส่ง"),
        images=["sprites/vault.png", "sprites/album.png", "sprites/file_result.png", "sprites/stop.png"], l_ref="LAB3 SSH",
    ))

    # S98: LAB 3 Cleanup (visual split diagram + exit SSH)
    slides.append(content_slide(
        "S98", g_lab, "จบการใช้งาน", "LAB 3 · ล้าง credential cache, ออกจาก SSH และจัดการ PAT",
        "จบการใช้งาน: แยก <code>git credential-cache exit</code> ออกจากการเพิกถอน token บน GitHub",
        build_lab3_cleanup_stage(),
        "ล้าง cache แล้วพิมพ์ <code>exit</code> ออกจาก SSH · เก็บ token ใช้ต่อ Week 03 ได้ (หรือ Delete เฉพาะใบที่เลิกใช้/หลุด)",
        cmd="git credential-cache exit", cmd_tone="navy",
        lab_link=("03_LAB3/README.md", "03_LAB3/README.md"),
        images=["sprites/laptop.png", "sprites/vault.png", "sprites/stop.png"], l_ref="LAB3 SSH",
    ))

    # ==============================================================
    # 12. ปิดบท (3 หน้า)
    # ==============================================================
    g_close = "12 · ปิดบท: ตอบคำถามพี่เลี้ยงและส่งต่อ Week 03"
    slides.append(content_slide(
        "S99", g_close, "คำตอบข้อ 1", "กลับไปตอบพี่เลี้ยงด้วยหลักฐานจาก Git",
        "คำตอบข้อที่ 1: เลือก <code>0.880</code> เป็นค่าฐาน และใช้ <code>git diff</code> ก่อน/หลัง commit ยืนยันผลที่เปลี่ยน",
        build_closing_answer1_stage(),
        "ทั้ง <code>0.890</code> และ <code>0.885</code> เกิดจริง · ใช้ <code>git log --oneline</code> และ <code>git diff HEAD~1 HEAD -- result.txt</code> ยืนยันการคืนค่าเป็น <code>0.880</code>",
        cmd=CMD_DIFF_H1, cmd_tone="navy", images=[], l_ref="L120, L132, L147–160, L488–495",
    ))

    slides.append(content_slide(
        "S100", g_close, "คำตอบข้อ 2–3", "กลับไปตอบพี่เลี้ยงด้วยหลักฐานการกู้คืน",
        "คำตอบข้อที่ 2–3: โค้ดอยู่ที่ private repo และอีกเครื่องสร้างข้อมูลสมมติซ้ำแล้วเทรนได้ <code>0.880</code>",
        build_closing_answer23_stage(),
        "กู้ได้เฉพาะสิ่งที่ <code>push</code> ไว้ (5 ไฟล์ 5 commit) · งานค้าง ข้อมูลจริง และโมเดลอยู่นอก Git จึงต้องรัน <code>make_data.py</code> ก่อน <code>train.py</code>",
        images=["sprites/vault.png", "sprites/gpu.png", "sprites/file_csv.png", "sprites/file_result.png"],
        l_ref="L559–566, L643–687",
    ))

    slides.append(dark_slide(
        reg, "S101", g_close, "ส่งต่อ Week 03", "w02_closing",
        "จบ Week 02 · ส่งโจทย์ต่อไป Week 03",
        "เราเทรนซ้ำได้ <code>0.880</code> แล้ว — แต่คำเตือนยังอยู่ และจับคำร้องเร่งด่วนได้กี่เรื่อง?",
        "สัปดาห์หน้า: คง <code>main</code> รุ่น <code>0.880</code> ไว้เป็นฐาน แล้วแตก <b>branch</b> เพื่อทดลองแก้ <code>ConvergenceWarning</code>, วัด <b>Recall</b> และรวมงานกลับด้วย <b>merge</b>",
        chips=[("เก็บ repo complaint-urgency ไว้ใช้ต่อ Week 03", False), ("ตารางสรุปคำสั่งอ่านได้ใน README.md ท้ายบท", False)],
        is_ai=True, l_ref="L678–687",
    ))

    reg.used_keys.discard("git_14")
    return first_git.sequence(slides,reg,content_slide,split_media_stage)


# ------------------------------------------------------------------ 4. Render HTML
def render_slide(idx, total, s):
    if s["kind"] == "dark":
        return f"""
    <section class="slide dark-slide" data-id="{esc(s['id'])}" data-index="{idx}"
             data-title="{esc(s['badge'] + ' · ' + s['title_plain'])}" data-group="{esc(s['group'])}">
      {s['html_inner']}
    </section>
        """

    demo_pill = f'<span class="demo-pill">{esc(s["demo_tag"])}</span>' if s.get("demo_tag") else ""
    lab_pill = ""
    if s.get("lab_link"):
        href, txt = s["lab_link"]
        lab_pill = f'<a class="lab-link-pill" href="{esc(href)}" target="_blank" rel="noopener">คู่มือ: {esc(txt)}</a>'
    kicker_cls = "kicker demo-kicker" if s.get("demo_tag") else "kicker"
    zoom_cls = " no-zoom" if s.get("no_zoom") else ""
    zoom_title = "" if s.get("no_zoom") else ' title="คลิกเพื่อขยายเวที"'

    cmd_html = ""
    cap_cls = "caption-box no-cmd"
    if s.get("cmd"):
        cap_cls = "caption-box"
        if s.get("allow_copy", True):
            btn_html = f'<button class="copy-btn" type="button" data-copy="{esc(s["cmd"])}">คัดลอกคำสั่ง</button>'
        else:
            btn_html = '<span class="cmd-nocopy">แทนค่าใน &lt;...&gt; ด้วยค่าจริงของคุณ</span>'
        cmd_html = f"""
      <div class="cmd-bar tone-{esc(s['cmd_tone'])}" data-anchor="cmd-bar">
        <span class="cmd-prompt" aria-hidden="true">$</span>
        <code class="cmd-text">{esc(s['cmd'])}</code>
        {btn_html}
      </div>"""

    return f"""
    <section class="slide scene-slide" data-id="{esc(s['id'])}" data-index="{idx}"
             data-title="{esc(s['badge'] + ' · ' + s['title_plain'])}" data-group="{esc(s['group'])}">
      <header class="hd">
        <div class="hd-top">
          <span class="{kicker_cls}">{esc(s['kicker'])}</span>
          <span class="hd-badges">
            {demo_pill}
            {lab_pill}
            <span class="frame-pill">{esc(s['badge'])} · หน้า {idx + 1} / {total}</span>
          </span>
        </div>
        <h2>{s['title']}</h2>
      </header>

      <div class="stage-wrap{zoom_cls}"{zoom_title}>
        {s['stage_html']}
      </div>
      {cmd_html}
      <div class="{cap_cls}" data-anchor="caption">
        <p class="caption">{s['caption']}</p>
      </div>
    </section>
    """


def main():
    os.makedirs(SITE_DIR, exist_ok=True)
    reg = register_all_images()
    slides = build_all_slides(reg)
    sprite_css, sp_stats, embedded_sp_vars = build_sprite_css()
    font_css, font_bytes = build_font_css()
    img_js_map = reg.build_js_map()

    slides_html = "\n".join(render_slide(i, len(slides), s) for i, s in enumerate(slides))

    page = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Week 02 · เริ่มใช้ Git กับ GitHub ในงาน ML (06048208 MLOps)</title>
<style>
{font_css}
{sprite_css}
{BASE_CSS}
{first_git.CSS}
{git_basics.CSS}
{git_motion.CSS}
{dev_cases.CSS}
{presenter.CSS}
</style>
</head>
<body>
<div id="viewport"><div id="deck">
{slides_html}
</div></div>
<div id="bar"></div>
{presenter.PANEL}
<div id="hud">
  {presenter.BUTTON}
  <button id="bo" title="สารบัญ (O)">☰</button>
  <button id="bp" title="ก่อนหน้า (←)">‹</button>
  <span id="count">1 / {len(slides)}</span>
  <button id="bn" title="ถัดไป (→)">›</button>
  <button id="bf" title="เต็มจอ (F)">⛶</button>
</div>
<div id="ov"></div>
<div id="lb"><div id="lb-hint">คลิกหรือกด Esc เพื่อปิด</div><div id="lb-inner"></div></div>
<script>
{img_js_map}
{APP_JS}
{git_motion.JS}
{git_sequence.JS}
{dev_cases.JS}
const teacherNotes={presenter.data(slides)};
{presenter.JS}
</script>
</body>
</html>
"""

    page = "\n".join(line.rstrip(" \t") for line in page.split("\n"))
    i6_res = verify_final_html_i6(page, embedded_sp_vars, reg)

    with open(OUT_HTML, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)

    manifest = []
    for i, s in enumerate(slides, 1):
        manifest.append({
            "page": i,
            "id": s["id"],
            "badge": s["badge"],
            "group": s["group"],
            "title": s["title_plain"],
            "scene_step": s.get("scene_step", ""),
            "images": s["images"],
            "l_ref": s["l_ref"],
        })
    with open(MANIFEST_PATH, "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, ensure_ascii=False, indent=2)

    html_size = os.path.getsize(OUT_HTML)
    total_sp = sum(b for _, _, _, b in sp_stats)
    total_img = sum(reg.items[k]["raw_bytes"] for k in reg.used_keys)
    print(f"OK wrote {os.path.relpath(OUT_HTML, ROOT_DIR)}")
    print(f"  slides: {len(slides)} | file size: {html_size / (1024 * 1024):.2f} MB ({html_size:,} bytes)")
    print(f"  sprites embedded once: {i6_res['sprites_verified']} vars ({total_sp/1024:.1f} KB raw PNG)")
    print(f"  images/GIFs embedded once: {i6_res['images_verified']} files ({total_img/1024:.1f} KB raw)")
    print(f"  fonts embedded offline: {font_bytes/1024:.1f} KB")
    if html_size > 25 * 1024 * 1024:
        raise RuntimeError(f"ขนาดไฟล์เกินเป้า 25 MB: {html_size / (1024*1024):.2f} MB")


if __name__ == "__main__":
    main()
