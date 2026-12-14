"""Three standalone concept slides before the terminal exercise."""
from html import escape

CSS = """
.git-basics{display:grid;grid-template-columns:48% 1fr;align-items:center;gap:36px;background:#fff;color:#112948;padding:22px 42px 22px 24px;font:27px/1.45 var(--font)}
.git-basics img{display:block;width:100%;height:524px;object-fit:contain}
.git-basics h3{font:700 34px/1.32 var(--font);color:#006b61;margin:0 0 10px}
.git-basics p{margin:9px 0 16px}
.git-basics .gg-block{background:#112948;color:#ffda91;border-radius:14px;padding:14px 21px;margin:12px 0 18px;font:25px/1.35 var(--mono)}
.git-basics .gg-cmd{display:flex;align-items:center;justify-content:space-between;color:white;gap:10px;margin:4px 0}
.git-basics .gg-cmd code{font:600 25px var(--mono)}
.git-basics .gg-cmd code:before{content:'$ ';color:#8ef4db}
.git-basics .gg-item{border-top:1px solid #cbd9e4;padding:9px 0;font-size:25px}
.git-basics .gg-item strong{display:block;font:700 25px/1.5 var(--mono);color:#006b61}
.git-basics .gg-note{padding:12px 18px;border-left:6px solid #bd5a16;background:#fff6e8;font-size:25px}
"""

def command(text,result=''):
    safe=escape(text)
    return (f'<div class="gg-block"><div class="gg-cmd"><code>{safe}</code>'
            f'<button type="button" class="copy-btn" data-copy="{safe}">คัดลอก</button></div>{result}</div>')

def add_pages(out,content,group,reg):
    def page(key,art,title,alt,body,caption):
        file='git-guide-'+art+'.png'
        reg.register(key,file,max_width=1440,is_ai=True)
        reg.mark_used(key)
        html=(f'<div class="scene-stage git-basics"><img data-asset="{key}" alt="{alt}">'
              f'<div>{body}</div></div>')
        out.append(content(key,group,'Week 02',group,title,html,caption,
                          no_zoom=True,images=[file],l_ref='Week02 offline'))

    page('Goffline','init','git init เริ่มเก็บประวัติที่โฟลเดอร์หลักครั้งเดียว',
         'เส้นประล้อม git-local และโฟลเดอร์ย่อย src กับ data มี .git ที่ระดับบนสุดเพียงแห่งเดียว',
         f"""<h3>เริ่มที่ git-local/</h3>
         <p>เปิด Terminal ในโฟลเดอร์หลักของโปรเจกต์ แล้วสั่ง</p>
         {command('git init')}
         <p>Git สร้างโฟลเดอร์ซ่อน <b>.git</b> เพื่อเก็บประวัติไว้ในเครื่อง</p>
         <p>เส้นประแสดงขอบเขตของ repo เดียวกัน จึงไม่ต้องสั่ง git init ซ้ำใน src/ หรือ data/</p>
         <div class="gg-note">ไฟล์ใหม่ยังไม่ถูกติดตามอัตโนมัติ ใช้ git add เลือกเนื้อหา แล้วใช้ git commit บันทึกเป็นรุ่น</div>""",
         'เริ่มได้ทั้งในโฟลเดอร์ว่างและโฟลเดอร์ที่มีงานอยู่แล้ว โดยยังไม่ต้องเชื่อมต่อ GitHub')

    page('GfileStatus','status','git status แสดงการเปลี่ยนแปลง 3 กลุ่มที่พบบ่อย',
         'test.py เป็นไฟล์ใหม่ README.md มีการแก้ไขที่ยังไม่ได้เลือก ส่วน .gitignore พร้อมบันทึกแล้ว',
         f"""{command('git status')}
         <div class="gg-item"><strong>1  Untracked files</strong>Git พบไฟล์ใหม่ test.py แต่ยังไม่ได้ติดตามไฟล์นี้</div>
         <div class="gg-item"><strong>2  Changes not staged for commit</strong>แก้ไข README.md ที่ Git ติดตามอยู่ แต่ยังไม่ได้ใช้ git add เลือกส่วนที่แก้ไข จึงยังไม่รวมใน commit ถัดไป</div>
         <div class="gg-item"><strong>3  Changes to be committed</strong>ใช้ git add เลือกเนื้อหาของ .gitignore แล้ว เมื่อสั่ง git commit จะบันทึกเนื้อหาที่เลือกไว้</div>
         <div class="gg-note"><b>working tree clean</b> หมายถึง Git ไม่พบการเปลี่ยนแปลงค้างอยู่ในโครงการ รวมถึงไฟล์ใหม่ที่ต้องรายงาน</div>""",
         'ลองอ่านผลจากภาพ ถ้าสั่ง git commit ตอนนี้ จะบันทึกเฉพาะการเปลี่ยนแปลงของ .gitignore')

    page('GlocalBranches','branch','git branch ดูสาขาในเครื่องและหาสาขาที่กำลังใช้',
         'สาขา report แยกจาก main ดาวข้าง main แสดงสาขาที่กำลังใช้อยู่',
         f"""<h3>ตัวอย่างโปรเจกต์ที่มีสองสาขา</h3>
         {command('git branch','* main<br>　report')}
         <p>เครื่องหมาย <b>*</b> หน้า main บอกว่ากำลังทำงานบนสาขานี้ ส่วน report เป็นอีกสาขาในเครื่อง</p>
         {command('git branch --show-current','main')}
         <p>เติม --show-current เมื่อต้องการเฉพาะชื่อสาขาปัจจุบัน</p>
         <div class="gg-note">หลัง git init ก่อนมี commit แรก รายการ git branch ยังว่างอยู่ ดูชื่อได้ด้วย git status หรือคำสั่งที่สอง</div>""",
         'แต่ละจุดคือ commit • สาขา report แยกจาก main เพื่อพัฒนารายงาน โดยยังไม่เปลี่ยนงานบน main')
