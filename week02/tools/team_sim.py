"""One guided, reversible Git scenario. See replay_team.py for the offline trace."""
import json
from pathlib import Path
from git_intro import label,rect,line,svg,asset,TEAL,NAVY,MUTED,AMBER,LIGHT

TRACE=json.loads(Path(__file__).with_name('team_history.json').read_text('utf8'))
# actor, destination, command, action, question and instructor note
STORY=[
(0,0,'git config --get user.name','มินตรวจชื่อผู้เขียนก่อนเริ่มงาน','ชื่อนี้ใช้ทำอะไร','สมมติว่ามินสร้าง repo ในเครื่องด้วย git init -b main แล้ว ตั้งชื่อและอีเมลไว้แล้ว และตั้ง origin ให้ชี้ไปยัง repo ว่างบน GitHub คำสั่งนี้อ่านชื่อ Min จาก config ไม่ได้ล็อกอิน GitHub'),
(0,0,'git commit','มินสร้าง V1 ในเครื่อง ตั้ง threshold = 0.50','ตอนนี้ใครเปิด V1 ได้','มินเขียน train.py แล้วสั่ง git add train.py ก่อน commit ทุกครั้ง ให้สังเกต hash ย่อข้าง V1 ตอนนี้บน GitHub ยังว่าง'),
(0,0,'git commit','มินเพิ่มรายงานจำนวนสแปม เกิด V2','ต้องออนไลน์ก่อนสร้าง V2 ไหม','มินเพิ่มบรรทัดนับสแปม แล้ว add และ commit อีกครั้งในเครื่อง V2 มีรหัสใหม่และอ้างถึง V1 ซึ่งยังเปิดดูได้'),
(0,1,'git push -u origin main','มินส่งทั้ง V1 และ V2 ขึ้น GitHub ในครั้งเดียว','ทำไมส่งครั้งเดียวจึงเห็นสองรุ่น','Git ส่งข้อมูลที่ปลายทางยังไม่มีและอัปเดต main ไปยัง V2 ซึ่งมี V1 เป็นรุ่นก่อนหน้า -u ตั้งสาขาที่ใช้รับส่งครั้งต่อไป'),
(1,2,'git clone <URL>','พลอยเข้าทีมครั้งแรก ได้ V1 และ V2 ในเครื่อง','รหัส V2 ของพลอยเหมือนของมินไหม','พลอย clone จาก URL ของ repo ได้ประวัติใน .git และไฟล์งานที่ V2 การคัดลอก commit เดิมคงรหัสเดิมไว้'),
(0,0,'git commit','มินปรับเกณฑ์เป็น 0.60 แล้วบันทึก V3','GitHub กับพลอยเห็น V3 หรือยัง','มินใช้ git add และ git commit เท่านั้น ทั้งคู่จึงยังอยู่ที่ V2'),
(0,1,'git push','มินส่ง V3 ขึ้น GitHub แต่พลอยยังอยู่ที่ V2','พลอยต้อง clone อีกครั้งหรือไม่','พลอยมี repo อยู่แล้ว แค่รับการเปลี่ยนแปลงใหม่เข้ามาในสาขาที่ใช้'),
(1,2,'git pull --ff-only','พลอยอัปเดต main จาก V2 ไป V3','ทำไมจึงไม่มี hash ใหม่','พลอยไม่มีงานแยกบน main จึงเลื่อนไปยัง V3 ที่มีอยู่ได้เลย ถ้าประวัติแยกทางกัน --ff-only จะหยุดให้ตัดสินใจ'),
(1,3,'git clone <URL>','นนท์เข้าทีม ได้ประวัติ V1 ถึง V3','ตอนนี้มีกี่เครื่องที่เปิดดูประวัติได้เอง','ทั้งสามเครื่องมี .git ของตัวเอง และแต่ละเครื่องเปิดดู V1 ถึง V3 ได้แม้ออฟไลน์'),
(3,3,'git switch -c tune','นนท์เปิดสาขา tune จาก V3 เพื่อทดลอง','เปิด branch แล้วได้ commit ใหม่เลยไหม','ยังไม่มี V4 สาขาใหม่เป็นชื่อที่ชี้ไปยัง V3 เหมือน main และนนท์สลับมาทำงานบน tune แล้ว'),
(3,3,'git diff','นนท์ตรวจสิ่งที่แก้ก่อน add บนสาขา tune','เครื่องหมายลบและบวกหมายถึงอะไร','git diff แสดงการแก้ในไฟล์เทียบกับเนื้อหาใน staging area บรรทัดเดิม 0.60 ถูกแทนด้วย 0.70 ยังไม่มีการบันทึก commit'),
(3,3,'git commit','นนท์บันทึก V4 บน tune ส่วน main ยังอยู่ที่ V3','ทำไม GitHub ยังไม่มี V4','นนท์ add และ commit เฉพาะในเครื่อง สาขา tune ยังไม่ได้ถูกส่งขึ้น GitHub'),
(2,2,'git commit','พลอยปรับเป็น 0.80 บน main แล้วบันทึก V5','V5 ต่อจาก V4 หรือ V3','พลอยเริ่มจาก V3 เหมือนนนท์ สังเกตเส้นที่แยกออกจาก V3 ตัวเลข V4 และ V5 ใช้เรียกตามลำดับเหตุการณ์'),
(2,1,'git push','พลอยส่ง V5 ขึ้น main บน GitHub','เหตุใด GitHub ข้ามจาก V3 ไป V5','V4 อยู่บนสาขาทดลองในเครื่องนนท์ ส่วน V5 ของพลอยสืบต่อจาก V3 โดยตรง'),
(1,3,'git switch main → git pull --ff-only','นนท์รับ V5 มาที่ main ส่วน tune เก็บ V4 ไว้','ตอนนี้สองสาขาของนนท์ต่างกันอย่างไร','นนท์สลับกลับ main แล้วรับงานจาก GitHub แยกเป็นสองคำสั่ง ให้ชี้เส้นที่แยกจาก V3 ไป V4 และ V5'),
(3,3,'git merge tune','เกิด conflict ทั้งคู่แก้บรรทัดเดียวกันใน train.py','ทีมจะเลือกค่าไหน และเพราะอะไร','บน main นนท์สั่งรวม tune แล้วใช้ git diff ดูจุดขัดแย้ง ทีมต้องตกลงค่าและทดสอบเอง เลือกปุ่มด้านล่างเพื่อจำลองการแก้ไฟล์ ลบเครื่องหมายขัดแย้ง แล้ว add และ commit'),
(3,3,'git add train.py → git commit','นนท์แก้ conflict แล้วสร้าง V6 จาก V5 และ V4','ทำไม V6 จึงมีเส้นเข้ามาสองเส้น','V6 เป็น merge commit ที่เชื่อมประวัติทั้งสองสาขา ย้อนกลับหนึ่งขั้นแล้วลองเลือกอีกค่า จะเห็น hash V6 เปลี่ยนตามเนื้อหาที่บันทึก'),
(3,1,'git push','นนท์ส่ง V6 ขึ้น GitHub พร้อมประวัติทั้งสองทาง','ทำไม GitHub จึงมี V4 ด้วย','V6 อ้างถึงทั้ง V5 และ V4 จึงส่ง commit ที่ขาดไปด้วย โดยไม่ได้สร้างสาขาชื่อ tune บน GitHub'),
(1,0,'git pull --ff-only','มินรับงานจาก V3 ไป V6 พลอยยังอยู่ที่ V5','ทำไมมินได้ V4 และ V5 ด้วย','ทั้งสองรุ่นเป็นบรรพบุรุษของ V6 มินไม่ได้ทำงานแยกเพิ่มจึงอัปเดตแบบ fast-forward ได้'),
(1,2,'git pull --ff-only','พลอยรับ V6 ตอนนี้ main ทั้งสามเครื่องตรงกับ GitHub','ทั้งสามเครื่องมี V6 กี่รหัส','เป็น commit เดียวกัน รหัสเดียวกันทุกเครื่อง แม้ชื่อสาขาอื่นในแต่ละเครื่องอาจต่างกัน การ push หรือ pull แบบนี้ไม่สร้าง commit ใหม่')]
NOTES=[row[4:] for row in STORY]
assert len(STORY)==len(TRACE['states'])

