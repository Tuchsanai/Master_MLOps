"""Week 03 Full Deck Asset Loader (site/tools/assets_loader.py).

- โหลดหลักฐานกลางจาก source/canonical_output_tty.txt
- ฝัง sprite ครั้งเดียวต่อชิ้น
- ฝังภาพ AI (WebP) และภาพหน้าจอจริง (PNG lossless พร้อมครอปเฉพาะส่วนอ่านชัด และรองรับดึงเฟรมจาก GIF)
- ฝังฟอนต์ Noto Sans Thai / Noto Sans / Noto Sans Mono แบบออฟไลน์ 100%
"""
import base64
import html
import io
import os
import re
from PIL import Image, ImageChops

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.dirname(TOOLS_DIR)
ROOT_DIR = os.path.dirname(SITE_DIR)

CANONICAL_TTY_PATH = os.path.join(ROOT_DIR, "source", "canonical_output_tty.txt")

SPRITE_SEARCH_DIRS = [
    os.path.join(ROOT_DIR, "sprites"),
    os.path.join(ROOT_DIR, "source", "w02_build", "sprites"),
]

IMAGE_SEARCH_DIRS = [
    os.path.join(ROOT_DIR, "img"),
    os.path.join(ROOT_DIR, "source", "capture"),
    os.path.join(ROOT_DIR, "source", "media", "current_week03"),
    ROOT_DIR,
]


def esc(s):
    return html.escape(str(s), quote=True)


# ------------------------------------------------------------------ 1. Canonical TTY evidence
def load_canonical_lines():
    if not os.path.isfile(CANONICAL_TTY_PATH):
        raise FileNotFoundError(f"ไม่พบไฟล์หลักฐานกลาง: {CANONICAL_TTY_PATH}")
    with open(CANONICAL_TTY_PATH, "r", encoding="utf-8") as f:
        return f.read().splitlines()


CANONICAL_LINES = load_canonical_lines()


def canonical_cmd(line_no, expected_prefix=None):
    """ดึงคำสั่งหลัง '$ ' จากบรรทัดที่ระบุใน source/canonical_output_tty.txt (1-based) แบบตรงตัว"""
    raw = CANONICAL_LINES[line_no - 1]
    if not raw.startswith("$ "):
        raise ValueError(f"canonical_output_tty.txt line {line_no} ไม่ขึ้นต้นด้วย '$ ': {raw!r}")
    cmd = raw[2:]
    if expected_prefix and not cmd.startswith(expected_prefix):
        raise ValueError(f"canonical_output_tty.txt line {line_no} ไม่ตรงกับ {expected_prefix!r}: {cmd!r}")
    return cmd


def canonical_line(line_no, must_contain=None):
    """ดึงบรรทัดผลลัพธ์ตรงตัวจาก source/canonical_output_tty.txt (1-based)"""
    raw = CANONICAL_LINES[line_no - 1]
    if must_contain and must_contain not in raw:
        raise ValueError(f"canonical_output_tty.txt line {line_no} ไม่มี {must_contain!r}: {raw!r}")
    return raw


# ------------------------------------------------------------------ 2. Sprites
SPRITE_MAX_DIM = {
    "commit_node": 200,
    "branch_tag": 200,
    "head_pin": 200,
    "merge_join": 240,
    "conflict_paper": 400,
    "copy_cards": 320,
    "scissors_split": 340,
    "person_intern": 220,
    "person_mentor": 220,
    "person_teammate": 220,
    "bell_alert": 220,
    "shield_check": 220,
    "gear_config": 220,
    "magnifier_review": 240,
    "file_py": 170,
    "file_result": 170,
    "file_readme": 170,
    "file_pkl": 170,
    "file_csv": 170,
    "file_gitignore": 170,
    "envelope": 200,
    "tray": 260,
    "laptop": 260,
    "vault": 240,
    "stop": 200,
}


def compute_crop_bbox(im, pad=6):
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg).convert("L")
    mask = diff.point(lambda x: 255 if x > 10 else 0)
    bbox = mask.getbbox()
    if not bbox:
        return (0, 0, im.width, im.height)
    return (
        max(0, bbox[0] - pad),
        max(0, bbox[1] - pad),
        min(im.width, bbox[2] + pad),
        min(im.height, bbox[3] + pad),
    )


