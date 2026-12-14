"""One file, two local commits and two feature branches."""
from git_intro import asset, label, line, rect, svg, NAVY, TEAL, MUTED, LIGHT, AMBER

LOCAL = [
    ('มินสร้าง V1 แล้วใครเปิดดูได้บ้าง','เริ่มจากโปรเจกต์ในเครื่องมินที่มี Git แล้ว p คือคะแนนสแปมของแต่ละอีเมลจากโมเดล เมื่อคะแนนถึง 0.50 จะจัดเป็นสแปม มินใช้ git add train.py แล้ว git commit เพื่อบันทึก V1 ไว้ในเครื่อง'),
    ('ต้องส่ง V1 ก่อนจึงจะบันทึก V2 ได้ไหม','มินเพิ่มบรรทัดที่ 3 ใน train.py ชื่อเดิม และเว้นส่วน # Report กับ # Chart ไว้ให้เพื่อนเติมโค้ด แล้ว add และ commit อีกครั้ง V1 และ V2 อยู่ในประวัติของเครื่องมินทั้งคู่ ตอนนี้ยังไม่มีงานบน GitHub'),
]
# command, visible caption, question, teaching cue
STEPS = [
    ('git push -u origin main','มินส่ง V1 และ V2 ขึ้น GitHub ในครั้งเดียว',
     'ทำไมส่งครั้งเดียวถึงได้สองรุ่น','มินตั้ง origin ให้ชี้ไปที่คลังว่างของทีมไว้แล้ว เมื่อส่ง main ที่ V2 ไป Git จะส่งประวัติที่ปลายทางยังไม่มี รวมถึง V1 ที่มาก่อนด้วย'),
    ('git clone <URL>','ก้องกับพลอยรับโครงการครั้งแรก ได้ไฟล์ V2 พร้อมประวัติ V1',
     'ในโฟลเดอร์จะเห็น train.py กี่ไฟล์','ทั้งคู่ต่างใช้ git clone จากที่อยู่เดียวกัน แต่ละเครื่องเปิดไฟล์รุ่น V2 อยู่และย้อนดู V1 ได้ในประวัติ'),
    ('git switch -c report','ก้องแยกสาขา report จาก V2 เพื่อทำรายงาน',
     'ทำไมต้องแยกสาขาก่อนเริ่มงาน','สาขาใหม่ช่วยให้ก้องทดลองได้โดย main ยังใช้โค้ดเดิม ตอนเปิดสาขา report กับ main ชี้ที่ V2 เดียวกัน ยังไม่มีรุ่นใหม่'),
    ('git commit','ก้องเพิ่มบรรทัดแสดงจำนวนสแปม แล้วบันทึกใน report',
     'เพื่อนเห็นรายงานแล้วหรือยัง','ก้องเติมโค้ดใต้ # Report ใน train.py แล้วใช้ git add train.py และ git commit บน report งานใหม่นี้ยังอยู่ในเครื่องก้อง'),
    ('git push -u origin report','ก้องส่งสาขา report ขึ้น GitHub โดย main ยังอยู่ที่ V2',
     'ส่งสาขาใหม่แล้ว main เปลี่ยนไหม','บน GitHub มีทั้ง main และ report แล้ว สาขา report มีบรรทัดรายงานเพิ่มขึ้น ส่วน main ยังเหมือนเดิม'),
    ('git switch -c chart','พลอยแยกสาขา chart จาก V2 เพื่อทำกราฟ',
     'พลอยเริ่มจากรายงานของก้องหรือจาก V2','พลอยเปิดสาขาจาก main ในเครื่องที่ยังเป็น V2 ทั้งสองคนจึงทำฟีเจอร์จากจุดเริ่มเดียวกันได้'),
    ('git commit','พลอยเพิ่มกราฟแท่งด้วยเครื่องหมาย # แล้วบันทึกใน chart',
     'ถ้าพบสแปมสามฉบับ จะเห็นอะไร','พลอยเติมโค้ดใต้ # Chart ใช้จำนวนที่นับไว้ใน V2 พิมพ์เครื่องหมาย # สามตัว แล้ว add และ commit เก็บงานบน chart'),
    ('git push -u origin chart','พลอยส่งสาขา chart ขึ้น GitHub ให้มินตรวจ',
     'ตอนนี้บน GitHub มีสาขาอะไรบ้าง','มี main ที่ V2 และสาขาฟีเจอร์ report กับ chart สองสาขานี้แยกจากจุดเดียวกัน ยังไม่มีใครรวมฟีเจอร์เข้า main'),
    ('git fetch origin','มินรับ report กับ chart มาไว้ในเครื่อง แต่ main ยังเป็น V2',
     'มินดูงานเพื่อนโดยไม่เปลี่ยนไฟล์ที่เปิดได้ไหม','fetch อัปเดตข้อมูลที่มินรู้เกี่ยวกับ origin/report และ origin/chart ในเครื่อง โดยยังไม่รวมเข้ากับ main'),
    ('git merge origin/report','มินรวม report เข้า main ได้บรรทัดแสดงจำนวนสแปม',
     'ตอนนี้ train.py มีงานของใครเพิ่มเข้ามา','มินอยู่บน main ที่ V2 เมื่อรวม origin/report จึงเลื่อนไปที่งานของก้องได้เลย ตอนนี้ไฟล์มีบรรทัดพิมพ์จำนวน ส่วนกราฟยังรอรวม'),
    ('git merge origin/chart','มินรวม chart เพิ่มบรรทัดวาดกราฟ ได้ V3 ในเครื่อง',
     'ทำไมโค้ดของก้องยังอยู่หลังรวมงานของพลอย','ก้องเพิ่มโค้ดในส่วน Report และพลอยเพิ่มในส่วน Chart ของไฟล์เดียวกัน Git รวมการแก้คนละส่วนได้อัตโนมัติในตัวอย่างนี้ เกิด merge commit ที่มีงานของทั้งคู่เป็นรุ่นก่อนหน้า เราเรียกผลนี้ว่า V3'),
    ('ทดสอบ V3','จากอีเมล 4 ฉบับ โปรแกรมแสดงทั้งจำนวนและกราฟสแปม',
     'ผลลัพธ์บรรทัดไหนมาจากสาขาไหน','ใช้คะแนนเดิม 0.90, 0.20, 0.70 และ 0.80 กับเกณฑ์ 0.50 จึงนับได้สามฉบับ ก้องแสดง Blocked: 3 และพลอยวาดกราฟด้วย # สามตัว ตอนนี้ V3 ยังอยู่ในเครื่องมิน'),
    ('git push','มินส่ง V3 ขึ้น GitHub ทั้งรายงานและกราฟอยู่ใน main',
     'ตอนนี้เพื่อนเห็น V3 ในเครื่องแล้วหรือยัง','main บน GitHub ชี้ไปยัง V3 ซึ่งรวมทั้งสองฟีเจอร์แล้ว สาขา report กับ chart ยังอยู่ที่งานเดิมของแต่ละคน'),
    ('git switch main  →  git pull','ก้องกับพลอยกลับมาที่ main แล้วรับ V3 ที่มีทั้งสองฟีเจอร์',
     'เพื่อนทั้งสองคนเห็นผลเหมือนมินไหม','ทั้งคู่สลับกลับ main แล้วใช้ git pull ตอนนี้ทั้งสามเครื่องมี V3 เมื่อใช้ข้อมูลเดียวกันจะเห็นทั้งจำนวนและกราฟเหมือนกัน'),
    ('git log --all','สรุปบนรีโมต','V3 รวมงานจากสาขาใดบ้าง','ไล่จาก V2 ไปตามเส้นสีส้มและสีม่วง แล้วตามกลับมาที่ V3 ทั้งสองสาขาต่างมี commit ของตนเอง ส่วน V3 เป็น merge commit ของมิน รีโมตมีห้า commit ที่ไม่ซ้ำกัน ใช้รหัสย่อจากการทดลองด้วย Git จริงในเครื่อง'),
]
NOTES=[('ตอนนี้ทั้งสองรุ่นอยู่ที่ไหน','มินบันทึกสองรุ่นในเครื่องแล้ว บน GitHub ยังว่างอยู่ ลองให้ผู้เรียนทายว่าต้องส่งกี่ครั้ง แล้วกด ↓ เพื่อส่งงาน')]+[row[2:] for row in STEPS]
GOLD='#ad5016'
PURPLE='#7349ac'
REPORT='print("Blocked:", blocked)'
CHART='print("#" * blocked)'