def primer():
    h=TRACE['ids'][0]
    s=asset('introNetwork',0,64,62,330)+label(229,444,'มิน  ·  เครื่องของฉัน',33)
    s+=label(229,498,'Local repository',27,MUTED)
    s+=rect(453,48,945,205,NAVY)+label(500,110,'train.py',32,'#87f6d8',True,'start')
    for j,t in enumerate(['threshold = 0.50','spam = p >= threshold']):
        s+=label(500,171+j*48,t,30,'white',False,'start')
    s+=label(480,322,'git add train.py    →    git commit -m "Filter spam"',32,TEAL,True,'start')
    s+=rect(453,366,945,161,LIGHT)+label(493,424,'V1   ·   '+h[:7]+'   ·   Filter spam',34,TEAL,True,'start')
    s+=label(493,488,h,27,NAVY,False,'start')
    s+=label(728,609,'V1 คือชื่อที่เราใช้เรียกในห้องเรียน ส่วน '+h[:7]+' คือรหัสย่อของ commit นี้',30)
    return svg(s)

def board(i,alt=False):
    a,b,cmd,action,*_=STORY[i]
    ids=TRACE['ids'][:]
    if alt:ids[5]=TRACE['other']
    xs=[185,547,909,1271]
    s=rect(10,6,1436,75,NAVY)+label(39,55,action,30,'white',True,'start')
    s+=label(1414,55,f'{i+1:02} / {len(STORY)}',27,'#91ffdf',True,'end')
    for k,state in enumerate(TRACE['states'][i]):
        x=xs[k]
        c=TEAL if b==k else NAVY
        s+=rect(x-171,152,342,328,('#fff0e2' if i==15 else '#e0f7f1') if b==k else '#eff4f8',17)
        s+=label(x,194,['มิน  ·  Local','GitHub  ·  Remote','พลอย  ·  Local','นนท์  ·  Local'][k],28,c)
        if state is None or not state[1]:
            s+=label(x,330,'ยังไม่ได้ clone' if state is None else 'ยังไม่มี commit',25,MUTED,False)
            continue
        current,refs=state
        main=refs['main']
        tune=refs.get('tune')
        s+=label(x,234,('main → V'+str(main))+('    tune → V'+str(tune) if tune else ''),22,c)
        pts={1:(x-71,274),2:(x-71,316),3:(x-71,358),4:(x+80,404),5:(x-71,404),6:(x-71,451)}
        shown={1,2,3}.intersection(range(1,main+1))
        if main>=5:shown.add(5)
        if tune==4 or main==6:shown.add(4)
        if main==6:shown.add(6)
        for u,v in [(1,2),(2,3),(3,4),(3,5),(4,6),(5,6)]:
            if v in shown:s+=line(*pts[u],*pts[v],AMBER if 4 in (u,v) else '#91aab9',4)
        for n in sorted(shown):
            px,py=pts[n]
            active=n==refs[current]
            color=AMBER if n==4 else TEAL
            s+='<g'+(' class="new-tip"' if active and b==k and i not in (9,10,15) else '')+'>'
            s+=rect(px-72,py-17,144,34,color if active else 'white',9)
            s+='<g font-family="Consolas,monospace">'+label(px,py+7,'V'+str(n)+' '+ids[n-1][:7],21,'white' if active else color)+'</g></g>'
    if a!=b:
        x1,x2=xs[a],xs[b]
        d=1 if x2>x1 else -1
        s+=line(x1,116,x2,116,TEAL,5)+line(x2,116,x2-17*d,103,TEAL)+line(x2,116,x2-17*d,129,TEAL)
        s+=f'<g class="flight" style="--travel:{x1-x2+d*114}px">'+rect(x2-d*76-59,94,118,43,NAVY,12)+label(x2-d*76,124,cmd.split(' → ')[-1].split()[1],24,'white')+'</g>'
    else:
        s+=label(xs[b],127,('แก้บน tune' if i in (9,10,11) else 'รอแก้ conflict' if i==15 else 'ทำงานในเครื่อง'),24,AMBER if i==15 else TEAL)
    detail={0:'Min',1:'threshold = 0.50',2:'print("Blocked:", spam.sum())',5:'threshold = 0.60',9:'main และ tune เริ่มที่ V3',10:'− threshold = 0.60     + threshold = 0.70',11:'tune   ·   threshold = 0.70',12:'main   ·   threshold = 0.80',15:'main  0.80     ≠     tune  0.70'}.get(i)
    if i>=16:detail='threshold = '+('0.80' if alt else '0.70')+'    ·    V6  '+ids[5][:7]
    if not detail:
        tip=TRACE['states'][i][b][1]['main']
        detail='main    →    V'+str(tip)+'    ·    '+ids[tip-1][:7]
    s+=rect(14,491,1428,68,NAVY,12)+'<g class="net-command">'+label(43,536,cmd,27,'#8df8d9',True,'start')+'</g>'
    s+=label(1404,536,detail,27,'#ffca91' if i==15 else 'white',True,'end')
    return svg(s)

