"""Week 01 walkthrough using the slide 7 player."""
from html import escape
import iris_demo
import git_guide
from git_intro import label, rect, line, svg, NAVY, TEAL, MUTED

CSS = git_guide.CSS + """
:is([data-id="S80"],[data-id="Gconfig"],[data-id="GlocalReview"],[data-id="GlabStart"]) .stage-wrap,:is([data-id="S80"],[data-id="Gconfig"],[data-id="GlocalReview"],[data-id="GlabStart"]) .scene-stage{inset:0;width:1600px;height:900px;border-radius:0;z-index:9}
:is([data-id="S80"],[data-id="Gconfig"],[data-id="GlocalReview"],[data-id="GlabStart"]) .hd,:is([data-id="S80"],[data-id="Gconfig"],[data-id="GlocalReview"],[data-id="GlabStart"]) .caption-box{visibility:hidden}
@media(prefers-reduced-motion:no-preference){
.setup .net-frame:not([hidden]) .pointer{animation:aim .7s ease-out both}
@keyframes aim{from{transform:translate(68px,40px)}to{transform:translate(0,0)}}
.setup .net-frame:not([hidden]) .typed{animation:historyReveal .45s ease-out both}
.setup.paused .net-frame:not([hidden]) :is(.typed,.pointer){animation-play-state:paused}
}
"""

def left(x,y,s,size=30,c=NAVY,b=True):
    return label(x,y,s,size,c,b,'start')

def section(art,topic,first,second,detail,question):
    return ('<div class="scene-stage"><svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" font-family="Leelawadee UI, Tahoma, sans-serif">'
            f'<image data-asset="{art}" width="1600" height="900" preserveAspectRatio="xMidYMid slice"/>'
            +line(95,205,185,205,'#62eed8',7)
            +left(94,277,topic,32,'#7ff4df')
            +left(88,410,first,84,'white')
            +left(90,518,second,84,'#7ff4df')
            +left(95,638,detail,36,'white',False)
            +left(95,702,question,36,'white',False)
            +'</svg></div>')

def cover():
    return ('<div class="scene-stage"><svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" font-family="Leelawadee UI, Tahoma, sans-serif">'
            '<image data-asset="labIntro" width="1600" height="900" preserveAspectRatio="xMidYMid slice"/>'
            +line(95,205,185,205,'#62eed8',7)
            +left(94,277,'WEEK 02    /    GIT SETUP',32,'#7ff4df')
            +left(88,410,'เริ่มต้นใช้ Git',79,'white')
            +left(90,518,'ใน devtools',80,'#7ff4df')
            +left(95,638,'ตรวจรุ่น Git ใน devtools',36,'white',False)
            +left(95,702,'ตั้งชื่อและอีเมลก่อนบันทึกงาน',36,'white',False)
            +'</svg></div>')

def screen(key,x,y,w,h,px,py,scale=1):
    return (f'<image data-asset="{key}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/>'
            f'<g transform="translate({px} {py}) scale({scale})"><g class="pointer"><circle r="22" fill="#ffb128" opacity=".55"/>'
            '<path d="M0 0 L10 45 L18 31 L30 48 L39 42 L27 25 L44 24 Z" fill="#10253e" stroke="white" stroke-width="3"/></g></g>')

def docker(i):
    x,y=[(108,137),(320,287),(81,434)][i]
    body=screen('setupDocker',30,62,1088,386,x,y)
    for j,(a,b) in enumerate([('Containers','เปิด Docker Desktop'),('devtools','จุดเขียว = รันอยู่'),('Engine running','ระบบพร้อมใช้งาน')]):
        top=65+j*134
        body+=rect(1130,top,305,117,TEAL if i==j else '#edf5f6')
        body+=left(1148,top+45,str(j+1)+'  '+a,26,'white' if i==j else NAVY)
        body+=left(1148,top+90,b,24,'white' if i==j else MUTED,False)
    return svg(body+rect(28,468,1400,94,NAVY)+label(728,527,[
        'ค้นหา devtools ในรายการ Containers แล้วดูสถานะข้างชื่อ',
        'ถ้าเป็น Stopped ให้กด ▶ Start   •   ถ้าไม่พบ ให้กลับไปสร้างตาม Week 01',
        'เมื่อ devtools รันแล้ว ลองเข้าได้สองทาง     SSH หน้า 10     หรือ     JupyterLab หน้า 12'][i],30,'white'))

