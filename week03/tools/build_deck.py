#!/usr/bin/env python3
"""สร้างเด็คเต็มสไลด์ Week 03 จำนวน 100 หน้าเป็น HTML ไฟล์เดียว (site/Week03_Git_Slides.html).

รันด้วยคำสั่งเดียว:
  python3 site/tools/build_deck.py
"""
import json
import os
import sys

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from assets_loader import (
    ROOT_DIR,
    SITE_DIR,
    ImageRegistry,
    build_font_css,
    build_sprite_css,
    esc,
    verify_final_html_assets,
)
from scenes_branch_merge import build_branch_and_merge_slides
from scenes_intro_cfg import build_intro_and_config_slides
from scenes_labs import build_lab_slides
from scenes_pr_ml import build_closing_slides, build_pr_and_ml_slides
from styles import APP_JS, BASE_CSS

OUT_HTML = os.path.join(SITE_DIR, "Week03_Git_Slides.html")
MANIFEST_JSON = os.path.join(TOOLS_DIR, "deck_manifest.json")

REQUIRED_SPRITES = [
    "commit_node",
    "branch_tag",
    "head_pin",
    "merge_join",
    "conflict_paper",
    "copy_cards",
    "scissors_split",
    "person_intern",
    "person_mentor",
    "person_teammate",
    "bell_alert",
    "shield_check",
    "gear_config",
    "magnifier_review",
    "file_py",
    "file_result",
    "file_readme",
    "file_pkl",
    "file_csv",
    "file_gitignore",
    "envelope",
    "tray",
    "laptop",
    "vault",
    "stop",
]


