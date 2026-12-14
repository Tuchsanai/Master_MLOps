"""One shared file, three teammates and two versions."""
from git_intro import asset, label, line, rect, svg, NAVY, TEAL, MUTED, LIGHT

# Min, Ploy, Kong, GitHub. Zero means no project at this location yet.
STEPS = [
    ((1,0,0,0), 0, 'commit', 'มินบันทึก train.py รุ่นแรกไว้ในเครื่องของตัวเอง',
     'ใครเปิด V1 ได้บ้าง', 'มินเขียนโปรแกรมกรองสแปม เลือกไฟล์ด้วย git add แล้วบันทึกด้วย git commit ตอนนี้ V1 อยู่ในเครื่องมินเท่านั้น'),
    ((1,0,0,1), 3, 'push', 'มินส่ง V1 ขึ้น GitHub ให้เพื่อนรับไปใช้',
     'ส่งขึ้น GitHub แล้วเพื่อนได้ไฟล์เลยไหม', 'ชี้ลูกศรจากเครื่องมินไปที่ GitHub ตอนนี้มี V1 สองที่ เพื่อนยังต้องรับงานลงเครื่อง'),
    ((1,1,0,1), 1, 'clone', 'พลอยรับโครงการครั้งแรก ได้ V1 มาไว้ในเครื่อง',
     'ทำไมพลอยใช้ clone', 'พลอยยังไม่มีโครงการนี้ในเครื่อง จึงใช้ git clone เพื่อรับไฟล์และประวัติของโครงการจาก GitHub'),
    ((2,1,0,1), 0, 'commit', 'มินเพิ่มรายงานสแปม แล้วบันทึกเป็น V2 ในเครื่อง',
     'มินเห็น V2 แล้วพลอยเห็นรุ่นไหน', 'มินแก้ไฟล์เดิมแล้วบันทึกรุ่นใหม่ พลอยยังเห็น V1 เช่นเดียวกับ GitHub การ commit ไม่ส่งงานออกจากเครื่อง'),
    ((2,1,0,2), 3, 'push', 'มินส่ง V2 ขึ้น GitHub แต่เครื่องพลอยยังใช้ V1',
     'ตอนนี้ใครมี V2 บ้าง', 'มินกับ GitHub มี V2 แล้ว หยุดตรงนี้ให้ผู้เรียนทายว่าเพื่อนที่ยังไม่มีโครงการกับเพื่อนที่มี V1 จะใช้คำสั่งเดียวกันไหม'),
    ((2,1,2,2), 2, 'clone', 'ก้องเพิ่งเข้าทีม จึงรับโครงการครั้งแรกที่ V2',
     'ทำไมก้องจึงได้ V2 ก่อนพลอย', 'ก้องเพิ่ง clone ตอนที่ GitHub มี V2 แล้ว จึงได้ไฟล์รุ่นล่าสุดพร้อมประวัติ V1 ส่วนพลอยยังไม่ได้รับงานใหม่'),
    ((2,2,2,2), 1, 'pull', 'พลอยอัปเดตจาก V1 เป็น V2 ตอนนี้ทั้งทีมใช้รุ่นเดียวกัน',
     'ถ้ามินส่ง V3 ขึ้น GitHub ทั้งสองคนจะใช้อะไร', 'ทั้งคู่มีโครงการแล้ว จึงใช้ git pull เพื่อรับและรวมงานใหม่ได้ ตัวอย่างนี้ไม่มีใครแก้ไฟล์แยกจากมิน ลองย้อนหนึ่งจังหวะเพื่อเทียบ clone กับ pull'),
]
NOTES = [row[-2:] for row in STEPS]


def primer():
    s = asset('teamArt',0,134,58,355) + asset('teamArt',3,965,58,355)
    s += label(310,460,'Git ในเครื่องมิน',38) + label(1142,460,'GitHub',38)
    s += label(310,517,'เก็บไฟล์และประวัติของงาน',30,MUTED,False)
    s += label(1142,517,'เก็บสำเนาที่ทีมใช้ร่วมกัน',30,MUTED,False)
    for y,d,t in [(190,1,'push  ส่งงาน'),(322,-1,'รับงาน  clone / pull')]:
        end = 728+d*180
        s += label(728,y-26,t,29,TEAL)+line(548,y,908,y)
        for dy in (-14,14):
            s += line(end,y,end-18*d,y+dy)
    s += rect(55,558,1346,75,LIGHT)+label(728,606,'มินแก้ไฟล์ในเครื่องแล้ว เพื่อนจะเห็นงานใหม่เมื่อไร',32,TEAL)
    return svg(s)


def transfer(start,end,version):
    x,y=start
    u,v=end
    length=((u-x)**2+(v-y)**2)**.5
    dx,dy=(u-x)/length,(v-y)/length
    s=line(x,y,u,v,TEAL,5)
    for sign in (-1,1):
        s+=line(u,v,u-17*dx+sign*12*dy,v-17*dy-sign*12*dx,TEAL,5)
    # Keep the moving version upright regardless of direction.
    mx,my=(x+u)/2,(y+v)/2
    return (s+f'<g class="parcel" style="--x:{(x-u)*.36}px;--y:{(y-v)*.36}px">'
            +rect(mx-36,my-22,72,44,NAVY,12)+label(mx,my+9,f'V{version}',26,'white')+'</g>')


