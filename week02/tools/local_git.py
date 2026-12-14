"""Offline exercise preceding the first GitHub repository."""
from html import escape
import lab_setup
from git_intro import label,rect,svg,TEAL,NAVY

CSS = """
.local-demo{background:white;padding:28px 36px;display:grid;grid-template-columns:870px 1fr;grid-template-rows:120px 435px;gap:25px 32px}
.local-console{background:#10233e;border-radius:16px;overflow:hidden;color:white;padding:22px 27px}
.local-console header{display:flex;justify-content:space-between;align-items:center;color:#95f1de;font:600 24px var(--mono);padding-bottom:16px;border-bottom:1px solid #506780}
.local-console pre{margin:20px 0 0;font:26px/1.46 var(--mono);white-space:pre-wrap}
.local-console .output{color:#ffd294}
.local-console .prompt{color:#87eed9;user-select:none}
.local-tree{background:#eff6f7;border-radius:16px;padding:24px}
.local-tree h3{font:700 28px var(--mono);margin:0 0 18px;color:#112948}
.local-entry{display:flex;align-items:center;justify-content:space-between;gap:6px;padding:11px 0;border-top:1px solid #c5dcdf;color:#112948;font:600 23px var(--mono)}
.local-entry span{font:600 22px var(--font);color:#007267}
.local-entry.skip span{color:#a74912}
.local-entry.new span{color:#935618}
.local-entry.skip{background:#ffedda}
.local-take{grid-row:1;grid-column:1/-1;border-left:6px solid #00786e;padding:0 24px;color:#112948;font:28px/1.5 var(--font)}
.local-take strong{display:block;color:#00786e;font-size:31px}
"""