def code(x,y,text,size=28,color=NAVY,anchor='middle'):
    return '<g font-family="Consolas, monospace">'+label(x,y,text,size,color,True,anchor)+'</g>'


def local_frame(n):
    s=asset('teamArt',0,68,24,322)+label(229,388,'เครื่องของมิน',34)
    s+=label(229,438,'ยังไม่ได้ส่งขึ้น GitHub',26,MUTED,False)
    s+=rect(451,24,970,316,NAVY,22)+label(498,82,'train.py',34,'white',True,'start')
    s+=label(1373,82,f'main  ·  V{n+1}',32,'#89fada',True,'end')+line(495,107,1376,107,'#48637b',2)
    for k,t in enumerate(['threshold = 0.50','spam = p >= threshold','blocked = int(spam.sum())'][:2+n]):
        y=166+63*k
        if k==2:s+=rect(478,y-42,908,58,'#114b51',9)
        s+=label(522,y,str(k+1),25,'#b7c8df')+code(570,y,t,34,'#8dfadd' if k==2 else 'white','start')
    s+=label(935,393,'นับจำนวนอีเมลที่ถูกจัดเป็นสแปม' if n else 'แยกอีเมลที่มีคะแนนตั้งแต่ 0.50 เป็นสแปม',32,TEAL)
    s+=label(935,443,'ทายว่าเป็นสแปม 3 ฉบับ  →  blocked = 3' if n else 'ลองใช้คะแนน 0.90, 0.20, 0.70 และ 0.80',26,MUTED,False)
    s+=rect(24,476,1408,84,'#e5f6f3')+label(63,530,'ประวัติ main',27,TEAL,True,'start')
    s+=rect(297,493,227,50,NAVY)+label(410,527,'main · V1 กรอง',24,'white')
    if n:
        s+=line(524,518,592,518,TEAL)+ '<g class="arrive">'+rect(592,493,250,50,TEAL)+label(717,527,'main · V2 นับจำนวน',23,'white')+'</g>'
    s+='<g class="net-command">'+code(1125,527,'git add train.py → git commit',26)+'</g>'
    return svg(s)


