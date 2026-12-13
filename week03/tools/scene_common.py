"""Helper กลางสำหรับสร้างสไลด์และเวที Week 03 (พิกัดคงที่ 1456x648)."""
import html
import re
from assets_loader import esc

# พิกัดแกน X คงที่สำหรับกราฟ commit 5–6 จุด
GRID_CX = [110, 326, 542, 758, 974, 1190]
GRID_NODE_W = 176
GRID_NODE_H = 104
GRID_NODE_TOP = 198
GRID_NODE_CY = GRID_NODE_TOP + GRID_NODE_H // 2  # 250

# 6 commit หลักจาก source/canonical_output_tty.txt
W02_COMMITS = [
    ("e4f237e", "เริ่มต้น"),
    ("c994c14", "ตั้ง seed"),
    ("2f7fd4b", ".gitignore"),
    ("e8ca78a", "ตัด days_late"),
    ("22fb8b1", "คืนค่า 0.880"),
]
SCALING_COMMIT = ("0e566e0", "แก้ scaling")


def plain_title(title_html):
    """แปลง HTML title เป็นข้อความธรรมดาโดยไม่ปล่อย HTML entity รั่วออกในสารบัญ."""
    stripped = re.sub(r"<[^>]+>", " ", title_html)
    unescaped = html.unescape(stripped)
    return re.sub(r"\s+", " ", unescaped).strip()


def render_stage_badges(has_ai=True, extra_pill=None):
    pills = []
    if extra_pill:
        pills.append(f'<span class="meta-pill warn">{esc(extra_pill)}</span>')
    if has_ai:
        pills.append('<span class="meta-pill">ภาพประกอบสร้างด้วย AI</span>')
    if not pills:
        return ""
    return '<div class="stage-meta" data-anchor="stage-meta">' + "".join(pills) + "</div>"


def dark_slide(reg, group, badge, asset_key, kicker, title, subtitle, chips=None, kicker_tone="", is_ai=None):
    reg.mark_used(asset_key)
    ai_flag = reg.items[asset_key]["is_ai"] if is_ai is None else is_ai
    chips_html = ""
    if chips:
        chips_html = '<div class="dark-meta">' + "".join(
            f'<span class="dark-chip{" " + tone if tone else ""}">{esc(txt)}</span>'
            for txt, tone in chips
        ) + "</div>"
    ai_html = '<div class="dark-ai-pill">ภาพประกอบสร้างด้วย AI</div>' if ai_flag else ""
    k_cls = f"dark-kicker {kicker_tone}".strip()
    return {
        "kind": "dark",
        "group": group,
        "badge": badge,
        "title_plain": plain_title(title),
        "has_ai": ai_flag,
        "asset_note": reg.items[asset_key]["rel"],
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


def content_slide(
    group,
    badge,
    kicker,
    title,
    stage_html,
    caption,
    cmd=None,
    cmds=None,
    tab_cmds=None,
    cmd_tone="teal",
    ctx_pill=None,
    ctx_cls="",
    has_ai=True,
    asset_note="sprite + HTML/SVG",
    export_name=None,
    scene_group=None,
):
    return {
        "kind": "content",
        "group": group,
        "badge": badge,
        "kicker": kicker,
        "title": title,
        "title_plain": plain_title(title),
        "stage_html": stage_html,
        "caption": caption,
        "cmd": cmd,
        "cmds": cmds,
        "tab_cmds": tab_cmds,
        "cmd_tone": cmd_tone,
        "ctx_pill": ctx_pill,
        "ctx_cls": ctx_cls,
        "has_ai": has_ai,
        "asset_note": asset_note,
        "export_name": export_name,
        "scene_group": scene_group,
    }


def render_commit_nodes_and_links(count=5, tip_idx=4, extra_classes=None):
    """สร้างโหนด commit ที่พิกัดคงที่ GRID_CX[0..count-1] และลูกศรชี้ซ้ายหา parent เสมอ."""
    extra_classes = extra_classes or {}
    commits = list(W02_COMMITS)
    if count >= 6:
        commits.append(SCALING_COMMIT)
    nodes_html = []
    links_svg = []
    for i in range(count):
        sha, msg = commits[i]
        x = GRID_CX[i] - GRID_NODE_W // 2
        cls = "cnode"
        if i == tip_idx:
            cls += " cn-tip"
        if i in extra_classes:
            cls += " " + extra_classes[i]
        nodes_html.append(
            f'<div class="{cls}" data-anchor="cnode-{i+1}" '
            f'style="left:{x}px;top:{GRID_NODE_TOP}px;width:{GRID_NODE_W}px;height:{GRID_NODE_H}px">'
            f'  <div class="cn-top">'
            f'    <div class="sp sp-commit-node" style="width:32px;height:32px;flex:none"></div>'
            f'    <span class="cn-sha">{esc(sha)}</span>'
            f'  </div>'
            f'  <div class="cn-msg">{esc(msg)}</div>'
            f'</div>'
        )
        if i > 0:
            x1 = GRID_CX[i - 1] + GRID_NODE_W // 2 + 2
            x2 = GRID_CX[i] - GRID_NODE_W // 2 - 2
            links_svg.append(
                f'<line x1="{x1 + 10}" y1="{GRID_NODE_CY}" x2="{x2}" y2="{GRID_NODE_CY}" stroke="#12305e" stroke-width="4"/>'
                f'<polygon points="{x1},{GRID_NODE_CY} {x1 + 13},{GRID_NODE_CY - 7} {x1 + 13},{GRID_NODE_CY + 7}" fill="#12305e"/>'
            )
    return "".join(nodes_html), "".join(links_svg)


def guess_box_html(text_html, left=754, top=484, width=686, height=114, anchor="guess-box"):
    return (
        f'<div class="guess-box" data-anchor="{esc(anchor)}" '
        f'style="left:{left}px;top:{top}px;width:{width}px;height:{height}px">'
        f'  <div class="guess-qmark">?</div>'
        f'  <div class="guess-text">{text_html}</div>'
        f'</div>'
    )


def mini_term_html(body_html, left=16, top=484, width=722, height=114, anchor="mini-term", body_style=""):
    st = f' style="{body_style}"' if body_style else ""
    return (
        f'<div class="mini-term" data-anchor="{esc(anchor)}" '
        f'style="left:{left}px;top:{top}px;width:{width}px;height:{height}px">'
        f'  <div class="mt-body"{st}>{body_html}</div>'
        f'</div>'
    )
