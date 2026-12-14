"""Offline exercise preceding the first GitHub repository."""
from html import escape
import lab_setup
import iris_demo
from git_intro import label,rect,svg,TEAL,NAVY

CSS = iris_demo.CSS + """
.local-demo{background:white;padding:28px 36px;display:grid;grid-template-columns:870px 1fr;grid-template-rows:120px 435px;gap:25px 32px}
.local-console{background:#10233e;border-radius:16px;overflow:hidden;color:white;padding:22px 27px}
.local-console header{display:flex;justify-content:space-between;align-items:center;color:#95f1de;font:600 24px var(--mono);padding-bottom:16px;border-bottom:1px solid #506780}
.local-console pre{margin:20px 0 0;font:26px/1.46 var(--mono);white-space:pre-wrap}
[data-id="LocalEditor"] .local-console pre{font-size:21px;line-height:1.56}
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

CSS += """
.pair-demo .local-take{position:absolute;inset:16px 24px auto;font-size:25px;line-height:1.38}
.pair-demo .local-take strong{font-size:29px}
.pair-demo .local-console,.pair-demo .shell-window{position:absolute;top:130px;width:698px;height:426px;margin:0}
.pair-demo .local-console{left:20px;padding:16px 22px}
.pair-demo .local-list{font:24px/32px var(--mono)}
.pair-demo .local-list strong{display:block;color:#ffd294;font:600 23px/34px var(--font);margin-top:10px}
.pair-demo .local-console header{font-size:22px;padding-bottom:12px}
.pair-demo .shell-window{right:20px;border:2px solid #00786e}
.pair-demo .shell-title{height:65px;background:#006c63;color:#fff;font-size:22px;padding:0 18px}
.pair-demo .shell-title span{font-size:21px;color:#fff}
.pair-demo .shell-title .retry{color:#fff3a8}
.pair-demo .shell-screen{font:22px/34px var(--mono);padding:16px 20px}
.pair-demo .shell-screen .reply{color:#ffda91}
.pair-demo .shell-screen input{width:29ch;font:inherit;color:white;border:none;border-bottom:2px solid #ffda91;background:transparent}
.editing .pair-demo .net-controls button:not([data-net=practice],[data-net=reset]),
.editing .pair-demo .shell-screen :is(.typing,.key-caret){display:none}
.editing .pair-demo .shell-screen .result{animation:none;visibility:hidden}
.editing .pair-demo .answered .result{visibility:visible}
.editing .pair-demo .answered .typing{display:inline;animation:none}
"""
# Lines beginning with "$ " are shell input. Outputs are abbreviated for projection.
INCLUDE_IRIS = False
CASES=[
 ('Init','สร้าง repo ในเครื่อง แล้วตรวจไฟล์และสาขาแรก','devtools',
  ['$ cd /workspace','$ mkdir git-local','$ cd git-local','$ git init',
   'Initialized empty Git repository in','/workspace/git-local/.git/',
   '$ ls -la','drwxr-xr-x 6 root root 4096 Dec 14 13:52 .git','$ git status','On branch main','No commits yet','$ git branch','$ git branch --show-current','main'],
  'git init สร้างที่เก็บประวัติในโฟลเดอร์งาน  •  git status ตรวจสถานะและสาขา',
  'ใช้ cd เข้าโฟลเดอร์และ mkdir สร้างโฟลเดอร์ใหม่ จากนั้นใช้ ls -la ดูรายละเอียด (-l) รวมชื่อที่ซ่อนอยู่ (-a) เช่น .git',
  'ผลย่อ • ถ้ามี git-local อยู่แล้วให้ใช้ชื่อใหม่ • No commits yet คือยังไม่มีรุ่นที่บันทึก • ↑ ↓ เลื่อนทีละคำสั่ง',
  'เริ่มงานแบบออฟไลน์ได้ไหม','ได้ ใช้ git init สร้าง repo ในเครื่อง แล้วตรวจ .git ด้วย ls -la และอ่านสาขาจาก git status'),
]

# Keep the optional Iris exercise available for the next lesson revision.
IRIS_CASES=[
 ('Editor','วางโค้ดใน test.py แล้วบันทึกก่อนรัน','test.py',
  iris_demo.CODE.splitlines(),
  'เปิด workspace → git-local ในแถบไฟล์ด้านซ้ายของ JupyterLab',
  'ใช้ Decision Tree เรียนรู้ชนิดดอกไม้จากข้อมูล Iris แล้วบันทึกความแม่นยำบนชุดฝึกลงใน train.log',
  'คัดลอกโค้ดไปวางใน test.py แล้วกด Ctrl+S • ตอนนี้ให้บันทึกไฟล์ก่อน ยังไม่ต้องรัน',
  'กดบันทึกแล้วได้ไฟล์อะไร','เมื่อบันทึกจะได้ test.py ส่วน train.log เกิดเมื่อรันสคริปต์ฝึกโมเดล'),
 ('Files','หลังบันทึก test.py มีอะไรเพิ่มใน git status','git-local',
  ['$ pwd','/workspace/git-local','$ git status','On branch main','Untracked files:','    .ipynb_checkpoints/','    test.py'],
  'กลับไปที่ Terminal เดิม ใช้ pwd ตรวจว่าอยู่ในโฟลเดอร์ไหน',
  'อ่าน git status เทียบกับตอนเริ่มต้น สาขายังเป็น main และยังไม่มี commit แต่ตอนนี้ Git พบไฟล์ใหม่ชื่อ test.py',
  'Untracked files คือรายการที่ Git ยังไม่ติดตาม • JupyterLab อาจสร้าง .ipynb_checkpoints/ เพื่อเก็บสำเนาไฟล์',
  'บันทึกไฟล์เท่ากับ commit แล้วหรือยัง','Ctrl+S เขียนไฟล์ลงเครื่องเท่านั้น ให้หา test.py ใต้ Untracked files'),
 ('Untracked','เมื่อรัน test.py ทำไม Git เห็นไฟล์ใหม่อีกไฟล์','git-local',
  ['$ python test.py','train_accuracy=96.00%','$ git status','Untracked files:','    .ipynb_checkpoints/','    test.py','    train.log'],
  'python test.py รันสคริปต์และเขียนความแม่นยำบนชุดฝึกลงใน train.log',
  'ลองดู git status อีกครั้ง ตอนนี้มีทั้งโค้ดและผลการรัน ถ้าอยากเก็บเฉพาะโค้ดในประวัติทีม เราจะข้ามไฟล์ผลลัพธ์ได้อย่างไร',
  'ผลลัพธ์ย่อ • เปิด train.log ใน JupyterLab จะเห็นข้อความ train_accuracy=96.00% • ค่านี้วัดจากชุดฝึก ยังไม่ได้วัดกับข้อมูลใหม่',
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
  ['$ git commit -m "Log Iris training accuracy"',' 2 files changed, 11 insertions(+)','$ git status','On branch main','nothing to commit, working tree clean'],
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

if INCLUDE_IRIS:
    CASES.extend(IRIS_CASES)

def stage(index,folder,lines):
    editor=folder in ('test.py','.gitignore')
    if editor:
        create='New Python File' if folder=='test.py' else 'New File'
        text='\n'.join(lines)
        return (f'<div class="local-console"><header>JupyterLab · {folder}<button class="copy-btn" data-copy="{escape(text)}" type="button">คัดลอกเนื้อหา</button></header><pre>{escape(text)}</pre></div>'
                f'<div class="local-tree"><h3>workspace / git-local</h3><div class="local-entry">1　{create}</div><div class="local-entry">2　ตั้งชื่อ {folder}</div><div class="local-entry">3　เปิดไฟล์แล้ววางข้อความ</div><div class="local-entry">4　Ctrl + S</div></div>')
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

def paired_terminal(lines,lesson,explain):
    # The two panels derive their commands and sample output from the same list.
    chunks=[]
    for row in lines:
        if row.startswith('$ '):
            chunks.append((row[2:],[]))
        else:
            chunks[-1][1].append(row)
    frames=[]
    history=''
    path='~'
    hints=['เข้าโฟลเดอร์รวมงาน','สร้างโฟลเดอร์ใหม่','เข้าโฟลเดอร์งาน','สร้างที่เก็บประวัติ','ดูรายการที่ซ่อนอยู่','อ่านสถานะของงาน','ยังไม่มี commit รายการจึงว่าง','ดูชื่อสาขาปัจจุบัน']
    for step,((cmd,output),hint) in enumerate(zip(chunks,hints,strict=True)):
        if step==4:
            history=''  # Start the status section at the current prompt.
        prompt=f'<i>{path}</i> $ '
        if cmd.startswith('cd '):
            path=cmd[3:]
        reply=''.join(f'<span class="reply">{escape(line)}</span>\n' for line in output)
        frames.append('<div class="shell-window"><div class="shell-title">devtools<span>'+hint+'</span></div>'
                      f'<div class="shell-screen" style="--chars:{len(cmd)};--time:{len(cmd)*88}ms">{history}{prompt}'
                      f'<span class="net-command typing">{escape(cmd)}</span><span class="caret key-caret"></span>'
                      f'<span class="result">\n{reply}<i>{path}</i> $ <span class="caret"></span></span></div></div>')
        history+=prompt+escape(cmd)+'\n'+reply
    commands=' && '.join(cmd for cmd,_ in chunks)
    rows=''.join(('<strong>1　สร้าง repo</strong>' if j==0 else '<strong>2　ตรวจไฟล์และสาขา</strong>' if j==4 else '')+
                 f'<div><span class="prompt">$ </span>{escape(cmd)}</div>' for j,(cmd,_) in enumerate(chunks))
    reference=('<div class="local-console"><header>Terminal · devtools'
               f'<button class="copy-btn" data-copy="{escape(commands)}" type="button">คัดลอกทั้ง 8 คำสั่ง</button></header>'
               f'<div class="local-list">{rows}</div></div>')
    header=f'<div class="local-take"><strong>{lesson}</strong>{explain}</div>'
    demo=lab_setup.player(frames,practice=True,delay=3950)
    return demo.replace('network-demo setup">','network-demo setup pair-demo">'+header+reference)


def comparison():
    body='<image data-asset="firstBranch" x="136" y="54" width="1184" height="362" preserveAspectRatio="xMidYMid meet"/>'
    for x,color,name,desc in [(436,'#ad490f','master','ยังไม่ได้ตั้ง init.defaultBranch'),(1020,TEAL,'main','ตั้ง init.defaultBranch เป็น main แล้ว')]:
        body+=label(x,52,desc,29,NAVY)+rect(x-214,417,428,67,color)+label(x,463,'On branch '+name,31,'white')
    body+=label(728,543,'ตรวจชื่อที่จะใช้เมื่อสร้าง repo ใหม่ได้ก่อนสั่ง git init  •  สาขาที่มีอยู่แล้วจะยังใช้ชื่อเดิม',28,NAVY)
    return ('<div class="scene-stage">'+svg(body)+'<div class="branch-probe"><code>git var GIT_DEFAULT_BRANCH</code>'
            '<button class="copy-btn" type="button" data-copy="git var GIT_DEFAULT_BRANCH">คัดลอกคำสั่ง</button></div></div>')

def branch_setup(out,content,group,reg):
    reg.register('firstBranch','git-first-branch.png',max_width=1800,is_ai=True)
    reg.mark_used('firstBranch')
    out.append(content('LocalCompare',group,'Week 02',group,'ตั้ง init.defaultBranch แล้วสาขาแรกเปลี่ยนอย่างไร',comparison(),
        'ผลทดสอบ Git 2.56.1 ใน devtools • ค่าเริ่มต้นอาจต่างกันตามรุ่นและการตั้งค่า • กด → เพื่อฝึกตั้งค่าทั้งสามรายการ',
        no_zoom=True,images=['git-first-branch.png'],l_ref='Week02 setup'))

def add_pages(out,content,group,reg):
    for i,(key,title,folder,lines,lesson,explain,cap,*_) in enumerate(CASES):
        if key=='Editor':
            out.append(content('LocalLaunch',group,'Week 02',group,'สร้าง test.py ใน JupyterLab แล้วฝึกโมเดลด้วย scikit-learn',iris_demo.player(lab_setup,reg),
                'ภาพหน้าจอจริง • Space หยุดหรือเล่นต่อ • ↑ ↓ ทีละขั้น • คัดลอกโค้ดได้ที่ปุ่มด้านล่าง • หน้าถัดไปลองทำเองทีละขั้น',
                no_zoom=True,images=['setup-address.png',*iris_demo.FILES],l_ref='Week02 offline'))
        if key=='Add':
            reg.register('gitFlow','git-local-flow.png',max_width=1540,is_ai=True)
            reg.mark_used('gitFlow')
            art='<image data-asset="gitFlow" x="65" y="65" width="1326" height="442"/>'
            for x,title,caption in [(265,'Working Directory','แก้ test.py ในโฟลเดอร์งาน'),(728,'Staging Area','git add เลือกเนื้อหาที่จะเก็บ'),(1191,'Local Repository','git commit บันทึกเป็นรุ่น')]:
                art+=label(x,57,title,34,NAVY)+label(x,557,caption,28,TEAL)
            out.append(content('LocalFlow',group,'Week 02',group,'จากไฟล์ที่แก้ไปสู่ประวัติในเครื่อง','<div class="scene-stage">'+svg(art)+'</div>',
                'ไฟล์ยังอยู่ในโฟลเดอร์เดิม • git status ใช้ตรวจได้ทุกขั้นว่ามีอะไรเปลี่ยนและเลือกอะไรไว้แล้ว',
                no_zoom=True,images=['git-local-flow.png'],l_ref='Week02 offline'))
        body=('<div class="scene-stage local-demo">'+stage(i+1,folder,lines)
              +f'<div class="local-take"><strong>{lesson}</strong>{explain}</div></div>')
        if key=='Init':
            body=paired_terminal(lines,lesson,explain)
        out.append(content('Local'+key,group,'Week 02',group,title,body,cap,no_zoom=True,
            lab_link=('00_LAB1/README.md#offline','ฝึกในเครื่อง'),l_ref='Week02 offline'))