def parcel(start,end,text,tag,color=TEAL):
    """Keep the moving badge in a separate lane, outside the shaft and tip."""
    x,y=start
    u,v=end
    length=((u-x)**2+(v-y)**2)**.5
    dx,dy=(u-x)/length,(v-y)/length
    base_x,base_y=u-24*dx,v-24*dy
    s=line(x,y,base_x,base_y,color,7)
    s+=f'<polygon points="{u},{v} {base_x-13*dy},{base_y+13*dx} {base_x+13*dy},{base_y-13*dx}" fill="{color}"/>'
    # The travelling highlight stops before the arrowhead.
    s+=f'<circle class="stream" cx="{x}" cy="{y}" r="6" fill="white" stroke="{color}" stroke-width="3" style="--tx:{base_x-x-12*dx}px;--ty:{base_y-y-12*dy}px"/>'
    mx,my=tag
    w=max(68,15*len(text)+23)
    return (s+f'<g class="parcel" style="--x:{-dx*23}px;--y:{-dy*23}px">'
            +rect(mx-w/2,my-21,w,42,color,11)+label(mx,my+9,text,25,'white')+'</g>')


def combine(i):
    """Show the same file in Min's working tree after each merge."""
    cmd,story,*_=STEPS[i]
    s=asset('teamArt',0,38,82,290)+label(183,414,'เครื่องมิน',30)
    s+=rect(354,20,1074,414,NAVY,20)
    s+=label(399,76,'train.py',34,'white',True,'start')
    s+=label(1378,76,'main  ·  V3' if i>=10 else 'main  ·  รับ report แล้ว',29,'#90f4dd',True,'end')
    s+=line(393,101,1388,101,'#47617e',2)
    s+=code(401,153,'blocked = int(spam.sum())',30,'#dce9f6','start')
    for k,(name,c,t) in enumerate([('report',GOLD,REPORT),('chart',PURPLE,CHART)]):
        y=214+k*65
        visible=i>=9+k
        if i==9+k:s+='<g class="arrive">'
        s+=rect(397,y-36,161,48,c if visible else '#3c5169')
        s+=label(477,y-3,name,26,'white')
        if visible:s+=code(590,y,t,31,'white','start')
        else:s+=label(591,y,'รอรวมกราฟของพลอย',28,'#b9cddd',False,'start')
        if i==9+k:s+='</g>'
    if i==11:
        s+='<g class="arrive">'+rect(396,323,984,82,'#e7f8f5')
        s+=label(490,376,'ผลลัพธ์',28,TEAL)+code(820,375,'Blocked: 3',37,GOLD)+code(1185,375,'###',42,PURPLE)+'</g>'
    else:
        s+=label(887,375,'ก้องเพิ่มรายงานในส่วน Report' if i==9 else 'ไฟล์เดียวกันมีทั้งโค้ดรายงานและโค้ดวาดกราฟ',29,'#9fe8db')
    s+=rect(16,479,1424,85,NAVY)
    s+=('<g class="net-command">'+code(278,531,cmd,29,'#8ef3d7')+'</g>' if i!=11 else label(278,531,cmd,30,'#8ef3d7'))
    s+=line(540,496,540,546,'#617e98',2)+label(986,531,story,26,'white')
    return svg(s)


