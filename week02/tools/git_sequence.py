"""Local Git sequence. One operation per slide, using the same three files."""
from html import escape

FILES = ('train.py','config.py','README.md')
# Abbreviated IDs from the devtools example. Learners' identities and times differ.
H1,H2='282e99b','278ecc0'
M1,M2='Add Iris script','Add config and README'
STEPS=[
 ('Start','หลัง git init งานในเครื่องแบ่งออกเป็น 3 ส่วน',[],
  'เริ่มจาก git-local ที่สร้างไว้หน้า 21 • git status บอกสาขาและสถานะของงาน โดยไม่เปลี่ยนไฟล์',
  'ทั้งสามส่วนอยู่ที่ไหน','ทั้งหมดอยู่ในเครื่องเดียวกัน ฝั่งซ้ายคือโฟลเดอร์ที่เราแก้ไฟล์ ตรงกลางคือเนื้อหาที่จะใช้สร้างรุ่นถัดไป ด้านขวาคือประวัติที่บันทึกแล้วใน .git ตัวอย่างนี้เริ่มจาก repo ว่างบน main'),
 ('One','สร้าง train.py แล้ว Git เก็บประวัติให้เลยหรือยัง',["echo 'print(\"Iris\")' > train.py"],
  'echo แสดงข้อความ ส่วน > เขียนข้อความลงไฟล์ • ใช้ในโฟลเดอร์ฝึกที่ยังไม่มี train.py เพราะ > เขียนทับไฟล์เดิม',
  'ทำไมจึงเห็น Untracked files','ไฟล์มีอยู่ใน Working Directory แล้ว แต่ Git ยังไม่ติดตามไฟล์นี้ เนื้อหาคือ print("Iris") และยังไม่มี commit'),
 ('Three','เพิ่มอีกสองไฟล์ แล้วตรวจรายชื่อก่อนเลือก',["echo 'SEED = 42' > config.py","echo '# Iris' > README.md"],
  'ตอนนี้มีสคริปต์ ไฟล์ตั้งค่า และเอกสาร • ทั้งสามไฟล์ยังอยู่ในกลุ่ม Untracked files',
  'ถ้าจะบันทึกเฉพาะสคริปต์ควรเลือกอะไร','ชี้รายชื่อทั้งสามก่อน ให้ผู้เรียนทายว่า git add train.py จะเปลี่ยนสถานะไฟล์อื่นหรือไม่ ตัวอย่างใช้ไฟล์ใหม่ในโฟลเดอร์ฝึกเท่านั้น'),
 ('Select','git add train.py เลือกไฟล์เดียวเพื่อเตรียมบันทึก',['git add train.py'],
  'git add เก็บเนื้อหา ณ เวลาที่เลือกไว้ใน Staging Area • ถ้าแก้อีกครั้ง ให้ add ใหม่เพื่อรวมส่วนที่เพิ่งแก้',
  'ไฟล์ถูกย้ายออกจากโฟลเดอร์หรือไม่','ไฟล์ต้นฉบับยังอยู่ที่เดิม Git จดเนื้อหาตอนที่สั่ง add ตอนนี้ train.py พร้อมบันทึก ส่วน README.md และ config.py ยังไม่ถูกติดตาม'),
 ('First','commit แรกบันทึกเฉพาะ train.py',[f'git commit -m "{M1}"'],
  'หลัง -m คือข้อความอธิบายการเปลี่ยนแปลง • git commit บันทึกเนื้อหาที่เลือกไว้ จึงไม่ต้องระบุชื่อไฟล์ซ้ำ',
  'ทำไมยังไม่เห็น working tree clean','ยังมีไฟล์ใหม่อีกสองไฟล์นอก commit แรก รหัส 282e99b เป็นส่วนต้นของ hash ที่ Git สร้างให้ commit ตัวอย่างนี้ ค่าที่แต่ละคนได้อาจต่างกัน'),
 ('All','git add . เลือกการเปลี่ยนแปลงที่เหลือพร้อมกัน',['git add .'],
  'จุดหมายถึงโฟลเดอร์ปัจจุบันและโฟลเดอร์ย่อย • ตรวจ git status ก่อนเสมอ เพื่อไม่ให้เลือกไฟล์ส่วนตัวหรือข้อมูลลับ',
  'ทำไมเห็นเพียงสองไฟล์ในรายการที่จะบันทึก','เราอยู่ที่ราก git-local คำสั่งนี้เลือกทั้งไฟล์ใหม่ที่ไม่ถูกข้ามและการแก้ไขหรือลบไฟล์ที่ติดตามอยู่ในขอบเขตนี้ train.py ตรงกับ commit แรก จึงไม่มีการเปลี่ยนแปลงเพิ่ม'),
 ('Second','commit ที่สองบันทึกสองไฟล์พร้อมกัน',[f'git commit -m "{M2}"'],
  'รุ่นที่สองมีครบสามไฟล์ เพราะยังมี train.py จากรุ่นแรก • working tree clean หมายถึงไม่มีงานค้างที่ Git รายงาน',
  'commit ที่สองเก็บสองหรือสามไฟล์','มีไฟล์เพิ่มสองไฟล์ แต่ภาพรวมของโปรเจกต์ในรุ่นนี้มีสามไฟล์ Git สร้างรหัสใหม่ให้ commit และ main ชี้มาที่รุ่นนี้ ทั้งหมดยังอยู่ในเครื่อง'),
 ('Nodes','หนึ่ง commit คือหนึ่งจุดในประวัติของโปรเจกต์',[],
  'แต่ละจุดมีรหัสย่อและข้อความกำกับ • commit ที่สองอ้างถึง commit แรก ส่วน main ชี้ไปยัง commit ล่าสุดในตัวอย่างนี้',
  'รหัสของทุกคนต้องเหมือนกันไหม','ไม่ต้องเหมือนกัน รหัสคำนวณจากข้อมูลของ commit รวมทั้งเนื้อหา รุ่นก่อนหน้า ผู้เขียน เวลา และข้อความ ตัวอย่างแสดงรหัสย่อ 7 ตัวอักษร ใช้ระบุ commit ไม่ใช่ชื่อสาขาหรือรหัสของไฟล์'),
 ('Log','git log --oneline อ่านประวัติจากใหม่ไปเก่า',['git log --oneline'],
  'git status ดูงานปัจจุบัน • git log ดูรุ่นที่บันทึกแล้ว • เมื่อต้องการแบ่งปันบน GitHub จึงเชื่อมต่อ remote แล้วใช้ git push',
  'บรรทัดไหนคือรุ่นล่าสุด','บรรทัดบนสุดตรงกับจุดที่ main ชี้อยู่ ใน Terminal อาจเห็น (HEAD -> main) ด้วย ถ้าเปิดตัวอ่านประวัติให้กด q เพื่อออก ทั้งสอง commit ยังอยู่ในเครื่อง กลับไป /workspace ก่อนเริ่ม LAB 1')
]
NOTES=[('Track'+k,q,a) for k,_,_,_,q,a in STEPS]