# Lines beginning with "$ " are shell input. Outputs are abbreviated for projection.
CASES=[
 ('Init','เริ่มจากโฟลเดอร์ใหม่ในเครื่อง','/workspace',
  ['$ cd /workspace','$ mkdir git-local','$ cd git-local','$ git init',
   'Initialized empty Git repository in','/workspace/git-local/.git/'],
  'git init สร้างที่เก็บประวัติ Git ในโฟลเดอร์ปัจจุบัน',
  'ใช้ cd เข้า /workspace แล้วใช้ mkdir สร้าง git-local เข้าไปในนั้นก่อนสั่ง git init จะได้โฟลเดอร์ซ่อน .git โดยยังไม่ต้องใช้อินเทอร์เน็ต',
  'ทำใน Terminal ของ devtools • ถ้ามี git-local อยู่แล้ว ให้ใช้ชื่อโฟลเดอร์ใหม่และใช้ชื่อนั้นตลอดตัวอย่าง',
  'ถ้าปิดอินเทอร์เน็ตยังเริ่มงานได้ไหม','ได้ เมื่อ Git ติดตั้งแล้ว ให้สร้างโฟลเดอร์งานแยกจาก /workspace แล้วเข้าไปก่อนสั่ง git init'),
 ('Status','ยังไม่มีไฟล์งาน ตอนนี้เราอยู่สาขาไหน','git-local',
  ['$ ls -la','drwxr-xr-x 6 root root 4096 Dec 14 13:52 .git','$ git status','On branch main','No commits yet','$ git branch --show-current','main'],
  'ls -la แสดงรายการแบบละเอียด (-l) รวมถึงชื่อที่ขึ้นต้นด้วยจุด (-a)',
  'git status บอกสาขาและสถานะไฟล์ ส่วน git branch --show-current แสดงเฉพาะชื่อสาขาปัจจุบัน',
  'ผลย่อ • d หน้าแถว .git หมายถึงโฟลเดอร์ • On branch main คือสาขาปัจจุบัน • No commits yet คือยังไม่มีรุ่นที่บันทึก',
  'ทำไมต้องมี -a','ls ปกติซ่อนชื่อที่ขึ้นต้นด้วยจุด ใช้ ls -la แล้วชี้ .git จากนั้นอ่าน git status ก่อนสร้างไฟล์ ลอง git branch ก่อน commit แรก รายการยังว่างอยู่'),
 ('Editor','วางโค้ดใน test.py แล้วบันทึกก่อนรัน','test.py',
  ['from pathlib import Path','epochs = 5','log = Path("train.log")','log.write_text(f"epochs={epochs}\\n")','print(log.read_text().strip())'],
  'เปิด workspace → git-local ในแถบไฟล์ด้านซ้ายของ JupyterLab',
  'เมื่อเปิด test.py แล้ว ให้คัดลอกโค้ดด้านล่างไปวางในตัวแก้ไขของ JupyterLab โค้ดนี้จะเขียนจำนวนรอบฝึกลงในไฟล์เมื่อสั่งรัน',
  'คัดลอกโค้ดไปวางใน test.py แล้วกด Ctrl+S • ตอนนี้ให้บันทึกไฟล์ก่อน ยังไม่ต้องรัน',
  'กดบันทึกแล้วได้ไฟล์อะไร','ได้เพียง test.py โค้ดจำลองการบันทึกจำนวนรอบฝึกโมเดลจะเริ่มทำงานเมื่อสั่งรันเท่านั้น'),
 ('Files','หลังบันทึก test.py มีอะไรเพิ่มใน git status','git-local',
  ['$ pwd','/workspace/git-local','$ git status','On branch main','Untracked files:','    .ipynb_checkpoints/','    test.py'],
  'กลับไปที่ Terminal เดิม ใช้ pwd ตรวจว่าอยู่ในโฟลเดอร์ไหน',
  'อ่าน git status เทียบกับตอนเริ่มต้น สาขายังเป็น main และยังไม่มี commit แต่ตอนนี้ Git พบไฟล์ใหม่ชื่อ test.py',
  'Untracked files คือรายการที่ Git ยังไม่ติดตาม • JupyterLab อาจสร้าง .ipynb_checkpoints/ เพื่อเก็บสำเนาไฟล์',
  'บันทึกไฟล์เท่ากับ commit แล้วหรือยัง','Ctrl+S เขียนไฟล์ลงเครื่องเท่านั้น ให้หา test.py ใต้ Untracked files'),
 ('Untracked','เมื่อรัน test.py ทำไม Git เห็นไฟล์ใหม่อีกไฟล์','git-local',
  ['$ python test.py','epochs=5','$ git status','Untracked files:','    .ipynb_checkpoints/','    test.py','    train.log'],
  'python test.py รันสคริปต์และเขียนจำนวนรอบฝึกลงใน train.log',
  'ลองดู git status อีกครั้ง ตอนนี้มีทั้งโค้ดและผลการรัน ถ้าอยากเก็บเฉพาะโค้ดในประวัติทีม เราจะข้ามไฟล์ผลลัพธ์ได้อย่างไร',
  'ผลลัพธ์ย่อ • เปิด train.log ใน JupyterLab จะเห็นข้อความ epochs=5 • ตัวอย่างนี้จำลองการเขียน log',
  'ไฟล์ไหนต้องส่งให้ทีม','เก็บโค้ดที่ใช้ซ้ำได้ ส่วนผลการรันของแต่ละเครื่องให้ลองข้ามด้วย .gitignore'),
 ('Ignore','ให้ Git ข้าม train.log ด้วยไฟล์ .gitignore','.gitignore',
  ['train.log','.ipynb_checkpoints/'],
  '.gitignore คือไฟล์ข้อความที่บอก Git ว่าจะข้ามไฟล์ใหม่ใดบ้าง',
  'ใน git-local คลิกขวาเลือก New File แล้วเปลี่ยนชื่อเป็น .gitignore วางสองบรรทัดนี้เพื่อข้าม log และสำเนาของ JupyterLab แล้วกด Ctrl+S',
  'ถ้าไม่เห็น .gitignore ให้เปิด View → Show Hidden Files • ถ้ามีไฟล์นี้อยู่แล้ว ให้เพิ่มกฎต่อท้าย',
  'ถ้าต้องการข้ามทุกไฟล์ log ล่ะ','ใช้ *.log แทน train.log เมื่อต้องการข้ามทุกชื่อที่ลงท้ายด้วย .log กฎนี้ไม่หยุดติดตามไฟล์ที่เคย commit แล้ว'),
 ('Ignored','train.log หายไปจาก git status แล้ว ไฟล์ยังอยู่ไหม','git-local',
  ['$ git status','Untracked files:','    .gitignore','    test.py','$ git status --ignored','Ignored files:','    .ipynb_checkpoints/','    train.log'],
  'ไฟล์ยังอยู่ในเครื่อง Git เพียงข้ามไฟล์ที่ตรงกับกฎ',
  'ใช้ git status --ignored เพื่อดูรายการที่ข้าม กฎใน .gitignore ไม่มีผลย้อนหลังกับไฟล์ที่ Git ติดตามอยู่แล้ว',
  'แสดงเฉพาะส่วนที่เกี่ยวข้อง • .gitignore ยังเป็นไฟล์ใหม่ จึงอยู่ในกลุ่ม Untracked files',
  'ทำไม .gitignore จึงยังปรากฏในรายการ','เราต้องการเก็บกฎไว้ในประวัติด้วย ชี้ว่า train.log เปลี่ยนกลุ่มโดยที่ไฟล์จริงยังอยู่'),
 ('Add','เลือกสองไฟล์ แล้วตรวจว่าพร้อมบันทึกหรือยัง','git-local',
  ['$ git add test.py .gitignore','$ git status','On branch main','No commits yet','Changes to be committed:','    new file:   .gitignore','    new file:   test.py'],
  'git add เลือกเนื้อหาปัจจุบันของไฟล์ไปเตรียมไว้ใน Staging Area',
  'อ่าน Changes to be committed แล้วตรวจว่ามีเพียง .gitignore และ test.py ถ้าแก้โค้ดเพิ่ม ให้สั่ง git add อีกครั้งเพื่อเลือกเนื้อหาล่าสุด',
  'ผลลัพธ์ย่อ • No commits yet ยังอยู่ เพราะเพิ่งเลือกไฟล์ ยังไม่ได้บันทึกเป็นรุ่น',
  'ไฟล์ต้นฉบับถูกย้ายหรือไม่','ไฟล์ยังอยู่ที่เดิม Git จดเนื้อหาตอนสั่ง add ไว้สำหรับ commit ถัดไป'),
 ('Commit','บันทึกรุ่นแรกในเครื่องโดยไม่ต้องต่ออินเทอร์เน็ต','git-local',
  ['$ git commit -m "Log training epochs"',' 2 files changed, 7 insertions(+)','$ git status','On branch main','nothing to commit, working tree clean'],
  'git commit บันทึกสิ่งที่เลือกไว้เป็นหนึ่งรุ่น ส่วน -m ระบุข้อความอธิบาย',
  'รุ่นแรกมี test.py และ .gitignore ส่วน train.log ยังอยู่ในเครื่องเท่านั้น ขณะนี้ยังไม่มีการส่งงานขึ้น GitHub',
  'ผลลัพธ์ย่อ • ตรวจชื่อและอีเมลจากหน้า 15 ก่อนสร้าง commit แรก',
  'working tree clean แปลว่าส่งงานขึ้น GitHub แล้วไหม','ยังบอกไม่ได้ว่าส่งงานแล้วหรือยัง ตัวอย่างนี้ยังไม่มี remote'),
 ('Branch','หลัง commit แรก ลองดูรายชื่อสาขาอีกครั้ง','git-local',
  ['$ git branch','* main','$ git branch --show-current','main','$ git status','On branch main','nothing to commit, working tree clean'],
  'git branch แสดงสาขาในเครื่อง ดาวหน้าชื่อ main บอกว่าเรากำลังใช้สาขานี้',
  'ตอนเริ่มต้น main ยังไม่มี commit ให้ชี้ไป ตอนนี้ main ชี้ไปยัง commit แรกแล้ว จึงเห็นชื่อในรายการ git branch',
  'จบตัวอย่างแล้วพิมพ์ cd /workspace ก่อนเริ่ม LAB 1 • ตอนนี้ประวัติทั้งหมดยังอยู่ในเครื่อง',
  'ทำไมตอนนี้ git branch จึงแสดงชื่อ','หลังสร้าง commit แรกแล้ว สาขามี commit ให้อ้างถึง ลองทบทวนว่า git status ยังบอกชื่อสาขาได้ทั้งก่อนและหลัง commit')
]