def board(i):
    if i in (9,10,11):return combine(i)
    if i==len(STEPS)-1:return recap()
    cmd,story,*_=STEPS[i]
    s=asset('teamArt',3,445,-4,161)+label(525,171,'GitHub',28)
    if i<0:
        story='มินมีทั้ง V1 และ V2 ในเครื่อง กด ↓ เพื่อส่งทั้งสองรุ่นครั้งเดียว'
        cmd='พร้อมส่งงาน'
        s+=label(760,98,'ยังไม่มีงานบน GitHub',29,MUTED)
    else:
        s+=line(617,90,810,90,TEAL)
    for x,v in [] if i<0 else [(653,'V1'),(773,'V2')]:
        s+=rect(x-48,43,96,79,TEAL,16)+label(x,73,'main',23,'white')+label(x,109,v,29,'white')
    if i>=4:
        s+=line(821,90,890,41,GOLD)+rect(890,17,153,48,GOLD)+label(966,50,'report',26,'white')
    if i>=7:
        s+=line(821,90,890,139,PURPLE)+rect(890,115,153,48,PURPLE)+label(966,148,'chart',26,'white')
    if i>=12:
        s+=line(1043,41,1110,90,GOLD)+line(1043,139,1110,90,PURPLE)
        s+=rect(1109,63,200,54,TEAL,20)+label(1209,100,'main · V3',28,'white')
    if i in (3,6):
        report=i==3
        s+=rect(226,182,1004,67,'#e1f7f1',12)
        s+=rect(238,190,191,51,GOLD if report else PURPLE)+label(334,225,'report' if report else 'chart',27,'white')
        s+=code(822,226,REPORT if report else CHART,32,TEAL)
    elif i in (2,5):
        s+=label(728,225,'ก้องเปิด report จาก main ที่ V2' if i==2 else 'พลอยเปิด chart จาก main ที่ V2',29,GOLD if i!=5 else PURPLE)
    # Card positions and colors are stable across all steps.
    states=['main · V1–V2' if i<0 else 'main · V3' if i>=11 else 'main · V2',
            'main · V3' if i==13 else 'chart · กราฟ' if i>=6 else 'chart · V2' if i==5 else 'main · V2' if i>0 else 'ยังไม่มีไฟล์',
            'main · V3' if i==13 else 'report · รายงาน' if i>=3 else 'report · V2' if i==2 else 'main · V2' if i>0 else 'ยังไม่มีไฟล์']
    for j,x in enumerate([222,1234,728]):
        y=253 if i in (3,6) else 239
        s+=asset('teamArt',j,x-(416-y)/2,y,416-y)
        state=states[j]
        shade=GOLD if state.startswith('report') else PURPLE if state.startswith('chart') else TEAL if 'V' in state else MUTED
        s+=label(x-69,454,['มิน','พลอย','ก้อง'][j],29,NAVY,True,'end')
        hot=(j==2 and i in (2,3)) or (j==1 and i in (5,6)) or (j in (1,2) and i in (1,13))
        s+=('<g class="arrive">' if hot else '<g>')+rect(x-54,418,214,48,shade,14)+label(x+53,451,state,24,'white')+'</g>'
    min_pc,cloud=(260,224),(433,101)
    if i in (0,12):
        s+=parcel(min_pc,cloud,'main · V1–V2' if i==0 else 'main · V3',(205,78))
    elif i==1:
        s+=parcel((843,100),(1160,230),'main · V1–V2',(1120,93))
        s+=parcel((728,134),(728,230),'main · V1–V2',(590,220))
    elif i==4:
        s+=parcel((793,231),(895,79),'report',(715,175),GOLD)
    elif i==7:
        s+=parcel((1216,225),(1060,141),'chart',(1205,99),PURPLE)
    elif i==8:
        s+=parcel(cloud,min_pc,'report + chart',(187,75))
    elif i==13:
        s+=parcel((1210,130),(1210,230),'main · V3',(1333,180))
        s+=parcel((1160,150),(803,238),'main · V3',(980,265))
    s+=rect(16,479,1424,85,NAVY)
    if i<0:s+=label(278,531,cmd,30,'#8ef3d7')
    else:s+='<g class="net-command">'+code(278,531,cmd,25 if len(cmd)>26 else 28,'#8ef3d7')+'</g>'
    s+=line(540,496,540,546,'#617e98',2)+label(986,531,story,26,'white')
    return svg(s)