def register_images():
    reg = ImageRegistry()

    # 1. AI Cover / Divider artwork (WebP quality 85, <= 1440px)
    ai_imgs = [
        ("w03_cover", "w03-cover.png"),
        ("w03_story_missed", "w03-story-missed.png"),
        ("w03_team_two", "w03-team-two.png"),
        ("w03_div_config", "w03-div-config.png"),
        ("w03_div_branch", "w03-div-branch.png"),
        ("w03_div_merge", "w03-div-merge.png"),
        ("w03_div_pr", "w03-div-pr.png"),
        ("w03_div_labs", "w03-div-labs.png"),
        ("w03_leak", "w03-leak.png"),
        ("w03_tradeoff", "w03-tradeoff.png"),
        ("w03_closing", "w03-closing.png"),
    ]
    for k, fn in ai_imgs:
        reg.register(k, fn, max_width=1440, is_ai=True, webp_quality=85)

    # 2. PowerShell (SSH) real captures — tightly cropped (no "Connection to localhost closed.", crisp >=16px at 720p)
    # Single-screen captures (drop trailing empty prompt)
    ssh_singles = [
        ("l1_01_ssh", "lab1-01-start-ssh.png", 1),
        ("l1_03_ssh", "lab1-03-branch-switch-rename-ssh.png", 1),
        ("l1_06_ssh", "lab1-06-switch-main-ssh.png", 1),
        ("l1_07_ssh", "lab1-07-merge-ff-ssh.png", 1),
        ("l2_01_ssh", "lab2-01-branch-recall-ssh.png", 1),
        ("l2_06_ssh", "lab2-06-delete-push-ssh.png", 1),
        ("l2_08_ssh", "lab2-08-commit-test30-ssh.png", 1),
        ("l2_11_ssh", "lab2-11-merge-again-ssh.png", 1),
        ("l3_01_ssh", "lab3-01-branch-oversample-ssh.png", 1),
        ("l3_02_ssh", "lab3-02-commit-push-ssh.png", 1),
        ("l3_05_chk", "lab3-05-check-branch-ssh.png", 1),
    ]
    for k, fn, drop_n in ssh_singles:
        reg.register(k, fn, is_ai=False, auto_ssh_crop=True, drop_bottom_lines=drop_n, lossless_png=True)
        reg.items[f"{k}_full"] = reg.items[k]

    # Exact line-bounded captures that exclude trailing "Connection to localhost closed." completely
    for k, fn, rng in [
        ("l1_05_ssh", "lab1-05-commit-log-ssh.png", (0, 17)),
        ("l2_02_ssh", "lab2-02-commit-recall-ssh.png", (0, 7)),
        ("l2_07_ssh", "lab2-07-branch-test30-ssh.png", (0, 2)),
    ]:
        reg.register(k, fn, is_ai=False, ssh_lines=rng, lossless_png=True)
        reg.items[f"{k}_full"] = reg.items[k]

    # Exact clean full Lightbox images for multi-slice captures that end with "Connection to localhost closed."
    reg.register("l1_08_ssh_full", "lab1-08-push-graph-ssh.png", is_ai=False, ssh_lines=(0, 23), lossless_png=True)
    reg.register("l2_13_ssh_full", "lab2-13-delete-push-graph-ssh.png", is_ai=False, ssh_lines=(0, 27), lossless_png=True)
    reg.register("l3_05_ssh_full", "lab3-05-commit-push-ssh.png", is_ai=False, ssh_lines=(0, 16), lossless_png=True)

    # Multi-section PowerShell captures — split cleanly into readable line-range crops + clean full for Lightbox
    # (key, full_key, filename, line_range, full_drop_bottom)
    ssh_slices = [
        ("l1_02_top", "l1_02_ssh_full", "lab1-02-config-ssh.png", (0, 13), 1),
        ("l1_02_bot", "l1_02_ssh_full", "lab1-02-config-ssh.png", (13, 22), 1),
        ("l1_04_ssh_top", "l1_04_ssh_full", "lab1-04-run-diff-ssh.png", (0, 17), 1),
        ("l1_04_ssh_bot", "l1_04_ssh_full", "lab1-04-run-diff-ssh.png", (15, 32), 1),
        ("l1_08_top", "l1_08_ssh_full", "lab1-08-push-graph-ssh.png", (0, 9), 2),
        ("l1_08_bot", "l1_08_ssh_full", "lab1-08-push-graph-ssh.png", (9, 23), 2),
        ("l2_03_top", "l2_03_ssh_full", "lab2-03-nida-config-ssh.png", (0, 8), 1),
        ("l2_03_bot", "l2_03_ssh_full", "lab2-03-nida-config-ssh.png", (5, 14), 1),
        ("l2_04_top", "l2_04_ssh_full", "lab2-04-commit-nida-ssh.png", (0, 10), 1),
        ("l2_04_bot", "l2_04_ssh_full", "lab2-04-commit-nida-ssh.png", (10, 24), 1),
        ("l2_05_top", "l2_05_ssh_full", "lab2-05-merge-ff-3way-ssh.png", (0, 9), 1),
        ("l2_05_bot", "l2_05_ssh_full", "lab2-05-merge-ff-3way-ssh.png", (9, 25), 1),
        ("l2_09_ssh", "l2_09_ssh_full", "lab2-09-commit-test25-ssh.png", (0, 19), 1),
        ("l2_13_top", "l2_13_ssh_full", "lab2-13-delete-push-graph-ssh.png", (0, 11), 2),
        ("l2_13_bot", "l2_13_ssh_full", "lab2-13-delete-push-graph-ssh.png", (11, 27), 2),
        ("l3_05_run", "l3_05_ssh_full", "lab3-05-commit-push-ssh.png", (0, 4), 2),
        ("l3_05_push", "l3_05_ssh_full", "lab3-05-commit-push-ssh.png", (3, 16), 2),
    ]
    for k, fk, fn, line_rng, f_drop in ssh_slices:
        reg.register(k, fn, is_ai=False, ssh_lines=line_rng, lossless_png=True)
        if fk not in reg.items:
            reg.register(fk, fn, is_ai=False, auto_ssh_crop=True, drop_bottom_lines=f_drop, lossless_png=True)

    # LAB 2 Step 12: crop cleanly ABOVE line 13 so neither slide nor Lightbox shows '(use "git commit" to conclude merge)'
    reg.register("l2_12_top", "lab2-12-run-commit-merge-ssh.png", is_ai=False, ssh_lines=(0, 13), lossless_png=True)
    reg.register("l2_12_bot", "lab2-12-run-commit-merge-ssh.png", is_ai=False, ssh_lines=(15, 24), lossless_png=True)

    # Real GIF frame extractions for LAB 2 Step 10 & LAB 3 Step 7 (cropped to clean real lines only)
    # LAB 2 Step 10: frame 35 split into merge conflict lines (0..6) & both modified lines (15..19); frame 58 starts at cat result.txt (19..33)
    reg.register("l2_10_merge", "lab2-10-conflict-abort-ssh.gif", gif_frame=35, ssh_lines=(0, 6), lossless_png=True)
    reg.register("l2_10_unmerged", "lab2-10-conflict-abort-ssh.gif", gif_frame=35, ssh_lines=(15, 19), lossless_png=True)
    reg.register("l2_10_gif_bot", "lab2-10-conflict-abort-ssh.gif", gif_frame=58, ssh_lines=(19, 33), lossless_png=True)

    # LAB 3 Step 7: frame 36 (git switch main + git pull + Fast-forward + cat result.txt 0.854/0.843, stopping before half prompt)
    reg.register("l3_07_gif_pull", "lab3-07-pull-graph-ssh.gif", gif_frame=36, ssh_lines=(0, 18), lossless_png=True)
    reg.register("l3_07_gif_pull_full", "lab3-07-pull-graph-ssh.gif", gif_frame=36, ssh_lines=(0, 18), lossless_png=True)
    # LAB 3 Step 7: frame 44 separated into result.txt score (8..11) and full 3-merge graph (11..27) for >= 16px readability at 720p
    reg.register("l3_07_res_only", "lab3-07-pull-graph-ssh.gif", gif_frame=44, crop_box=(0, 202, 544, 259), lossless_png=True)
    reg.register("l3_07_gif_graph", "lab3-07-pull-graph-ssh.gif", gif_frame=44, ssh_lines=(11, 27), lossless_png=True)
    reg.register("l3_07_gif_graph_full", "lab3-07-pull-graph-ssh.gif", gif_frame=44, ssh_lines=(8, 33), lossless_png=True)
    # LAB 3 Step 7.2: frame 70 (git branch -d exp/oversample + git branch * main + git status clean)
    reg.register("l3_07_gif_del", "lab3-07-pull-graph-ssh.gif", gif_frame=70, ssh_lines=(24, 33), lossless_png=True)
    reg.register("l3_07_gif_del_full", "lab3-07-pull-graph-ssh.gif", gif_frame=70, ssh_lines=(24, 33), lossless_png=True)

    # 3. JupyterLab real captures (1280x760) — tightly cropped to edited lines (~12-17 lines) + full for Lightbox
    jl_captures = [
        ("l1_04_jl", "lab1-04-jl-scaling.png", (290, 126, 1012, 434)),
        ("l2_01_jl", "lab2-01-jl-recall.png", (290, 340, 1012, 650)),
        ("l2_04_jl", "lab2-04-jl-readme.png", (290, 34, 800, 270)),
        ("l2_07_jl", "lab2-07-jl-split30.png", (290, 268, 1012, 468)),
        ("l2_09_jl", "lab2-09-jl-split25.png", (290, 268, 1012, 468)),
        ("l2_11_jl", "lab2-11-jl-resolve.png", (290, 268, 1012, 468)),
        ("l3_01_jl", "lab3-01-jl-oversample.png", (290, 104, 1012, 428)),
        ("l3_05_jl", "lab3-05-jl-balanced.png", (290, 220, 1012, 430)),
    ]
    for k, fn, box in jl_captures:
        reg.register(k, fn, is_ai=False, crop_box=box, lossless_png=True)
        reg.register(f"{k}_full", fn, is_ai=False, lossless_png=True)

    # 4. GitHub PR real screenshots — tightly cropped field-by-field (no whitespace/sidebar!) + full for Lightbox
    reg.register("pr_01_crop", "lab2-pr-01-banner.png", is_ai=False, crop_box=(16, 76, 1005, 224), lossless_png=True)
    reg.register("pr_01_full", "lab2-pr-01-banner.png", is_ai=False, lossless_png=True)

    reg.register("pr_02_base_title", "lab2-pr-02-form.png", is_ai=False, crop_box=(0, 32, 1080, 252), lossless_png=True)
    reg.register("pr_02_desc", "lab2-pr-02-form.png", is_ai=False, crop_box=(44, 380, 910, 540), lossless_png=True)
    reg.register("pr_02_btn", "lab2-pr-02-form.png", is_ai=False, crop_box=(860, 862, 1315, 980), lossless_png=True)
    reg.register("pr_02_full", "lab2-pr-02-form.png", is_ai=False, lossless_png=True)

    reg.register("pr_03_crop", "lab2-pr-03-created.png", is_ai=False, crop_box=(8, 12, 860, 272), lossless_png=True)
    reg.register("pr_03_full", "lab2-pr-03-created.png", is_ai=False, lossless_png=True)

    reg.register("pr_04_res", "lab2-pr-04-files.png", is_ai=False, crop_box=(75, 90, 620, 350), lossless_png=True)
    reg.register("pr_04_code", "lab2-pr-04-files.png", is_ai=False, crop_box=(85, 836, 1160, 1094), lossless_png=True)
    reg.register("pr_04_full", "lab2-pr-04-files.png", is_ai=False, lossless_png=True)

    reg.register("pr_05_top", "lab2-pr-05-comment.png", is_ai=False, crop_box=(150, 45, 1280, 355), lossless_png=True)
    reg.register("pr_05_btn", "lab2-pr-05-comment.png", is_ai=False, crop_box=(780, 520, 1320, 636), lossless_png=True)
    reg.register("pr_05_full", "lab2-pr-05-comment.png", is_ai=False, lossless_png=True)

    reg.register("pr_06_top", "lab2-pr-06-posted.png", is_ai=False, crop_box=(150, 0, 1345, 308), lossless_png=True)
    reg.register("pr_06_full", "lab2-pr-06-posted.png", is_ai=False, lossless_png=True)

    reg.register("pr_07_commits", "lab2-pr-07-updated.png", is_ai=False, crop_box=(60, 0, 965, 236), lossless_png=True)
    reg.register("pr_07_merge", "lab2-pr-07-updated.png", is_ai=False, crop_box=(0, 266, 1180, 506), lossless_png=True)
    reg.register("pr_07_full", "lab2-pr-07-updated.png", is_ai=False, lossless_png=True)

    reg.register("pr_08_msg", "lab2-pr-08-confirm.png", is_ai=False, crop_box=(60, 0, 960, 126), lossless_png=True)
    reg.register("pr_08_btn", "lab2-pr-08-confirm.png", is_ai=False, crop_box=(60, 460, 460, 584), lossless_png=True)
    reg.register("pr_08_full", "lab2-pr-08-confirm.png", is_ai=False, lossless_png=True)

    reg.register("pr_09_strip", "lab2-pr-09-merged.png", is_ai=False, crop_box=(0, 254, 1275, 424), lossless_png=True)
    reg.register("pr_09_full", "lab2-pr-09-merged.png", is_ai=False, lossless_png=True)

    return reg