def stage(index,folder,lines):
    editor=folder in ('test.py','.gitignore')
    if editor:
        create='Python File' if folder=='test.py' else 'New File'
        text='\n'.join(lines)
        return (f'<div class="local-console"><header>JupyterLab · {folder}<button class="copy-btn" data-copy="{escape(text)}" type="button">คัดลอกเนื้อหา</button></header><pre>{escape(text)}</pre></div>'
                f'<div class="local-tree"><h3>workspace / git-local</h3><div class="local-entry">1　{create}</div><div class="local-entry">2　Rename → {folder}</div><div class="local-entry">3　เปิดไฟล์แล้ววางข้อความ</div><div class="local-entry">4　Ctrl + S</div></div>')
    commands=' && '.join(row[2:] for row in lines if row.startswith('$ '))
    code='\n'.join('<span class="prompt">$ </span>'+escape(row[2:]) if row.startswith('$ ') else
                   '<span class="output">'+escape(row)+'</span>' for row in lines)
    files=[('.git/','ข้อมูลของ Git','')]
    state='บันทึกแล้ว' if index>=8 else 'พร้อมบันทึก' if index==7 else 'ยังไม่ติดตาม'
    if index>=5:
        files.append(('.gitignore',state,''))
    if index>=3:
        files.append(('test.py',state,''))
    if index>=4:
        files.append(('train.log','ข้ามตามกฎ' if index>=5 else state,'skip' if index>=5 else 'new'))
    if index>=3:
        files.append(('.ipynb_checkpoints/','ข้ามตามกฎ' if index>=5 else 'สำเนา','skip' if index>=5 else 'new'))
    tree=''.join(f'<div class="local-entry {css}">{name}<span>{status}</span></div>' for name,status,css in files)
    return (f'<div class="local-console"><header>Terminal　·　{folder}'
            f'<button class="copy-btn" data-copy="{escape(commands)}" type="button">คัดลอกคำสั่ง</button></header>'
            f'<pre>{code}</pre></div><div class="local-tree"><h3>git-local/</h3>{tree}</div>')

