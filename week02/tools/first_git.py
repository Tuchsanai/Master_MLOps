"""Week 02 teaching order. Keep original scene IDs for cross-references."""
from html import escape
import lab_setup, local_git

CSS = lab_setup.CSS + local_git.CSS + """
[data-id="S01"] .dark-scrim{background:none}
[data-id="S01"] .dark-content{top:145px;width:760px;gap:28px}
[data-id="S01"] .dark-title{font-size:78px;line-height:1.22}
[data-id="S01"] .dark-sub{font-size:34px;color:#99f6e4}
[data-id="S01"] .dark-meta{flex-direction:column;gap:5px;margin-top:12px;border-left:5px solid #5eead4;padding-left:22px}
[data-id="S01"] .dark-chip{padding:0;border:0;background:none;color:#dbe7ff;font-size:25px;line-height:1.55;font-weight:400}
[data-id="S01"] .dark-chip:first-child{font-size:34px;font-weight:700;color:white}
.first{display:flex;flex-direction:column;justify-content:center;padding:60px 82px;gap:32px;color:var(--navy)}
.first .question{font-size:39px;font-weight:700;line-height:1.4}
.first .term{background:#10223e;padding:30px 42px;color:#f1f6ff;border-radius:15px;font:29px/1.85 var(--mono);white-space:pre}
.first .term b{color:#60e7d4}
.first .term em{color:#ffc676;font-style:normal}
.first .why{font-size:30px;line-height:1.6}
.first .pair{display:grid;grid-template-columns:1fr 1fr;gap:60px}
.first .pair section{border-top:6px solid #128784;padding-top:24px;font-size:30px;line-height:1.6}
.first .pair section+section{border-color:#ed8c43}
.first strong{display:block;font-size:42px;margin-bottom:15px}
.first .route{display:flex;align-items:center;gap:18px;font-size:34px;font-weight:700}
.first .route span{flex:1;text-align:center;color:#fff;background:#10223e;border-radius:12px;padding:28px 6px;font:30px/1.6 var(--mono)}
.first .route small{display:block;color:#7ee3dc;font:24px/1.6 sans-serif}
"""