CSS="""
.trackgit{background:#fff;color:#112948;padding:16px 26px;font:25px/1.38 var(--font)}
.trackgit .tg-top{display:flex;align-items:center;justify-content:space-between;height:43px;font-weight:700;color:#006b61}
.trackgit .tg-top b{color:#112948;font:600 24px var(--mono)}
.trackgit .tg-board{display:grid;grid-template-columns:repeat(3,1fr);gap:68px;height:334px;margin:9px 0 14px}
.trackgit .tg-part{position:relative;border:2px solid #dbe8ec;border-radius:14px;padding:8px 14px}
.trackgit .tg-head{display:flex;align-items:center;gap:12px;height:97px;margin-bottom:8px}
.trackgit .tg-head img{width:96px;height:96px;object-fit:cover}
.trackgit .tg-head b{display:block;font:700 26px var(--font)}
.trackgit .tg-head span{font-size:21px;color:#456078}
.trackgit .tg-row{position:relative;height:50px;margin:7px 0;padding:8px 14px;background:#ecf3fa;border-radius:9px;font:600 24px/34px var(--mono)}
.trackgit .tg-row.staged{background:#ffedcc;color:#86400a}
.trackgit .tg-row.saved{background:#ddf6f1;color:#045e55}
.trackgit .tg-row small{float:right;font:600 20px/34px var(--font)}
.trackgit .tg-row.blank{background:transparent}
.trackgit .tg-arrow{position:absolute;right:-80px;top:4px;width:64px;font:700 44px/42px Arial;text-align:center;color:#ae510f}
.trackgit .tg-arrow.commit{color:#00776c}
.trackgit .tg-empty{text-align:center;padding:43px 0 0;color:#536b80;font-size:24px}
.trackgit .tg-id{margin-top:8px;text-align:center;font:600 20px var(--mono);color:#006c63}
.trackgit .tg-bottom{height:210px;display:grid;grid-template-columns:1fr 1fr;gap:2px;background:#405671;border-radius:14px;overflow:hidden}
.trackgit .tg-console{background:#102642;color:#fff;padding:15px 21px;font:23px/1.4 var(--mono);min-width:0}
.trackgit .tg-line{display:flex;align-items:center;justify-content:space-between;margin-bottom:7px}
.trackgit .tg-line code{color:#94f5df;font:600 22px var(--mono);white-space:pre}
.trackgit .tg-console .copy-btn{font-size:18px;padding:1px 10px}
.trackgit .tg-console strong{color:#ffdb8b;font-weight:500}
.trackgit .tg-console p{margin:6px 0;font:24px/1.4 var(--font)}
.trackgit .tg-history{height:334px;margin:9px 0 14px;display:grid;grid-template-columns:1fr 175px 1fr;align-items:center}
.trackgit .tg-node{padding:20px 26px;background:#f1f6fb;border-left:8px solid #547397;border-radius:13px}
.trackgit .tg-node.latest{border-color:#007467;background:#e4f7f2}
.trackgit .tg-node b{display:block;font-size:26px}
.trackgit .tg-node code{display:block;font:600 25px/1.8 var(--mono)}
.trackgit .tg-node em{font:700 30px var(--mono);color:#a94f11}
.trackgit .tg-link{text-align:center;color:#006b61;font-size:21px}
.trackgit .tg-link b{display:block;font:52px/1 Arial}
@media(prefers-reduced-motion:no-preference){
.active .tg-arrow{animation:tgReveal .65s ease-out both}
.active .tg-new{animation:tgReveal .5s .48s ease-out both}
@keyframes tgReveal{from{opacity:0;transform:translateX(-14px)}to{opacity:1;transform:none}}
}
"""

