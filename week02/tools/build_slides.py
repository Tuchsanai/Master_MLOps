#!/usr/bin/env python3
"""สร้าง Week02_Git_Slides.html ของบทนี้ (สไลด์ประกอบการสอน ไฟล์เดียว ฝังภาพเป็น Base64)

  python tools/build_slides.py            (รันจากโฟลเดอร์ week02)
  python tools/build_slides.py --linked   (อ้างภาพจาก assets/ ไฟล์เล็ก ใช้ตอนตรวจ)

สไลด์ภาคทฤษฎีอ่านตารางและตัวอย่างคำสั่งจาก README.md หลักเท่านั้น
- แผนภาพ SVG และ widget จาก tools/slides_diagrams.py
- ภาพประกอบจาก assets/story-*.jpg และ assets/git-*.jpg
- เครื่องมือเรนเดอร์: tools/slides_engine.py (คัดลอกจากสกิล readme-slides ไม่แก้)
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slides_engine as E
import slides_diagrams as D
from slides_engine import CTX, add, md, note, table
from slides_diagrams import M, OM

S = E.slide
OUT, TITLE = "Week02_Git_Slides.html", "MLOps สัปดาห์ที่ 2 · ภาคทฤษฎี · เริ่มใช้ Git กับ GitHub ในงาน ML"
A = "assets/"
E.load("README.md")

# สไตล์สิ่งพิมพ์ชุดเดียวกับสไลด์ Week 01 (พื้นเรียบ ตารางเส้นบาง ภาพไม่มีเงา โค้ดขอบเหลี่ยม) + การจัดวางของบทนี้
E.CSS += r"""
.tag{margin-left:auto;color:#52677e;font:500 15px var(--mono)}
.hd{border-bottom:1px solid #c4d1da}.slide:not(.cover):not(.divider){background:#fcfcfa}
.fig img,.fig.wide img{box-shadow:none;border-radius:0}
.note.eye{border:0;padding:0}.note .lbl{color:#326665}
table{border:0;border-radius:0}th{background:#e5eeef;color:#214a56}th code{background:#d4e3e6;color:#12305e}td,th{border-bottom:1px solid #c7d3d9}
tbody tr:nth-child(even) td{background:#f6f8f8}
pre.code{border-radius:0;padding-right:.8em;font-variant-ligatures:none}
.inner .big{font-size:80px;line-height:1.18;margin-top:14px}.inner .hint:empty{display:none}
.slide:not(.cover):not(.divider){padding-bottom:74px}
.slide .tt,.inner h1{text-wrap:balance}
.cap,.capline{text-wrap:pretty}
pre.code.cmd{font-size:.74em;white-space:pre-wrap;overflow-wrap:anywhere;padding-right:5.4em}pre.code.cmd.sm{font-size:.62em}
.ex .fig{flex:2.15 1 0}.ex .fig img{border:1px solid #d5dde6}
.cover .inner h1{font-size:66px;margin-top:70px;line-height:1.18}.cover .inner .sub{font-size:27px;max-width:820px}
.cover .inner,.divider .inner{max-width:1010px}
.divider:not(.photo) .inner{max-width:1010px}
.divider.photo .inner{max-width:900px}
.divider.photo .shade{background:linear-gradient(90deg,rgba(6,13,26,.95) 0%,rgba(6,13,26,.82) 48%,rgba(6,13,26,.18) 68%,rgba(6,13,26,0) 85%)}
.divider.photo .inner .small{display:inline-block;align-self:flex-start;padding:5px 15px;border-radius:999px;background:rgba(255,255,255,.11);border:1.5px solid rgba(143,224,220,.45);color:#8fe0dc}
.divider.photo .inner .big{margin-top:24px;line-height:1.18}
.divider.photo .imgnote{left:96px;right:auto;bottom:20px;opacity:.65}
.divider .inner h1{font-size:46px}.divider .inner .sub{font-size:24px;gap:.7em}
.divider code{white-space:nowrap}
.dchips{display:flex;flex-wrap:wrap;gap:12px;margin-top:8px}
.dchip{display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border-radius:999px;background:rgba(255,255,255,.11);border:1.5px solid rgba(143,224,220,.45);color:#fff;font-size:20px;font-weight:600;line-height:1.25}
.dchip.hi{background:rgba(232,127,28,.22);border-color:#ffb661;color:#fff6e8}
.dfoot{margin-top:auto;padding-top:18px;font-size:19px;color:#9fb6dd}
.cover .by{margin-top:34px;font-size:26px;color:#ffd58a}
.art{position:absolute;right:30px;bottom:70px;width:540px;height:auto;opacity:.55}
.art.subart{width:460px;right:56px;bottom:140px;opacity:.85}
.cover .art{opacity:.9;bottom:120px}
.pg{color:#b35c0a;font-weight:700;font-family:var(--mono)}
.example{flex:1 1 0;min-height:0;display:flex;gap:28px;align-items:stretch}
.example .lc{min-width:0;display:flex;flex-direction:column;justify-content:center;gap:.5em}
.example .lc>*{flex:none;margin:0}
.example .rc{min-width:0;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:.45em}
.wg+.cap{font-size:.8em}
.example p,.body>p.lead2{line-height:1.5;font-size:.9em}.example .side{justify-content:center}
.lb3{font-size:.74em;font-weight:700;color:#326665;margin-bottom:-.25em!important}
pre.code.out{background:#f2f5f4;color:#1c2533;border-left:5px solid #0f8f8c;font-size:.66em;line-height:1.48;tab-size:8;padding:.7em 1em}
pre.code.out.sm{font-size:.58em}
pre.code.out.lg{font-size:.78em;line-height:1.44;padding:.8em 1em}
pre.code.out mark{background:#ffe2b8;color:inherit;padding:.1em 0}
.side .stp code,.example .stp code{overflow-wrap:anywhere}
.slide.nwcode .stp code{white-space:nowrap;overflow-wrap:normal}
.slide.paturl .stp code{font-size:.74em}
.slide.cmdtbl td code{white-space:nowrap;overflow-wrap:normal}
.slide.grpcol th:first-child,.slide.grpcol td:first-child{white-space:nowrap}
.roadmap{display:flex;flex-direction:column;gap:.7em}
.rstrip{display:grid;grid-template-columns:5em 14em 1fr;align-items:center;gap:20px;padding:.52em .85em;border-left:6px solid #12305e;background:#fff;border-top:1px solid #d8e0ec;border-right:1px solid #d8e0ec;border-bottom:1px solid #d8e0ec}
.rstrip.app{border-left-color:#5b6b80;background:#f6f8f8}
.rstrip .rn{flex:none;font-weight:700;color:#12305e;font-size:.92em;white-space:nowrap}
.rstrip.app .rn{color:#52677e}
.rstrip .rt{flex:none;font-weight:700;color:#0f8f8c;font-size:.88em}
.rstrip .rd{font-size:.8em;color:#3b4a5e;line-height:1.4}
""" + D.WCSS

E.JS += D.WJS % json.dumps(D.COMMITS, ensure_ascii=False)


# ------------------------------------------------------------------ ชิ้นส่วนของหน้า
def steps(items, start=1):
    return "".join('<div class="stp"><span class="n">%d</span><span>%s</span></div>' % (k + start, md(x)) for k, x in enumerate(items))


def dchips(items):
    """ชิปในหน้าคั่น · items = [ข้อความ หรือ (ข้อความ, True ถ้าเน้นสีส้ม)]"""
    out = []
    for it in items:
        txt, hi = it if isinstance(it, tuple) else (it, False)
        out.append('<span class="dchip%s">%s</span>' % (" hi" if hi else "", md(txt)))
    return '<div class="dchips">%s</div>' % "".join(out)


def dia(title, svg_, items, post="", flex=1.75, tag="", pg="", maxfs=1.25):
    """แผนภาพ SVG ด้านซ้าย + คำอธิบายเรียงเลขด้านขวา"""
    sl = S(title, '<div class="ex"><div class="svgbox" style="flex:%s 1 0">%s</div><div class="side fitbox">%s%s</div></div>'
           % (flex, svg_, steps(items), post), tag=tag, maxfs=maxfs)
    sl["pg"] = pg
    return sl


def wide(title, svg_, cap="", pg="", tag=""):
    sl = S(title, '<div class="svgfull">%s</div>%s' % (svg_, '<p class="cap">%s</p>' % md(cap) if cap else ""), tag=tag, maxfs=1.15)
    sl["pg"] = pg
    return sl


def widget(title, html_, cap=""):
    return S(title, html_ + ('<p class="cap">%s</p>' % md(cap) if cap else ""), tag="ทดลองในสไลด์", maxfs=1.25)


def shot(title, src, items, post="", tag="", cls=""):
    """ภาพประกอบด้านซ้ายและคำอธิบายด้านขวา"""
    sl = E.explain(title, src, items, post=post)
    sl["tag"] = tag
    if cls:
        sl["cls"] = (sl["cls"] + " " + cls).strip()
    return sl


def cmd(text):
    return E.pre_html(text, "text", "cmd")


def out(text, hl=(), cls=""):
    """ผลจากเทอร์มินัล (ตรงตัวอักษรตาม README) · hl = ข้อความของบรรทัดที่เน้น"""
    rows = []
    for l in text.split("\n"):
        e = E.esc(l)
        if any(h in l for h in hl):
            e = "<mark>%s</mark>" % e
        rows.append(e)
    return '<pre class="code out %s"><span class="t">%s</span></pre>' % (cls, "\n".join(rows))


def lb(text):
    return '<div class="lb3">%s</div>' % md(text)


def p(text):
    return "<p>%s</p>" % md(text)


def example(title, left, right, lf=1.25, rf=1.0, maxfs=1.05):
    """ตัวอย่างคำสั่งและผลลัพธ์คู่กับคำอธิบาย"""
    return S(title, '<div class="example"><div class="lc fitbox" style="flex:%g 1 0">%s</div><div class="rc fitbox" style="flex:%g 1 0">%s</div></div>'
             % (lf, "".join(left), rf, right), maxfs=maxfs)


def art(d, svg_html=None):
    d["raw"] += D.cover_art() if svg_html is None else svg_html
    return d


def cover_page():
    raw = ('<div class="inner"><div class="small">Machine Learning Operations (MLOps) · Week 02 · ภาคทฤษฎี<br>Git สำหรับงาน ML สัปดาห์ที่ 1 จาก 3</div>'
           '<h1>เริ่มใช้ Git กับ GitHub<br>ในงาน ML</h1>'
           '<div class="sub">ใช้ Git และ GitHub ตรวจสอบว่าโค้ดอยู่ที่ไหน ผลที่รายงานมาจากโค้ดรุ่นใด และระหว่างสองรุ่นมีอะไรเปลี่ยน</div>'
           '<div class="by">ผศ. ดร.ทัศนัย พลอยสุวรรณ</div><div class="hint"></div></div>')
    return art({"raw": raw, "cls": "cover", "style": "", "title": "เริ่มใช้ Git กับ GitHub ในงาน ML", "kicker": "", "tag": "", "lead": ""})


def roadmap():
    rows = []
    for label, topic, goal in table("ลำดับของบท", "ส่วน")["rows"]:
        name = label.split("]")[0].lstrip("[")
        kind = "" if name.isdigit() else " app"
        if name.isdigit():
            name = "ส่วนที่ " + name
        rows.append('<div class="rstrip%s"><span class="rn">%s</span><span class="rt">%s</span><span class="rd">%s</span></div>'
                    % (kind, md(name), md(topic), md(goal)))
    return '<div class="roadmap">%s</div>' % "".join(rows)


def embed_assets(path):
    """ทำให้เป็น Single-File HTML: ฝังภาพประกอบทุกไฟล์เป็น Base64 เปิดได้โดยไม่ต้องมีโฟลเดอร์ assets"""
    import base64
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif"}
    page = open(path, encoding="utf-8").read()
    cache, n = {}, [0]

    def uri(rel):
        if rel not in cache:
            with open(os.path.join(E.ROOT, rel), "rb") as f:
                cache[rel] = "data:%s;base64,%s" % (mime[os.path.splitext(rel)[1].lower()], base64.b64encode(f.read()).decode("ascii"))
        n[0] += 1
        return cache[rel]

    page = re.sub('src="(assets/[^"]+)"', lambda m: 'src="%s"' % uri(m.group(1)), page)
    page = re.sub(r'url\((assets/[^)]+)\)', lambda m: 'url(%s)' % uri(m.group(1)), page)
    left = re.findall('(?:src="|url[(])assets/', page)
    assert not left, "ยังมีไฟล์ที่ไม่ได้ฝัง: %d" % len(left)
    open(path, "w", encoding="utf-8", newline="\n").write(page)
    print("single-file: embedded %d references (%d files) · %.1f MB" % (n[0], len(cache), len(page.encode("utf-8")) / 1e6))


AF, ED = D.COMMITS[0][0], D.COMMITS[1][0]


def build():
    def ref(sl, pg="", cls=""):
        sl["tag"] = "อ้างอิง"
        if pg:
            sl["pg"] = pg
        if cls:
            sl["cls"] = (sl["cls"] + " " + cls).strip()
        return sl

    # ============================================================ เปิดเรื่อง
    CTX.update(kicker="", group="เริ่มต้น")
    add(cover_page())
    CTX["kicker"] = "ลำดับของบท"
    add(S("Git ช่วยให้ทีมตรวจสอบที่มาของผลการเทรนได้อย่างไร", roadmap(), cls="mid", maxfs=1.2))

    # ============================================================ 1 · สถานการณ์ของสัปดาห์นี้
    CTX.update(kicker="", group="1 · สถานการณ์ของสัปดาห์นี้")
    add(art(E.divider("ส่วนที่ 1", "สถานการณ์ของสัปดาห์นี้<br>งานอยู่ในเครื่องเดียว",
                      "<p>เรื่องเดียวกับ Week 01: ร้านค้าออนไลน์ที่ต้องการโมเดลทำนายคำร้องเร่งด่วน</p>"
                      "<p>ผู้เรียนรับบทนักศึกษาฝึกงานในทีม ML และตอบคำถามสามข้อของพี่เลี้ยง</p>")))
    CTX["kicker"] = "สถานการณ์ของสัปดาห์นี้ · งานอยู่ในเครื่องเดียว"
    add(dia("ทีม ML ต้องการโมเดลที่ทำนายว่าคำร้องเรื่องใดเร่งด่วน", D.business(), [
        "ร้านค้าออนไลน์ได้รับคำร้องจากลูกค้าวันละหลายพันเรื่อง",
        "โมเดลทำนายว่า **คำร้องเรื่องใดเร่งด่วน**",
        "คำร้องเร่งด่วนถูกส่งให้เจ้าหน้าที่ดูแลก่อน",
        "คุณเป็นนักศึกษาฝึกงานในทีม ML"]))
    add(shot("วันศุกร์ได้ accuracy 0.905 แต่วันจันทร์รันซ้ำได้ 0.865", A + "story-01.jpg", [
        "วันศุกร์คุณเทรนโมเดลเสร็จใน `devtools` ได้ accuracy 0.905 และรายงานพี่เลี้ยงไปแล้ว",
        "วันจันทร์พี่เลี้ยงขอดูโค้ด คุณรันซ้ำให้ดู ได้ 0.865",
        "พี่เลี้ยงถามสามข้อ: ตัวเลขไหนคือของจริง โค้ดอยู่ที่ไหนนอกจากในเครื่องของคุณ และถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร"], tag="ภาพประกอบสร้างด้วย AI"))
    add(E.tbl("ข้อมูลคือ complaints.csv จำนวน 2,000 แถว หนึ่งแถวคือหนึ่งคำร้อง", table("1. สถานการณ์", "คอลัมน์"), tag="ข้อมูลสมมติ"))

    # ============================================================ 2 · พื้นฐาน Git, GitHub และ token
    CTX.update(kicker="", group="2 · พื้นฐาน Git, GitHub และ token")
    add(art(E.divider("ส่วนที่ 2", "พื้นฐาน Git, GitHub และ token",
                      "<p>ทำไมต้องมี version control, Git กับ GitHub ต่างกันอย่างไร และทำไม GitHub ต้องใช้ token แทนรหัสผ่าน</p>"
                      + dchips(["2.1 ปัญหาชื่อไฟล์", "2.2 VCS และกำเนิด Git", "2.3 Git กับ GitHub", "2.4 Personal Access Token"]))))

    # 2.1 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์
    CTX["kicker"] = "พื้นฐาน Git · 2.1 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์"
    sl4 = shot("การเก็บรุ่นด้วยชื่อไฟล์ทำให้ไม่สามารถระบุได้ว่าไฟล์ใดใหม่กว่าและตรงกับผลที่รายงาน", A + "git-01-pain.jpg", [
        "ทุกครั้งที่จะแก้ไขโค้ด เรากลัวว่าโค้ดเดิมที่ใช้ได้จะเสียหาย จึงคัดลอกไฟล์เก็บไว้ก่อนแล้วตั้งชื่อใหม่",
        "หลังเทรนโมเดลมาสองสัปดาห์ โฟลเดอร์งานจึงมีไฟล์ชื่อคล้ายกันตั้งแต่ `train.py` ถึง `train_final_ใช้อันนี้.py`",
        "วิธีนี้คือ **การเก็บรุ่นด้วยชื่อไฟล์** ใช้ได้ในช่วงสองสามวันแรก แต่เมื่อจำนวนไฟล์เพิ่มขึ้น ชื่อไฟล์ไม่สามารถบอกได้ว่าไฟล์ใดใหม่กว่าและไฟล์ใดตรงกับผลที่รายงาน",
        "เมื่อทำงานเป็นทีม การส่งไฟล์คัดลอกไปมาทำให้ไม่มีบันทึกตรวจสอบว่าใครแก้อะไรและเมื่อไร"],
        tag="ภาพจำลองสร้างด้วย AI", cls="nwcode")
    add(sl4)
    add(shot("การเก็บรุ่นด้วยชื่อไฟล์ทำให้เกิดปัญหา 3 ประการในงาน Machine Learning", A + "git-02-three-problems.jpg", [
        "**ไม่รู้ว่าไฟล์ใดคือรุ่นที่ให้ผลในรายงาน** — รายงาน `accuracy = 0.905` ไปแล้ว แต่บอกไม่ได้ว่าได้จาก `train_v2_fix.py` หรือ `train_final.py`",
        "**ไม่รู้ว่าสองไฟล์ต่างกันตรงบรรทัดใด** — ต้องเปิด `train_v2.py` กับ `train_final.py` แล้วเทียบด้วยตาทีละบรรทัด",
        "**งานทั้งหมดอยู่ในเครื่องเดียว** — เครื่องเสียหรือ container ถูกลบ งานสองสัปดาห์สูญหายทั้งหมด"],
        post=note("เปรียบได้กับจุดบันทึกในวิดีโอเกม (save point) ที่ให้เราบันทึกสถานะของงานไว้เป็นจุดที่ชัดเจนและตรวจสอบย้อนหลังได้โดยไม่ต้องคัดลอกไฟล์ซ้ำหลายชื่อ", label="แนวคิดการแก้ปัญหา"),
        tag="ภาพประกอบสร้างด้วย AI"))

    # 2.2 version control และกำเนิดของ Git
    CTX["kicker"] = "พื้นฐาน Git · 2.2 version control และกำเนิดของ Git"
    add(E.tbl("ระบบ version control ตอบความต้องการทั้ง 4 ด้านจากปัญหาการเก็บรุ่นด้วยชื่อไฟล์", table("2.2", "สิ่งที่ต้องการ"),
              pre=p("เครื่องมือที่ช่วยเปรียบเทียบสิ่งที่แก้ไขและเก็บรุ่นของไฟล์ไว้เปิดดูย้อนหลังเมื่อเราสั่งบันทึกเรียกว่า **version control system (VCS)**"),
              post=note("ในกรณีของ Git ระบบจะเก็บรุ่นของงานเมื่อเราสั่ง `commit` ซึ่งตอบความต้องการทั้ง 4 ด้านจากปัญหาในข้อ 2.1", label="สรุป"), tag=""))
    add(shot("สถาปัตยกรรมแบบ Distributed ทำให้บันทึก commit ในเครื่องได้แม้ไม่มีเครือข่าย", A + "git-05-centralized-vs-distributed.jpg", [
        "ระบบ version control แบ่งตามสถาปัตยกรรมได้เป็น 2 แบบ ซึ่งเห็นความแตกต่างชัดเจนเมื่อพิจารณาในสถานการณ์ที่ไม่มีเครือข่าย",
        "**Centralized VCS** (เช่น Subversion) เก็บประวัติไว้ที่เซิร์ฟเวอร์กลาง ผู้ใช้แก้ไขไฟล์ในเครื่องได้แต่ต้องเชื่อมต่อเซิร์ฟเวอร์กลางจึงจะ commit ได้",
        "**Distributed VCS** (เช่น Git และ Mercurial) ให้แต่ละเครื่องมี local repository พร้อมประวัติของโปรเจกต์อยู่ในเครื่องของตนเอง",
        "ผู้ใช้จึงสามารถ commit งานลงในเครื่องได้แม้ไม่มีอินเทอร์เน็ต แล้วค่อยส่งงานขึ้นไปรวมกับทีมเมื่อมีเครือข่าย"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(shot("Linus Torvalds สร้าง Git ในเดือนเมษายน ค.ศ. 2005 เพื่อพัฒนา Linux kernel แบบกระจายศูนย์", A + "git-06-git-origin-timeline.jpg", [
        "**ค.ศ. 1991 และ ค.ศ. 2002**: Linus Torvalds ริเริ่มพัฒนา **Linux kernel** ตั้งแต่ปี ค.ศ. 1991 ต่อมาชุมชนใช้ระบบ distributed เชิงพาณิชย์ชื่อ **BitKeeper** ตั้งแต่ปี ค.ศ. 2002",
        "**เมษายน ค.ศ. 2005**: เมื่อบริษัทผู้พัฒนา BitKeeper ยุติการให้สิทธิ์ใช้งานฟรี Linus Torvalds จึงพัฒนา **Git** เป็นซอฟต์แวร์ open source ที่ทำงานรวดเร็ว กระจายศูนย์สมบูรณ์ และตรวจสอบความถูกต้องของประวัติได้ด้วยรหัสแฮช",
        "**ค.ศ. 2008 และ ค.ศ. 2018**: เกิดบริการคลาวด์ **GitHub** สำหรับฝาก Git repository ในปี ค.ศ. 2008 และบริษัท Microsoft เข้าซื้อกิจการ GitHub ในปี ค.ศ. 2018",
        "ปัจจุบัน Git เป็นฐานของระบบนิเวศ DevOps และ MLOps เช่น GitHub, GitLab และ Bitbucket"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("ระบบแบบ distributed รองรับการเทรนโมเดลข้ามหลายสภาพแวดล้อมในงาน Machine Learning", D.distributed_ml(), [
        "ในงาน Machine Learning ทีมมักเทรนโมเดลในหลายสภาพแวดล้อม ทั้งเครื่องส่วนตัว container `devtools` และเครื่องเซิร์ฟเวอร์ GPU",
        "การที่ Git เป็นระบบแบบ distributed ทำให้ผู้พัฒนาบันทึกการทดลองเป็น commit ในเครื่องของตนเองได้ทันทีแม้ไม่มีอินเทอร์เน็ต",
        "เมื่อสั่ง `git push` สำเร็จไปยัง remote repository จึงจะมีสำเนาของประวัติการทดลองเก็บไว้นอกเครื่อง"]))

    # 2.3 Git กับ GitHub
    CTX["kicker"] = "พื้นฐาน Git · 2.3 Git กับ GitHub"
    add(shot("Git ทำงานในเครื่องของเรา ส่วน GitHub คือบริการคลาวด์สำหรับเก็บ repository", A + "git-07-git-vs-github.jpg", [
        "**Git** คือโปรแกรม open source ที่ติดตั้งและทำงานในเครื่องของเรา (ในวิชานี้คือใน container `devtools`)",
        "**GitHub** คือบริการคลาวด์สำหรับเก็บ Git repository บนอินเทอร์เน็ตเพื่อให้ทีมเข้าถึงร่วมกันได้ โดยไม่ใช่ open source และมีทั้งแผนใช้งานฟรีและแบบชำระเงิน",
        "ใช้ `git clone` คัดลอก repository พร้อมประวัติจาก GitHub ลงมาในเครื่องครั้งเดียวตอนเริ่มต้น และใช้ `git push` ส่ง commit ใหม่ขึ้นไปยัง `origin`",
        "repository ชื่อ `complaint-urgency` ตั้งเป็น **private repository** ซึ่งมองเห็นได้เฉพาะเจ้าของและผู้ที่ได้รับเชิญ"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(E.tbl("คำศัพท์หลัก 5 คำอธิบายความสัมพันธ์ระหว่างเครื่องของเรากับ GitHub", table("2.3", "คำ"),
              post=note("commit ที่สร้างในเครื่องแต่ยังไม่ได้ `git push` จะอยู่ใน `devtools` เท่านั้น หาก container ถูกลบก่อนส่งขึ้น GitHub งานส่วนนั้นจะสูญหาย", label="ข้อควรระวัง"), tag=""))

    # 2.4 Personal Access Token (PAT)
    CTX["kicker"] = ""
    add(E.divider("PAT", "Personal Access Token<br>กุญแจดิจิทัลสำหรับคุยกับ GitHub",
                  "<p>ทำไม GitHub ไม่รับรหัสผ่าน<br>และเราจะสร้างกุญแจแบบจำกัดสิทธิ์ได้อย่างไร</p>"
                  + dchips(["ทำไมต้องใช้ PAT", "Fine-grained 3 ขอบเขต", "3 ข้อห้ามสำคัญ"]),
                  img=A + "git-12-pat-divider.jpg", small="2.4 · Personal Access Token"))
    CTX["kicker"] = "พื้นฐาน Git · 2.4 Personal Access Token"
    add(shot("GitHub ไม่รับรหัสผ่านเมื่อใช้ Git ผ่าน HTTPS จึงต้องใช้ PAT แทนเหมือนคีย์การ์ดเฉพาะงาน", A + "git-13-pat-why.jpg", [
        "รหัสผ่านบัญชีเปรียบเหมือนกุญแจที่ไขได้ทุกอย่างในบัญชี GitHub จึงไม่รับรหัสผ่านเมื่อใช้ Git ผ่าน HTTPS",
        "เราต้องใช้ **personal access token (PAT)** ที่ขึ้นต้นด้วย `github_pat_` แทนรหัสผ่านตอน `git clone` และ `git push`",
        "ถ้า token หลุด เราลบเฉพาะ token นั้นทิ้งได้โดยไม่ต้องเปลี่ยนรหัสผ่านบัญชี"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(shot("วิชานี้เลือก Fine-grained PAT เพราะจำกัดขอบเขตความเสียหายได้ 3 ด้าน", A + "git-14-pat-fine-grained.jpg", [
        "**repository ที่เข้าถึงได้**: จำกัดเฉพาะ `complaint-urgency` — ถ้า token หลุด repository อื่นไม่ถูกกระทบ",
        "**สิทธิ์**: ตั้งเป็น **Contents: Read and write** — พอสำหรับ `clone` และ `push` (ถ้าเป็น Read-only จะ `push` ไม่ผ่าน)",
        "**อายุ**: `90 วัน` — ครอบคลุมช่วงที่เรียนเรื่อง Git และหมดอายุเอง"],
        post=note("GitHub ยังมี token แบบ classic (ขึ้นต้นด้วย `ghp_`) ซึ่งวิชานี้ไม่ใช้ เพราะ token ใบเดียวเข้าถึงได้ทุก repository ของบัญชี", label="หมายเหตุ"),
        tag="ภาพประกอบสร้างด้วย AI"))
    add(shot("token มีค่าเท่ากับรหัสผ่าน — ห้ามทำ 3 อย่างนี้เด็ดขาด", A + "git-15-pat-dont.jpg", [
        "ห้ามใส่ token ใน URL เช่น<br>`https://<token>@github.com/...`<br>เพราะ Git จะบันทึกลงไฟล์ `.git/config` และคำสั่งจะค้างในประวัติของ shell",
        "ห้ามเขียน token ลงในไฟล์ของโปร\u2060เจกต์ เช่น โค้ดหรือไฟล์ `.env`",
        "ห้ามส่ง token ให้ผู้อื่นหรือถ่ายภาพหน้าจอที่เห็น token"],
        post=note("**ถ้า token หลุดหรือหาย:** ให้ลบ token นั้นในหน้า **Settings → Developer settings → Personal access tokens** แล้วสร้างใหม่", kind="warn"),
        tag="ภาพประกอบสร้างด้วย AI", cls="nwcode paturl"))
    # ============================================================ 3 · ผลของโมเดลขึ้นกับอะไร และ Git เก็บงานอย่างไร
    CTX.update(kicker="", group="3 · ผลของโมเดลและกลไก Git")
    add(art(E.divider("ส่วนที่ 3", "ผลของโมเดลขึ้นกับอะไร<br>และ Git เก็บงานอย่างไร",
                      "<p>ทำไมต้องตั้ง <code>random_state</code> และ Git บันทึกงานจากโฟลเดอร์ขึ้น GitHub ผ่านพื้นที่ใดบ้าง</p>"
                      + dchips(["3.1 โค้ดอย่างเดียวไม่พอ", "3.2 reproducibility", "3.3 commit", "3.4 พื้นที่ 3 ส่วน", "3.5 origin/main"]))))

    # 3.1 โค้ดอย่างเดียวไม่พอจะได้ผลเดิม
    CTX["kicker"] = "ผลของโมเดลและกลไก Git · 3.1 โค้ดอย่างเดียวไม่พอจะได้ผลเดิม"
    add(dia("ในงาน ML ผลของการเทรนขึ้นกับ 4 อย่าง ไม่ใช่โค้ดอย่างเดียว", D.factors(False), [
        "ในซอฟต์แวร์ทั่วไป โค้ดรุ่นเดียวกันให้ผลเหมือนกันทุกครั้ง",
        "ในงาน ML ผลขึ้นกับ **โค้ด** และ **ค่าที่ตั้ง** เช่น `test_size=0.2`",
        "ผลยังขึ้นกับ **ข้อมูล** เช่น `complaints.csv`",
        "และขึ้นกับ **การสุ่ม** เช่น การแบ่ง train/test"], pg="1/2"))
    add(dia("แต่ละปัจจัยมีผู้เก็บรุ่นต่างกัน Git เก็บได้ 2 จาก 4", D.factors(True), [
        "โค้ดและค่าที่ตั้ง เก็บรุ่นด้วย **Git** เพราะค่าที่ตั้งอยู่ในโค้ด",
        "ข้อมูล เก็บรุ่นด้วย **DVC** ซึ่งเรียนหลังจบหัวข้อ Git",
        "การสุ่ม ควบคุมด้วยการตั้ง `random_state` ให้คงที่"], pg="2/2"))

    # 3.2 reproducibility
    CTX["kicker"] = "ผลของโมเดลและกลไก Git · 3.2 reproducibility"
    add(dia("Reproducibility คือการรันซ้ำแล้วได้ผลเท่าเดิม", D.repro(), [
        "**Reproducibility** คือการที่คนอื่นหรือตัวเราในอนาคตรันซ้ำแล้วได้ผลเท่าเดิม",
        "ถ้าทำซ้ำไม่ได้ เราจะตอบไม่ได้ว่าโมเดลรุ่นใหม่ดีขึ้นจริง",
        "หรือแค่การสุ่มรอบนี้เข้าข้าง"]))
    add(dia("รัน train.py สามครั้งโดยไม่ตั้ง random_state ผลแกว่งถึง 0.04", D.runs_plot(), [
        "ครั้งที่ 1 ได้ 0.865 ครั้งที่ 2 ได้ 0.905 และครั้งที่ 3 ได้ 0.885",
        "โค้ดและข้อมูลเหมือนเดิมทุกครั้ง",
        "ต่างกันแค่การสุ่มแบ่งข้อมูล"], tag="ผลรันจริงของบทนี้"))
    add(dia("train_test_split สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม", D.split(False), [
        "`test_size=0.2` แบ่งข้อมูล 80% ไว้เทรน และ 20% ไว้วัดผล",
        "ทุกครั้งที่รัน แถวที่ถูกเลือกเป็นชุดทดสอบเปลี่ยนไป",
        "วัดผลบนชุดทดสอบคนละชุด accuracy จึงไม่เท่ากัน"], pg="1/2"))
    add(dia("random_state คือเลขตั้งต้นของการสุ่ม เมื่อเลขเท่าเดิม การแบ่งข้อมูลก็เหมือนเดิม", D.split(True), [
        "เพิ่ม `random_state=42` ในบรรทัดที่แบ่งข้อมูล",
        "ชุดทดสอบเป็นชุดเดิมทุกครั้งที่รัน",
        "ทุกครั้งได้ `accuracy = 0.880` และเท่ากับของเพื่อนทุกคน"], pg="2/2"))
    add(widget("ทดลอง: รัน train.py หลายครั้ง แล้วเปิด random_state=42", D.w_run()))

    # หน้าคั่นย่อย: กลไกของ Git (3.3–3.5)
    CTX["kicker"] = ""
    add(art(E.divider("กลไกของ Git", "commit, พื้นที่ 3 ส่วน และ origin/main",
                      "<p>จากไฟล์โค้ดในโฟลเดอร์งาน สู่ประวัติ commit ในเครื่อง และส่งขึ้น GitHub</p>"
                      + dchips(["3.3 commit & linked list", "3.4 พื้นที่ 3 ส่วน", "3.5 main vs origin/main"]),
                      small="ส่วนที่ 3 · หัวข้อ 3.3–3.5")))

    # 3.3 commit: ภาพถ่ายและสายโซ่ linked list
    CTX["kicker"] = "ผลของโมเดลและกลไก Git · 3.3 commit: ภาพถ่ายและสายโซ่ linked list"
    add(shot("commit คือภาพถ่ายของสิ่งที่อยู่ใน staging area ทำให้มีไฟล์ train.py เพียงไฟล์เดียวเสมอ", A + "git-03-commit-snapshot.jpg", [
        "**commit** คือภาพถ่าย (snapshot) ของสิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit ซึ่งเริ่มต้นเท่ากับ commit ล่าสุด แล้ว `git add` จะนำเนื้อหารุ่นใหม่ของไฟล์ที่เลือกเข้าไปแทน",
        "ไฟล์ที่ไม่ได้แก้ไข (อย่าง `README.md`) ยังอยู่ใน commit ใหม่ด้วยรุ่นเดิม ไม่ใช่มีเฉพาะไฟล์ที่เพิ่งสั่ง `git add` ในรอบนั้น",
        "โฟลเดอร์งานจึงมี `train.py` เพียงไฟล์เดียวเสมอ ส่วนรุ่นก่อนหน้าทั้งหมดเก็บอยู่ในประวัติ",
        "ข้อความ commit ในภาพย่อมาจากข้อความเต็มในตัวอย่าง ได้แก่ `Add training script with fixed random_state` และ `Ignore data and model files, track result`"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(E.tbl("หนึ่ง commit ประกอบด้วยข้อมูลหลัก 4 ส่วนตามโครงสร้างภายในของ Git", table("3.3", "ส่วนของ commit"), tag=""))
    add(shot("ประวัติ commit แบบสายเดียวอ่านย้อนจากใหม่ไปเก่าตามรหัส parent แบบ linked list", A + "git-08-commit-linked-list.jpg", [
        "commit ใหม่แต่ละตัวเก็บค่า `parent` ชี้กลับไปยัง commit ก่อนหน้า ยกเว้น commit แรกสุด (`af1c8f3`) ที่ไม่มี `parent`",
        "วิธีอ่านเริ่มที่ `bfc8b3e` ซึ่งป้าย `HEAD -> main` ชี้อยู่ อ่านช่อง `parent` พบ `ed212b4` แล้วตามต่ออีกครั้งถึง `af1c8f3` ซึ่งเป็นรุ่นแรก",
        "รหัส commit ที่ใช้ในบทนี้เป็นรหัสแฮชแบบ SHA-1 ยาว 40 ตัวอักษร (นิยมแสดงแบบย่อ 7 ตัวอักษร) คำนวณจากเนื้อหาทั้งหมดรวมรหัส `parent` จึงแก้ไขไม่ได้และตรวจสอบความถูกต้องได้",
        "เมื่อมีการรวมสาขาแบบ merge ใน Week 03 commit หนึ่งตัวสามารถมี `parent` ได้ 2 ตัว ประวัติของ Git โดยทั่วไปจึงเป็นกราฟ"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(example("คำสั่ง git log และ git cat-file แสดงความสัมพันธ์ parent และข้อมูลภายในของ commit", [
        lb("ดูความสัมพันธ์ parent ด้วยคำสั่ง"),
        cmd(E.codes("3.3", "bash")[0]["text"]),
        lb("ผลลัพธ์จากการรันจริงกับ repository ทดลอง"),
        out(E.codes("3.3", "text")[0]["text"], hl=["parent=", "tree ", "parent "], cls="lg")],
        '<div class="side">%s</div>' % steps([
            "ตัวอย่างนี้ได้จากการรันจริงกับ repository ทดลอง",
            "ผลของ `git log --format` แสดงให้เห็นว่า `89c79c8` มี `parent=f296bde`, `f296bde` มี `parent=f51c303` และ `f51c303` ซึ่งเป็น commit แรกสุดไม่มี `parent`",
            "ผลของ `git cat-file -p HEAD` แสดงองค์ประกอบจริงภายใน commit ล่าสุดครบทั้ง `tree`, `parent`, `author`, `committer` และข้อความอธิบาย"]),
        lf=1.75, rf=0.95, maxfs=1.25))
    add(dia("การระบุรหัส commit กำกับค่า accuracy สนับสนุน reproducibility ในงาน MLOps", D.commit_mlops(), [
        "ในงาน MLOps เมื่อรายงานค่า accuracy ให้ใส่รหัส commit กำกับไว้ด้วย",
        "เพื่อนร่วมทีมสามารถเปิดดู `train.py` และ `result.txt` ของรุ่นเดียวกันแล้วลองรันซ้ำเพื่อเทียบผลได้",
        "แนวปฏิบัตินี้สนับสนุนแนวคิด **reproducibility** ในหัวข้อ 3.2"]))
    add(widget("การกด git commit จะสร้างสายประวัติของ commit ต่อเนื่องกันทีละรายการ", D.w_chain(),
               "ตัวอย่างนี้มี 5 commit บน branch เดียว ป้าย `HEAD -> main` อยู่ที่ commit ล่าสุดเสมอ"))

    # 3.4 พื้นที่ 3 ส่วนในเครื่องและวงจรสู่ remote
    CTX["kicker"] = "ผลของโมเดลและกลไก Git · 3.4 พื้นที่ 3 ส่วนในเครื่องและวงจรสู่ remote"
    add(shot("Git แบ่งพื้นที่ทำงานในเครื่องเป็น 3 ส่วนเพื่อให้เลือกไฟล์ก่อนบันทึกเป็น commit", A + "git-04-three-areas.jpg", [
        "หาก Git บันทึกทุกไฟล์ในโฟลเดอร์ทุกครั้ง ไฟล์ที่ทดลองค้างอยู่และไฟล์โมเดลขนาดใหญ่จะติดเข้าไปในประวัติด้วย Git จึงแบ่งพื้นที่ทำงานเป็น 3 ส่วน",
        "**Working directory** (โต๊ะทำงาน) คือโฟลเดอร์งานที่เราเห็นและแก้ไขไฟล์ ตรวจสอบด้วย `git status`",
        "**Staging area** (กล่องที่บรรจุสำเนาของไว้พร้อมปิด) คือพื้นที่เตรียมสภาพไฟล์สำหรับ commit ถัดไปด้วย `git add` ตรวจสอบด้วย `git status` และ `git diff --staged`",
        "**Local repository** (ชั้นเก็บกล่องที่ปิดแล้ว) คือประวัติ commit ทั้งหมดในโฟลเดอร์ซ่อน `.git` ตรวจสอบด้วย `git log` (กล่อง `af1c8f3` ในภาพคือ commit แรก ส่วน commit ที่เก็บ `train.py` จะได้รหัส `ed212b4`)"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("พื้นที่ทำงานทั้ง 3 ส่วนมีคำสั่งสำหรับตรวจสอบสถานะและประวัติแตกต่างกัน", D.areas_views(), [
        "`git status` ใช้ตรวจสอบ working directory และ staging area",
        "`git diff --staged` ใช้ดูความเปลี่ยนแปลงที่เตรียมไว้ใน staging area",
        "`git log` แสดงประวัติ commit แบบเต็มที่ตามได้จาก commit ปัจจุบัน"]))

    wd_all_untracked = [("README.md", "idle"), ("make_data.py", "untracked"), ("train.py", "untracked"),
                        ("complaints.csv", "untracked"), ("model.pkl", "untracked"), ("result.txt", "untracked")]
    wd_after_add = [("README.md", "idle"), ("make_data.py", "idle"), ("train.py", "idle"),
                    ("complaints.csv", "untracked"), ("model.pkl", "untracked"), ("result.txt", "untracked")]
    add(dia("หลังคำสั่ง git clone โฟลเดอร์งานมีเฉพาะ README.md และยังไม่มีไฟล์รอ commit",
            D.areas(wd=[("README.md", "idle")], repo=[(AF, "")]), [
                "**Working directory**: มีเฉพาะ `README.md`",
                "**Staging area**: ไม่มีอะไรรอ commit (เริ่มต้นมีสภาพเท่ากับ commit ล่าสุด)",
                "**Repository**: Local มี `af1c8f3` และ `origin` มี `af1c8f3` ตรงกัน"], pg="1/5"))
    add(dia("หลังสร้างและรันโค้ด ไฟล์ใหม่ทั้ง 5 ไฟล์อยู่ใน working directory",
            D.areas(wd=wd_all_untracked, repo=[(AF, "")], act="edit"), [
                "สร้าง `make_data.py` และ `train.py` แล้วรันจนได้ `complaints.csv`, `model.pkl` และ `result.txt`",
                "**Working directory**: มีครบทั้ง 6 ไฟล์ (`README.md` และไฟล์ใหม่ 5 ไฟล์)",
                "**Staging area**: ไม่มีอะไรรอ commit · **Repository**: Local และ `origin` ยังมี `af1c8f3`"], pg="2/5"))
    add(dia("คำสั่ง git add นำเนื้อหาของ train.py และ make_data.py เข้า staging area",
            D.areas(wd=wd_after_add, st=[("train.py", "new"), ("make_data.py", "new")], repo=[(AF, "")], act="add"), [
                "สั่ง `git add train.py make_data.py` เพื่อนำเนื้อหารุ่นใหม่ของไฟล์ที่เลือกเข้า staging area",
                "**Working directory**: ไฟล์เดิมครบทั้ง 6 ไฟล์ (ไฟล์จริงยังอยู่ในโฟลเดอร์ให้แก้ไขต่อได้)",
                "**Staging area**: มี `train.py` และ `make_data.py` รอ commit · **Repository**: Local และ `origin` ยังมี `af1c8f3`",
                "หากแก้ไขไฟล์เพิ่มเติมหลัง `git add` โดยไม่ `git add` ซ้ำ commit จะได้รุ่นที่ add ไว้ ไม่ใช่รุ่นล่าสุดในโฟลเดอร์งาน"], pg="3/5"))
    add(dia("คำสั่ง git commit สร้าง commit ใหม่ใน local repository จากสิ่งที่อยู่ใน staging area",
            D.areas(wd=wd_after_add, repo=[(ED, "", "new"), (AF, "")], act="commit"), [
                "สั่ง `git commit -m \"Add training script with fixed random_state\"`",
                "**Working directory**: ไฟล์เดิมครบทั้ง 6 ไฟล์ · **Staging area**: ไม่มีอะไรรอ commit",
                "**Repository**: Local มี `ed212b4` ต่อจาก `af1c8f3` ส่วน `origin` ยังมีเฉพาะ `af1c8f3`",
                "`complaints.csv`, `model.pkl` และ `result.txt` ไม่อยู่ใน `ed212b4` (`result.txt` จะเข้า commit ถัดไป ส่วนอีกสองไฟล์ถูกกันด้วย `.gitignore`)"], pg="4/5"))
    add(dia("คำสั่ง git push ส่ง commit ใหม่ขึ้น GitHub ให้ทั้ง local และ origin ตรงกัน",
            D.lr(remote=[(AF, ""), (ED, "new")], local=[(AF, ""), (ED, "")], ltags={1: [M, OM]}, rtags={1: [M]}, act="push"), [
                "สั่ง `git push` เพื่อส่ง commit ใหม่จาก local repository ขึ้นไปยัง `origin` บน GitHub",
                "**Working directory**: ไฟล์เดิมครบทั้ง 6 ไฟล์ · **Staging area**: ไม่มีอะไรรอ commit",
                "**Repository**: Local และ `origin` มี `ed212b4` ต่อจาก `af1c8f3` ตรงกัน"], pg="5/5"))
    add(widget("การเตรียมเนื้อหาใน staging area และบันทึก commit ทำให้ผลของ git status เปลี่ยนตามแต่ละขั้นตอน", D.w_areas()))
    add(shot("เส้นทางไฟล์ใน Git เชื่อมพื้นที่ 3 ส่วนในเครื่องเข้ากับ remote repository บน GitHub", A + "git-09-workflow-four-areas.jpg", [
        "**Working directory**: โฟลเดอร์งานที่มี `train.py` และ `make_data.py` โดยมี `.gitignore` กัน `complaints.csv` และ `model.pkl` ไม่ให้ถูกติดตาม (รายละเอียดในหัวข้อ 4.2)",
        "**Staging area**: ใช้ `git add` เตรียมเนื้อหารุ่นใหม่ของ `train.py` และ `make_data.py` ไว้สำหรับ commit ถัดไป",
        "**Local repository (`.git`)**: ใช้ `git commit` บันทึกภาพถ่ายจาก staging area เป็น commit ใหม่ในเครื่อง (ข้อมูลยังไม่ถูกส่งขึ้น GitHub โดยอัตโนมัติ)",
        "**Remote repository (`origin`)**: ใช้ `git push` ส่ง commit ขึ้นไปยัง GitHub และใช้ `git pull` เมื่อต้องการรับความเปลี่ยนแปลงจาก GitHub กลับมาในเครื่อง"],
        tag="ภาพประกอบสร้างด้วย AI"))

    # 3.5 main กับ remote-tracking branch origin/main
    CTX["kicker"] = "ผลของโมเดลและกลไก Git · 3.5 main กับ remote-tracking branch origin/main"
    add(shot("ป้าย main บอกตำแหน่งงานในเครื่อง ส่วน origin/main จดจำตำแหน่งล่าสุดที่เห็นบน GitHub", A + "git-10-remote-tracking-branch.jpg", [
        "ป้าย **`main`** บอกว่าเราทำงานถึง commit ใด และจะขยับไปข้างหน้าเมื่อทำ `git commit` ขณะอยู่บน `main`",
        "ป้าย **`origin/main`** คือ **remote-tracking branch** (รูปแบบ `<remote>/<branch>`) ที่จดจำว่าเครื่องเราเห็น `main` บน GitHub อยู่ที่ตำแหน่งใดล่าสุด",
        "หลัง `git clone` ทั้งสองป้ายอยู่ที่ `af1c8f3` (`up to date`) เมื่อสร้าง commit `ed212b4` ป้าย `main` นำหน้า 1 ขั้น (`ahead of 'origin/main' by 1 commit`) จนกว่าจะสั่ง `git push`",
        "สัปดาห์นี้ทุก commit อยู่บน `main` เท่านั้น (เรียน branch และ merge ใน Week 03) โดย `origin` บน GitHub คือแหล่งความจริงกลางของทีมหาก container `devtools` ถูกลบหรือสร้างใหม่"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("คำสั่ง git status เทียบเฉพาะข้อมูลในเครื่อง จึงต้องสั่ง git fetch ก่อนจึงทราบว่า GitHub เปลี่ยน", D.status_local_only(), [
        "ผู้ใช้ไม่ได้ขยับ `origin/main` ด้วยตนเอง แต่ Git จะอัปเดตให้เมื่อสื่อสารกับ remote (`git clone`, `git push`, `git fetch`, `git pull`)",
        "สามารถดูรายชื่อ remote-tracking branch ในเครื่องได้ด้วยคำสั่ง `git branch -r`",
        "`git status` เทียบตำแหน่งของ `main` กับข้อมูล `origin/main` ที่มีอยู่ในเครื่องเท่านั้น",
        "หากต้องการทราบว่า GitHub เปลี่ยนหรือยัง ต้องสั่ง `git fetch` มาก่อน"]))
    add(widget("การทำ commit, push และลบ container แสดงความแตกต่างระหว่างงานในเครื่องกับบน GitHub", D.w_remote(),
               "commit สีส้มคือ commit ที่ GitHub ยังไม่มี จำนวนของ commit สีส้มตรงกับตัวเลขในข้อความ `ahead of 'origin/main'`"))

    # ============================================================ 4 · คุมสิ่งที่เข้า Git และไล่หาความต่าง
    CTX.update(kicker="", group="4 · คุมสิ่งที่เข้า Git และไล่หาความต่าง")
    add(art(E.divider("ส่วนที่ 4", "คุมสิ่งที่เข้า Git<br>และไล่หาความต่าง",
                      "<p>ไฟล์ใดควรอยู่ใน Git วิธีกันไฟล์ที่ไม่ควรขึ้น และคำสั่งที่ใช้หาว่าอะไรเปลี่ยน</p>"
                      + dchips(["4.1 อะไรควรอยู่ใน Git", "4.2 .gitignore", "4.3 Git ช่วยงาน ML ตรงไหน"]))))

    # 4.1 อะไรควรอยู่ใน Git
    CTX["kicker"] = "คุมสิ่งที่เข้า Git · 4.1 อะไรควรอยู่ใน Git"
    add(shot("ไฟล์ข้อความขนาดเล็กควรอยู่ใน Git ส่วนข้อมูล โมเดล และความลับอยู่นอก Git", A + "story-02.jpg", [
        "**ควร**: โค้ด เช่น `train.py` และ `make_data.py` เป็นไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้",
        "**ควร**: ผลวัดขนาดเล็ก เช่น `result.txt` ทำให้เห็นว่า commit ใดได้ผลเท่าไร",
        "**ไม่ควร**: ข้อมูล เช่น `complaints.csv` และโมเดล เช่น `model.pkl`",
        "**ห้าม**: ความลับ เช่น token และไฟล์ `.env`"], tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("ข้อมูลมีขนาดใหญ่ และโมเดลสร้างใหม่ได้ จึงไม่ควรอยู่ใน Git", D.not_in_git(), [
        "ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน 100 MB",
        "โมเดล เช่น `model.pkl` เป็นไฟล์ที่สร้างใหม่ได้จากโค้ดกับข้อมูล",
        "Git แสดงความต่างของไฟล์โมเดลไม่ได้"]))
    add(dia("ความลับที่เข้า Git แล้ว ลบออกจากประวัติยาก", D.secret(), [
        "ความลับ เช่น token และไฟล์ `.env` ห้ามอยู่ใน Git",
        "ใครเข้าถึง repository ได้ก็เห็น",
        "ลบออกจากประวัติยาก เพราะ commit เก่ายังเก็บไฟล์นั้นไว้"]))
    add(widget("ทดลอง: ไฟล์ 6 ตัวของบทนี้ ตัวใดควรอยู่ใน Git", D.w_sort()))

    # 4.2 .gitignore: กันไฟล์ไม่ให้เข้า Git
    CTX["kicker"] = "คุมสิ่งที่เข้า Git · 4.2 .gitignore: กันไฟล์ไม่ให้เข้า Git"
    sl_ign = example("ไฟล์ .gitignore ใช้ระบุชื่อหรือรูปแบบของไฟล์ที่ยังไม่ได้ติดตามเพื่อไม่ให้ Git ติดตาม", [
        lb("ตัวอย่างเนื้อหาไฟล์ .gitignore (หนึ่งกฎต่อหนึ่งบรรทัด)"),
        out(E.codes("4.2", "text")[0]["text"], cls="lg"),
        p("สามบรรทัดแรกตรงกับไฟล์และโฟลเดอร์ในตัวอย่าง ส่วนบรรทัดสุดท้ายครอบคลุมไฟล์บันทึกเหตุการณ์")],
        '<div class="side">%s</div>' % steps([
            "เขียนหนึ่งกฎต่อหนึ่งบรรทัด เพื่อระบุชื่อหรือรูปแบบของไฟล์ที่ Git ไม่ต้องติดตาม เช่น `complaints.csv` และ `model.pkl`",
            "เครื่องหมาย `/` ท้ายชื่ออย่าง `__pycache__/` หมายถึงโฟลเดอร์ ส่วน `*.log` เป็นตัวอย่างรูปแบบไฟล์ที่ลงท้ายด้วย `.log`",
            "`.gitignore` มีผลเฉพาะกับไฟล์ที่ Git ยังไม่ได้ติดตามเท่านั้น หากไฟล์ใดเคยถูกติดตามอยู่แล้ว `.gitignore` จะไม่มีผลกับไฟล์นั้น"]),
        lf=1.0, rf=1.25, maxfs=1.18)
    sl_ign["cls"] = "nwcode"
    add(sl_ign)

    # 4.3 Git ช่วยงาน ML ตรงไหน
    CTX["kicker"] = "คุมสิ่งที่เข้า Git · 4.3 Git ช่วยงาน ML ตรงไหน"
    heads = ["โค้ดเทรนอยู่ที่ไหน: private repository บน GitHub และ git push",
             "ผลที่รายงานมาจากโค้ดรุ่นใด: commit ที่มีทั้ง train.py และ result.txt",
             "ผลตกจากเมื่อวาน เราแก้อะไรไป: git status และ git diff",
             "รุ่นก่อนหน้าได้ผลเท่าไร: git log และ git diff HEAD~1 HEAD",
             "กันโมเดลกับข้อมูลไม่ให้ขึ้น repository: ไฟล์ .gitignore"]
    for k, h in enumerate(heads):
        add(wide(h, D.match(k + 1), pg="%d/5" % (k + 1)))
    add(dia("Git ไม่เก็บรุ่นของข้อมูลและโมเดล", D.no_help(), [
        "Git **ไม่เก็บ** รุ่นของข้อมูลและโมเดล",
        "ถ้า `complaints.csv` เปลี่ยน ประวัติใน Git จะไม่บอกอะไร",
        "เรื่องนี้แก้ด้วย **DVC** หลังจบหัวข้อ Git"]))

    # ============================================================ สรุป
    CTX.update(kicker="สรุปของสัปดาห์", group="สรุป")
    add(E.tbl("กรณีศึกษาคำร้องเร่งด่วนให้คำตอบอะไรกับทีม ML", table("สรุปของสัปดาห์", "คำถามของพี่เลี้ยง"), tag=""))

    # ============================================================ ภาคผนวก: อ้างอิงคำสั่ง Git ของสัปดาห์นี้
    CTX.update(kicker="", group="ภาคผนวก · อ้างอิงคำสั่ง Git")
    add(art(E.divider("ภาคผนวก", "อ้างอิงคำสั่ง Git ของสัปดาห์นี้",
                      "<p>เลือกคำสั่งตามงานที่ต้องการ ตั้งแต่การเริ่มโปรเจกต์ไปจนถึงการตรวจสอบประวัติ</p>"
                      + dchips(["ก. git fetch / git pull", "ข. git init", "ค. git config", "ง. สรุปคำสั่งทั้งหมด"]))))

    # ก. git fetch และ git pull
    CTX["kicker"] = "ภาคผนวก · ก. git fetch และ git pull"
    add(shot("คำสั่ง git fetch ดึงประวัติมาเก็บโดยไม่แก้ไขไฟล์ ส่วน git pull รวมความเปลี่ยนแปลงเข้าสู่โฟลเดอร์งาน", A + "git-11-fetch-vs-pull.jpg", [
        "เมื่อมี commit ใหม่บน `origin` (เช่น จากเพื่อนร่วมทีมหรือจากอีกเครื่อง) มี 2 คำสั่งสำหรับรับข้อมูลลงมาคือ `git fetch` และ `git pull`",
        "`git fetch` ดึงประวัติใหม่จาก remote มาเก็บใน `.git` และอัปเดต `origin/main` โดยไม่แตะไฟล์ใน working directory และไม่เปลี่ยน branch `main` จึงปลอดภัยในการรันเพื่อตรวจสอบทุกเมื่อ",
        "`git pull` ทำงานเหมือน `git fetch` แล้วรวมความเปลี่ยนแปลงเข้ากับ branch ปัจจุบัน (`main`) พร้อมอัปเดตไฟล์ใน working directory เมื่อรวมสำเร็จ",
        "หากมีงานแก้ไขค้างที่ชนกัน `git pull` จะหยุดและไม่เขียนทับ จึงควร commit งานที่แก้ไขค้างอยู่ในเครื่องให้เรียบร้อยก่อนรัน"],
        tag="อ้างอิง"))
    add(ref(example("ผลจริงแสดงว่าไฟล์ใหม่จะปรากฏในโฟลเดอร์งานหลังจากสั่ง git pull เท่านั้น", [
        lb("ผลลัพธ์จากการรันจริงกับ repository ทดลอง"),
        out(E.codes("ก.", "text")[0]["text"], hl=["origin/main", "behind", "Fast-forward", "NOTE.md"], cls="lg")],
        '<div class="side">%s</div>' % steps([
            "ตัวอย่างนี้ได้จากการรันจริงกับ repository ทดลอง",
            "หลังสั่ง `git fetch` ระบบอัปเดต `origin/main` จาก `89c79c8` เป็น `5fe5700` โดยไฟล์ในโฟลเดอร์ยังไม่เปลี่ยนแปลง",
            "`git status` แสดงว่าเครื่องเราตามหลัง `origin/main` อยู่ 1 commit (`behind 'origin/main' by 1 commit`)",
            "ไฟล์ `NOTE.md` ปรากฏในโฟลเดอร์งานหลังจากสั่ง `git pull` สำเร็จแบบ `Fast-forward` แล้ว"]),
        lf=1.55, rf=0.95, maxfs=1.25)))

    # ข. เริ่มโปรเจกต์จากเครื่องก่อน (git init)
    CTX["kicker"] = "ภาคผนวก · ข. เริ่มโปรเจกต์จากเครื่องก่อน (git init)"
    add(ref(E.tbl("การเริ่มใช้งาน Git กับ GitHub มี 2 เส้นทางตามจุดเริ่มต้นของโปรเจกต์", table("ข.", "หัวข้อเปรียบเทียบ"),
                  post=note("เส้นทางที่ 1 ใช้เมื่อเริ่มสร้าง repository บน GitHub ส่วนเส้นทางที่ 2 ใช้เมื่อมีโฟลเดอร์โค้ดในเครื่องอยู่แล้วและต้องการนำขึ้น repository ว่างบน GitHub", label="การเลือกใช้"),
                  tag="อ้างอิง"), cls="cmdtbl"))
    add(ref(example("สร้าง repository ด้วย git\u00a0init ผูก remote ด้วย git\u00a0remote\u00a0add\u00a0origin แล้วส่งด้วย git\u00a0push\u00a0-u\u00a0origin\u00a0main", [
        lb("ผลลัพธ์จากการรันจริงกับ repository ทดลอง"),
        out(E.codes("ข.", "text")[0]["text"], hl=["Initialized", "origin\t", "set up to track"], cls="lg"),
        p("มีขั้นตอน `git add` และ `git commit` แรกคั่นหลัง `git init`")],
        '<div class="side">%s</div>' % steps([
            "`git init` สร้าง local repository ใหม่พร้อมโฟลเดอร์ซ่อน `.git` หนึ่งครั้งต่อโปรเจกต์ (หลังสั่งจะยังไม่มี commit ใด ๆ)",
            "`git remote add origin <url>` ผูก local repository เข้ากับ remote ชื่อ `origin` และ `git remote -v` แสดงชื่อกับ URL ทั้งฝั่ง fetch และ push (ไม่ได้ทดสอบการเชื่อมต่อ)",
            "`git branch -M main` เปลี่ยนชื่อ branch ปัจจุบันเป็น `main` ให้ตรงกับ GitHub ซึ่งตั้งแต่ 1 ตุลาคม 2020 ใช้ `main` เป็นชื่อเริ่มต้น (ข้ามได้ถ้าชื่อ `main` อยู่แล้ว)",
            "`git push -u origin main` ส่ง commit ขึ้น `origin` ครั้งแรก โดย `-u` ให้ Git จำว่า `main` ติดตาม `origin/main` เพื่อให้ครั้งถัดไปพิมพ์เพียง `git push` ได้"]),
        lf=1.45, rf=1.0, maxfs=1.25)))

    # ค. การตั้งค่า Git (git config)
    CTX["kicker"] = "ภาคผนวก · ค. การตั้งค่า Git (git config)"
    t_cfg = table("ค.", "คำสั่ง")
    add(ref(E.tbl("คำสั่ง git config ระดับ --global สำหรับตั้งค่าเริ่มต้น",
                  {"head": t_cfg["head"], "rows": t_cfg["rows"][:5]},
                  pre=p("ระดับ `--global` (เก็บใน `~/.gitconfig`) มีผลกับทุก repository ส่วนระดับ local (เก็บใน `.git/config`) มีผลเฉพาะ repository นั้นและมีผลเหนือกว่าเมื่อตั้งค่าเดียวกัน"),
                  tag="อ้างอิง"), pg="1/2", cls="cmdtbl"))
    add(ref(E.tbl("คำสั่ง git config สำหรับตรวจดู ลบค่าตั้ง และล้าง token ในหน่วยความจำ",
                  {"head": t_cfg["head"], "rows": t_cfg["rows"][5:]},
                  post=note("`user.name` และ `user.email` คือชื่อและอีเมลที่ Git เขียนลงใน commit เท่านั้น ไม่ใช่บัญชีที่ใช้ยืนยันตัวตนกับ GitHub", label="ข้อสังเกต"),
                  tag="อ้างอิง"), pg="2/2", cls="cmdtbl"))

    # ง. สรุปคำสั่ง Git ของสัปดาห์นี้
    CTX["kicker"] = "ภาคผนวก · ง. สรุปคำสั่ง Git ของสัปดาห์นี้"
    t_sum = table("ง.", "กลุ่ม")
    add(ref(E.tbl("คำสั่งกลุ่มตั้งค่า เริ่ม repository และบันทึกงานครอบคลุมการทำงานหลักในเครื่อง",
                  {"head": t_sum["head"], "rows": t_sum["rows"][:8]}, tag="อ้างอิง"), pg="1/3", cls="cmdtbl grpcol"))
    add(ref(E.tbl("คำสั่งกลุ่มดูประวัติใช้ตรวจสอบประวัติ commit และความต่างรายบรรทัด",
                  {"head": t_sum["head"], "rows": t_sum["rows"][8:14]}, tag="อ้างอิง"), pg="2/3", cls="cmdtbl grpcol"))
    add(ref(E.tbl("คำสั่งกลุ่มเชื่อม remote และส่งรับงานใช้จัดการ remote และสื่อสารกับ GitHub",
                  {"head": t_sum["head"], "rows": t_sum["rows"][14:]},
                  post=note("ตัวอย่างในบทนี้ใช้ branch `main` และยังไม่ใช้การแตก branch, `merge`, `restore`, `reset` หรือ `revert`", label="ขอบเขต"),
                  tag="อ้างอิง"), pg="3/3", cls="cmdtbl grpcol"))

    # ============================================================ จบ Week 02
    CTX.update(kicker="", group="จบ Week 02")
    add(art(E.divider("จบ Week 02", "ถัดไป Week 03<br>แก้ปัญหาที่ค้างบน branch แยก",
                      "<p>คำเตือน <code>ConvergenceWarning</code> ยังอยู่ และ accuracy 0.880 ยังไม่ได้บอกว่าโมเดลจับคำร้องเร่งด่วนได้กี่เรื่อง</p>"
                      "<p>เราจะแก้ทั้งสองเรื่องบน branch แยก โดยไม่ทำให้รุ่นที่ใช้ได้บน <code>main</code> เสียหาย</p>"
                      '<p>อ่านทฤษฎีเพิ่มเติมใน <a href="README.md" target="_blank">README.md</a></p>')))
    return E.SL


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8", errors="replace")
    E.write(build(), out=OUT, title=TITLE)
    if "--linked" not in sys.argv:      # ค่าเริ่มต้น = ไฟล์เดียวจบ · ใส่ --linked เพื่ออ้างภาพจาก assets/ (ไฟล์เล็ก ใช้ตอนตรวจ)
        embed_assets(os.path.join(E.ROOT, OUT))