CHECKS=[
 ('cd /workspace','เข้าโฟลเดอร์ฝึก','เก็บงานแล็บไว้ที่เดียวกัน',''),
 ('pwd','ตรวจตำแหน่ง','ผลต้องเป็น /workspace','/workspace'),
 ('git --version','ตรวจว่าเรียก Git ได้','เลขรุ่นอาจต่างกันได้','git version 2.56.1')]
PS = 'PS C:\\Users\\Student&gt; '
PASSWORD = "root@localhost's password:"
SSH=[
 ('ssh root@localhost -p 2222','เปิด PowerShell','macOS / Linux ใช้ Terminal',''),
 ('Password:','รหัสฝึกคือ passwd','พิมพ์แล้วกด Enter',''),
 ('root@devtools:~#','เข้ามาใน devtools แล้ว','ดูชื่อหลังเครื่องหมาย @','')]
LAB=[
 ('http://localhost:8885/lab','เปิดเว็บในเครื่องเรา','พิมพ์ที่อยู่แล้วกด Enter','ใช้พอร์ต 8885 ของ Week 01'),
 ('File Browser   /   workspace','ดับเบิลคลิก workspace','ดูรายชื่อโฟลเดอร์ทางซ้าย','เลื่อนลงจนเห็น workspace'),
 ('JupyterLab   /   Launcher','เปิด Launcher','กดปุ่ม + สีฟ้าด้านซ้ายบน','ถ้าเปิดอยู่แล้ว ไปขั้นต่อไปได้'),
 ('Launcher   /   Other   /   Terminal','คลิก Terminal','เลื่อนลงไปที่หมวด Other','เลือกไอคอน >_ เพื่อใช้เชลล์')]

CSS+="""
[data-id="Gpath"] .shell-screen{font-size:30px;line-height:43px}
.jp-window{background:white;color:#15263c;border:2px solid #b7c6d5}
.jp-window .shell-bar{background:#edf2f7;color:#15263c;border-top:5px solid #e77120}
.jp-window .shell-screen i{color:#006d61}
.jp-window .shell-screen b{color:#15519b}
.jp-window .shell-screen .caret{background:#15263c}
.shell-title{height:101px;display:flex;align-items:center;justify-content:space-between;padding:0 43px;font:700 32px var(--font);color:#112948}
.shell-title span{font-size:27px;color:#00786e}
.shell-window{margin:0 28px;height:460px;border-radius:18px;background:#0b1524;color:#f0f6ff;overflow:hidden;font:32px/49px var(--mono);font-variant-ligatures:none;letter-spacing:0}
.shell-bar{display:flex;justify-content:space-between;padding:0 32px;background:#203249;color:#d0def1;font:24px/60px var(--mono)}
.shell-screen{padding:21px 34px;white-space:pre}
.shell-screen i{color:#69e7bc;font-style:normal}
.shell-screen b{color:#83c3ff;font-weight:400}
.shell-screen .typing{display:inline-block;vertical-align:top;overflow:hidden;width:calc(var(--chars)*1ch)}
.shell-screen .caret{display:inline-block;width:.58ch;height:1.07em;background:#b9f8de;vertical-align:-.14em}
@media(prefers-reduced-motion:no-preference){
.shell-screen .typing{animation:writeCommand var(--time) steps(var(--chars),end) .35s backwards}
.shell-screen .result{animation:enterCommand .01s step-end calc(var(--time) + .67s) backwards}
.shell-screen .key-caret{animation:enterCommand .01s step-end calc(var(--time) + .67s) reverse both}
.shell-screen .result .caret{animation:blinkShell 1.2s step-end infinite}
@keyframes writeCommand{from{width:0}}
@keyframes enterCommand{from{visibility:hidden}to{visibility:visible}}
@keyframes blinkShell{50%{opacity:.12}}
.setup.paused .shell-screen *{animation-play-state:paused}
}
@media(prefers-reduced-motion:reduce){.key-caret{display:none!important}}
"""