def _render_cmd_bar_items(cmd_list):
    if len(cmd_list) == 1:
        c_txt, c_tone = cmd_list[0]
        return (
            f'<div class="cmd-bar tone-{esc(c_tone)}" data-anchor="cmd-bar">'
            f'  <span class="cmd-prompt" aria-hidden="true">$</span>'
            f'  <code class="cmd-text">{esc(c_txt)}</code>'
            f'  <button class="copy-btn" type="button" data-copy="{esc(c_txt)}">คัดลอกคำสั่ง</button>'
            f'</div>'
        )
    slots = []
    for c_txt, c_tone in cmd_list:
        weight = max(len(c_txt) + 14, 22)
        slots.append(
            f'<div class="cmd-slot tone-{esc(c_tone)}" style="flex:{weight}">'
            f'  <span class="cmd-prompt" aria-hidden="true">$</span>'
            f'  <code class="cmd-text">{esc(c_txt)}</code>'
            f'  <button class="copy-btn" type="button" data-copy="{esc(c_txt)}">คัดลอก</button>'
            f'</div>'
        )
    return f'<div class="cmd-bar-multi" data-anchor="cmd-bar">{"".join(slots)}</div>'


def render_slide(idx, total, s):
    sid = f"slide-{idx + 1:02d}"
    sg_attr = f' data-scene-group="{esc(s["scene_group"])}"' if s.get("scene_group") else ""
    if s["kind"] == "dark":
        return f"""
    <section class="slide dark-slide" data-id="{sid}" data-index="{idx}"{sg_attr}
             data-title="{esc(s['badge'] + ' · ' + s['title_plain'])}" data-group="{esc(s['group'])}">
      {s['html_inner']}
    </section>
        """

    ctx_cls = f"ctx-pill {s.get('ctx_cls', '')}".strip()
    ctx_html = f'<span class="{ctx_cls}">{esc(s["ctx_pill"])}</span>' if s.get("ctx_pill") else ""
    cmd_html = ""
    cap_cls = "caption-box no-cmd"
    if s.get("tab_cmds") is not None:
        tab_cmds = s["tab_cmds"]
        wraps = []
        has_frame0_cmd = bool(tab_cmds.get(0))
        if has_frame0_cmd:
            cap_cls = "caption-box"
        for f_idx in sorted(tab_cmds.keys()):
            c_list = tab_cmds[f_idx]
            if not c_list:
                continue
            act = " active" if f_idx == 0 else ""
            wraps.append(
                f'\n      <div class="tab-cmd-wrap{act}" data-frame="{f_idx}">{_render_cmd_bar_items(c_list)}</div>'
            )
        cmd_html = "".join(wraps)
    elif s.get("cmds"):
        cap_cls = "caption-box"
        cmd_html = "\n      " + _render_cmd_bar_items(s["cmds"])
    elif s.get("cmd"):
        cap_cls = "caption-box"
        cmd_html = "\n      " + _render_cmd_bar_items([(s["cmd"], s["cmd_tone"])])

    return f"""
    <section class="slide scene-slide" data-id="{sid}" data-index="{idx}"{sg_attr}
             data-title="{esc(s['badge'] + ' · ' + s['title_plain'])}" data-group="{esc(s['group'])}">
      <header class="hd">
        <div class="hd-top">
          <span class="kicker">{esc(s['kicker'])}</span>
          <span class="hd-badges">
            {ctx_html}
            <span class="frame-pill">{esc(s['badge'])} · หน้า {idx + 1} / {total}</span>
          </span>
        </div>
        <h2>{s['title']}</h2>
      </header>

      <div class="stage-wrap" title="คลิกเพื่อขยายเวที">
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
    reg = register_images()

    slides = []
    slides.extend(build_intro_and_config_slides(reg))   # 1–19  (19 slides)
    slides.extend(build_branch_and_merge_slides(reg))   # 20–47 (28 slides)
    slides.extend(build_pr_and_ml_slides(reg))          # 48–60 (13 slides)
    slides.extend(build_lab_slides(reg))                # 61–96 (36 slides)
    slides.extend(build_closing_slides(reg))            # 97–100 (4 slides)

    total = len(slides)
    assert total == 100, f"Expected 100 slides, got {total}"

    sprite_css, sp_stats, embedded_sp_vars = build_sprite_css(REQUIRED_SPRITES)
    font_css, font_bytes = build_font_css()
    img_js_map = reg.build_js_map()

    slides_html = "\n".join(render_slide(i, total, s) for i, s in enumerate(slides))

    page = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Week 03 · branch, merge, config และ pull request ในงาน ML (06048208 MLOps)</title>
<style>
{font_css}
{sprite_css}
{BASE_CSS}
</style>
</head>
<body>
<div id="viewport"><div id="deck">
{slides_html}
</div></div>
<div id="bar"></div>
<div id="hud">
  <button id="bo" title="สารบัญ (O)">☰</button>
  <button id="bp" title="ก่อนหน้า (←)">‹</button>
  <span id="count">1 / {total}</span>
  <button id="bn" title="ถัดไป (→)">›</button>
  <button id="bf" title="เต็มจอ (F)">⛶</button>
</div>
<div id="ov"></div>
<div id="lb"><div id="lb-hint">คลิกหรือกด Esc เพื่อปิด</div><div id="lb-inner"></div></div>
<script>
{img_js_map}
{APP_JS}
</script>
</body>
</html>
"""

    res = verify_final_html_assets(page, embedded_sp_vars, reg)

    with open(OUT_HTML, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)

    manifest = []
    for i, s in enumerate(slides):
        manifest.append({
            "page": i + 1,
            "id": f"slide-{i + 1:02d}",
            "kind": s["kind"],
            "group": s["group"],
            "badge": s["badge"],
            "title_plain": s["title_plain"],
            "has_ai": bool(s.get("has_ai", False)),
            "asset_note": s.get("asset_note", ""),
            "export_name": s.get("export_name"),
            "scene_group": s.get("scene_group"),
            "has_cmd": bool(s.get("cmd") or s.get("cmds") or (s.get("tab_cmds") and any(s["tab_cmds"].values()))),
            "allow_table": s["badge"] == "ตารางสรุปคำสั่ง",
        })
    with open(MANIFEST_JSON, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    html_size = os.path.getsize(OUT_HTML)
    total_sp = sum(b for _, _, _, b in sp_stats)
    total_img = sum(reg.items[k]["raw_bytes"] for k in reg.used_keys)
    exports_cnt = sum(1 for m in manifest if m["export_name"])
    print(f"OK wrote {os.path.relpath(OUT_HTML, ROOT_DIR)}")
    print(f"  slides: {total} | exports mapped: {exports_cnt} | file size: {html_size / (1024 * 1024):.2f} MB ({html_size:,} bytes)")
    print(f"  sprites embedded once: {res['sprites_verified']} vars ({total_sp/1024:.1f} KB raw PNG)")
    print(f"  images embedded once: {res['images_verified']} keys ({total_img/1024:.1f} KB raw)")
    print(f"  fonts embedded offline: {font_bytes/1024:.1f} KB")
    if html_size > 25 * 1024 * 1024:
        raise RuntimeError(f"HTML file exceeds 25 MB limit: {html_size:,} bytes")


if __name__ == "__main__":
    main()
