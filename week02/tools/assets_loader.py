"""โหลดหลักฐานกลาง (canonical_output.txt), ฝัง sprites/ภาพ/GIF/ฟอนต์ครั้งเดียวต่อไฟล์ และตรวจ I6 บน HTML สุดท้าย"""
import base64
from collections import deque
import html
import io
import os
import re
from PIL import Image, ImageChops

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.dirname(TOOLS_DIR)
ROOT_DIR = os.path.dirname(SITE_DIR)

SITE_ASSETS_DIR = os.path.join(SITE_DIR, "assets")
SPRITE_DIR = os.path.join(SITE_ASSETS_DIR, "sprites")
_LOCAL_CANONICAL = os.path.join(TOOLS_DIR, "canonical_output.txt")
CANONICAL_PATH = _LOCAL_CANONICAL if os.path.isfile(_LOCAL_CANONICAL) else os.path.join(ROOT_DIR, "canonical_output.txt")

# ค้นหาสื่อ: รองรับทั้งโครงงานนี้ (source/media/...) และชุดส่งมอบ deliver/
MEDIA_SEARCH_ROOTS = [
    SITE_DIR,
    os.path.join(ROOT_DIR, "source", "media"),
    ROOT_DIR,
]


def esc(s):
    return html.escape(str(s), quote=True)


# ------------------------------------------------------------------ 1. Canonical evidence
def load_canonical_lines():
    if not os.path.isfile(CANONICAL_PATH):
        raise FileNotFoundError(f"ไม่พบไฟล์หลักฐานกลาง: {CANONICAL_PATH}")
    with open(CANONICAL_PATH, "r", encoding="utf-8") as f:
        return f.read().splitlines()


CANONICAL_LINES = load_canonical_lines()


def canonical_cmd(line_no, expected_prefix=None):
    """ดึงคำสั่งหลัง '$ ' จากบรรทัดที่ระบุใน canonical_output.txt (1-based) แบบตรงตัว"""
    raw = CANONICAL_LINES[line_no - 1]
    if not raw.startswith("$ "):
        raise ValueError(f"canonical_output.txt L{line_no} ไม่ขึ้นต้นด้วย '$ ': {raw!r}")
    cmd = raw[2:]
    if expected_prefix and not cmd.startswith(expected_prefix):
        raise ValueError(f"canonical_output.txt L{line_no} ไม่ตรงกับ {expected_prefix!r}: {cmd!r}")
    return cmd


def canonical_line(line_no, must_contain=None):
    """ดึงบรรทัดผลลัพธ์ตรงตัวจาก canonical_output.txt (1-based)"""
    raw = CANONICAL_LINES[line_no - 1]
    if must_contain and must_contain not in raw:
        raise ValueError(f"canonical_output.txt L{line_no} ไม่มี {must_contain!r}: {raw!r}")
    return raw


# ------------------------------------------------------------------ 2. Sprites (16 files -> 17 CSS vars)
REQUIRED_SPRITES = [
    "laptop",
    "gpu",
    "tray",
    "camera",
    "album",
    "vault",
    "file_py",
    "file_csv",
    "file_pkl",
    "file_result",
    "file_readme",
    "file_gitignore",
    "flag",
    "bookmark",
    "envelope",
    "stop",
]

SPRITE_MAX_DIM = {
    "laptop": 380,
    "gpu": 380,
    "tray": 480,
    "camera": 340,
    "album": 360,
    "vault": 360,
    "flag": 240,
    "bookmark": 240,
    "envelope": 220,
    "stop": 200,
    "file_py": 180,
    "file_csv": 180,
    "file_pkl": 180,
    "file_result": 180,
    "file_readme": 180,
    "file_gitignore": 180,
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
            if r >= 250 and g >= 250 and b >= 250:
                px[x, y] = (255, 255, 255)
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True)
    raw = buf.getvalue()
    return base64.b64encode(raw).decode("ascii"), im.size, len(raw)