def shell(step, jupyter=False):
    def prompt(path):
        return f'<i>root@devtools</i>:<b>{path}</b># '
    def window(title,advice,content,style=''):
        theme=' jp-window' if jupyter else ''
        source='JupyterLab  /  Terminal' if jupyter else 'Windows PowerShell'
        tab='root@devtools: /workspace' if jupyter else 'SSH  /  localhost:2222'
        return (f'<div class="shell-title">{title}<span>{advice}</span></div>'
                f'<div class="shell-window{theme}"><div class="shell-bar"><span>{source}</span><span>{tab}</span></div>'
                f'<div class="shell-screen" style="{style}">{content}</div></div>')
    if not jupyter:
        history=PS+SSH[0][0]+'\n'+PASSWORD
        if step<0:
            cmd,title,hint,_=SSH[step+len(SSH)]
            if step==-3:
                return window(title,'เริ่มจากเครื่องของเรา แล้วกด Enter',
                    PS+f'<span class="net-command typing">{cmd}</span><span class="caret key-caret"></span>'
                    +'<span class="result">\n'+PASSWORD+'<span class="caret"></span></span>',
                    f'--chars:{len(cmd)};--time:{len(cmd)*85}ms')
            if step==-2:
                return window(title,'พิมพ์ในเครื่องฝึกเท่านั้น • หน้าจอจะไม่แสดงรหัส',history+'<span class="caret"></span>')
            return window(title,hint,history+'\n'+prompt('~')+'<span class="caret"></span>')
    if step<0:
        return window('รอให้แท็บ Terminal เปิดขึ้น','เห็น root@devtools แล้ว พิมพ์คำสั่งได้ทันที',
                      prompt('/workspace')+'<span class="caret"></span>')
    checks=CHECKS[1:] if jupyter else CHECKS
    cmd,title,_,_=checks[step]
    rows=[] if jupyter else [history+'\n']
    for j,(command,_,_,result) in enumerate(checks[:step+1]):
        prefix=prompt('~' if j==0 and not jupyter else '/workspace')
        if j<step:
            rows.append(prefix+command+'\n'+(result+'\n' if result else ''))
        else:
            rows.append(prefix+f'<span class="net-command typing">{command}</span><span class="caret key-caret"></span>')
            rows.append('<span class="result">\n'+(result+'\n' if result else '')+prompt('/workspace')+'<span class="caret"></span></span>')
    advice=['สังเกตว่า ~ เปลี่ยนเป็น /workspace','ผลต้องเป็น /workspace','เลขรุ่นอาจต่างกันได้'][step]
    if jupyter:
        advice=['เทียบกับ SSH ควรได้ /workspace','ทั้งสองทางใช้ Git ใน devtools ตัวเดียวกัน'][step]
    return window(title,advice,''.join(rows),f'--chars:{len(cmd)};--time:{len(cmd)*105}ms')

def branch_demo():
    frames=[shell(i) for i in range(-len(SSH),len(CHECKS))]
    repo='/workspace/git-practice'
    def prompt(path):
        return f'<i>root@devtools</i>:<b>{path}</b># '
    workspace=prompt('/workspace')
    project=prompt(repo)
    history=[prompt('~')+'cd /workspace',workspace+'pwd','/workspace',workspace+'git --version','git version 2.56.1']
    for prefix,cmd,output,title,advice in [
        (workspace,'cd git-practice',[],'เข้าโปรเจกต์เดิม','เปิดโฟลเดอร์ที่สร้างด้วย git init ในหน้า 44'),
        (project,'git branch',['* main'],'ดูสาขาปัจจุบัน','เครื่องหมาย * อยู่หน้าสาขาที่เรากำลังใช้'),
        (project,'git log --oneline',['424cc30 Raise threshold to 0.70','6db386c Set threshold to 0.50'],
         'อ่านประวัติบน main','บรรทัดแรกคือ C2 • รหัส commit ของแต่ละคนอาจต่างกัน')]:
        past='\n'.join(history[-(8-len(output)):])+'\n'
        reply=''.join(f'<span class="reply">{line}</span>\n' for line in output)
        frames.append(f'<div class="shell-title">{title}<span>{advice}</span></div>'
            '<div class="shell-window"><div class="shell-bar"><span>Windows PowerShell</span><span>SSH  /  localhost:2222</span></div>'
            f'<div class="shell-screen" style="--chars:{len(cmd)};--time:{len(cmd)*105}ms">{past}{prefix}'
            f'<span class="net-command typing">{cmd}</span><span class="caret key-caret"></span>'
            f'<span class="result">\n{reply}{project}<span class="caret"></span></span></div></div>')
        history.extend([prefix+cmd,*output])
    return player(frames,practice=True,delay=3500)