def comparison():
    body='<image data-asset="firstBranch" x="136" y="54" width="1184" height="362" preserveAspectRatio="xMidYMid meet"/>'
    for x,color,name,desc in [(436,'#ad490f','master','ยังไม่ได้ตั้ง init.defaultBranch'),(1020,TEAL,'main','ตั้ง init.defaultBranch เป็น main แล้ว')]:
        body+=label(x,52,desc,29,NAVY)+rect(x-214,417,428,67,color)+label(x,463,'On branch '+name,31,'white')
    body+=label(728,548,'git init สร้างที่เก็บประวัติใหม่ ส่วน git status บอกว่าอยู่สาขาไหน',30,NAVY)
    body+=label(728,603,'git config --global init.defaultBranch main มีผลกับงานที่สร้างใหม่ สาขาเดิมยังใช้ชื่อเดิม',27,TEAL)
    return '<div class="scene-stage">'+svg(body)+'</div>'

def branch_setup(out,content,group,reg):
    reg.register('firstBranch','git-first-branch.png',max_width=1800,is_ai=True)
    reg.mark_used('firstBranch')
    out.append(content('LocalCompare',group,'Week 02',group,'ตั้ง init.defaultBranch แล้วสาขาแรกเปลี่ยนอย่างไร',comparison(),
        'ผลทดสอบ Git 2.56.1 ใน devtools • ค่าเริ่มต้นอาจต่างกันตามรุ่นและการตั้งค่า • กด → เพื่อฝึกตั้งค่าทั้งสามรายการ',
        no_zoom=True,images=['git-first-branch.png'],l_ref='Week02 setup'))