def board(i):
    versions,target,cmd,story,*_=STEPS[i]
    s=''
    for j,(x,y,size,name) in enumerate([(217,161,246,'มิน'),(1239,161,246,'พลอย'),(728,250,160,'ก้อง'),(728,-4,176,'GitHub')]):
        s+=asset('teamArt',j,x-size/2,y,size)
        base=444 if j!=3 else 186
        s+=label(x-14,base,name,32,NAVY,True,'end')
        v=versions[j]
        if v:
            shade=TEAL if v==2 else '#365788'
            cls=' class="arrive"' if j==target else ''
            s+=f'<g{cls}>'+rect(x+2,base-35,81,46,shade,23)+label(x+42,base-2,f'V{v}',27,'white')+'</g>'
        else:
            s+=label(x+4,base-2,'ยังว่าง' if j==3 else 'ยังไม่มีไฟล์',23,MUTED,False,'start')
    paths={3:((343,262),(634,114)),1:((822,114),(1113,262))}
    if target==2:
        # Route the first download beside the two centered illustrations.
        s+=transfer((854,176),(854,351),2)
    elif target in paths:
        s+=transfer(*paths[target],versions[target])
    else:
        s+=rect(77,62,280,65,LIGHT)+label(217,105,'บันทึกในเครื่อง',28,TEAL)
        s+=line(217,128,217,150,TEAL,4)
    s+=rect(22,482,1412,78,NAVY)
    s+='<g class="net-command">'+label(188,532,'git '+cmd,34,'#79f3d6')+'</g>'
    s+=line(345,502,345,540,'#617e98',2)+label(884,532,story,30,'white')
    return svg(s)


def demo():
    frames=''.join(f'<div class="net-frame" data-index-case="{i}"{"" if not i else " hidden"}>'+board(i)+'</div>' for i in range(len(STEPS)))
    buttons=''.join(f'<button type="button" data-net="{k}">{v}</button>' for k,v in
                    [('reset','เริ่มใหม่'),('back','← ย้อน'),('play','เล่นอัตโนมัติ'),('next','ถัดไป →')])
    return ('<div class="scene-stage devcases network-demo">'+frames+
            '<div class="net-controls">'+buttons+'<span class="net-count" aria-live="polite"></span></div></div>')


CSS="""
.net-frame[hidden]{display:none}
.net-controls{position:absolute;inset:auto 0 13px;display:flex;align-items:center;justify-content:center;gap:16px}
.net-controls button{border:2px solid #006c63;color:#006c63;background:white;font:600 23px var(--font);border-radius:10px;padding:7px 23px;cursor:pointer}
.net-controls button[data-net=play]{background:#006c63;color:white;width:224px}
.net-controls button:disabled{opacity:.42;cursor:default}
.net-count{font:600 22px var(--font);color:#112948}
@media(prefers-reduced-motion:no-preference){
.network-demo .parcel{animation:passVersion 1.45s ease-in-out both}
.network-demo .arrive{transform-box:fill-box;transform-origin:center;animation:popVersion .55s ease-out both}
.network-demo .net-frame:has(.parcel) .arrive{animation-delay:1.15s}
.network-demo.paused :is(.parcel,.arrive){animation-play-state:paused}
@keyframes passVersion{from{transform:translate(var(--x),var(--y))}to{transform:translate(calc(-1 * var(--x)),calc(-1 * var(--y)))}}
@keyframes popVersion{0%{opacity:.3;transform:scale(.78)}65%{transform:scale(1.12)}100%{transform:scale(1)}}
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
 const last=frames.length-1;
 let at=0,timer=null,active=false,due=0,left=3000;
 function draw(){
   frames.forEach((f,i)=>f.hidden=i!==at);
   btn('back').disabled=at===0;
   btn('next').disabled=at===last;
   btn('play').textContent=timer!==null?'หยุดชั่วคราว':at===last?'เล่นซ้ำ':'เล่นอัตโนมัติ';
   count.textContent=(at+1)+' / '+frames.length;
 }
 function stop(){
   clearTimeout(timer);timer=null;
 }
 function pause(){
   if(timer===null)return;
   left=Math.max(0,due-performance.now());
   stop();stage.classList.add('paused');draw();
 }
 function move(n,auto=false,delay=3000){
   stop();stage.classList.remove('paused');
   at=n;left=3000;
   if(auto&&at<last){
     due=performance.now()+delay;
     timer=setTimeout(()=>move(at+1,true),delay);
   }
   draw();
 }
 stage.advanceCase=delta=>{
   if(at+delta<0||at+delta>last){stop();return false}
   move(at+delta);return true;
 };
 btn('back').onclick=()=>stage.advanceCase(-1);
 btn('next').onclick=()=>stage.advanceCase(1);
 btn('play').onclick=()=>timer===null?move(at===last?0:at,true,left):pause();
 btn('reset').onclick=()=>move(0);
 function sync(){
   const on=slide.classList.contains('active');
   if(on&&!active)move(0,!matchMedia('(prefers-reduced-motion: reduce)').matches);
   active=on;
   if(!on||document.hidden||document.body.classList.contains('ov'))pause();
 }
 const observer=new MutationObserver(sync);
 observer.observe(slide,{attributes:true,attributeFilter:['class']});
 observer.observe(document.body,{attributes:true,attributeFilter:['class']});
 document.addEventListener('visibilitychange',sync);
 draw();sync();
})();
"""