def jupyter(i):
    if i>=len(LAB):
        return shell(i-len(LAB)-1,jupyter=True)
    cmd,title,hint,tip=LAB[i]
    view,x,y=[('0 0 310 171',117,36),('0 215 305 168',67,354),('0 24 310 171',52,64),('125 190 323 178',226,311)][i]
    body=rect(28,24,1400,86,NAVY)+left(60,80,cmd,35,'#87f4de')
    body+=f'<svg x="45" y="125" width="795" height="437" viewBox="{view}" overflow="hidden">'
    if i==3:
        body+='<image class="typed" data-asset="setupLauncher" width="640" height="424" preserveAspectRatio="none"/>'
    else:
        body+=screen('setupAddress',0,0,640,424,x,y,0.33 if i==1 else 0.46)
        if i==1:
            body+='<rect x="17" y="346" width="103" height="12" rx="2" fill="none" stroke="#e97015" stroke-width="1.2"/>'
        if i==2:
            body+=rect(11,86,110,109,'white',0)+left(15,96,'/  workspace  /',7,NAVY)
    body+='</svg>'
    body+=left(900,198,'เปิด Terminal ผ่านเว็บ',28,TEAL)
    body+=left(900,280,title,36)+left(900,345,hint,28,MUTED,False)
    return svg(body+line(900,395,1400,395,'#d2f4ec',4)+left(900,460,tip,28,TEAL))

def preview(ssh):
    first=SSH[0][0] if ssh else LAB[0][0]
    details='ครั้งแรก ตรวจลายนิ้วมือก่อนตอบ yes  •  รหัสฝึก passwd' if ssh else 'ดับเบิลคลิก workspace ในแถบไฟล์ด้านซ้าย'
    body=''
    for y,h,name,rows in [
        (16,152,'1   '+('PowerShell' if ssh else 'เบราว์เซอร์'),[(first,''),('',details)]),
        (184,191,'2   เข้าโฟลเดอร์' if ssh else '2   เปิด Terminal',
         [('cd /workspace',''),('pwd',''),('','/workspace')] if ssh else
         [('','กด + เปิด Launcher แล้วเลือก Other → Terminal'),('pwd',''),('','/workspace')]),
        (391,146,'3   ตรวจ Git',[('git --version',''),('','git version 2.56.1')])]:
        body+=left(35,y+64,name,32,TEAL)+rect(335,y,1090,h,NAVY)
        for j,(cmd,info) in enumerate(rows):
            body+=left(375,y+56+j*54,cmd or info,32 if cmd else 28,'white' if cmd else '#ffcc79')
    return '<div class="scene-stage">'+svg('<g transform="translate(0,40)">'+body+'</g>')+'</div>'

def player(frames,practice=False,delay=3500,lead_in=0):
    body=''.join(f'<div class="net-frame" data-index-case="{i}" data-ms="{3500 if i<lead_in else delay}"{"" if i==0 else " hidden"}>{f}</div>' for i,f in enumerate(frames))
    buttons=''.join(f'<button type="button" data-net="{k}">{s}</button>' for k,s in
                    [('reset','เริ่มใหม่'),('play','หยุดชั่วคราว'),('back','↑ ย้อนขั้น'),('next','↓ ขั้นถัดไป')])
    if practice:
        buttons+='<button type="button" data-net="practice">ฝึกพิมพ์เอง</button>'
    return ('<div class="scene-stage devcases network-demo setup">'+body+
            '<div class="net-controls">'+buttons+'<span class="net-count" aria-live="polite"></span></div></div>')