# Short IDs and ref tips from the isolated Git replay described in TEACHING.md.
def recap():
    s=rect(16,8,1424,76,NAVY,17)+label(52,58,'GitHub  ·  ประวัติของ train.py',35,'white',True,'start')
    s+=label(1400,56,'main  ·  V3 รวมรายงานและกราฟ',29,'#8ef3d7',True,'end')
    for x,t in [(230,'รุ่น / สาขา'),(394,'ผู้เขียน'),(558,'รหัสย่อ'),(887,'ข้อความ commit'),(1261,'สาขาที่ชี้อยู่')]:
        s+=label(x,130,t,24,MUTED)
    s+=line(35,146,1415,146,'#d9e5eb',2)
    pts=[(83,183),(83,251),(53,319),(113,387),(83,455)]
    for a,b,c in [(0,1,TEAL),(1,2,GOLD),(1,3,PURPLE),(2,4,GOLD),(3,4,PURPLE)]:
        s+=line(*pts[a],*pts[b],c,5)
    for i,(tag,name,h,msg,ref,color) in enumerate([
        ('main · V1','มิน','2dcd689','Filter spam','',TEAL),
        ('main · V2','มิน','433fd48','Count blocked emails','',TEAL),
        ('report','ก้อง','b36ebf1','Show spam count','report',GOLD),
        ('chart','พลอย','719f017','Draw spam chart','chart',PURPLE),
        ('main · V3','มิน','3371a78','Combine report and chart','main',TEAL)]):
        x,y=pts[i]
        s+=f'<circle cx="{x}" cy="{y}" r="12" fill="{color}"/>'
        s+=label(230,y+9,tag,28,color)+label(394,y+9,name,27)
        s+=code(558,y+9,h,27,color)+code(676,y+9,msg,26,NAVY,'start')
        if ref:
            s+=rect(1152,y-22,218,44,color)+label(1261,y+9,ref,26,'white')
        else:s+=label(1261,y+8,'อยู่ในประวัติ',24,MUTED,False)
    s+=label(728,543,'ทั้งสองสาขาเริ่มจาก V2 แล้วมินรวมงานทั้งคู่เป็น V3 บน main',29)
    return svg(s)


