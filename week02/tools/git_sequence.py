"""Local Git sequence. One operation per slide, using the same three files."""
from html import escape
import json
from pathlib import Path

FILES = ('train.py','config.py','README.md')
# Abbreviated IDs from the devtools example. Learners' identities and times differ.
H1,H2='282e99b','278ecc0'
M1,M2='Add Iris script','Add config and README'
H3,M3='d57811c','Add run instructions'
STEPS=[
 ('Start','หลัง git init ตรวจว่าอยู่บน main และยังไม่มี commit',['git init'],
  'ภาพนี้แสดงการเริ่มครั้งแรกใน git-local ว่าง ถ้าทำ git init ในหน้า 21 แล้ว ให้เริ่มที่ git status',
  'ทั้งสามส่วนอยู่ที่ไหน','ทั้งหมดอยู่ในเครื่องเดียวกัน ฝั่งซ้ายคือโฟลเดอร์ที่เราแก้ไฟล์ ตรงกลางคือเนื้อหาที่จะใช้สร้างรุ่นถัดไป ด้านขวาคือประวัติที่บันทึกแล้วใน .git ตัวอย่างนี้เริ่มจาก repo ว่างบน main'),
 ('One','echo แสดงข้อความ แล้วเขียนลงไฟล์ได้อย่างไร',["echo 'Iris'"],
  'ลองพิมพ์ echo ก่อน ยังไม่ต้องสร้างไฟล์ • เมื่อใช้ > หรือ >> เชลล์จะส่งข้อความลงไฟล์แทนการแสดงบนจอ',
  'ทำไมใช้ > แล้วหน้าจอจึงเงียบ','echo ส่งข้อความออกมาพร้อมขึ้นบรรทัดใหม่ เชลล์ใช้ > สร้างไฟล์หรือเขียนทับเนื้อหาเดิม ส่วน >> สร้างไฟล์ถ้ายังไม่มีหรือเขียนต่อท้ายถ้ามีแล้ว ตัวอย่างด้านบนให้อ่านจากซ้ายไปขวา ยังไม่ต้องสร้าง note.txt'),
 ('Three','สร้างไฟล์ทั้งสามใน git-local ด้วย echo ชุดเดียว',['echo \'print("Iris")\' > train.py\necho \'SEED = 42\' > config.py\necho \'# Iris\' > README.md'],
  'คัดลอกทั้งสามบรรทัดไปวางใน Terminal ครั้งเดียว • ใช้ในโฟลเดอร์ฝึกที่ว่าง เพราะ > เขียนทับไฟล์ชื่อเดิม',
  'ทำไมมีสามบรรทัด','echo แต่ละบรรทัดเขียนข้อความลงไฟล์หนึ่งไฟล์ บรรทัดแรกสร้างสคริปต์ บรรทัดถัดไปสร้างไฟล์ตั้งค่าและคำอธิบายโครงการ เมื่อทำสำเร็จ echo จะไม่แสดงข้อความ เพราะส่งผลไปที่ไฟล์แล้ว ให้ตรวจรายชื่อด้วย git status'),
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
 ('Nodes','แก้ README.md แล้วบันทึกเป็น commit ที่สาม',["echo 'Run python train.py' >> README.md",'git status --short','git add README.md','git status --short','git commit -m "Add run instructions"'],
  '>> ต่อท้ายไฟล์เดิม • M ในคอลัมน์ขวาคือแก้แล้วแต่ยังไม่เลือก เมื่อ git add แล้ว M จะอยู่คอลัมน์ซ้าย',
  'ทำไมรหัสจึงเปลี่ยนทั้งที่ชื่อไฟล์เหมือนเดิม','เราเพิ่มวิธีรันโปรแกรมลงท้าย README.md แล้วเลือกไฟล์นี้อีกครั้ง ในผลแบบย่อ ช่องแรกแสดงความต่างระหว่าง staging กับ commit ล่าสุด ช่องที่สองเปรียบเทียบไฟล์ในโฟลเดอร์กับ staging เมื่อบันทึกแล้ว main ชี้ไปยัง commit ที่สาม'),
 ('Log','บน main แต่ละ commit เชื่อมกันเป็นลำดับอย่างไร',['git log --oneline'],
  'อ่านตามลูกศรจากรุ่นแรกไปรุ่นล่าสุด • Parent ระบุรหัสของรุ่นก่อนหน้า • git log --oneline แสดงรุ่นล่าสุดก่อน',
  'ทำไมจึงอ่านประวัติย้อนกลับได้','ลองเริ่มที่จุด 3 แล้วจับคู่ Parent กับ Hash ID ของจุด 2 จากนั้นย้อนถึงจุด 1 ซึ่งไม่มี Parent ประวัติที่แตกสาขาและรวมกันอาจมีหลายเส้นทาง แต่ละโหนดมีข้อความและรหัสย่อจาก hash ของข้อมูล commit ซึ่งรวมถึงภาพรวมไฟล์ รหัสรุ่นก่อน ผู้เขียนและเวลา รหัสจึงอาจต่างกัน ใน Terminal อาจเห็น (HEAD -> main) ข้างรุ่นล่าสุด กด q เพื่อออกจากตัวอ่านประวัติแล้วกลับไป /workspace ก่อนเริ่ม LAB 1')
]
RUN=json.loads(Path(__file__).with_name('git_sequence_run.json').read_text())
NOTES=[('Track'+k,q,a) for k,_,_,_,q,a in STEPS]