def setup(out,reg,content,group):
    for key,file,ai in [('labIntro','git-lab-intro.png',True),('setupDocker','setup-docker.png',False),('setupLauncher','setup-launcher.png',False),('setupAddress','setup-address.png',False)]:
        reg.register(key,file,max_width=1800,is_ai=ai)
        reg.mark_used(key)
    for key in ['w02_div_labs','lab1_ssh_gif','lab1_e_gif']:
        reg.used_keys.discard(key)
    for sid,title,body,cap,files in [
        ('S80','เริ่มต้นใช้ Git ใน devtools',cover(),'Week 02 เตรียมเครื่องมือและตั้งค่า Git',['git-lab-intro.png']),
        ('S81','ก่อนเริ่มงาน ให้ตรวจว่า devtools กำลังรันอยู่',player([docker(i) for i in range(3)]),'ตรวจพอร์ต SSH 2222:22 และ JupyterLab 8885:8888  •  Space หยุดหรือเล่นต่อ  •  ↑ ↓ ย้อนหรือเดินทีละขั้น',['setup-docker.png']),
        ('GsshPlan','วิธีที่ 1   เข้า devtools ผ่าน SSH ใน PowerShell',preview(True),'พิมพ์คำสั่งสีขาวทีละบรรทัด • สีเหลืองคือคำแนะนำและผลตัวอย่าง • กด → ดูตัวอย่างใน PowerShell',[]),
        ('Gpath','ตัวอย่างที่ 1   จาก PowerShell ไปยัง /workspace ผ่าน SSH',player([shell(i) for i in range(-len(SSH),len(CHECKS))]),'SSH เริ่มที่ ~ เมื่อใช้ cd สำเร็จ ให้สังเกตตำแหน่งที่เปลี่ยนไปหลังชื่อเครื่อง • Space หยุดหรือเล่นต่อ • ↑ ↓ ทีละขั้น',[]),
        ('GlabPlan','วิธีที่ 2   เปิด Terminal ในโฟลเดอร์ workspace ผ่าน JupyterLab',preview(False),'เปิดโฟลเดอร์ก่อนสร้าง Terminal แล้วตรวจด้วย pwd ถ้าได้ /workspace เริ่มใช้ Git ได้เลย • กด → ดูตัวอย่าง',[]),
        ('Gversion','ตัวอย่างที่ 2   เปิด workspace แล้วตรวจ Git ใน JupyterLab',player([jupyter(i) for i in range(len(LAB)+len(CHECKS))]),'ตรวจตำแหน่งใน Terminal ที่เพิ่งเปิดด้วย pwd • Space หยุดหรือเล่นต่อ • ↑ ↓ ทีละขั้น',['setup-address.png','setup-launcher.png'])]:
        out.append(content(sid,group,'Week 02',group,title,body,cap,no_zoom=True,images=files,l_ref='Week02 setup'))

AUTHOR_NAME='Somchai Student'
AUTHOR_EMAIL='student@example.com'

CSS+="""
.git-settings{display:grid;grid-template-columns:1fr 1fr;gap:44px;background:white;padding:32px 38px;color:#112948}
.git-settings section{min-width:0;border-top:6px solid #00786e}
.git-settings section+section{border-color:#d67931}
.git-settings h3{font:700 37px/1.4 var(--font);margin:18px 0 10px}
.git-settings p{font:400 26px/1.5 var(--font);margin:0;min-height:100px}
.git-settings .setup-code{background:#112948;color:white;border-radius:14px;padding:16px 23px}
.git-settings .setup-code+.setup-code{margin-top:14px}
.git-settings header{display:flex;justify-content:space-between;align-items:center;color:#8df4dd;font:600 24px/1.5 var(--font)}
.git-settings code{display:block;font:24px/1.45 var(--mono);margin-top:6px;white-space:nowrap}
.git-settings code span{display:block;color:#ffce82}
.git-settings .example{margin:24px 8px 0;font:400 25px/1.5 var(--font)}
.git-settings .example strong{display:block;color:#00786e;font-weight:700;margin-bottom:6px}
"""