def add_pages(out,content,group,reg):
    for i,(key,title,folder,lines,lesson,explain,cap,*_) in enumerate(CASES):
        if key=='Editor':
            start=lab_setup.jupyter(0).replace('เปิดเว็บในเครื่องเรา','เปิด Google Chrome').replace('เปิด Terminal ผ่านเว็บ','เปิด JupyterLab')
            folder_frame=lab_setup.jupyter(1).replace('เปิด Terminal ผ่านเว็บ','ดูแถบไฟล์ด้านซ้าย').replace('เลื่อนลงจนเห็น workspace','ถ้าอยู่ใน /workspace แล้ว ข้ามได้')
            frames=[start,folder_frame]
            for last in (False,True):
                body=rect(24,16,1408,84,NAVY)+label(728,72,'JupyterLab     /     workspace     /     git-local',36,'white')
                body+=rect(25,120,430,425,'#eff6f7')+label(240,184,'File Browser',32,NAVY)
                body+=label(240,260,'/ workspace /',30,TEAL)+rect(52,302,376,70,TEAL)+label(240,349,'git-local',32,'white')
                if not last:
                    body+=label(935,245,'ดับเบิลคลิก git-local',45,NAVY)+label(935,335,'เปิดโฟลเดอร์ที่สร้างด้วย git init',32,TEAL)+label(935,413,'กด + เพื่อเปิด Launcher',32,NAVY)
                else:
                    body+=label(240,440,'untitled.py',29,NAVY)+label(930,186,'Launcher    /    Other',32,NAVY)
                    body+=rect(716,225,428,86,'#fff0db')+label(930,281,'Python File',36,'#90420e')
                    body+=label(930,395,'คลิกขวาที่ untitled.py เลือก Rename',32,NAVY)+label(930,472,'ตั้งชื่อ test.py แล้วกด Enter',34,TEAL)
                frames.append(svg(body))
            out.append(content('LocalLaunch',group,'Week 02',group,'เปิด Chrome แล้วสร้างไฟล์ในคอนเทนเนอร์ผ่าน JupyterLab',lab_setup.player(frames,delay=4200),
                'เดโมจำลอง • http://localhost:8885/lab • Space หยุดหรือเล่นต่อ • ↑ ↓ ทีละขั้น • เปิด test.py แล้วไปหน้าถัดไป',
                no_zoom=True,images=['setup-address.png'],l_ref='Week02 offline'))
        if key=='Add':
            reg.register('gitFlow','git-local-flow.png',max_width=1540,is_ai=True)
            reg.mark_used('gitFlow')
            art='<image data-asset="gitFlow" x="65" y="65" width="1326" height="442"/>'
            for x,title,caption in [(265,'Working Directory','แก้ test.py ในโฟลเดอร์งาน'),(728,'Staging Area','git add เลือกเนื้อหาที่จะเก็บ'),(1191,'Local Repository','git commit บันทึกเป็นรุ่น')]:
                art+=label(x,57,title,34,NAVY)+label(x,557,caption,28,TEAL)
            out.append(content('LocalFlow',group,'Week 02',group,'จากไฟล์ที่แก้ไปสู่ประวัติในเครื่อง','<div class="scene-stage">'+svg(art)+'</div>',
                'ไฟล์ยังอยู่ในโฟลเดอร์เดิม • git status ใช้ตรวจได้ทุกขั้นว่ามีอะไรเปลี่ยนและเลือกอะไรไว้แล้ว',
                no_zoom=True,images=['git-local-flow.png'],l_ref='Week02 offline'))
        body=('<div class="scene-stage local-demo">'+stage(i,folder,lines)
              +f'<div class="local-take"><strong>{lesson}</strong>{explain}</div></div>')
        out.append(content('Local'+key,group,'Week 02',group,title,body,cap,no_zoom=True,
            lab_link=('00_LAB1/README.md#offline','ฝึกในเครื่อง'),l_ref='Week02 offline'))