CSS="""
.trackgit{background:#fff;color:#112948;padding:16px 26px;font:25px/1.38 var(--font)}
.trackgit .tg-top{display:flex;align-items:center;justify-content:space-between;height:43px;font-weight:700;color:#006b61}
.trackgit .tg-top b{color:#112948;font:600 24px var(--mono)}
.trackgit .tg-board{display:grid;grid-template-columns:repeat(3,1fr);gap:68px;height:250px;margin:4px 0 10px}
.trackgit .tg-part{position:relative;border:2px solid #dbe8ec;border-radius:14px;padding:8px 14px}
.trackgit .tg-head{display:flex;align-items:center;gap:12px;height:65px;margin-bottom:4px}
.trackgit .tg-head img{width:66px;height:66px;object-fit:cover}
.trackgit .tg-head b{display:block;font:700 26px var(--font)}
.trackgit .tg-head span{font-size:21px;color:#456078}
.trackgit .tg-row{position:relative;height:37px;margin:4px 0;padding:2px 14px;background:#ecf3fa;border-radius:9px;font:600 24px/34px var(--mono)}
.trackgit .tg-row.staged{background:#ffedcc;color:#86400a}
.trackgit .tg-row.saved{background:#ddf6f1;color:#045e55}
.trackgit .tg-row small{float:right;font:600 20px/34px var(--font)}
.trackgit .tg-row.blank{background:transparent}
.trackgit .tg-arrow{position:absolute;right:-80px;top:-3px;width:64px;font:700 44px/42px Arial;text-align:center;color:#ae510f}
.trackgit .tg-arrow.commit{color:#00776c}
.trackgit .tg-empty{text-align:center;padding:43px 0 0;color:#536b80;font-size:24px}
.trackgit .tg-id{margin-top:8px;text-align:center;font:600 20px var(--mono);color:#006c63}
.trackgit .tg-bottom{height:318px;display:grid;grid-template-columns:44% 1fr;gap:2px;background:#405671;border-radius:14px;overflow:hidden}
.trackgit .tg-console{background:#102642;color:#fff;padding:10px 17px;font:21px/1.25 var(--mono);min-width:0}
.trackgit .tg-line{display:flex;align-items:center;justify-content:space-between;margin-bottom:7px}
.trackgit .tg-line code{color:#94f5df;font:600 20px var(--mono);white-space:pre-wrap}
.trackgit .tg-console .copy-btn{font-size:18px;padding:1px 10px}
.trackgit .tg-console strong{color:#ffdb8b;font-weight:500}
.trackgit .tg-console p{margin:6px 0;color:#c5d8e9;font:21px/1.3 var(--font)}
.trackgit .tg-history{height:250px;margin:4px 0 10px;display:flex;align-items:start}
.trackgit .tg-node{--ink:#415aab;position:relative;flex:1;text-align:center;padding-top:10px}
.trackgit .tg-node:nth-child(2){--ink:#ae500d}
.trackgit .tg-node:last-child{--ink:#007467}
.trackgit .tg-node b{display:grid;place-items:center;width:70px;height:70px;border-radius:50%;background:var(--ink);color:white;margin:0 auto 12px;font:700 36px var(--mono);box-shadow:0 0 0 7px color-mix(in srgb,var(--ink) 13%,white)}
.trackgit .tg-node:not(:last-child)::before,.trackgit .tg-node:not(:last-child)::after{content:'';position:absolute;top:42px;left:calc(50% + 53px);width:calc(100% - 116px);height:6px;background:var(--ink)}
.trackgit .tg-node:not(:last-child)::after{top:30px;left:calc(150% - 72px);width:0;height:0;background:none;border:15px solid transparent;border-left:22px solid var(--ink)}
.trackgit .tg-node code{display:block;font:600 25px/1.42 var(--mono)}
.trackgit .tg-node code:first-of-type{color:var(--ink);font-size:28px}
.trackgit .tg-node code:last-child{color:#48617a;font-size:22px}
.trackgit .tg-node span{position:absolute;left:calc(50% + 52px);top:24px;background:#dbf5eb;color:#005f56;border-radius:9px;padding:6px 9px;font:700 19px var(--mono)}
.trackgit .tg-label{color:#b3cce4;font:600 21px var(--font);margin:0 0 6px}
.trackgit .tg-console .copy-btn{flex:none}
.trackgit .tg-top button{font:600 20px var(--font);cursor:pointer;background:white;color:#006b61;border:1px solid #09786c;border-radius:9px;padding:1px 15px}
.trackgit .tg-top button[aria-pressed=true]{background:#006b61;color:white}
.trackgit .tg-terminal{padding:10px 14px;display:flex;flex-direction:column;justify-content:center;align-items:stretch}
.trackgit .tg-terminal :is(pre,small){display:block;background:none;margin:0;padding:0;color:white;font:20px/23px var(--mono);white-space:pre-wrap;border:none;overflow:visible}
.trackgit .tg-terminal small{min-height:1.16em;color:#94f5df;font-weight:600}
.trackgit:is(.tg-step-2,.tg-step-3,.tg-step-4) .tg-terminal :is(pre,small){font-size:18px;line-height:21px}
.trackgit .tg-terminal .tg-red{color:#ff8787}
.trackgit .tg-terminal .tg-green{color:#70ed97}
.trackgit .tg-terminal .typing-now:after{content:"▎";color:#94f5df}
.trackgit .tg-board.tg-add{position:relative;grid-template-columns:1fr 1fr 1fr;column-gap:0}
.trackgit .tg-add .tg-part:first-of-type{margin-right:89px}
.trackgit .tg-add .tg-part:nth-of-type(2){margin-left:115px;margin-right:24px}
.trackgit .tg-add .tg-head img{width:57px;height:57px}
.trackgit .tg-add .tg-head b{font-size:24px}
.trackgit .tg-add .tg-head span{font-size:19px}
.trackgit .tg-add .tg-arrow{right:-206px;width:176px;font-size:0}
.trackgit .tg-add .tg-arrow:before{content:'';position:absolute;top:19px;left:0;width:170px;height:5px;background:#a64b0a}
.trackgit .tg-add .tg-arrow:after{content:'';position:absolute;right:-9px;top:10px;border:12px solid transparent;border-left:18px solid #a64b0a}
.trackgit .tg-action{position:absolute;left:calc(33.333% - 87px);top:38px;width:200px;text-align:center;color:#9f4200;font:700 20px var(--mono)}
.trackgit .tg-echo{gap:24px;grid-template-columns:repeat(3,1fr)}
.trackgit .tg-echo>div{padding:15px 22px;background:#ecf4fc;border-radius:12px}
.trackgit .tg-echo>div:nth-child(2){background:#fff1db}
.trackgit .tg-echo>div:last-child{background:#def6ee}
.trackgit .tg-echo code,.trackgit .tg-echo pre{display:block;font:600 23px/1.4 var(--mono);margin:10px 0;padding:0;background:none;color:#122a47}
.trackgit .tg-echo pre{padding:8px 15px;background:#fff;border-radius:9px}
.trackgit .tg-echo pre:first-line{color:#006c63}
.trackgit .tg-echo>div:first-child pre{color:white;background:#102642}
.trackgit .tg-echo>div:first-child pre:first-line{color:#94f5df}
.trackgit.tg-full *{animation:none}
.trackgit .tg-board [hidden]{display:none!important}
@media(prefers-reduced-motion:no-preference){
.active .tg-arrow{animation:tgReveal .65s ease-out both}
.active .tg-new{animation:tgReveal .5s .48s ease-out both}
@keyframes tgReveal{from{opacity:0;transform:translateX(-14px)}to{opacity:1;transform:none}}
}
"""