def settings():
    def command(index,label):
        cmd=VERIFY[index][0]
        *prefix,value=cmd.split(' ',4)
        return (f'<div class="setup-code"><header>{label}'
                f'<button class="copy-btn" type="button" data-copy="{escape(cmd)}" aria-label="คัดลอกคำสั่ง{label}" aria-live="polite">คัดลอก</button></header>'
                f'<code>{escape(" ".join(prefix))} <span>{escape(value)}</span></code></div>')
    return ('<div class="scene-stage git-settings">'
            '<section><h3>1　ชื่อและอีเมลผู้เขียน</h3>'
            '<p>ข้อมูลทั้งสองจะติดไปกับ commit ที่คุณสร้าง<br>เปลี่ยนข้อความในเครื่องหมายคำพูดเป็นข้อมูลของคุณ</p>'
            +command(0,'ชื่อผู้เขียน')+command(1,'อีเมลผู้เขียน')+'</section>'
            '<section><h3>2　สาขาเริ่มต้น</h3>'
            '<p>เมื่อใช้ git init สร้าง repo ใหม่ Git จะเริ่มที่ main<br>สาขาของโปรเจกต์เดิมยังใช้ชื่อเดิม</p>'
            +command(2,'ตั้งชื่อสาขาแรก')+
            '<div class="example"><strong>ถ้าใช้ git clone ล่ะ</strong>Git จะเลือกสาขาเริ่มต้นจากโปรเจกต์ต้นทาง<br>ซึ่งอาจใช้ชื่ออื่นได้</div></section></div>')

VERIFY=[
    (f'git config --global user.name "{AUTHOR_NAME}"','','4   ตั้งชื่อผู้เขียน','ใส่ชื่อที่ทีมรู้จักไว้ในเครื่องหมายคำพูด'),
    (f'git config --global user.email "{AUTHOR_EMAIL}"','','5   ตั้งอีเมล','ใช้ที่อยู่ที่ต้องการให้ปรากฏในประวัติ'),
    ('git config --global init.defaultBranch main','','2   ตั้งสาขาแรก','กำหนด main สำหรับ git init ครั้งต่อไป')]


CSS+="""
:is([data-id="S84"],[data-id="Gmain"]) .shell-screen{font-size:26px;line-height:36px;padding:14px 28px}
:is([data-id="S84"],[data-id="Gmain"]) .net-controls button[data-net=practice]{background:#112948;color:white}
:is([data-id="S84"],[data-id="Gmain"]) .shell-screen input{font:inherit;width:55ch;max-width:62%;color:white;background:transparent;border:0;border-bottom:2px solid #ffcf78;outline:none;padding:0}
:is([data-id="S84"],[data-id="Gmain"]) .shell-screen .reply{color:#ffcf78}
:is([data-id="S84"],[data-id="Gmain"]) .retry{color:#a53714}
:is([data-id="S84"],[data-id="Gmain"]).editing .net-controls button:not([data-net=practice],[data-net=reset]){display:none}
:is([data-id="S84"],[data-id="Gmain"]).editing .shell-screen .typing,:is([data-id="S84"],[data-id="Gmain"]).editing .shell-screen .key-caret{display:none}
:is([data-id="S84"],[data-id="Gmain"]).editing .shell-screen .result{animation:none;visibility:hidden}
:is([data-id="S84"],[data-id="Gmain"]).editing .answered .result{visibility:visible}
:is([data-id="S84"],[data-id="Gmain"]).editing .answered .typing{display:inline;animation:none}
"""

CSS+="""
[data-id="Gmain"] .shell-screen input{width:28ch}
"""

def check_terminal():
    prompt='<i>root@devtools</i>:<b>/workspace</b># '
    frames=[]
    past=[]
    probe='git var GIT_DEFAULT_BRANCH'
    for cmd,result,title,hint in [
        (probe,'master','1   ตรวจชื่อสาขาเริ่มต้น','ดูค่าที่ git init จะใช้ใน devtools ก่อนตั้งค่า'),
        VERIFY[2],
        (probe,'main','3   ตรวจอีกครั้ง','ตอนนี้ repo ใหม่จะเริ่มที่ main'),
        VERIFY[0], VERIFY[1],
        ('git config --global --get user.name',AUTHOR_NAME,'6   ตรวจชื่อผู้เขียน','อ่านชื่อที่ตั้งไว้ด้วย --get'),
        ('git config --global --get user.email',AUTHOR_EMAIL,'7   ตรวจอีเมล','ตรวจทั้งชื่อและอีเมลก่อนเริ่มงาน')]:
        reply=f'<span class="reply">{result}</span>\n' if result else ''
        # Keep the command, its output and the next prompt inside the ten-line viewport.
        previous='\n'.join(past[-7 if result else -8:])+'\n'
        frames.append(f'<div class="shell-title">{title}<span>{hint}</span></div>'
            '<div class="shell-window"><div class="shell-bar"><span>SSH  /  devtools  /  workspace</span>'
            f'<button class="copy-btn" type="button" data-copy="{escape(cmd)}">คัดลอกคำสั่งขั้นนี้</button></div>'
            f'<div class="shell-screen" style="--chars:{len(cmd)};--time:{len(cmd)*85}ms">{previous}{prompt}'
            f'<span class="net-command typing">{cmd}</span><span class="caret key-caret"></span>'
            f'<span class="result">\n{reply}{prompt}<span class="caret"></span></span></div></div>')
        past.append(prompt+cmd)
        if result:
            past.append(reply.rstrip('\n'))
    return player(frames,practice=True,delay=5200)

