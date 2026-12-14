from git_motion import stage
"""A separate, reproducible Git demonstration. No student submission changes."""
CSS="""
.slide [data-asset="classic-03"]{transform:scale(2.45);transform-origin:50% 5%}
.slide [data-asset="classic-04"]{transform:scale(2.45);transform-origin:42% 9%}
.slide [data-asset="classic-05"],.slide [data-asset="classic-06"]{transform:scale(2.7);transform-origin:32% 17%}
.slide [data-asset="classic-07"]{transform:scale(2.5);transform-origin:32% 99%}
.slide [data-asset="10-developer"]{transform:scale(2.1);transform-origin:30% 53%}
.lesson{color:#11294a;padding:48px 54px}
.lesson .line{font:28px/1.5 var(--mono);background:#11294a;color:white;border-radius:12px;padding:20px 26px}
.lesson .line b{color:#71ebd6}
.zones{display:grid;grid-template-columns:1fr 115px 1fr 115px 1fr;align-items:center;margin:44px 0 34px}
.zone{background:#fff;border:2px solid #c6d3df;border-radius:16px;height:294px;text-align:center;padding:24px 10px}
.zone.on{border:4px solid #058680;padding:22px 8px;box-shadow:0 10px 20px #13796f18}
.zone h3{margin:0;font:700 28px/1.4 var(--font)}
.zone small{font-size:24px;color:#476278}
.zone .file{margin:19px auto;width:88%;background:#eef3f8;font:24px/1.55 var(--mono);border-radius:10px;padding:12px 0}
.zone.on .file{background:#d7f7ee;color:#005650}
.zone .file b{font-size:32px}
.arrow{text-align:center;font:22px/1.4 var(--mono);color:#52677e}
.arrow.on{color:#037268;font-weight:bold}
.arrow span{display:block;font:55px/1 sans-serif}
.explain{font:600 30px/1.55 var(--font)}
.nodes{display:flex;align-items:center;justify-content:center;gap:25px;height:300px}
.node{width:280px;text-align:center;display:grid;justify-items:center;gap:10px}
.node b{background:#0b807c;color:white;font:700 38px/114px var(--mono);width:114px;border-radius:100%}
.node i{font:24px/1.4 var(--mono)}
.node em{font:700 24px/1.4 var(--mono);color:#9d4110;min-height:36px}
.nodes .edge{font:60px/1 sans-serif;color:#52677e}
"""
def basic_pages(group,page,pair,term):
    group('06 · สาธิต Git ด้วยไฟล์เดียวก่อนเริ่ม LAB 2')
    a='practice'
    pair('start','จะเริ่มด้วย git clone หรือ git init','เลือกตามสิ่งที่มีอยู่ตอนเริ่มงาน เลือกเพียงทางเดียว',
         ('git clone &lt;URL&gt;','มี repo บน GitHub แล้ว รับประวัติและไฟล์ลงเครื่องพร้อมชื่อปลายทาง origin ทั้ง Public และ Private ใช้คำสั่งเดียวกัน'),
         ('git init','มีโฟลเดอร์งานในเครื่องและต้องการเริ่มเก็บรุ่น Git จะสร้าง .git ไว้ในโฟลเดอร์นั้น เริ่มต้นโดยยังไม่มี commit หรือปลายทาง'),
         'LAB 1 ใช้ clone สำเร็จแล้ว • ต่อไปเป็นการสาธิตใน git-practice แยกจาก complaint-urgency',a)
    term('init','git init เริ่มเก็บประวัติในโฟลเดอร์ที่เราเลือก','สาธิตในโฟลเดอร์ใหม่ที่อยู่ข้างโปรเจกต์ LAB 1',
         ['$ cd /workspace','$ mkdir git-practice','$ cd git-practice','$ git init','Initialized empty Git repository in /workspace/git-practice/.git/'],
         'mkdir สร้างโฟลเดอร์ • cd พาเราเข้าไป • git init ทำให้โฟลเดอร์นี้เป็นพื้นที่ทำงานของ Git',
         'ใช้ ls -a ดู .git ที่ซ่อนอยู่ • คำสั่งนี้ไม่ได้สร้าง repo บน GitHub',a)
    def zones(key,title,cmd,values,active,summary,cap):
        html=''
        for i,(name,sub) in enumerate([('Working Directory','ไฟล์ที่เปิดแก้ได้'),('Staging Area','เนื้อหาที่เลือกไว้'),('Local Repository','ประวัติในเครื่อง')]):
            if i:
                label=['','add','commit'][i]
                html+=f'<div class="arrow {"on" if active==i else ""}">{label}<span>⟶</span></div>'
            v=values[i]
            info=('rule.txt' if i<2 else ('C1 ← C2' if key=='c2' else 'C1 · rule.txt')) if v else '—'
            html+=f'<div class="zone {"on" if active==i else ""}"><h3>{name}</h3><small>{sub}</small><div class="file">{info}<br><b>{v or "ว่าง"}</b></div></div>'
        page(key,title,f'<div class="scene-stage lesson"><div class="line"><b>git-practice</b>　{cmd}</div><div class="zones">{html}</div><div class="explain">{summary}</div></div>',cap,a)
    zones('work','ไฟล์หนึ่งไฟล์เกี่ยวข้องกับพื้นที่ใดบ้าง','rule.txt　→　threshold = 0.50',['0.50','',''],0,
          'สร้าง rule.txt แล้วบันทึกค่า 0.50 ตอนนี้มีเนื้อหาอยู่ในไฟล์ที่เราแก้เท่านั้น','git status แสดง Untracked files เพราะ Git ยังไม่ได้ติดตาม rule.txt')
    zones('add1','git add เลือกเนื้อหาตอนที่สั่ง','$ git add rule.txt',['0.50','0.50',''],1,
          'Git เตรียมค่า 0.50 ไว้ใน Staging Area หรือ index ไฟล์ต้นทางยังเปิดแก้ได้ตามเดิม','git status แสดง Changes to be committed • ยังไม่มี commit จนกว่าเราจะสั่งบันทึกรุ่น')
    zones('edit','แก้ไฟล์หลัง add แล้วค่าใน Staging Area เปลี่ยนไหม','rule.txt　→　threshold = 0.70',['0.70','0.50',''],0,
          'กด Save อีกครั้ง เฉพาะไฟล์ใน Working Directory เปลี่ยนเป็น 0.70','ลองทายก่อนเปิดหน้าถัดไป ถ้าสั่ง git commit ตอนนี้ Git จะบันทึกค่าใด')
    term('twice','ทำไม git status แสดง rule.txt สองครั้ง','ไฟล์เดียวมีทั้งส่วนที่เลือกแล้วและส่วนที่เพิ่งแก้',
         ['$ git status','Changes to be committed:','    new file:   rule.txt','Changes not staged for commit:','    modified:   rule.txt'],
         'git diff --staged แสดงค่า 0.50 ที่เตรียมไว้ ส่วน git diff แสดงการแก้จาก 0.50 เป็น 0.70',
         'ผลย่อจาก devtools • ถ้าต้องการบันทึก 0.70 ตั้งแต่รุ่นแรก ให้ add ซ้ำก่อน commit',a)
    zones('c1','commit แรกบันทึกค่า 0.50 ตามที่เลือกไว้','$ git commit -m "Set threshold to 0.50"',['0.70','0.50','0.50'],2,
          'C1 คือชื่อย่อของ commit แรก ส่วน -m ระบุข้อความอธิบายรุ่นนี้ ไฟล์ที่แก้เป็น 0.70 ยังอยู่','หลัง commit เนื้อหาใน index ตรงกับ C1 จึงไม่มีส่วนที่รอบันทึก • ค่า 0.70 ยังเป็นการแก้ที่ไม่ได้เลือก')
    zones('add2','ใช้ git add ซ้ำเมื่ออยากบันทึกค่าที่เพิ่งแก้','$ git add rule.txt',['0.70','0.70','0.50'],1,
          'ตอนนี้ Staging Area มีค่า 0.70 ส่วนประวัติล่าสุดยังเป็น 0.50','git diff ไม่แสดงความต่างแล้ว • git diff --staged แสดงการเปลี่ยนจาก 0.50 เป็น 0.70')
    zones('c2','commit ครั้งที่สองเพิ่มประวัติอีกหนึ่งรุ่น','$ git commit -m "Raise threshold to 0.70"',['0.70','0.70','0.70'],2,
          'C2 เก็บค่า 0.70 และอ้างถึง C1 ที่เก็บ 0.50 เรายังย้อนดูได้ทั้งสองรุ่น','git status แสดง working tree clean • ทั้งสอง commit ยังอยู่ในเครื่อง')
    page('animateLocal','ลองทีละขั้น • เนื้อหาใดจะเข้าไปอยู่ในประวัติ',stage('local'),'กด → ทีละครั้งเพื่อดูผลของแต่ละคำสั่ง • กด ← เพื่อย้อน • ใช้ปุ่มเล่นซ้ำได้ทุกขั้น',a)
    group('07 · อ่านประวัติ สาขา และปลายทาง')
    def graph(key,title,cmd,tags,why,cap):
        pieces=[]
        for i,tag in enumerate(tags):
            val=['0.50','0.70','0.80'][i]
            h=['6db386c','424cc30','9178481'][i]
            pieces.append(f'<div class="node"><em>{tag}</em><b>C{i+1}</b><i>{h} · {val}</i></div>')
        if len(pieces)==2:
            pieces.append('<div class="node" style="visibility:hidden"></div>')
        nodes='<span class="edge">⟵</span>'.join(pieces)
        if len(tags)==2:
            nodes=nodes.replace('<span class="edge">⟵</span><div class="node" style=', '<span class="edge" style="visibility:hidden">⟵</span><div class="node" style=')
        page(key,title,f'<div class="scene-stage lesson"><div class="line"><b>git-practice</b>　{cmd}</div><div class="nodes">{nodes}</div><div class="explain">{why}</div></div>',cap,a)
    graph('nodes','หนึ่งจุดแทนหนึ่ง commit ลูกศรชี้กลับไปหารุ่นก่อน','$ git log --oneline',['','HEAD → main'],
          'ประวัติสายเดียวอ่านคล้ายรายการที่เชื่อมกัน C2 มี C1 เป็น parent ส่วน C1 เป็นรุ่นแรกจึงไม่มี parent',
          'git log แสดงรุ่นใหม่สุดก่อน • ประวัติ Git เป็นกราฟที่แตกแขนงและรวมกันได้ บาง commit มี parent มากกว่าหนึ่งตัว')
    term('main','git branch บอกว่าเรากำลังทำงานบนสาขาไหน','ดูสาขาในเครื่อง แล้วเทียบกับประวัติ',
         ['$ git branch','* main','$ git log --oneline','424cc30 Raise threshold to 0.70','6db386c Set threshold to 0.50'],
         'เครื่องหมาย * บอกสาขาปัจจุบัน • main เป็นชื่อที่ชี้ไปยัง C2 • HEAD บอกว่าเรากำลังอยู่ที่สาขาไหนในตัวอย่างนี้',
         'git branch อย่างเดียวใช้ดูรายชื่อ • git branch -M main ใช้เปลี่ยนชื่อสาขาปัจจุบันแบบบังคับ จึงไม่ต้องรันในตัวอย่างนี้',a)
    term('remote','git remote -v ตรวจว่ารับและส่งงานที่ไหน','GitHub · git-practice ว่าง ไม่มี README, .gitignore หรือ license',
         ['$ git remote -v','$ git remote add origin https://github.com/student/git-practice.git','$ git remote -v','origin  file:///tmp/practice.git (fetch)','origin  file:///tmp/practice.git (push)'],
         'remote add ผูกชื่อ origin กับ URL • ในห้องทดลอง Git แปลง URL ตัวอย่างไปยัง repo จำลองบนเครื่อง',
         'หลัง init รายการยังว่าง • บน GitHub จริง ให้ใช้ URL จาก Code → HTTPS • clone มี origin อยู่แล้ว',a)
    graph('push','git push ส่งประวัติให้ทีมเห็นบน GitHub','$ git push -u origin main',['','main · origin/main'],
          'ส่ง C1 และ C2 ไปยังสาขา main ที่ origin ตัวเลือก -u ตั้งสาขาที่จะติดตาม ครั้งต่อไปในกรณีนี้ใช้ git push ได้',
          'origin/main เป็นข้อมูลในเครื่องที่บอกตำแหน่งสาขาปลายทางล่าสุดที่ Git รับรู้ • การ push ต้องมีสิทธิ์เขียน')
    graph('peer','เพื่อนส่ง C3 แล้ว ทำไมไฟล์เรายังเป็น 0.70','GitHub · main → C3',['','main · origin/main','บน GitHub'],
          'เพื่อนแก้ค่าเป็น 0.80 แล้ว push ถึง GitHub เครื่องเรายังไม่ติดต่อปลายทาง จึงยังเห็นข้อมูลเดิมที่ C2',
          'ภาพรวมสองฝั่ง • ตอนนี้ในเครื่องเรายังไม่มี C3 แม้หน้าเว็บจะมีแล้ว')
    graph('fetch','git fetch รับประวัติมาตรวจก่อน','$ git fetch',['','HEAD → main','origin/main'],
          'เครื่องเราได้ C3 และเลื่อน origin/main ไปที่ C3 ส่วน main ยังอยู่ที่ C2 เปิด rule.txt ยังเห็น 0.70',
          'git branch -r ใช้ดูรายชื่อสาขาที่ติดตามจากปลายทาง • git status แจ้งว่า main ตามหลังอยู่ 1 commit')
    graph('pull','git pull นำงานจากทีมมารวมในสาขาปัจจุบัน','$ git pull',['','','main · origin/main'],
          'pull ดึงข้อมูลแล้วรวมงาน ในตัวอย่างนี้ main เลื่อนจาก C2 ไป C3 ได้ทันที เรียกว่า fast-forward เปิดไฟล์แล้วเห็น 0.80',
          'ถ้าทั้งสองฝั่งแก้แยกกัน อาจต้องเลือกวิธีรวมงานและแก้ conflict • ไม่จำเป็นต้อง fetch แยกก่อน pull ทุกครั้ง')
    page('animateRemote','ลองทีละขั้น • ส่งงาน รับประวัติ แล้วอัปเดตไฟล์',stage('remote'),'กด → ทีละจังหวะ • pull เป็นคำสั่งเดียวที่แยกให้ดูช้า ๆ สองช่วง • กด ← เพื่อย้อน',a)
    term('recap','กลับมาดูประวัติหลังรับงานจากเพื่อน','เรียงจากรุ่นใหม่ไปเก่า อ่านแต่ละบรรทัดเป็นหนึ่ง commit',
         ['$ git log --oneline','9178481 Raise threshold to 0.80','424cc30 Raise threshold to 0.70','6db386c Set threshold to 0.50'],
         'จบการสาธิตใน git-practice แล้ว กลับไปใช้สำเนาจาก LAB 1 ที่ /workspace/complaint-urgency',
         'ก่อนเริ่ม LAB 2 ตรวจด้วย pwd และ git status อีกครั้ง • ไม่ต้อง init หรือ clone ซ้ำ',a)