def command(s):
    s=escape(s)
    return f'<div class="tg-line"><code>$ {s}</code><button class="copy-btn" type="button" data-copy="{s}">คัดลอก</button></div>'

def board(n):
    if n>=7:
        return f"""<div class="tg-history">
        <div class="tg-node"><b>รุ่นแรก · 1 ไฟล์</b><em>{H1}</em><code>{M1}</code><code>train.py</code></div>
        <div class="tg-link"><b>⟵</b>อ้างถึงรุ่นก่อน</div>
        <div class="tg-node latest"><b>รุ่นที่สอง · 3 ไฟล์　← main</b><em>{H2}</em><code>{M2}</code><code>train.py · config.py · README.md</code></div></div>"""
    parts=[]
    present=set(range(min(3,0 if n==0 else 1 if n==1 else 3)))
    staged={3:{0},5:{1,2}}.get(n,set())
    saved={0,1,2} if n>=6 else {0} if n>=4 else set()
    for j,(name,desc,position,ids,css) in enumerate([
        ('Working Directory','ไฟล์ในโฟลเดอร์งาน','left',present,''),
        ('Staging Area','การเปลี่ยนแปลงที่เลือกไว้','center',staged,'staged'),
        ('Local Repository','ไฟล์ในรุ่นล่าสุด','right',saved,'saved')]):
        head=f'<div class="tg-head"><img data-asset="gitStations" style="object-position:{position}" alt=""><div><b>{name}</b><span>{desc}</span></div></div>'
        rows=''
        if not ids:
            text=['ยังไม่มีไฟล์งาน','ยังไม่มีรายการที่เลือกไว้','ยังไม่มี commit'][j]
            rows=f'<div class="tg-empty">{text}</div>'
        else:
            for i,file in enumerate(FILES):
                if i not in ids:
                    rows+='<div class="tg-row blank"></div>'
                    continue
                tag=''
                if j==0:
                    tag='<small>'+('เลือกแล้ว' if i in staged else 'บันทึกแล้ว' if i in saved else 'ไฟล์ใหม่')+'</small>'
                move=j==0 and i in staged
                arrow='<span class="tg-arrow">→</span>' if move else ''
                fresh=(j==1 or (j==0 and ((n==1 and i==0) or (n==2 and i>0))))
                if j==2 and ((n==4 and i==0) or (n==6 and i>0)):
                    arrow='<span class="tg-arrow commit" style="right:auto;left:-80px">→</span>'
                    fresh=True
                rows+=f'<div class="tg-row {css}{" tg-new" if fresh else ""}">{tag}{file}{arrow}</div>'
        if j==2 and saved:
            rows+=f'<div class="tg-id">{H1+" · "+M1 if n==4 or n==5 else H2+" · "+M2}</div>'
        parts.append(f'<div class="tg-part">{head}{rows}</div>')
    return '<div class="tg-board">'+''.join(parts)+'</div>'