def finalize_sprite_png(im, max_dim):
    if max(im.width, im.height) > max_dim:
        im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r >= 248 and g >= 248 and b >= 248:
                px[x, y] = (255, 255, 255)
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True)
    raw = buf.getvalue()
    return base64.b64encode(raw).decode("ascii"), im.size, len(raw)


def find_sprite_path(name):
    for d in SPRITE_SEARCH_DIRS:
        cand = os.path.join(d, f"{name}.png")
        if os.path.isfile(cand):
            return cand
    raise FileNotFoundError(f"ไม่พบไฟล์ sprite '{name}.png' ใน {SPRITE_SEARCH_DIRS}")


def build_sprite_css(sprite_names):
    vars_css = []
    cls_css = []
    stats = []
    embedded_vars = []
    for name in sprite_names:
        path = find_sprite_path(name)
        raw_im = Image.open(path).convert("RGB")
        bbox = compute_crop_bbox(raw_im, pad=6)
        cropped = raw_im.crop(bbox)
        max_dim = SPRITE_MAX_DIM.get(name, 240)
        b64, (w, h), nb = finalize_sprite_png(cropped, max_dim)
        css_name = name.replace("_", "-")
        var_name = f"--sp-{css_name}"
        vars_css.append(f'  {var_name}: url("data:image/png;base64,{b64}");')
        cls_css.append(f".sp-{css_name} {{ background-image: var({var_name}); }}")
        stats.append((name, w, h, nb))
        embedded_vars.append(var_name)
    return ":root {\n" + "\n".join(vars_css) + "\n}\n" + "\n".join(cls_css), stats, embedded_vars


