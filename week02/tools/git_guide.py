"""Manual primer for the offline exercise on slide 18."""
from html import escape

CSS = """
.git-guide{background:white;color:#112948;font:26px/1.45 var(--font)}
.git-guide .net-controls{top:10px;bottom:auto;gap:12px}
.git-guide .net-controls button{padding:6px 22px;font:600 23px var(--font)}
.git-guide .net-controls [aria-pressed=true]{background:#006c63;color:white}
.git-guide .net-controls [hidden]{display:none}
.git-guide .net-frame{position:absolute;inset:86px 31px 14px}
.git-guide .overview-art{display:flex;justify-content:space-around;height:336px}
.git-guide .overview-art img{width:336px;height:336px;object-fit:cover}
.git-guide .summaries{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;gap:18px}
.git-guide .summaries div{padding:0 10px;font-size:25px}
.git-guide .summaries b{display:block;color:#006b61;font:700 34px/1.7 var(--mono)}
.git-guide .gg-title{font-size:32px;font-weight:700;color:#006b61;margin-bottom:12px}
.git-guide .gg-pair{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.git-guide .gg-pair>div{background:#eef6f6;border-radius:16px;padding:16px 24px}
.git-guide .gg-console{background:#112948;color:#ffda91;border-radius:14px;padding:13px 22px;margin:10px 0 12px;font:25px/1.5 var(--mono)}
.git-guide .gg-cmd{display:flex;align-items:center;justify-content:space-between;color:white;gap:10px;margin:5px 0}
.git-guide .gg-cmd code{font:600 24px var(--mono)}
.git-guide .gg-cmd code:before{content:'$ ';color:#8ef4db}
.git-guide .gg-row{display:grid;grid-template-columns:467px 1fr;gap:12px;align-items:center;border-top:1px solid #cbd9e4;padding:13px 12px;font-size:25px}
.git-guide .gg-row code{font:600 24px var(--mono);color:#075f5a}
.git-guide .gg-note{margin-top:12px;padding:11px 22px;border-left:6px solid #bd5a16;background:#fff6e8;font-size:25px}
.git-guide .gg-pair strong{color:#006b61;font-size:29px}
.git-guide .gg-empty{font:italic 23px var(--font);color:#b8cfdf}
"""

NOTES=[
 ('เริ่มจากคำถามอะไรดี','ให้ชี้ภาพตามลำดับ โฟลเดอร์นี้เป็น repo หรือยัง มีไฟล์อะไรเปลี่ยน และตอนนี้ทำงานอยู่สาขาไหน กดปุ่มด้านบนเพื่อขยายแต่ละเรื่อง'),
 ('git init ต้องต่อเน็ตไหม','ไม่ต้องต่ออินเทอร์เน็ต โฟลเดอร์ว่างหรือมีงานอยู่แล้วก็เริ่มได้ ในตัวอย่างนี้ .git เป็นโฟลเดอร์ซ่อนที่ Git จัดการ การเริ่ม repo ยังไม่สร้าง commit และไม่ส่งไฟล์ขึ้น GitHub'),
 ('สถานะไฟล์มีกี่แบบ','ใช้สี่กรณีนี้เป็นจุดเริ่มต้น Git เทียบไฟล์ที่ทำงานอยู่กับสิ่งที่เลือกไว้ และเทียบสิ่งที่เลือกไว้กับ commit ล่าสุด ไฟล์เดียวอยู่ได้สองกลุ่มถ้าแก้อีกหลัง git add'),
 ('No commits yet ต่างจาก working tree clean อย่างไร','ข้อความแรกบอกว่ายังไม่มี commit ส่วน clean บอกว่าไม่มีการเปลี่ยนแปลงค้างที่ Git รายงาน ไฟล์ที่ถูกข้ามยังอยู่ได้ และ clean ไม่ได้บอกว่า push แล้ว'),
 ('ทำไม git branch เงียบ','เมื่อยังไม่มี commit สาขาแรกยังไม่มีจุดให้อ้างถึง จึงไม่มีรายการ ให้ลอง git status หรือ git branch --show-current หลัง commit แรก git branch จะแสดงดาวหน้าสาขาปัจจุบัน')
]

def cmd(text):
    safe=escape(text)
    return f'<div class="gg-cmd"><code>{safe}</code><button type="button" class="copy-btn" data-copy="{safe}">คัดลอก</button></div>'

def rows(items):
    return ''.join(f'<div class="gg-row"><code>{key}</code><span>{value}</span></div>' for key,value in items)