def command(s):
    s=escape(s)
    prefix='' if '\n' in s else '$ '
    return f'<div class="tg-line"><code>{prefix}{s}</code><button class="copy-btn" type="button" data-copy="{s}">คัดลอก</button></div>'

def board(n):
    if n==1:
        return """<div class="tg-board tg-echo">
        <div><b>1　แสดงบนจอ</b><code>echo 'Iris'</code><pre>$ echo 'Iris'
Iris</pre></div>
        <div><b>2　สร้างหรือเขียนทับ</b><code>echo 'Iris' &gt; note.txt</code><pre>note.txt
Iris</pre></div>
        <div><b>3　เพิ่มบรรทัดต่อท้าย</b><code>echo 'Rose' &gt;&gt; note.txt</code><pre>note.txt
Iris
Rose</pre></div></div>"""

    if n==8:
        nodes=[]
        for i,(h,msg,parent) in enumerate([(H1,M1,'ไม่มี'),(H2,M2,H1),(H3,M3,H2)],1):
            label='<span>HEAD → main</span>' if i==3 else ''
            nodes.append(f'<div class="tg-node"><b aria-label="Commit {i}">{i}</b>{label}<code>Hash ID · {h}</code><code>{msg}</code><code>Parent · {parent}</code></div>')
        return '<div class="tg-history">'+''.join(nodes)+'</div>'
    parts=[]
    present=set(range(3)) if n else set()
    staged={3:{0},5:{1,2}}.get(n,set())
    saved={0,1,2} if n>=6 else {0} if n>=4 else set()
    for j,(name,desc,position,ids,css) in enumerate([
        ('Working Directory','ไฟล์ในโฟลเดอร์งาน','left',present,''),
        ('Staging Area','การเปลี่ยนแปลงที่เลือกไว้','center',staged,'staged'),
        ('Local Repository','ไฟล์ในรุ่นล่าสุด','right',saved,'saved')]):
        head=f'<div class="tg-head"><img data-asset="gitStations" style="object-position:{position}" alt=""><div><b>{name}</b><span>{desc}</span></div></div>'
        rows=''
        if not ids:
            text=['ยังไม่มีไฟล์งาน','ไม่มีการเปลี่ยนแปลงรอบันทึก','ยังไม่มี commit'][j]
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
                fresh=(j==1 or (j==0 and n==2))
                if j==2 and ((n==4 and i==0) or (n==6 and i>0) or (n==7 and i==2)):
                    arrow='<span class="tg-arrow commit" style="right:auto;left:-80px">→</span>'
                    fresh=True
                rows+=f'<div class="tg-row {css}{" tg-new" if fresh else ""}">{tag}{file}{arrow}</div>'
        if j==2 and saved:
            rows+=f'<div class="tg-id">{H1+" · "+M1 if n==4 or n==5 else H2+" · "+M2 if n==6 else H3+" · "+M3}</div>'
        parts.append(f'<div class="tg-part">{head}{rows}</div>')
    if staged:
        label='git add train.py' if n==3 else 'git add .'
        return f'<div class="tg-board tg-add"><code class="tg-action">{label}</code>{"".join(parts)}</div>'
    return '<div class="tg-board">'+''.join(parts)+'</div>'

