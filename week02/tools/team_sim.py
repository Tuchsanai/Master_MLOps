"""One file, two local commits and two feature branches."""
from git_intro import asset, label, line, rect, svg, NAVY, TEAL, MUTED, LIGHT, AMBER

# command, visible caption, question, teaching cue
STEPS = [
    ('git push -u origin main','มินส่ง V1 และ V2 ขึ้น GitHub ในครั้งเดียว',
     'ทำไมส่งครั้งเดียวถึงได้สองรุ่น','มินตั้ง origin ให้ชี้ไปที่คลังว่างของทีมไว้แล้ว เมื่อส่ง main ที่ V2 ไป Git จะส่งประวัติที่ปลายทางยังไม่มี รวมถึง V1 ที่มาก่อนด้วย'),
    ('git clone <URL>','ก้องกับพลอยรับโครงการครั้งแรก ได้ไฟล์ V2 พร้อมประวัติ V1',
     'ในโฟลเดอร์จะเห็น train.py กี่ไฟล์','ทั้งคู่ต่างใช้ git clone จากที่อยู่เดียวกัน แต่ละเครื่องเปิดไฟล์รุ่น V2 อยู่และย้อนดู V1 ได้ในประวัติ'),
    ('git switch -c report','ก้องแยกสาขา report จาก V2 เพื่อทำรายงาน',
     'ทำไมต้องแยกสาขาก่อนเริ่มงาน','สาขาใหม่ช่วยให้ก้องทดลองได้โดย main ยังใช้โค้ดเดิม ตอนเปิดสาขา report กับ main ชี้ที่ V2 เดียวกัน ยังไม่มีรุ่นใหม่'),
    ('git commit','ก้องบันทึกรายงานเป็น R1 บนสาขา report',
     'เพื่อนเห็นรายงานแล้วหรือยัง','R1 คือชื่อที่ใช้เรียกรุ่นแรกของก้องบนสาขา report ก้องเติมโค้ดใต้ # Report ใน train.py แล้วใช้ git add train.py และ git commit บน report งานใหม่นี้ยังอยู่ในเครื่องก้อง'),
    ('git push -u origin report','ก้องส่ง R1 ขึ้นสาขา report บน GitHub ส่วน main ยังอยู่ที่ V2',
     'ส่งสาขาใหม่แล้ว main เปลี่ยนไหม','บน GitHub มีทั้ง main และ report แล้ว สาขา report มีบรรทัดรายงานเพิ่มขึ้น ส่วน main ยังเหมือนเดิม'),
    ('git switch -c chart','พลอยแยกสาขา chart จาก V2 เพื่อทำกราฟ',
     'พลอยเริ่มจากรายงานของก้องหรือจาก V2','พลอยเปิดสาขาจาก main ในเครื่องที่ยังเป็น V2 ทั้งสองคนจึงทำฟีเจอร์จากจุดเริ่มเดียวกันได้'),
    ('git commit','พลอยบันทึกกราฟแท่งเป็น C1 บนสาขา chart',
     'ถ้าพบสแปมสามฉบับ จะเห็นอะไร','C1 คือชื่อที่ใช้เรียกรุ่นแรกของพลอยบนสาขา chart พลอยเติมโค้ดใต้ # Chart ใช้จำนวนที่นับไว้ใน V2 พิมพ์เครื่องหมาย # สามตัว แล้ว add และ commit เก็บงานบน chart'),
    ('git push -u origin chart','พลอยส่ง C1 ขึ้นสาขา chart บน GitHub ส่วน main ยังอยู่ที่ V2',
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
NOTES=[('ตอนนี้ทั้งสองรุ่นอยู่ที่ไหน','มินบันทึกสองรุ่นในเครื่องแล้ว บน GitHub ยังว่างอยู่ ลองให้ผู้เรียนทายว่าต้องส่งกี่ครั้ง หากต้องการรอคำตอบ ให้กดหยุดก่อน')]+[row[2:] for row in STEPS]
GOLD='#ad5016'
PURPLE='#7349ac'
REPORT='print("Blocked:", blocked)'
CHART='print("#" * blocked)'


def code(x,y,text,size=28,color=NAVY,anchor='middle'):
    return '<g font-family="Consolas, monospace">'+label(x,y,text,size,color,True,anchor)+'</g>'


def local_history():
    s=asset('teamArt',0,48,78,420)+label(258,550,'เครื่องของมิน',34)
    s+=label(955,151,'ประวัติ train.py บนสาขา main',38)
    s+=line(732,320,1180,320,'#8bb8b6',9)
    for x,version,detail,color in [(732,'V1','กรองสแปม',NAVY),(1180,'V2','เพิ่มการนับจำนวนสแปม',TEAL)]:
        s+=f'<circle cx="{x}" cy="320" r="92" fill="{color}"/>'
        s+=label(x,341,version,64,'white')+label(x,492,detail,34,color)
    return '<div class="scene-stage">'+svg(s)+'</div>'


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


def local_merge(i):
    # Both feature tips have already been fetched. Only the local main moves here.
    s=label(222,34,'ในเครื่องมิน',25,NAVY)
    for j,(x,name,color) in enumerate([(117,'report · R1',GOLD),(326,'chart · C1',PURPLE)]):
        active=i==9+j
        done=i>=9+j
        tx=181 if j==0 else 262
        if done:
            s+=line(x,104,tx,160,color,5)
            s+=f'<polygon points="{tx},{160} {tx+(-19 if j==0 else 19)},155 {tx+(-7 if j==0 else 7)},141" fill="{color}"/>'
        if active:
            s+=f'<circle class="stream" cx="{x}" cy="104" r="6" fill="white" stroke="{color}" stroke-width="3" style="--tx:{(tx-x)*.66}px;--ty:37px"/>'
        s+=rect(x-92,51,184,48,color if done else '#e5eaf1',13)
        s+=label(x,83,name,24,'white' if done else MUTED)
    s+='<g class="arrive">'+rect(110,168,224,49,TEAL,14)+label(222,201,'main · R1' if i==9 else 'main · V3',26,'white')+'</g>'
    return s


def board(i):
    if i==len(STEPS)-1:return recap()
    cmd,story,*_=STEPS[i]
    s=asset('teamArt',3,445,-4,161)+label(525,171,'GitHub',28)
    if i<0:
        story='มินมี V1 และ V2 ในเครื่อง ทั้งสองรุ่นยังไม่ได้ส่งขึ้น GitHub'
        cmd='พร้อมส่งงาน'
        s+=label(760,98,'ยังไม่มีงานบน GitHub',29,MUTED)
    else:
        s+=line(617,90,810,90,TEAL)
    for x,v in [] if i<0 else [(653,'V1'),(773,'V2')]:
        s+=rect(x-48,43,96,79,TEAL,16)+label(x,73,'main',23,'white')+label(x,109,v,29,'white')
    if i>=0:s+=label(710,30,'สาขา main',24,TEAL)
    if i>=4:
        s+=line(821,90,890,41,GOLD)+rect(890,4,182,76,GOLD)+label(981,34,'สาขา report',24,'white')+label(981,67,'R1',28,'white')
    if i>=7:
        s+=line(821,90,890,139,PURPLE)+rect(890,100,182,76,PURPLE)+label(981,130,'สาขา chart',24,'white')+label(981,163,'C1',28,'white')
    if i>=12:
        s+=line(1072,41,1128,90,GOLD)+line(1072,139,1128,90,PURPLE)
        s+=rect(1128,46,166,76,TEAL,16)+label(1211,76,'สาขา main',24,'white')+label(1211,109,'V3',28,'white')
    if i in (3,6):
        report=i==3
        s+=rect(226,182,1004,67,'#e1f7f1',12)
        s+=rect(238,190,191,51,GOLD if report else PURPLE)+label(334,225,'report · R1' if report else 'chart · C1',25,'white')
        s+=code(822,226,REPORT if report else CHART,32,TEAL)
    elif i in (2,5):
        s+=label(728,225,'ก้องเปิด report จาก main ที่ V2' if i==2 else 'พลอยเปิด chart จาก main ที่ V2',29,GOLD if i!=5 else PURPLE)
    elif i in (9,10,11):
        s+=local_merge(i)
        if i==11:
            s+=rect(551,183,178,50,'#fff0db')+code(640,217,'Blocked: 3',25,GOLD)
            s+=rect(745,183,104,50,'#efe6ff')+code(797,217,'###',29,PURPLE)
    # Card positions and colors are stable across all steps.
    states=['main · V1–V2' if i<0 else 'main · V3' if i>=10 else 'main · R1' if i==9 else 'main · V2',
            'main · V3' if i==13 else 'chart · C1' if i>=6 else 'chart · V2' if i==5 else 'main · V2' if i>0 else 'ยังไม่มีไฟล์',
            'main · V3' if i==13 else 'report · R1' if i>=3 else 'report · V2' if i==2 else 'main · V2' if i>0 else 'ยังไม่มีไฟล์']
    for j,x in enumerate([222,1234,728]):
        y=253 if i in (3,6) else 239
        s+=asset('teamArt',j,x-(416-y)/2,y,416-y)
        state=states[j]
        shade=GOLD if state.startswith('report') else PURPLE if state.startswith('chart') else TEAL if state.startswith('main') else MUTED
        s+=label(x-69,454,['มิน','พลอย','ก้อง'][j],29,NAVY,True,'end')
        hot=(j==0 and i in (9,10)) or (j==2 and i in (2,3)) or (j==1 and i in (5,6)) or (j in (1,2) and i in (1,13))
        s+=('<g class="arrive">' if hot else '<g>')+rect(x-54,418,250,48,shade,14)+label(x+71,451,('สาขา '+state if shade!=MUTED else state),23,'white')+'</g>'
    min_pc,cloud=(260,224),(433,101)
    if i in (0,12):
        s+=parcel(min_pc,cloud,'main · V1–V2' if i==0 else 'main · V3',(205,78))
    elif i==1:
        s+=parcel((843,100),(1160,230),'main · V1–V2',(1120,93))
        s+=parcel((728,134),(728,230),'main · V1–V2',(590,220))
    elif i==4:
        s+=parcel((793,231),(898,95),'report · R1',(665,196),GOLD)
    elif i==7:
        s+=parcel((1216,225),(1087,143),'chart · C1',(1255,82),PURPLE)
    elif i==8:
        s+=parcel(cloud,min_pc,'report + chart',(187,75))
    elif i==13:
        s+=parcel((1210,130),(1210,230),'main · V3',(1333,180))
        s+=parcel((1160,171),(803,238),'main · V3',(980,265))
    s+=rect(16,479,1424,85,NAVY)
    if i in (-1,11):s+=label(278,531,cmd,30,'#8ef3d7')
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
        ('report · R1','ก้อง','b36ebf1','Show spam count','report',GOLD),
        ('chart · C1','พลอย','719f017','Draw spam chart','chart',PURPLE),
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


def demo():
    frames=''.join(f'<div class="net-frame" data-index-case="{i}"{"" if not i else " hidden"}>'+board(i-1)+'</div>'
                   for i in range(len(NOTES)))
    buttons=''.join(f'<button type="button" data-net="{k}">{v}</button>' for k,v in
                    [('reset','เริ่มใหม่'),('play','หยุดชั่วคราว'),('back','↑ ย้อนขั้น'),('next','↓ ขั้นถัดไป')])
    jumps='<button data-net="merge">ดูการรวมงาน</button><button data-net="summary">สรุป</button>'
    return ('<div class="scene-stage devcases network-demo">'+frames+
            '<div class="net-controls">'+buttons+jumps+'<span class="net-count" aria-live="polite"></span></div></div>')



CSS="""
.net-frame[hidden]{display:none}
.net-controls{position:absolute;inset:auto 0 13px;display:flex;align-items:center;justify-content:center;gap:16px}
.net-controls button{border:2px solid #006c63;color:#006c63;background:white;font:600 23px var(--font);border-radius:10px;padding:7px 23px;cursor:pointer}
.net-controls button[data-net=play]{background:#006c63;color:white;width:200px}
.net-controls button:disabled{opacity:.42;cursor:default}
.net-count{font:600 22px var(--font);color:#112948}
@media(prefers-reduced-motion:no-preference){
.network-demo .stream{animation:sendDot 1s ease-in-out both}
@keyframes sendDot{from{transform:translate(0,0)}to{transform:translate(var(--tx),var(--ty))}}
.network-demo .parcel{animation:passVersion 1s ease-in-out both}
.network-demo .arrive{transform-box:fill-box;transform-origin:center;animation:popVersion .4s ease-out both}
.network-demo .net-frame:has(.stream) .arrive{animation-delay:.85s}
.network-demo.paused :is(.parcel,.arrive,.stream){animation-play-state:paused}
@keyframes passVersion{from{transform:translate(var(--x),var(--y))}to{transform:translate(calc(-1 * var(--x)),calc(-1 * var(--y)))}}
@keyframes popVersion{0%{opacity:.3;transform:scale(.78)}65%{transform:scale(1.12)}100%{transform:scale(1)}}
}
"""
JS=r"""
(() => {
 for(const stage of document.querySelectorAll('.network-demo')){
   const frames=Array.from(stage.querySelectorAll('.net-frame'));
   const btn=k=>stage.querySelector('[data-net="'+k+'"]');
   const last=frames.length-1;
   const slide=stage.closest('.slide');
   const guide=stage.dataset.guide;
   let practice=false, restore=null;
   function exercise(){
     const frame=frames[at], command=frame.querySelector('.typing');
     if(!command)return;
     const result=frame.querySelector('.result'), caret=frame.querySelector('.key-caret');
     const hint=frame.querySelector('.shell-title span'), original=hint.textContent;
     const expected=command.textContent;
     const input=document.createElement('input');
     input.setAttribute('aria-label','ฝึกพิมพ์ '+expected);
     input.autocomplete='off';
     input.spellcheck=false;
     hint.textContent='พิมพ์ '+expected+' แล้วกด Enter';
     command.style.display=caret.style.display='none';
     command.after(input);
     result.classList.add('awaiting');
     input.focus({preventScroll:true});
     restore=()=>{
       input.remove();
       command.style.display=caret.style.display='';
       result.classList.remove('awaiting','answered');
       hint.classList.remove('retry');
       hint.textContent=original;
     };
     input.onkeydown=e=>{
       if(e.key!=='Enter'||e.isComposing)return;
       e.preventDefault();
       if(input.value.trim().split(/\s+/).join(' ')!==expected){
         hint.textContent='ลองอีกครั้ง  •  '+expected;
         hint.classList.add('retry');
         return;
       }
       input.remove();
       command.style.display='inline';
       result.classList.replace('awaiting','answered');
       hint.classList.remove('retry');
       hint.textContent=at===last?'ตรวจ Git สำเร็จแล้ว':'ถูกต้อง  •  กดขั้นถัดไปเพื่อทำต่อ';
       btn(at===last?'reset':'next').focus({preventScroll:true});
     };
   }
   // Allow more reading time for two-version transfers, feature code and integration.
   const focusSteps=new Set([2,3,5,8,10,11,12,13,15]);
   const duration=n=>Number(stage.dataset.delay)||(focusSteps.has(n+1)?2000:1500);
   let at=0, timer=null, due=0, remaining=duration(0), active=false;
   function controls(){
     btn('back').disabled=at===0;
     btn('next').disabled=at===last;
     btn('play').textContent=timer!==null?'หยุดชั่วคราว':at===last&&(!typing()||remaining===0)?'เล่นซ้ำ':'เล่นต่อ';
     if(guide){
       btn('reset').hidden=btn('back').hidden=btn('next').hidden=at===0;
       btn('reset').textContent='สรุปคำสั่ง';
       btn('practice').hidden=at!==0;
       if(at===0||practice)btn('play').textContent='ดูเดโม';
     }
   }
   function cancel(){
     clearTimeout(timer);
     timer=null;
   }
   const typing=()=>!!frames[at].querySelector('.typing');
   function play(){
     if(at===last&&(!typing()||remaining===0)){show(guide?1:0,true);return}
     stage.classList.remove('paused');
     due=performance.now()+remaining;
     timer=setTimeout(()=>{
       if(at<last)show(at+1,true);
       else{cancel();remaining=0;controls()}
     },remaining);
     controls();
   }
   function pause(){
     if(timer===null)return;
     remaining=Math.max(0,due-performance.now());
     cancel();
     stage.classList.add('paused');
     controls();
   }
   function show(n,auto=false){
     if(n<0||n>last){pause();return}
     cancel();
     if(restore){restore();restore=null}
     if(n===0)practice=false;
     if(n===at&&typing()){
       // Reset restarts the current command even when already on step one.
       frames[at].querySelectorAll('.shell-screen *').forEach(el=>{
         for(const animation of el.getAnimations?.()||[])animation.currentTime=0;
       });
     }
     at=n;
     remaining=duration(at);
     stage.classList.remove('paused');
     frames.forEach((f,i)=>f.hidden=i!==at);
     stage.querySelector('.net-count').textContent=guide?(at===0?'เลือกวิธีเรียน':(practice?'ฝึกพิมพ์  ':'')+at+' / '+last):(at+1)+' / '+frames.length;
     if(practice)exercise();
     if(!auto&&at===last)remaining=0;
     if(auto&&(at<last||typing()))play();
     else controls();
   }
   stage.stepFrame=delta=>show(at+delta);
   stage.togglePlay=()=>{
     if(guide&&(at===0||practice)){practice=false;show(1,true);return}
     timer===null?play():pause();
   };
   btn('play').onclick=stage.togglePlay;
   btn('back').onclick=()=>stage.stepFrame(-1);
   btn('next').onclick=()=>stage.stepFrame(1);
   btn('reset').onclick=()=>show(0,!guide&&timer!==null);
   if(guide)btn('practice').onclick=()=>{
     practice=true;
     show(frames.findIndex(frame=>frame.querySelector('.typing')));
   };
   if(btn('merge'))btn('merge').onclick=()=>show(10);
   if(btn('summary'))btn('summary').onclick=()=>show(last);
   let suspended=false;
   function sync(){
     const on=slide.classList.contains('active')&&!stage.hidden;
     if(!on){active=false;suspended=false;pause();return}
     if(document.hidden||document.body.classList.contains('ov')){
       if(timer!==null){suspended=true;pause()}
       return;
     }
     if(!active)show(0,!guide);
     else if(suspended)play();
     active=true;
     suspended=false;
   }
   const observer=new MutationObserver(sync);
   observer.observe(stage,{attributes:true,attributeFilter:['hidden']});
   observer.observe(slide,{attributes:true,attributeFilter:['class']});
   observer.observe(document.body,{attributes:true,attributeFilter:['class']});
   document.addEventListener('visibilitychange',sync);
   show(0);
   sync();
 }
})();
"""