def demo():
    frames=''
    for i in range(len(STORY)):
        for alt in range(2 if i>=16 else 1):
            frames+=f'<div class="net-frame" data-index-case="{i}" data-alt="{alt}"{"" if i==0 else " hidden"}>'+board(i,alt)+'</div>'
    return ('<div class="scene-stage devcases network-demo">'+frames+
        '<div class="net-controls"><button data-net="reset">เริ่มใหม่</button><button data-net="back">← ย้อน</button>'
        '<button data-net="play">เล่นอัตโนมัติ</button><button data-net="next">ถัดไป →</button>'
        '<button data-net="low" hidden>เลือก 0.70 ของนนท์</button><button data-net="high" hidden>เลือก 0.80 ของพลอย</button>'
        '<span class="net-count" aria-live="polite"></span></div></div>')

CSS="""
.net-frame[hidden],.net-controls button[hidden]{display:none}
.net-controls{position:absolute;inset:auto 0 14px;display:flex;align-items:center;justify-content:center;gap:15px}
.net-controls button{border:2px solid #006c63;color:#006c63;background:white;font:600 23px var(--font);border-radius:10px;padding:7px 20px;cursor:pointer}
.net-controls button:is([data-net=next],[data-net=low],[data-net=high]){background:#006c63;color:white}
.net-controls button[data-net=high]{background:#a74912;border-color:#a74912}
.net-controls button:disabled{opacity:.42;cursor:default}
.net-count{font:600 22px var(--font);color:#112948}
@media(prefers-reduced-motion:no-preference){
.network-demo .flight{animation:sendTip 1.15s ease-in-out both}
.network-demo .new-tip{transform-box:fill-box;transform-origin:center;animation:landTip .6s ease-out both}
.network-demo.paused :is(.flight,.new-tip){animation-play-state:paused}
@keyframes sendTip{from{transform:translateX(var(--travel))}to{transform:translateX(0)}}
@keyframes landTip{0%{opacity:.2;transform:scale(.8)}65%{transform:scale(1.07)}100%{transform:scale(1)}}
}
"""
JS="""
(() => {
 const stage=document.querySelector('.network-demo');
 if(!stage)return;
 const slide=stage.closest('.slide');
 const frames=Array.from(stage.querySelectorAll('.net-frame'));
 const btn=k=>stage.querySelector('[data-net="'+k+'"]');
 const count=stage.querySelector('.net-count');
 const last=Number(frames.at(-1).dataset.indexCase);
 let at=0,alt=0,timer=null;
 function stop(){
   clearTimeout(timer);timer=null;
 }
 function render(){
   const choose=at===15;
   frames.forEach(f=>f.hidden=Number(f.dataset.indexCase)!==at||Number(f.dataset.alt)!==(at>15?alt:0));
   btn('back').disabled=at===0;
   btn('next').hidden=btn('play').hidden=choose;
   btn('low').hidden=btn('high').hidden=!choose;
   btn('next').disabled=at===last;
   btn('play').textContent=timer!==null?'หยุดชั่วคราว':at===last?'เล่นซ้ำ':'เล่นอัตโนมัติ';
   count.textContent=choose?'เลือกค่าเพื่อรวมงาน':at===last?'ทั้งทีมใช้ V6 แล้ว':(at+1)+' / '+(last+1);
 }
 function move(n,auto=false){
   stop();stage.classList.remove('paused');
   at=n;
   if(!n)alt=0;
   if(auto&&at<last&&at!==15)timer=setTimeout(()=>move(at+1,true),3200);
   render();
 }
 function pause(){
   stop();stage.classList.add('paused');render();
 }
 stage.advanceCase=delta=>{
   if(at===15&&delta>0){
     btn('low').focus({preventScroll:true});
     return true;
   }
   if(at+delta<0||at+delta>last){stop();return false}
   move(at+delta);return true;
 };
 btn('back').onclick=()=>stage.advanceCase(-1);
 btn('next').onclick=()=>stage.advanceCase(1);
 btn('play').onclick=()=>timer===null?move(at===last?0:at,true):pause();
 btn('reset').onclick=()=>move(0);
 btn('low').onclick=()=>{alt=0;move(16)};
 btn('high').onclick=()=>{alt=1;move(16)};
 const observer=new MutationObserver(()=>{
   if(!slide.classList.contains('active')||document.body.classList.contains('ov'))pause();
 });
 observer.observe(slide,{attributes:true,attributeFilter:['class']});
 observer.observe(document.body,{attributes:true,attributeFilter:['class']});
 document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()});
 move(0);
})();
"""