def console(n,commands):
    lines=commands if n==1 else commands+['git status']
    recorded=RUN[n]
    assert lines==[cmd for cmd,result in recorded]
    left=''.join(command(c) for c in lines)
    notes=['git init สร้างโฟลเดอร์ .git เพื่อเก็บประวัติในเครื่อง',
           'echo แสดงข้อความในเครื่องหมายคำพูด ลองเปลี่ยน Iris เป็นชื่อดอกไม้อื่นแล้วดูผลลัพธ์',
           'Untracked files คือไฟล์ที่ Git ยังไม่ติดตาม ลองหาชื่อไฟล์สีแดงทั้งสามในผล git status',
           'สีเขียวคือไฟล์ที่เลือกแล้ว ส่วนสีแดงคือไฟล์ที่ยังไม่ติดตามในตัวอย่างนี้',
           'รหัสหลัง root-commit ระบุ commit แรก',
           'ตรวจรายชื่อไฟล์ก่อนบันทึกทั้งสองไฟล์',
           'main ชี้ไปที่ '+H2+' และไม่มีงานค้าง',
           '',
           'แต่ละจุดแทนหนึ่ง commit เมื่อบันทึกครั้งใหม่ Git จะเก็บรหัสของรุ่นก่อนหน้าไว้ในช่อง Parent ตัวอย่างนี้จึงต่อกันเป็นรายการเดียว เพราะยังไม่มีการแยกสาขา']
    right=[]
    for cmd,result in recorded:
        output=escape(result).expandtabs(3).replace('\n\n','\n')
        if cmd=='git status':
            output='\n'.join(f'<span class="tg-green">{line}</span>' if line.lstrip().startswith('new file:') else f'<span class="tg-red">{line}</span>' if line.strip() in FILES else line for line in output.splitlines())
        elif cmd=='git status --short':
            color='red' if result.startswith(' ') else 'green'
            output=output.replace('M ',f'<span class="tg-{color}">M</span> ',1)
        elif cmd=='git log --oneline':
            for h in (H1,H2,H3):
                output=output.replace(h,f'<strong>{h}</strong>')
        for line in cmd.splitlines():
            right.append(f'<small>$ {escape(line)}</small>')
        if result:
            right.append(f'<pre>{output}</pre>')
    return f'<div class="tg-bottom"><div class="tg-console"><div class="tg-label">คำสั่ง · รันตามลำดับ</div>{left}<p>{notes[n]}</p></div><div class="tg-console tg-terminal">{"".join(right)}</div></div>'