def make_camera_rest_image(raw_cam):
    """ซ่อนลำแสงแฟลชส้มที่ติดมากับ camera.png (รองรับทุกความละเอียด เช่น 512x512 หรือ 1024x1024)
    โดยคงขนาดและ bbox เดียวกับ camera_flash เป๊ะ เพื่อให้ตัวกล้องนิ่ง 0 px ทุกเฟรม"""
    im = raw_cam.copy()
    px = im.load()
    w, h = im.size
    sx = w / 1024.0
    sy = h / 1024.0

    visited = [[False] * w for _ in range(h)]
    beam_mask = [[False] * w for _ in range(h)]
    q = deque()
    for x in range(w):
        q.append((x, 0))
        q.append((x, h - 1))
    for y in range(h):
        q.append((0, y))
        q.append((w - 1, y))

    def is_bg_or_beam(x, y):
        r, g, b = px[x, y]
        ox = x / sx
        oy = y / sy
        in_beam_zone = (ox < 342) or (oy > 670) or ((oy - 518) > (ox - 332) * 1.24)
        if not in_beam_zone:
            return r >= 246 and g >= 246 and b >= 246
        if r >= 245 and g >= 245 and b >= 245:
            return True
        if r >= 165 and (r - b) >= 6 and g >= 120:
            return True
        if r >= 218 and g >= 208 and b >= 198:
            return True
        return False

    while q:
        x, y = q.popleft()
        if x < 0 or x >= w or y < 0 or y >= h or visited[y][x]:
            continue
        visited[y][x] = True
        if is_bg_or_beam(x, y):
            beam_mask[y][x] = True
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                    q.append((nx, ny))

    for y in range(h):
        for x in range(w):
            if beam_mask[y][x]:
                px[x, y] = (255, 255, 255)
            else:
                r, g, b = px[x, y]
                ox = x / sx
                oy = y / sy
                if 515 <= ox <= 630 and 270 <= oy <= 375 and r > 170 and (r - b) > 25:
                    lum = int(0.3 * r + 0.5 * g + 0.2 * b)
                    px[x, y] = (
                        min(220, int(lum * 0.78)),
                        min(230, int(lum * 0.85)),
                        min(240, int(lum * 0.92)),
                    )
    return im


def build_sprite_css():
    vars_css = []
    cls_css = []
    stats = []
    embedded_vars = []
    for name in REQUIRED_SPRITES:
        path = os.path.join(SPRITE_DIR, f"{name}.png")
        if not os.path.isfile(path):
            raise FileNotFoundError(f"[I6] ไม่พบไฟล์ sprite ที่จำเป็น: {path}")
        raw_im = Image.open(path).convert("RGB")
        bbox = compute_crop_bbox(raw_im, pad=6)
        max_dim = SPRITE_MAX_DIM.get(name, 300)

        if name == "camera":
            cam_flash = raw_im.crop(bbox)
            b64_f, (wf, hf), nbf = finalize_sprite_png(cam_flash, max_dim)
            vars_css.append(f'  --sp-camera-flash: url("data:image/png;base64,{b64_f}");')
            cls_css.append(".sp-camera-flash { background-image: var(--sp-camera-flash); }")
            stats.append(("camera_flash", wf, hf, nbf))
            embedded_vars.append("--sp-camera-flash")

            cam_rest = make_camera_rest_image(raw_im).crop(bbox)
            b64_r, (wr, hr), nbr = finalize_sprite_png(cam_rest, max_dim)
            vars_css.append(f'  --sp-camera-rest: url("data:image/png;base64,{b64_r}");')
            cls_css.append(".sp-camera-rest { background-image: var(--sp-camera-rest); }")
            stats.append(("camera_rest", wr, hr, nbr))
            embedded_vars.append("--sp-camera-rest")
        else:
            cropped = raw_im.crop(bbox)
            b64, (w, h), nb = finalize_sprite_png(cropped, max_dim)
            css_name = name.replace("_", "-")
            var_name = f"--sp-{css_name}"
            vars_css.append(f'  {var_name}: url("data:image/png;base64,{b64}");')
            cls_css.append(f".sp-{css_name} {{ background-image: var({var_name}); }}")
            stats.append((name, w, h, nb))
            embedded_vars.append(var_name)

    return ":root {\n" + "\n".join(vars_css) + "\n}\n" + "\n".join(cls_css), stats, embedded_vars