def demo(local=False):
    render=local_frame if local else lambda n:board(n-1)
    frames=''.join(f'<div class="net-frame" data-index-case="{i}"{"" if not i else " hidden"}>'+render(i)+'</div>'
                   for i in range(len(LOCAL if local else NOTES)))
    buttons=''.join(f'<button type="button" data-net="{k}">{v}</button>' for k,v in
                    [('reset','เริ่มใหม่'),('back','↑ ย้อนขั้น'),('next','↓ ขั้นถัดไป')])
    jumps='' if local else '<button data-net="merge">ดูการรวมงาน</button><button data-net="summary">สรุป</button>'
    return ('<div class="scene-stage devcases network-demo">'+frames+
            '<div class="net-controls">'+buttons+jumps+'<span class="net-count" aria-live="polite"></span></div></div>')



CSS="""
.net-frame[hidden]{display:none}
.net-controls{position:absolute;inset:auto 0 13px;display:flex;align-items:center;justify-content:center;gap:16px}
.net-controls button{border:2px solid #006c63;color:#006c63;background:white;font:600 23px var(--font);border-radius:10px;padding:7px 23px;cursor:pointer}
.net-controls button[data-net=next]{background:#006c63;color:white;width:224px}
.net-controls button:disabled{opacity:.42;cursor:default}
.net-count{font:600 22px var(--font);color:#112948}
@media(prefers-reduced-motion:no-preference){
.network-demo .stream{animation:sendDot 1.35s ease-in-out both}
@keyframes sendDot{from{transform:translate(0,0)}to{transform:translate(var(--tx),var(--ty))}}
.network-demo .parcel{animation:passVersion 1.35s ease-in-out both}
.network-demo .arrive{transform-box:fill-box;transform-origin:center;animation:popVersion .55s ease-out both}
.network-demo .net-frame:has(.parcel) .arrive{animation-delay:1.15s}
.network-demo.still :is(.parcel,.arrive,.stream){animation:none}
@keyframes passVersion{from{transform:translate(var(--x),var(--y))}to{transform:translate(calc(-1 * var(--x)),calc(-1 * var(--y)))}}
@keyframes popVersion{0%{opacity:.3;transform:scale(.78)}65%{transform:scale(1.12)}100%{transform:scale(1)}}
}
"""
JS="""
(() => {
 for(const stage of document.querySelectorAll('.network-demo')){
   const frames=Array.from(stage.querySelectorAll('.net-frame'));
   const btn=k=>stage.querySelector('[data-net="'+k+'"]');
   const last=frames.length-1;
   let at=0;
   function show(n){
     if(n<0||n>last)return;
     at=n;
     stage.classList.remove('still');
     frames.forEach((f,i)=>f.hidden=i!==at);
     btn('back').disabled=at===0;
     btn('next').disabled=at===last;
     stage.querySelector('.net-count').textContent=(at+1)+' / '+frames.length;
   }
   stage.stepFrame=delta=>show(at+delta);
   btn('back').onclick=()=>stage.stepFrame(-1);
   btn('next').onclick=()=>stage.stepFrame(1);
   btn('reset').onclick=()=>show(0);
   if(btn('merge')){
     btn('merge').onclick=()=>show(10);
     btn('summary').onclick=()=>show(last);
   }
   const slide=stage.closest('.slide');
   new MutationObserver(()=>{
     if(!slide.classList.contains('active'))stage.classList.add('still');
   }).observe(slide,{attributes:true,attributeFilter:['class']});
   show(0);
 }
})();
"""