def add_pages(out,content,group,reg):
    file='git-local-stations.png'
    reg.register('gitStations',file,max_width=1800,is_ai=True)
    reg.mark_used('gitStations')
    for n,(key,title,commands,caption,*_) in enumerate(STEPS):
        lead=f'<div class="tg-top"><b>git-local/　·　main</b><span>ขั้นที่ {n+1} / {len(STEPS)}　 <button data-play="auto">▶ พิมพ์อัตโนมัติ</button> <button data-play="full">แสดงทั้งหมด</button> <button data-play="again">↻ เล่นซ้ำ</button></span></div>'
        body='<div class="scene-stage trackgit tg-step-'+str(n)+'">'+lead+board(n)+console(n,commands)+'</div>'
        out.append(content('Track'+key,group,'Week 02',group,title,body,caption,no_zoom=True,
            images=[file] if n<8 else [],l_ref='Week02 local workflow'))

JS=r"""
(() => {
  let mode = document.documentElement.classList.contains('no-anim') || matchMedia('(prefers-reduced-motion: reduce)').matches ? 'full' : 'auto';
  for (const box of document.querySelectorAll('#deck .trackgit')) {
    const slide=box.closest('.slide');
    const terminal=box.querySelector('.tg-terminal');
    const lines=Array.from(terminal.children);
    const entries=lines.map(el=>({el,cmd:el.tagName==='SMALL',text:el.textContent}));
    const prompts=entries.filter(item=>item.cmd);
    const tick=6200/prompts.reduce((total,item)=>total+item.text.length,0);
    const pause=1400/prompts.length;
    const files=box.querySelectorAll('.tg-step-2 .tg-new');
    const added=box.querySelectorAll('.tg-add .tg-new,.tg-add .tg-arrow');
    const tags=box.querySelectorAll('.tg-add .tg-row:has(.tg-arrow) small');
    function syncDiagram(done){
      files.forEach((el,i)=>{if(el.hidden!==(i>=done))el.hidden=i>=done;});
      added.forEach(el=>{if(el.hidden!==!done)el.hidden=!done;});
      tags.forEach(el=>{const tag=done?'เลือกแล้ว':'ไฟล์ใหม่';if(el.textContent!==tag)el.textContent=tag;});
    }
    let frame;
    function render() {
      cancelAnimationFrame(frame);
      const active=slide.classList.contains('active');
      const play=active && mode==='auto';
      box.classList.toggle('tg-full',!play);
      box.querySelectorAll('[data-play]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.play===mode)));
      entries.forEach(({el,cmd,text})=>{
        el.style.visibility=play?'hidden':'';
        el.classList.remove('typing-now');
        if(cmd)el.textContent=text;
      });
      syncDiagram(play?0:Infinity);
      if(!play)return;
      const start=performance.now();
      function update(now){
        let elapsed=now-start,done=0;
        for(const {el,cmd,text} of entries){
          if(elapsed<0)break;
          el.style.visibility='';
          if(!cmd)continue;
          const duration=tick*text.length;
          const count=Math.min(text.length,Math.floor(elapsed/tick));
          if(el.textContent.length!==count)el.textContent=text.slice(0,count);
          el.classList.toggle('typing-now',elapsed<duration);
          elapsed-=duration+pause;
          if(elapsed>=0)done++;
        }
        syncDiagram(done);
        if(elapsed<0)frame=requestAnimationFrame(update);
      }
      frame=requestAnimationFrame(update);
    }
    box.querySelectorAll('[data-play]').forEach(b=>b.addEventListener('click',()=>{
      mode=b.dataset.play==='full'?'full':'auto';
      render();
    }));
    new MutationObserver(render).observe(slide,{attributes:true,attributeFilter:['class']});
    render();
  }
})();
"""