# ------------------------------------------------------------------ 3. Image Registry (embed once, reuse anywhere)
class ImageRegistry:
    """ลงทะเบียนภาพทั้งหมดที่สเปกระบุ (I6): หาไม่เจอ -> ล้มทันทีพร้อมชื่อไฟล์
    ฝัง base64 ครั้งเดียวต่อไฟล์ต้นทาง แล้วให้ <img> อ้างซ้ำผ่าน data-asset (hydrate ทันทีก่อนแสดง)"""

    def __init__(self):
        self.items = {}  # key -> {path, rel, mime, data_uri, w, h, raw_bytes, is_ai}
        self.used_keys = set()

    def resolve_path(self, rel_path):
        # 1. ลองใต้ site/assets/ ก่อนสำหรับไฟล์ใหม่ w02-*.jpg
        cand0 = os.path.join(SITE_ASSETS_DIR, rel_path)
        if os.path.isfile(cand0):
            return cand0
        # 2. ค้นใต้ MEDIA_SEARCH_ROOTS (เช่น assets/git-01-pain.jpg, 00_LAB1/images/07b-code.png)
        for root in MEDIA_SEARCH_ROOTS:
            cand = os.path.join(root, rel_path)
            if os.path.isfile(cand):
                return cand
        raise FileNotFoundError(f"[I6] ไม่พบไฟล์ภาพที่สเปกระบุ: {rel_path}")

    def register(self, key, rel_path, max_width=1600, is_ai=False, jpeg_quality=86):
        if key in self.items:
            return key
        full_path = self.resolve_path(rel_path)
        ext = os.path.splitext(full_path)[1].lower()

        if ext == ".gif":
            with open(full_path, "rb") as f:
                raw = f.read()
            im = Image.open(io.BytesIO(raw))
            w, h = im.size
            mime = "image/gif"
        elif ext in (".jpg", ".jpeg"):
            im = Image.open(full_path).convert("RGB")
            if im.width > max_width:
                nh = int(round(im.height * (max_width / im.width)))
                im = im.resize((max_width, nh), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                im.save(buf, format="JPEG", quality=jpeg_quality, optimize=True)
                raw = buf.getvalue()
            else:
                with open(full_path, "rb") as f:
                    raw = f.read()
            w, h = im.size
            mime = "image/jpeg"
        elif ext == ".png":
            im = Image.open(full_path)
            w, h = im.size
            orig_size = os.path.getsize(full_path)
            # Re-encode หน้าจอ LAB ขนาดใหญ่ (> 220 KB หรือกว้าง > max_width) เป็น WebP/JPG กว้าง <= 1600 px
            if w > max_width or orig_size > 220 * 1024:
                if w > max_width:
                    nh = int(round(h * (max_width / w)))
                    im = im.resize((max_width, nh), Image.Resampling.LANCZOS)
                    w, h = im.size
                buf = io.BytesIO()
                im.convert("RGB").save(buf, format="WEBP", quality=86, method=4)
                raw = buf.getvalue()
                mime = "image/webp"
            else:
                with open(full_path, "rb") as f:
                    raw = f.read()
                mime = "image/png"
        else:
            raise ValueError(f"[I6] ไม่รองรับนามสกุลไฟล์ภาพ: {rel_path}")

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
            raise KeyError(f"[I6] อ้างภาพที่ยังไม่ได้ลงทะเบียน: {key}")
        self.used_keys.add(key)
        return key

    def build_js_map(self):
        # ฝังเฉพาะภาพที่ถูกใช้งานจริง ครั้งเดียวต่อคีย์
        entries = []
        for key in sorted(self.used_keys):
            uri = self.items[key]["data_uri"]
            entries.append(f'  "{key}": "{uri}"')
        return "const IMG_ASSETS = {\n" + ",\n".join(entries) + "\n};"


# ------------------------------------------------------------------ 4. Offline Fonts (Noto Sans Thai / Sans / Mono)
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
    bundled = os.path.join(SITE_ASSETS_DIR, "git-fonts.css")
    if os.path.isfile(bundled):
        with open(bundled, encoding="utf8") as file:
            css = file.read()
        return css, sum(len(base64.b64decode(data)) for data in re.findall("base64,([^\"]+)", css))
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


# ------------------------------------------------------------------ 5. I6 Final HTML Verification (SHOULD #6)
def verify_final_html_i6(html_text, expected_sprite_vars, img_registry):
    """ตรวจไฟล์ HTML สุดท้ายจริง ๆ ว่า:
    1) sprite CSS variable ทุกตัวมี data:image/png;base64,... จริงและไม่ว่าง
    2) ภาพ data-asset ทุกตัวที่อ้างใน HTML มีข้อมูลฝังอยู่ใน IMG_ASSETS จริงและฝังครั้งเดียว
    3) ไม่มีคำสั่งอ้างอิงภาพภายนอก (http/https ใน img src หรือ CSS url)
    """
    errors = []

    # 1. ตรวจทุก sprite var
    for var_name in expected_sprite_vars:
        pat = re.compile(rf'{re.escape(var_name)}\s*:\s*url\("data:image/png;base64,([A-Za-z0-9+/=]+)"\)')
        m = pat.search(html_text)
        if not m or len(m.group(1)) < 100:
            errors.append(f"[I6] ขาดข้อมูล sprite ใน HTML สุดท้าย: {var_name}")

    # ตรวจคลาส .sp-* ที่ถูกใช้ใน class="..." ทุกตัวว่ามี var รองรับ
    used_sp_classes = set()
    for m_cls in re.finditer(r'class="([^"]+)"', html_text):
        for tok in m_cls.group(1).split():
            if tok.startswith("sp-") and tok != "sp-abs":
                used_sp_classes.add(tok[3:])
    for cls_suf in sorted(used_sp_classes):
        var_name = f"--sp-{cls_suf}"
        if var_name not in expected_sprite_vars:
            errors.append(f"[I6] HTML อ้างคลาส .sp-{cls_suf} แต่ไม่มี {var_name} ฝังอยู่")

    # 2. ตรวจภาพ data-asset ทุกตัวที่อ้างใน HTML
    referenced_assets = set(re.findall(r'data-asset="([^"]+)"', html_text))
    for key in sorted(referenced_assets):
        pat = re.compile(rf'"{re.escape(key)}"\s*:\s*"data:image/[a-zA-Z0-9.+-]+;base64,([A-Za-z0-9+/=]+)"')
        matches = pat.findall(html_text)
        if len(matches) != 1 or len(matches[0]) < 100:
            rel = img_registry.items[key]["rel"] if key in img_registry.items else key
            errors.append(f"[I6] ภาพ '{key}' ({rel}) ไม่ได้ฝังครบ 1 ครั้งใน HTML สุดท้าย (พบ {len(matches)})")

    # ตรวจว่าภาพที่ลงทะเบียนว่าใช้งานทั้งหมดถูกอ้างจริง
    for key in sorted(img_registry.used_keys):
        if key not in referenced_assets:
            rel = img_registry.items[key]["rel"]
            errors.append(f"[I6] ภาพ '{key}' ({rel}) ลงทะเบียนใช้งานแต่ไม่พบการอ้างใน HTML สุดท้าย")

    # 3. ตรวจว่าไม่มีการโหลดรูป/ฟอนต์จากเครือข่ายภายนอกใน src / url()
    ext_srcs = re.findall(r'<(?:img|script|link)\b[^>]+(?:src|href)="https?://', html_text)
    if ext_srcs:
        errors.append(f"[I6] พบแท็กโหลดทรัพยากรภายนอก: {ext_srcs[:3]}")
    ext_css_urls = re.findall(r'url\(["\']?https?://', html_text)
    if ext_css_urls:
        errors.append(f"[I6] พบ CSS url() ภายนอก: {ext_css_urls[:3]}")

    if errors:
        raise RuntimeError("I6 Final HTML Verification FAILED:\n  - " + "\n  - ".join(errors))
    return {
        "sprites_verified": len(expected_sprite_vars),
        "images_verified": len(referenced_assets),
    }