# ------------------------------------------------------------------ 3. Image Registry
def auto_ssh_crop_box(im, min_w=620, min_h=84, pad_r=18, pad_b=12, drop_bottom_lines=0):
    """ครอปพื้นที่ว่างด้านล่างและขวาของหน้าต่าง PowerShell (ตัดแถบ scrollbar ขวาและเลือกตัดบรรทัดท้ายออก)"""
    w, h = im.size
    body = im.crop((6, 46, w - 18, h - 6)).convert("RGB")
    bg = Image.new("RGB", body.size, (12, 12, 12))
    diff = ImageChops.difference(body, bg).convert("L")
    bbox = diff.point(lambda x: 255 if x > 18 else 0).getbbox()
    if not bbox:
        return (0, 0, w, h)
    y_end = bbox[3] + 46
    if drop_bottom_lines > 0:
        # Snap cleanly to the bottom of the last kept line (line pitch 19px, header starts at y=48)
        last_line_idx = max(0, int((y_end - 49) // 19.0))
        kept_lines = max(1, last_line_idx + 1 - drop_bottom_lines)
        y_end = 48 + int(round(kept_lines * 19.0)) + 2
        # Re-measure right bound within the remaining vertical slice
        sub = im.crop((6, 46, w - 18, min(h - 6, y_end))).convert("RGB")
        sub_bg = Image.new("RGB", sub.size, (12, 12, 12))
        sub_diff = ImageChops.difference(sub, sub_bg).convert("L")
        sub_bbox = sub_diff.point(lambda x: 255 if x > 18 else 0).getbbox()
        x_end = (sub_bbox[2] + 6) if sub_bbox else (bbox[2] + 6)
        bottom = min(h, max(y_end, min_h))
    else:
        x_end = bbox[2] + 6
        bottom = min(h, max(y_end + pad_b, min_h))
    right = min(w - 14, max(x_end + pad_r, min_w))
    return (0, 0, right, bottom)


def ssh_line_crop_box(im, start_line=0, end_line=None, min_w=540, pad_r=14):
    """ครอปช่วงบรรทัด [start_line, end_line) ของหน้าต่าง PowerShell (0-based, line pitch 19px)."""
    w, h = im.size
    y0 = 0 if start_line == 0 else max(46, 48 + int(round(start_line * 19.0)) - 1)
    if end_line is None:
        y1 = h - 6
    else:
        y1 = min(h, 48 + int(round(end_line * 19.0)) + 2)
    # Measure horizontal extent within the vertical slice (excluding titlebar at y < 46 and right scrollbar)
    scan_top = max(46, y0)
    sub = im.crop((4, scan_top, w - 18, max(scan_top + 10, y1))).convert("RGB")
    bg = Image.new("RGB", sub.size, (12, 12, 12))
    diff = ImageChops.difference(sub, bg).convert("L")
    bbox = diff.point(lambda x: 255 if x > 18 else 0).getbbox()
    x_end = (bbox[2] + 4) if bbox else (w - 18)
    right = min(w - 14, max(x_end + pad_r, min_w))
    return (0, y0, right, y1)


class ImageRegistry:
    def __init__(self):
        self.items = {}
        self.used_keys = set()

    def resolve_path(self, rel_path):
        for root in IMAGE_SEARCH_DIRS:
            cand = os.path.join(root, rel_path)
            if os.path.isfile(cand):
                return cand
        raise FileNotFoundError(f"ไม่พบไฟล์ภาพที่ระบุ: {rel_path}")

    def register(
        self,
        key,
        rel_path,
        max_width=1600,
        is_ai=False,
        crop_box=None,
        auto_ssh_crop=False,
        drop_bottom_lines=0,
        ssh_lines=None,
        gif_frame=None,
        lossless_png=False,
        webp_quality=86,
    ):
        if key in self.items:
            return key
        full_path = self.resolve_path(rel_path)
        ext = os.path.splitext(full_path)[1].lower()
        im = Image.open(full_path)

        if gif_frame is not None:
            im.seek(gif_frame)
            im = im.convert("RGB")
            ext = ".png"  # Save extracted GIF frame as crisp lossless PNG

        if ssh_lines is not None:
            s_ln, e_ln = ssh_lines
            crop_box = ssh_line_crop_box(im, start_line=s_ln, end_line=e_ln)
        elif auto_ssh_crop:
            crop_box = auto_ssh_crop_box(im, drop_bottom_lines=drop_bottom_lines)
        if crop_box is not None:
            im = im.crop(crop_box)

        w, h = im.size
        if w > max_width:
            nh = int(round(h * (max_width / w)))
            im = im.resize((max_width, nh), Image.Resampling.LANCZOS)
            w, h = im.size

        if ext in (".jpg", ".jpeg"):
            buf = io.BytesIO()
            im.convert("RGB").save(buf, format="JPEG", quality=88, optimize=True)
            raw = buf.getvalue()
            mime = "image/jpeg"
        elif ext == ".png":
            if is_ai and not lossless_png:
                buf = io.BytesIO()
                im.convert("RGB").save(buf, format="WEBP", quality=webp_quality, method=4)
                raw = buf.getvalue()
                mime = "image/webp"
            else:
                buf = io.BytesIO()
                im.convert("RGB").save(buf, format="PNG", optimize=True)
                raw = buf.getvalue()
                mime = "image/png"
        elif ext == ".gif":
            with open(full_path, "rb") as f:
                raw = f.read()
            mime = "image/gif"
        else:
            raise ValueError(f"ไม่รองรับนามสกุลไฟล์ภาพ: {rel_path}")

        b64 = base64.b64encode(raw).decode("ascii")
        self.items[key] = {
            "path": full_path,
            "rel": rel_path,
            "mime": mime,
            "data_uri": f"data:{mime};base64,{b64}",
            "w": w,
            "h": h,
            "raw_bytes": len(raw),
            "is_ai": is_ai,
        }
        return key

    def mark_used(self, key):
        if key not in self.items:
            raise KeyError(f"อ้างภาพที่ยังไม่ได้ลงทะเบียน: {key}")
        self.used_keys.add(key)
        return key

    def build_js_map(self):
        entries = []
        for key in sorted(self.used_keys):
            uri = self.items[key]["data_uri"]
            entries.append(f'  "{key}": "{uri}"')
        return "const IMG_ASSETS = {\n" + ",\n".join(entries) + "\n};"


# ------------------------------------------------------------------ 4. Offline Fonts
FONT_FILES = [
    ("NotoSansThaiEmbed", 400, "/usr/share/fonts/truetype/noto/NotoSansThai-Regular.ttf", None),
    ("NotoSansThaiEmbed", 700, "/usr/share/fonts/truetype/noto/NotoSansThai-Bold.ttf", None),
    ("NotoSansEmbed", 400, "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf", "U+0020-007E,U+00A0-00FF,U+2010-2027,U+2190-21FF,U+2713,U+2717"),
    ("NotoSansEmbed", 700, "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", "U+0020-007E,U+00A0-00FF,U+2010-2027,U+2190-21FF,U+2713,U+2717"),
    ("NotoMonoEmbed", 400, "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf", "U+0020-007E,U+00A0-00FF,U+2010-2027,U+2190-21FF,U+2713"),
    ("NotoMonoEmbed", 700, "/usr/share/fonts/truetype/noto/NotoSansMono-Bold.ttf", "U+0020-007E,U+00A0-00FF,U+2010-2027,U+2190-21FF,U+2713"),
]


def load_font_bytes(path, unicodes):
    if not os.path.isfile(path):
        return None
    if not unicodes:
        with open(path, "rb") as f:
            return f.read()
    try:
        from fontTools import subset
        from fontTools.ttLib import TTFont

        opts = subset.Options()
        opts.layout_features = ["kern", "liga"]
        opts.hinting = False
        opts.desubroutinize = True
        font = TTFont(path, recalcTimestamp=False)
        subsetter = subset.Subsetter(options=opts)
        subsetter.populate(unicodes=subset.parse_unicodes(unicodes))
        subsetter.subset(font)
        buf = io.BytesIO()
        font.save(buf)
        return buf.getvalue()
    except Exception:
        with open(path, "rb") as f:
            return f.read()


def build_font_css():
    faces = []
    total = 0
    for family, weight, path, unicodes in FONT_FILES:
        raw = load_font_bytes(path, unicodes)
        if not raw:
            continue
        total += len(raw)
        b64 = base64.b64encode(raw).decode("ascii")
        faces.append(
            f'@font-face {{ font-family: "{family}"; font-weight: {weight}; font-style: normal; '
            f'font-display: swap; src: url("data:font/ttf;base64,{b64}") format("truetype"); }}'
        )
    return "\n".join(faces), total


# ------------------------------------------------------------------ 5. Final HTML Asset Verification
def verify_final_html_assets(html_text, expected_sprite_vars, img_registry):
    errors = []
    for var_name in expected_sprite_vars:
        pat = re.compile(rf'{re.escape(var_name)}\s*:\s*url\("data:image/png;base64,([A-Za-z0-9+/=]+)"\)')
        m = pat.search(html_text)
        if not m or len(m.group(1)) < 100:
            errors.append(f"ขาดข้อมูล sprite ใน HTML สุดท้าย: {var_name}")

    used_sp_classes = set()
    for m_cls in re.finditer(r'class="([^"]+)"', html_text):
        for tok in m_cls.group(1).split():
            if tok.startswith("sp-") and tok != "sp-abs":
                used_sp_classes.add(tok[3:])
    for cls_suf in sorted(used_sp_classes):
        var_name = f"--sp-{cls_suf}"
        if var_name not in expected_sprite_vars:
            errors.append(f"HTML อ้างคลาส .sp-{cls_suf} แต่ไม่มี {var_name} ฝังอยู่")

    referenced_assets = set(re.findall(r'data-(?:full-)?asset="([^"]+)"', html_text))
    for key in sorted(referenced_assets):
        pat = re.compile(rf'"{re.escape(key)}"\s*:\s*"data:image/[a-zA-Z0-9.+-]+;base64,([A-Za-z0-9+/=]+)"')
        matches = pat.findall(html_text)
        if len(matches) != 1 or len(matches[0]) < 100:
            rel = img_registry.items[key]["rel"] if key in img_registry.items else key
            errors.append(f"ภาพ '{key}' ({rel}) ไม่ได้ฝังครบ 1 ครั้งใน HTML สุดท้าย (พบ {len(matches)})")

    ext_srcs = re.findall(r'<(?:img|script|link)\b[^>]+(?:src|href)="https?://', html_text)
    if ext_srcs:
        errors.append(f"พบแท็กโหลดทรัพยากรภายนอก: {ext_srcs[:3]}")
    ext_css_urls = re.findall(r'url\(["\']?https?://', html_text)
    if ext_css_urls:
        errors.append(f"พบ CSS url() ภายนอก: {ext_css_urls[:3]}")

    if errors:
        raise RuntimeError("Asset Verification FAILED:\n  - " + "\n  - ".join(errors))
    return {
        "sprites_verified": len(expected_sprite_vars),
        "images_verified": len(referenced_assets),
    }