def console(n,commands):
    left=''.join(command(c) for c in commands)
    left+=[
        '<p>ทำต่อใน /workspace/git-local หลัง git init</p><p>แก้ไฟล์ → เลือกเนื้อหา → บันทึกเป็นรุ่น</p>',
        '<p>สร้างไฟล์ Python หนึ่งไฟล์ในโฟลเดอร์งาน</p>',
        '<p>พิมพ์ทีละบรรทัด แล้วตรวจครบทั้ง 3 ไฟล์</p>',
        '<p>เลือกเฉพาะ train.py ไว้สำหรับ commit แรก</p>',
        f'<strong>[main (root-commit) {H1}] {M1}</strong>',
        '<p>ตรวจแล้วว่าเหลือเพียง README.md และ config.py</p>',
        f'<strong>[main {H2}] {M2}</strong>',
        '<p>รหัสย่อ (Hash ID) ใช้อ้างถึง commit</p><p>ข้อความ (Message) อธิบายสิ่งที่เปลี่ยนไป</p><p>รหัสบนเครื่องของแต่ละคนอาจต่างกัน</p>',
        f'<strong>{H2}</strong> {M2}<br><strong>{H1}</strong> {M1}'
    ][n]
    status=['On branch main','No commits yet'] if n<4 else ['On branch main']
    if n==3:status=['Changes to be committed: train.py','Untracked files: README.md, config.py']
    elif n in (1,2,4):status+=['Untracked files:',('train.py' if n==1 else 'README.md, config.py'+(', train.py' if n==2 else ''))]
    elif n==5:status+=['Changes to be committed:','README.md, config.py']
    elif n>=6:status+=['nothing to commit, working tree clean']
    right=command('git status')+'<br>'.join(escape(s) for s in status)
    return f'<div class="tg-bottom"><div class="tg-console">{left}</div><div class="tg-console">{right}</div></div>'

def add_pages(out,content,group,reg):
    file='git-local-stations.png'
    reg.register('gitStations',file,max_width=1800,is_ai=True)
    reg.mark_used('gitStations')
    for n,(key,title,commands,caption,*_) in enumerate(STEPS):
        lead=f'<div class="tg-top"><b>git-local/　·　main</b><span>ขั้นที่ {n+1} / {len(STEPS)}　·　แสดงผล Git แบบย่อ</span></div>'
        body='<div class="scene-stage trackgit">'+lead+board(n)+console(n,commands)+'</div>'
        out.append(content('Track'+key,group,'Week 02',group,title,body,caption,no_zoom=True,
            images=[file] if n<7 else [],l_ref='Week02 local workflow'))