def render(reg):
    reg.register('gitCommands','git-commands.png',max_width=1800,is_ai=True)
    reg.mark_used('gitCommands')
    overview="""<div class="overview-art"><img data-asset="gitCommands" style="object-position:left" alt="โฟลเดอร์งาน"><img data-asset="gitCommands" alt="รายการเปลี่ยนแปลง"><img data-asset="gitCommands" style="object-position:right" alt="สาขา Git"></div>
    <div class="summaries">
    <div><b>git init</b>เริ่มเก็บประวัติในโฟลเดอร์งาน<br>Git สร้างโฟลเดอร์ซ่อนชื่อ .git</div>
    <div><b>git status</b>ดูว่ามีไฟล์อะไรเปลี่ยนไป<br>และเลือกอะไรไว้บันทึกแล้วบ้าง</div>
    <div><b>git branch</b>ดูรายชื่อสาขาในเครื่อง<br>ดาว * บอกสาขาที่กำลังใช้งาน</div></div>"""
    init=f"""<div class="gg-title">git init เปลี่ยนโฟลเดอร์งานให้เป็นที่เก็บประวัติในเครื่อง</div>
    <div class="gg-pair"><div><strong>ก่อนเริ่ม</strong><br>เปิด Terminal ในโฟลเดอร์ว่าง git-local
    <div class="gg-console">{cmd('pwd')}/workspace/git-local{cmd('ls -la')}.　..</div>
    ls -la แสดงรายการแบบละเอียด รวมถึงชื่อที่ขึ้นต้นด้วยจุด ตอนนี้ยังไม่มี .git</div>
    <div><strong>หลังเริ่ม</strong><br>สร้าง repo แล้วตรวจโฟลเดอร์อีกครั้ง
    <div class="gg-console">{cmd('git init')}{cmd('ls -la')}.　..　.git/</div>
    .git เป็นโฟลเดอร์ซ่อนที่ Git ใช้เก็บข้อมูลและประวัติของงาน ปล่อยให้ Git จัดการเอง</div></div>
    <div class="gg-note">ผลลัพธ์ย่อเฉพาะชื่อ • เริ่มได้แม้ออฟไลน์ ตอนนี้ยังไม่มี commit และยังไม่ได้ส่งงานขึ้น GitHub</div>"""
    status="""<div class="gg-title">git status อ่านสถานะงานอย่างไร  •  4 กรณีที่พบบ่อย</div>"""+rows([
      ('Untracked files','สร้าง test.py แล้ว Git เห็นไฟล์ใหม่ แต่ยังไม่ได้ติดตาม'),
      ('Changes to be committed','ใช้ git add test.py แล้ว เนื้อหาที่เลือกไว้พร้อมบันทึกใน commit ถัดไป'),
      ('Changes not staged for commit','แก้หรือลบไฟล์ที่ติดตามอยู่ แต่ยังไม่ได้เลือกการเปลี่ยนแปลงล่าสุด'),
      ('working tree clean','ไม่มีงานค้างที่ Git รายงาน ไฟล์ที่ตั้งให้ข้ามอาจยังอยู่ในเครื่อง')])+"""
    <div class="gg-note">ลองแก้ test.py อีกครั้งหลัง git add แล้วสั่ง git status จะเห็นชื่อไฟล์เดียวกันสองกลุ่ม เพราะเนื้อหาที่เลือกไว้กับที่เพิ่งแก้ต่างกัน</div>"""
    more=f"""<div class="gg-title">อ่านจากบนลงล่าง  •  สาขา ประวัติ และรายการไฟล์</div>
    <div class="gg-pair"><div><strong>หลัง git init</strong>
    <div class="gg-console">{cmd('git status')}On branch main<br>No commits yet</div>
    On branch main บอกสาขาที่ใช้อยู่<br>No commits yet บอกว่ายังไม่มีรุ่นที่บันทึก<br>แม้จะสร้างไฟล์ใหม่แล้วก็ยังเห็นข้อความนี้ได้</div>
    <div><strong>เมื่อมีไฟล์ที่ตั้งใจให้ข้าม</strong>
    <div class="gg-console">{cmd('git status --ignored')}Ignored files:<br>　train.log</div>
    ผลลัพธ์ย่อหลังใส่ train.log ใน .gitignore<br>ไฟล์ยังอยู่ในเครื่อง แต่ปกติ git status จะซ่อนรายการนี้</div></div>
    <div class="gg-note">อีกกรณีหนึ่งคือ Unmerged paths เมื่อรวมงานแล้วมีจุดขัดแย้งที่ยังไม่ได้แก้ จึงต้องอ่านทั้งหัวข้อและชื่อไฟล์</div>"""
    branch=f"""<div class="gg-title">git branch ดูรายชื่อสาขาในเครื่อง  •  ลองเทียบก่อนและหลัง commit แรก</div>
    <div class="gg-pair"><div><strong>ก่อนมี commit</strong>
    <div class="gg-console">{cmd('git branch')}<span class="gg-empty">ยังไม่มีรายชื่อแสดง</span>{cmd('git branch --show-current')}main</div>
    สาขาแรกยังไม่มี commit ให้ชี้ไป แต่รู้ชื่อได้จาก git status หรือ git branch --show-current</div>
    <div><strong>หลังบันทึก commit แรก</strong>
    <div class="gg-console">{cmd('git branch')}* main{cmd('git branch --show-current')}main</div>
    git branch แสดงทุกสาขาในเครื่อง มีดาวหน้าสาขาที่ใช้อยู่ ส่วน --show-current แสดงเฉพาะชื่อปัจจุบัน</div></div>
    <div class="gg-note">ถ้าอยากดูรายชื่อทั้งหมดในเครื่อง พิมพ์ git branch ได้เลย • ตัวอย่างนี้ตั้งชื่อเริ่มต้นเป็น main ตามหน้า 17</div>"""
    frames=''.join(f'<div class="net-frame" data-index-case="{i}"{"" if not i else " hidden"}>{body}</div>' for i,body in enumerate([overview,init,status,more,branch]))
    tabs=''.join(f'<button type="button" data-guide="{i}">{t}</button>' for i,t in enumerate(['ภาพรวม','git init','git status','อ่านผลเพิ่มเติม','git branch']))
    return ('<div class="scene-stage devcases network-demo git-guide">'+frames+
            '<div class="net-controls">'+tabs+'<span class="net-count"></span></div></div>')