def sequence(slides,reg,content,split):
    out=[]
    def group(name):
        nonlocal current
        current=name
    current=''
    def take(*numbers):
        for n in numbers:
            s=slides[n-1]
            s['group']=current
            out.append(s)
    def page(key,title,body,caption,anchor='setup',cmd=None):
        href='00_LAB1/README.md#'+anchor
        out.append(content('G'+key,current,'Git เบื้องต้น',current,title,
            body if body.startswith('<div class="scene-stage') else '<div class="scene-stage first">'+body+'</div>',caption,cmd=cmd,
            lab_link=None if anchor=='setup' else (href,'สาธิต Git' if anchor=='practice' else 'LAB 1'),no_zoom=True,l_ref='Week02 setup' if anchor=='setup' else 'LAB1 '+anchor))
    def term(key,title,q,lines,why,caption,anchor='setup',cmd=None):
        code='\n'.join('<b>$</b> '+escape(x[2:]) if x.startswith('$ ') else '<em>'+escape(x)+'</em>' for x in lines)
        page(key,title,f'<div class="question">{q}</div><div class="term">{code}</div><div class="why">{why}</div>',caption,anchor,cmd)
    def pair(key,title,q,a,b,cap,anchor='setup'):
        body=''.join(f'<section><strong>{h}</strong>{p}</section>' for h,p in [a,b])
        page(key,title,f'<div class="question">{q}</div><div class="pair">{body}</div>',cap,anchor)
    def photos(num,title,files,labels,cap,anchor):
        cfg=[]
        for f,t in zip(files,labels):
            path='00_LAB1/images/'+f+'.png'
            reg.register(f,path,max_width=1600,is_ai=False)
            cfg.append((f,t,'','',False))
        out.append(content('P'+str(num),current,'LAB 1 ข',current,title,split(reg,*cfg),cap,
            lab_link=('00_LAB1/README.md#'+anchor,'LAB 1 · สร้าง PAT'),images=[f+'.png' for f in files],l_ref='LAB1 PAT'))
    from git_intro import intro
    out.extend(intro(slides,reg,content))
    group('02 · Week 02 เตรียมเครื่องมือและตั้งค่า Git')
    lab_setup.setup(out,reg,content,current)
    def divider(key,title,art,topic,lines):
        reg.mark_used(art)
        out.append(content(key,current,'Week 02',current,title,
            lab_setup.section(art,topic,*lines),title,no_zoom=True,
            images=[art.replace('_','-')+'.jpg'],l_ref='Week02 section'))
    divider('Gconfig','ตั้งค่า Git ก่อนเริ่มงาน','w02_div_basics','WEEK 02    /    GIT CONFIG',
            ('ตั้งค่า Git','ก่อนเริ่มงาน','ใครเป็นผู้เขียน commit','สาขาแรกของโปรเจกต์จะชื่ออะไร'))
    page('name','ตั้งค่า Git ด้วย --global สำหรับผู้ใช้คนนี้',lab_setup.settings(),
         'กดคัดลอกทีละคำสั่ง แล้ววางใน Terminal ของ devtools • แก้ชื่อและอีเมลตัวอย่างก่อนกด Enter • กด → เปรียบเทียบชื่อสาขาแรก')
    local_git.branch_setup(out,content,current,reg)
    out.append(content('S84',current,'Week 02',current,'ตั้งสาขาเริ่มต้น ชื่อ และอีเมล แล้วตรวจค่าที่บันทึก',
        lab_setup.check_terminal(),
        'Terminal จำลอง • หากตั้ง main ไว้แล้วจะเห็น main ตั้งแต่แรก • เมื่อใช้จริงให้เปลี่ยนชื่อและอีเมลเป็นของตัวเอง',
        no_zoom=True,l_ref='Week02 setup'))
    group('02 · เริ่มใช้ Git ในเครื่อง')
    reg.register('localStart','git-local-start.png',max_width=1800,is_ai=True)
    reg.mark_used('localStart')
    out.append(content('Goffline',current,'Week 02',current,'เริ่มใช้ Git ในเครื่อง',
        lab_setup.section('localStart','WEEK 02    /    LOCAL GIT','เริ่มใช้ Git','ในเครื่อง','สร้าง repo ได้แม้ออฟไลน์','ลอง git init และ git status'),
        'เริ่มจากโฟลเดอร์ในเครื่องก่อนเชื่อมต่อ GitHub',no_zoom=True,images=['git-local-start.png'],l_ref='Week02 offline'))
    local_git.add_pages(out,content,current,reg)
    group('03 · LAB 1 ก สร้างที่เก็บโค้ดบน GitHub')
    divider('GlabStart','LAB 1 เริ่มทำงานกับ GitHub','w02_div_labs','WEEK 02    /    LAB 1',
            ('เริ่มทำงาน','กับ GitHub','สร้าง repo และกำหนดสิทธิ์','รับโค้ดลงเครื่องด้วย git clone'))
    pair('access','ใครควรเห็นโค้ดคัดแยกคำร้องลูกค้า','เปรียบเทียบการอ่าน repo บน GitHub ผ่าน HTTPS',
         ('Public','ทุกคนอ่านโค้ดได้ โดยทั่วไป clone ได้ทันทีโดยไม่ต้องใช้ token เหมาะกับตัวอย่างที่ตั้งใจเผยแพร่'),
         ('Private','เฉพาะผู้มีสิทธิ์จึงอ่านได้ ต้องยืนยันตัวตนเมื่อ clone เหมาะกับโค้ดที่ทีมยังพัฒนาอยู่'),
         'LAB 1 เลือก Private เพื่อจำกัดคนอ่าน • ทั้งสองแบบต้องมีสิทธิ์เขียนจึงจะ push ได้ • ห้ามเก็บ token หรือข้อมูลลูกค้าจริงใน repo','repo')
    take(82)
    group('04 · LAB 1 ข ยืนยันตัวตนด้วย PAT')
    take(12,13)
    pair('patkind','ทำไมต้องเลือกสิทธิ์ก่อนสร้าง token','การตั้งชื่อ token ไม่ได้จำกัดว่าใช้กับ repo ใดได้บ้าง',('Fine-grained','เลือกเฉพาะ repo และสิทธิ์ที่จำเป็นได้ เช่น อ่านและเขียน Contents สำหรับงานที่ต้อง push'),('Classic ใน LAB 1','เลือก scope repo เพื่อทำตามภาพในคู่มือ สิทธิ์นี้ครอบคลุมหลาย repo ได้ ใช้บัญชีฝึกที่ไม่มีงานสำคัญเท่านั้น'),'แนะนำ Fine-grained เมื่อบริการรองรับ • ถ้าใช้บัญชีฝึกตามคู่มือ ให้เพิกถอน Classic เมื่อจบการฝึก','pat')
    take(15)
    photos(0,'เริ่มจากรูปโปรไฟล์ของคุณที่มุมขวาบน',['08-avatar','09-settings'],['เปิดเมนูบัญชี','เลือก Settings'],'Settings ของบัญชีอยู่ในเมนูรูปโปรไฟล์ ส่วน Settings ใน repo ใช้จัดการโปรเจกต์','classic-menu')
    photos(1,'ใน Settings ให้เลื่อนลงไปที่ Developer settings',['10-developer','classic-01'],['1  เลื่อนลงไปที่ Developer settings','2  เปิด Personal access tokens'],'ใช้เมนูจากรูปโปรไฟล์มุมขวาบนของ GitHub • Settings ภายใน repo ใช้จัดการโปรเจกต์','classic-menu')
    photos(2,'เลือก Personal access tokens แล้วเปิดแบบฟอร์ม Classic',['classic-01','classic-02'],['3  Tokens (classic) → Generate new token','4  Generate new token (classic)'],'ใช้บัญชีฝึกที่ไม่มีงานสำคัญ • หากต้องยืนยันตัวตน ให้หยุดแชร์จอก่อนดำเนินการ','classic-menu')
    photos(3,'ตั้งชื่อให้จำได้ และกำหนดวันหมดอายุ',['classic-03','classic-04'],['5  Note → devtools-mlops','6  Expiration → 30 days ตามภาพ'],'Note ช่วยให้หา token เพื่อเพิกถอนได้ • เลือกอายุสั้นพอสำหรับการฝึก • ชื่อ token ไม่ได้จำกัดสิทธิ์','classic-note')
    photos(4,'เลือกสิทธิ์ repo แล้วตรวจรายการที่เลือกตามมา',['classic-05','classic-06'],['7  Select scopes → repo','8  ตรวจช่องย่อยในกลุ่ม repo'],'Classic อาจเข้าถึงหลาย repo ตามสิทธิ์บัญชี • public_repo ใช้กับงาน Private นี้ไม่ได้','classic-scope')
    photos(5,'หยุดแชร์จอและปิดการบันทึกก่อนกด Generate token',['classic-07','07b-code'],['9  สร้างแล้วเก็บในตัวจัดการรหัสผ่านทันที','10  กลับหน้า repo เพื่อคัดลอก URL เท่านั้น'],'GitHub แสดง token ครั้งเดียว • เก็บแยกจาก URL • ใช้เมื่อ Git ถาม Password เท่านั้น • หากหลุดให้เพิกถอนทันที','classic-scope')
    slides[82]['title']=slides[82]['title_plain']='ทบทวนขั้นสร้าง PAT ก่อนกลับไปที่ devtools'
    take(83)
    group('05 · LAB 1 ค–ง รับสำเนาและตรวจสถานะ')
    take(85)
    term('status','ตรวจว่าอยู่ใน repo และพร้อมเริ่มงาน','เมื่อเข้าโฟลเดอร์ complaint-urgency แล้ว',['$ git status','On branch main','nothing to commit, working tree clean','$ git log --oneline','0a2f7fc Initial commit'],
         'main คือสาขาปัจจุบัน • clean หมายถึงไม่มีการเปลี่ยนแปลงที่ Git รายงาน • log แสดงประวัติที่รับมา',
         'ย่อผลจาก repo จำลอง • รหัส commit ของคุณจะต่างออกไป • สถานะ clean อย่างเดียวบอกไม่ได้ว่า push แล้วหรือยัง','https-clone','git status')
    take(86)
    term('test','ถ้าสร้างไฟล์ในเครื่อง GitHub จะเห็นทันทีไหม','ผลคัดย่อจากการทดลองที่ 4 ในคู่มือ',['$ git status','Untracked files:','    notes.txt'],
         'Git เห็นไฟล์ใหม่ แต่ยังไม่ติดตาม ลองรีเฟรช GitHub จะยังเห็น README.md เหมือนเดิม',
         'ลบเฉพาะ notes.txt ที่สร้างเพื่อทดลองตามคู่มือ แล้วตรวจ git status ให้กลับเป็น clean ก่อนเริ่ม LAB 2','experiments','git status')
    from git_basics import basic_pages
    basic_pages(group,page,pair,term,divider)
    group('08 · LAB 2 เทรนโมเดลให้ได้ผลซ้ำ')
    take(11,2,3,4,*range(16,24),87,88,89)
    group('09 · LAB 2 เลือกไฟล์ บันทึกรุ่น และส่งขึ้น GitHub')
    take(*range(24,36),90,91)
    group('10 · LAB 3 เลือกไฟล์ เปรียบเทียบรุ่น และส่งงาน')
    take(77,78,79,*range(36,48),*range(92,99))
    group('11 · อ่านสถานะและรับงานจากทีม')
    take(*range(48,67))
    group('12 · สาธิตเสริม เมื่อเริ่มจากไฟล์ในเครื่อง')
    take(*range(67,77))
    group('13 · สรุปหลักฐานจากทั้งสาม LAB')
    take(99,100,101)
    ids=[s["id"] for s in out]
    assert all(ids.count(s["id"])==1 for s in slides if s['id'] not in {'S05','S06','S07','S08','S09','S10','S14'})
    for s in out:
        if s['id'] in {'Gstatus','Gtest','Gremote','Gpush','Gpeer','Gfetch','Gpull','GanimateRemote','Grecap'}:
            s['demo_tag']='จำลอง GitHub ด้วย bare repo'
        if s['id']=='S01':
            s['title_plain']='Git และ GitHub สำหรับงาน ML'
        if 'kicker' in s and s['kicker'].startswith('ตอนที่'):
            s['kicker']=s['group']
        if s['kind']=='dark' and 'ตอนที่' in s['html_inner']:
            import re
            s['html_inner']=re.sub(r'ตอนที่ [0-9]+(?: \(ต่อ\))? · ', '', s['html_inner'])
            if s['badge'].startswith('ตอนที่'):
                s['badge']=s['group'].split(' · ')[0]
    return out