CHECK_NOTES=[
    ('ทำไมต้อง cd อีกครั้งเมื่อเปิดอีกหน้าต่าง','แต่ละเชลล์มีโฟลเดอร์ปัจจุบันของตัวเอง ให้ทุกคนทำงานใน /workspace จะได้หาไฟล์เจอง่าย'),
    ('ผลที่ควรเห็นคืออะไร','ให้ผู้เรียนอ่านผล pwd ถ้าไม่ใช่ /workspace ให้ลอง cd /workspace แล้วตรวจซ้ำ'),
    ('เลขรุ่นต้องตรงกับสไลด์ไหม','ขอให้เห็น git version ตามด้วยเลขรุ่น หากไม่พบคำสั่ง ให้ตรวจว่าอยู่ใน devtools ของ Week 01')]
STEPS={
    'S84':[
        ('ทำไมไม่ใช้ git branch','เราต้องการดูค่าเริ่มต้นสำหรับ repo ใหม่ ก่อนตั้งค่าใน devtools ชุดนี้ได้ master ถ้าเคยตั้งแล้วอาจเห็น main ทันที'),
        ('ทำไมไม่มีข้อความตอบกลับ','การตั้งค่าที่สำเร็จมักไม่แสดงผล ลองใช้คำสั่งเดิมตรวจซ้ำ'),
        ('สาขาเดิมเปลี่ยนชื่อด้วยไหม','ไม่เปลี่ยน ค่า main ใช้ตอนเริ่ม repo ใหม่ด้วย git init'),
        ('user.name ใช้ทำอะไร','เป็นชื่อผู้เขียนที่จะแสดงในประวัติ commit ใช้ชื่อสมมติในเดโม เมื่อทำจริงให้เปลี่ยนเป็นชื่อของตัวเอง'),
        ('user.email ใช้อีเมลไหน','ใช้ที่อยู่ที่ต้องการให้ปรากฏใน commit เช่นอีเมล noreply ของ GitHub'),
        ('ชื่อที่บันทึกตรงไหม','--get อ่านค่ากลับโดยไม่เปลี่ยนค่า ลองเทียบกับชื่อที่เพิ่งพิมพ์'),
        ('ตั้งค่าครบหรือยัง','ตรวจว่ามี main ชื่อ และอีเมลครบแล้ว --global มีผลกับผู้ใช้ในคอนเทนเนอร์นี้ โดยแต่ละ repo อาจมีค่าของตัวเอง')],
    'Goffline':git_guide.NOTES,
    'LocalInit':[
        ('ตอนนี้อยู่ที่ไหน','cd /workspace เข้าโฟลเดอร์รวมงานใน devtools'),
        ('mkdir ทำอะไร','สร้างโฟลเดอร์ git-local หากเคยสร้างแล้วให้ใช้ชื่อใหม่ตลอดแบบฝึก'),
        ('ทำไมต้อง cd อีกครั้ง','การสร้างโฟลเดอร์ยังไม่เปลี่ยนตำแหน่ง ต้องเข้า git-local ก่อน'),
        ('git init สร้างอะไร','สร้างโฟลเดอร์ซ่อน .git ภายใน git-local สำหรับเก็บประวัติในเครื่อง'),
        ('ทำไมใช้ ls -la','-l ดูรายละเอียด -a รวมชื่อที่ขึ้นต้นด้วยจุด ในภาพยกเฉพาะบรรทัด .git'),
        ('git status บอกอะไร','ดูชื่อสาขาและตรวจว่ายังไม่มี commit แรก'),
        ('git branch แสดงอะไร','แสดงรายชื่อสาขาในเครื่อง แต่ตอนนี้ยังไม่มี commit จึงยังไม่มีรายชื่อ'),
        ('ก่อน commit แรกดูชื่อสาขาได้ไหม','ได้ด้วย git branch --show-current ส่วน git branch อย่างเดียวอาจยังไม่แสดงรายการ')],
    'LocalLaunch':list(iris_demo.STEPS),
    'S81':[
        ('เปิด Docker Desktop แล้วเริ่มพิมพ์ Git ได้เลยไหม','เปิด Containers เพื่อดูรายการเครื่องฝึกของเรา ลองค้นหา devtools'),
        ('จะรู้ได้อย่างไรว่าเครื่องฝึกพร้อม','ดูจุดสีเขียวข้างชื่อ ถ้าเป็น Stopped ให้กด Start ถ้าไม่พบให้ล้างตัวกรองก่อนกลับไปตรวจ Week 01'),
        ('สองวิธีนี้ใช้พอร์ตใด','ตรวจ Engine running และสถานะ devtools แล้วชี้พอร์ตฝั่งเครื่องเรา 2222 สำหรับ SSH และ 8885 สำหรับ JupyterLab')],
    'Gpath':[
        ('ต้องพิมพ์ที่ไหน','เริ่มที่ PowerShell หรือ Terminal ของเครื่องเรา localhost คือเครื่องนี้ และ -p 2222 เลือกพอร์ตที่ Docker เปิดไว้'),
        ('พิมพ์แล้วไม่เห็นอะไร ผิดปกติไหม','ตรวจลายนิ้วมือก่อนตอบ yes ในครั้งแรก เมื่อถามรหัสผ่านให้พิมพ์ passwd แล้วกด Enter หน้าจอจะไม่แสดงรหัส'),
        ('รู้ได้อย่างไรว่าอยู่ในเครื่องฝึกแล้ว','ดู prompt ที่มี root@devtools พิมพ์เฉพาะคำสั่งหลัง #')]+CHECK_NOTES,
    'Gversion':[
        ('ต้อง SSH ก่อนเปิดเว็บไหม','เข้าได้โดยตรงเมื่อ devtools รันอยู่ ลองเปิด http://localhost:8885/lab ในเบราว์เซอร์ของเครื่องที่รัน Docker'),
        ('เลือกโฟลเดอร์ที่ไหน','ดับเบิลคลิก workspace ในแถบไฟล์ทางซ้าย ตรวจชื่อโฟลเดอร์ด้านบนก่อนเปิด Terminal ใหม่'),
        ('ถ้าเห็นไฟล์เดิมแทน Launcher ต้องทำอย่างไร','กด + สีฟ้าเหนือรายการไฟล์ทางซ้ายเพื่อเปิดแท็บ Launcher ถ้ามีแท็บอยู่แล้วให้เลือกแท็บนั้น'),
        ('จะพิมพ์คำสั่งเชลล์ที่ไหน','ในหมวด Other ให้คลิก Terminal สังเกตว่าไอคอนอยู่คนละหมวดกับ Notebook และ Console'),
        ('ดูตรงไหนว่าเข้าเครื่องฝึกแล้ว','ชี้ root@devtools ที่ต้นบรรทัด ตำแหน่งเริ่มต้นขึ้นกับการตั้งค่า ในตัวอย่าง Week 01 เปิดที่ /workspace แล้ว')]+CHECK_NOTES[1:]}


STEPS['Gmain']=STEPS['Gpath']+[
    ('ทำไมต้องเข้า git-practice ก่อน','/workspace เป็นโฟลเดอร์รวมงาน ให้เข้า repo เดิมที่มี C1 และ C2 โดยไม่ต้อง git init ซ้ำ'),
    ('ดาวหน้าชื่อ main บอกอะไร','git branch แสดงสาขาในเครื่อง ดาวระบุสาขาที่ใช้อยู่ ในตัวอย่างนี้ HEAD อยู่บน main และ main ชี้ไปที่ C2'),
    ('จะรู้ได้อย่างไรว่า C2 เก็บค่าอะไร','อ่านประวัติล่าสุดก่อน ดูข้อความ Raise threshold to 0.70 เปรียบเทียบกับ C1 ที่ 0.50 โดยรหัส commit เป็นตัวอย่าง')]
