"""Two developers, one file, four questions. The teacher chooses when to reveal each answer."""
from git_intro import divider,label,rect,line,svg,TEAL,NAVY,AMBER,MUTED,LIGHT

ART='dev-cases'
CASES=[
 ('เลือกรุ่นไม่ถูก','มีไฟล์ชื่อ final หลายชุด','จะเลือกรุ่นที่ใช้เมื่อวานอย่างไร',
  'รุ่นไหนกรองสแปมได้ 80 ฉบับ',
  ['มินเจอ train.py, train_final.py และ train_final2.py','ชื่อ final บอกไม่ได้ว่ารุ่นไหนใช้ทำรายงาน'],
  'คราวหน้าต้องจดอะไรคู่กับผลที่รายงาน',
  'commit  ·  บันทึกรุ่นพร้อมรหัส',
  ['Git เรียกรุ่นที่บันทึกว่า commit แต่ละรุ่นมีรหัสของตัวเอง','มินจดรหัสไว้ในรายงาน จึงเปิดโค้ดรุ่นที่ใช้จริงได้'],
  'รู้ว่ารายงานนี้ใช้โค้ดรุ่นไหน','จดรหัส commit คู่กับผลที่รายงาน'),
 ('แก้ทับงานเพื่อน','สองคนแก้ไฟล์เดียวกัน','คนส่งทีหลังทับงานเพื่อน',
  'ทำไมโค้ดของพลอยหายไป',
  ['พลอยเพิ่มการตรวจข้อมูล มินแก้เกณฑ์ในไฟล์เดียวกัน','มินส่งไฟล์ของตัวเองไปทับ ส่วนตรวจข้อมูลจึงหาย'],
  'จะเก็บงานของทั้งสองคนไว้ในไฟล์เดียวกันได้อย่างไร',
  'branch และ merge  ·  แยกงานแล้วรวมกัน',
  ['แต่ละคนทำงานในสาขาของตน แล้วนำการแก้มารวมกัน','ถ้าแก้ชนกัน Git จะแจ้งให้ทีมเลือกว่าจะเก็บส่วนไหน'],
  'รวมงานของคนสองคน','แยกสาขาแล้วตรวจส่วนที่แก้ชนกันตอนรวมงาน'),
 ('หาต้นเหตุไม่เจอ','ผลลัพธ์เปลี่ยนไป','ใครแก้บรรทัดไหน เมื่อไร',
  'ใช้เมลชุดเดิม แต่กรองสแปมได้น้อยลง',
  ['สแปม 100 ฉบับ เคยกรองได้ 80 ตอนนี้เหลือ 8','พลอยอยากรู้ว่าระหว่างสองรุ่น โค้ดเปลี่ยนตรงไหน'],
  'จะเริ่มตรวจตรงไหน ถ้าไม่อยากอ่านโค้ดใหม่ทั้งไฟล์',
  'log และ diff  ·  ดูประวัติแล้วเทียบโค้ด',
  ['เปิดประวัติเพื่อดูผู้เขียนและเวลาของแต่ละรุ่น','มินเปลี่ยนเกณฑ์กรองสแปมจาก 0.50 เป็น 0.95'],
  'ตามหาจุดที่ทำให้ผลเปลี่ยน','ดูประวัติแล้วเปรียบเทียบบรรทัดที่แก้'),
 ('อยากย้อนแค่บางส่วน','รุ่นใหม่มีข้อผิดพลาด','จะย้อนเฉพาะส่วนที่ผิดได้ไหม',
  'จะแก้กลับโดยไม่ทิ้งงานเพื่อนได้ไหม',
  ['มินปรับเกณฑ์ในรุ่น 2 พลอยเพิ่มรายงานในรุ่น 3','ถ้าเอาไฟล์เก่ามาทับทั้งไฟล์ งานของพลอยอาจหายไปด้วย'],
  'ถ้าจะย้อนเฉพาะเกณฑ์ที่มินแก้ ควรเลือกย้อนรุ่นไหน',
  'revert  ·  ย้อนผลของการแก้ที่เลือก',
  ['ใช้ revert ย้อนผลของรุ่น 2 ได้รุ่น 4 ที่ใช้เกณฑ์เดิม','ตรวจว่างานรุ่น 3 ยังอยู่ แล้วทดสอบรายงานอีกครั้ง'],
  'ย้อนการแก้ที่ทำให้โปรแกรมพัง','สร้างรุ่นใหม่ที่ย้อนผลของ commit ที่เลือก')
]

def art(i,x,y,size):
    # Quadrants of a single illustration sheet. Keep the original at full resolution.
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{475*(i%2)} {500*(i//2)} {475 if i%2==0 else 525} 500" overflow="hidden">'
            f'<image data-asset="{ART}" width="1000" height="1000" preserveAspectRatio="none"/></svg>')

def attachment_example():
    art='<image data-asset="chatFiles" x="30" y="47" width="818" height="548"><title>ไฟล์ Python ที่ส่งกันในแชต ได้แก่ train.py, train_final.py และ train_final2.py</title></image>'
    def txt(y,text,size=31,c=NAVY,b=True):
        return label(919,y,text,size,c,b,'start')
    return svg(art+line(883,68,883,580,'#dce7e9',2)
        +txt(120,'กรองได้ 80 ฉบับ วันนี้เหลือ 8',37,TEAL)
        +txt(199,'มินกับพลอยส่งไฟล์ Python (.py)',29,NAVY,False)
        +txt(248,'ให้กันในแชต ทุกครั้งที่แก้โค้ด',29,NAVY,False)
        +txt(297,'ก็เปลี่ยนชื่อแล้วส่งไฟล์ใหม่',29,NAVY,False)
        +rect(907,359,518,180,'#fff3df')
        +label(1166,414,'ถ้ามีแค่ชื่อไฟล์',27,AMBER)
        +label(1166,482,'มั่นใจได้ไหมว่าไฟล์ไหนให้ผลเดิม',30))

def overview():
    body=''
    for i,c in enumerate(CASES):
        x=182+364*i
        if i:body+=line(x-182,38,x-182,552,'#dce7e9',2)
        body+=label(x,62,'0'+str(i+1),31,TEAL)
        body+=art(i,x-157,82,314)
        body+=label(x,445,c[0],32)
        body+=label(x,499,c[1],26,MUTED,False)+label(x,540,c[2],23,MUTED,False)
    body+=rect(42,570,1372,62,NAVY)+label(728,611,'ถ้าได้ไฟล์ล่าสุดจากเพื่อนเพียงไฟล์เดียว เราจะรู้ไหมว่าใครแก้อะไรไปบ้าง',28,'white')
    return svg(body)

def story(i,reveal):
    c=CASES[i]
    body=art(i,22,32,490)
    def left(y,t,n,color=NAVY,bold=True):
        return label(560,y,t,n,color,bold,'start')
    body+=left(70,f'ปัญหาที่ {i+1} จาก 4',27,TEAL)+left(149,c[3],40)
    body+=left(221,c[4][0],29,NAVY,False)+left(270,c[4][1],29,NAVY,False)
    if reveal:
        body+=rect(534,318,891,206,LIGHT)+left(371,c[6],31,TEAL)
        body+=left(432,c[7][0],28,NAVY,False)+left(478,c[7][1],28,NAVY,False)
    else:
        body+=rect(534,318,891,206,'#fff3df')+left(388,'ลองตอบก่อน',29,AMBER)+left(458,c[5],29)
    return svg(body)

VERSIONS = [
    ('09:00', 'มิน', 'ตั้งเกณฑ์ไว้ที่ 0.50', 'ถ้าเพิ่มเกณฑ์เป็น 0.95 ตัวกรองจะจับสแปมได้มากขึ้นหรือน้อยลง'),
    ('09:20', 'มิน', 'เพิ่มเกณฑ์เป็น 0.95', 'อีเมลที่ได้คะแนน 0.82 เคยถูกกรอง ตอนนี้หลุดเข้ากล่องรับแล้ว เพราะอะไร'),
    ('09:45', 'พลอย', 'เพิ่มรายงานสแปมที่หลุด', 'ถ้าเอาไฟล์รุ่น 1 มาทับทั้งไฟล์ เราจะเสียโค้ดบรรทัดไหนของพลอย'),
    ('10:00', 'มิน', 'ย้อนการแก้ของรุ่น 2', 'มินใช้ git revert ย้อนรุ่น 2 จึงกรองสแปมเพิ่มได้อีก 72 ฉบับ และยังมีรายงานของพลอย'),
]

# Fixed simulated predict_proba output for the spam class, shared by all four commits.
SPAM_SCORES = tuple(round(.985 - rank * .005, 3) if rank < 80 else .32
                    for rank in ((i * 37 + 17) % 100 for i in range(100)))

def summary(step):
    def left(x,y,t,n,c=NAVY,b=True):
        return label(x,y,t,n,c,b,'start')
    body=line(188,80,1268,80,'#cddde3',6)
    if step:
        body+=line(188,80,188+360*step,80,TEAL,6)
    for j,(time,author,action,_) in enumerate(VERSIONS):
        x=188+j*360
        active=j==step
        color=(AMBER if j in (1,2) else TEAL) if active else (NAVY if j<step else MUTED)
        body+=label(x,35,time+'  ·  '+author,27,color)
        if active:
            body+=f'<circle cx="{x}" cy="80" r="34" fill="{color}" opacity=".15"/>'
        body+=f'<circle cx="{x}" cy="80" r="25" fill="{color if j<=step else "#e4edf1"}"/>'
        body+=label(x,89,str(j+1),26,'white' if j<=step else MUTED)
        body+=label(x,148,action if j<=step else f'รุ่น {j+1}',27,color,active)

    strict=step in (1,2)
    limit=.95 if strict else .50
    caught=sum(score>=limit for score in SPAM_SCORES)
    mint,coral,ink='#55f1cd','#ff896e','#09192f'
    accent=coral if strict else mint
    body+=rect(14,178,1428,382,ink,23)
    body+=line(750,207,750,531,'#284360',2)
    body+=left(53,235,'train.py',34,'white')+label(702,233,f'รุ่น {step+1}  /  4',25,accent,True,'end')
    body+=line(50,259,708,259,'#284360',2)
    code=['p = model.predict_proba(X)[:, 1]',
          f'threshold = {limit:.2f}',
          'spam = p >= threshold',
          'print("Blocked:", spam.sum())']
    if step>=2:
        code.append('print("Missed:", (~spam).sum())')
    for k,t in enumerate(code):
        y=312+52*k
        hot=k==(4 if step==2 else 1)
        if hot:
            body+=rect(40,y-35,677,48,'#532c34' if step==1 else '#104552',8)
            body+=rect(40,y-35,6,48,coral if step==1 else mint,3)
        body+=left(64,y,str(k+1),23,'#9eb8d3',False)
        body+='<g font-family="Consolas, monospace">'+left(110,y,t,29,coral if hot and step==1 else mint if hot else '#f6faff',hot)+'</g>'
    body+=left(802,232,'ชุดทดสอบจำลอง  ·  สแปม 100 ฉบับ',28,'white')
    for i,score in enumerate(SPAM_SCORES):
        x,y=802+i%20*30,262+i//20*29
        blocked=score>=limit
        fill=mint if blocked else coral
        changed=.50<=score<.95 and step in (1,3)
        cls=f' class="mail-flip" style="animation-delay:{(i%20)*22}ms"' if changed else ''
        body+=f'<g transform="translate({x} {y})"><g{cls}>'+rect(0,0,24,18,fill,3)
        body+='<path d="M1 2L12 10L23 2" fill="none" stroke="#09192f" stroke-width="2"/>'
        if blocked:
            body+=line(5,14,19,14,ink,2)
        body+='</g></g>'
    body+=left(800,446,'กรองได้',25,mint)+left(1098,446,'หลุดเข้ากล่องรับ',25,coral)
    body+=left(798,527,str(caught),78,mint)+left(1096,527,str(100-caught),78,coral)
    if step>=2:
        body+=left(1201,513,f'Missed: {100-caught}',24,'white')
    body+=label(728,623,VERSIONS[step][3],30,NAVY)
    return svg(body)

def opening(reg,content,group):
    path='git-dev-cases.png'
    reg.register(ART,path,max_width=1800,is_ai=True)
    reg.mark_used(ART)
    reg.register('chatFiles','git-chat-files.png',max_width=1600,is_ai=True)
    reg.mark_used('chatFiles')
    opening_frames=('<div class="dev-frame" data-index-case="0">'+attachment_example()+'</div>'
                    '<div class="dev-frame" data-index-case="1" hidden>'+overview()+'</div>')
    def slide(key,title,stage,cap,images):
        return content(key,group,'กรณีศึกษา',group,title,
            '<div class="scene-stage devcases">'+stage+'</div>',cap,
            no_zoom=True,images=images,l_ref='Intro · Development cases')
    frames=''.join(f'<div class="dev-frame" data-index-case="{j}"{"" if j==0 else " hidden"}>'+story(j//2,j%2)+'</div>' for j in range(8))
    buttons='<div class="dev-controls"><button data-case-action="reset">เริ่มใหม่</button><button data-case-action="back" disabled>← ย้อนกลับ</button><button data-case-action="next">ดูว่า Git ช่วยอย่างไร →</button><span aria-live="polite">ปัญหา 1 / 4</span></div>'
    return [
      slide('Iproblems','สามไฟล์ในแชต รุ่นไหนกรองสแปมได้ 80 ฉบับ',opening_frames,
        '<button type="button" id="fileSwap">ดู 4 ปัญหา →</button> <span id="fileCue" aria-live="polite">กด → เพื่อดูปัญหาที่ตามมา เมื่อทีมเก็บไฟล์หลายรุ่นไว้ในแชต</span>',['git-chat-files.png',path]),
      slide('Icases','Git ช่วยมินกับพลอยตามหาสาเหตุและแก้งานได้อย่างไร',frames+buttons,
        'กด → เพื่อดูคำตอบ แล้วกดอีกครั้งเพื่อไปปัญหาถัดไป • กด ← เพื่อย้อนดูทีละจังหวะ',[path]),
      slide('Ivcs','แก้โค้ดบรรทัดเดียว สแปมหลุดเพิ่มกี่ฉบับ',
        ''.join(f'<div class="dev-frame" data-index-case="{j}"{"" if j==0 else " hidden"}>'+summary(j)+'</div>' for j in range(4))
        +'<div class="dev-frame intro-break" data-index-case="4" hidden>'+divider()+'</div>',
        '<span id="sectionCue">แต่ละจุดคือรุ่นที่ทีมบันทึกไว้ใน Git (commit) • กด → ดูรุ่นถัดไป หรือ ← ย้อนดูโค้ด</span>', ['git-divider-intro.png'])]

CSS="""
.net-frame[hidden]{display:none}
.net-controls{position:absolute;inset:auto 0 2px;display:flex;align-items:center;justify-content:center;gap:18px}
.net-controls button{border:1px solid #006c63;color:#006c63;background:white;font:600 22px var(--font);border-radius:9px;padding:4px 22px;cursor:pointer}
.net-controls button[data-net=play]{width:210px;background:#006c63;color:white}
.net-controls button:disabled{opacity:.42;cursor:default}
.net-count{font:600 22px var(--font);color:#112948}
@media(prefers-reduced-motion:no-preference){
.network-demo .packet{animation:transfer 1.55s ease-in-out both}
.network-demo .to-left{--dx:-108px}
.network-demo .to-right{--dx:108px}
.network-demo.paused .packet{animation-play-state:paused}
@keyframes transfer{0%{transform:translateX(calc(-1 * var(--dx)))}100%{transform:translateX(var(--dx))}}
}

[data-id="Ivcs"].break-open .stage-wrap {inset:0;width:1600px;height:900px;z-index:9}
[data-id="Ivcs"].break-open .devcases {width:1600px;height:900px;border-radius:0}
[data-id="Ivcs"].break-open .hd,[data-id="Ivcs"].break-open .caption-box{visibility:hidden}
.intro-break svg {display:block}
@media (prefers-reduced-motion:no-preference){
  [data-id="Ivcs"] .dev-frame:not([hidden]) {animation:historyReveal .25s ease-out}
  .mail-flip {transform-box:fill-box;transform-origin:center;animation:mailFlip .32s ease-out backwards}
  @keyframes mailFlip {from{transform:scaleY(.05);opacity:.25}to{transform:scaleY(1);opacity:1}}
  @keyframes historyReveal {from{opacity:.45;transform:translateX(9px)}to{opacity:1;transform:none}}
}

.devcases {background:white}
#fileSwap{border:0;border-radius:9px;background:#006c63;color:white;font:600 22px var(--font);padding:8px 20px;margin-right:14px;cursor:pointer}
#fileSwap:hover{background:#084c4b}
.devcases > svg,.dev-frame > svg {display:block}
.dev-frame[hidden]{display:none}
.dev-controls{position:absolute;left:55px;right:55px;bottom:26px;border-top:2px solid #dce7e9;padding-top:19px;display:flex;gap:18px;align-items:center}
.dev-controls button{border-radius:10px;border:2px solid #08786e;background:white;color:#00665b;padding:9px 24px;font:600 24px var(--font);cursor:pointer}
.dev-controls button:last-of-type{background:#006c63;color:white;min-width:330px}
.dev-controls button:disabled{opacity:.4;cursor:default}
.dev-controls span{margin-left:auto;color:#345069;font-size:24px;font-weight:600}
"""
JS="""
(() => {
 for(const stage of document.querySelectorAll('.network-demo')){
   const slide=stage.closest('.slide');
   const frames=Array.from(stage.querySelectorAll('.net-frame'));
   const btn=k=>stage.querySelector('[data-net="'+k+'"]');
   const count=stage.querySelector('.net-count');
   let at=0,timer=null,active=false,done=false,remaining=2000,due=0;
   function render(){
     frames.forEach((f,i)=>f.hidden=i!==at);
     btn('back').disabled=at===0;
     btn('next').disabled=at===4;
     btn('play').textContent=timer!==null?'หยุดชั่วคราว':done?'เล่นซ้ำ':'เล่นต่อ';
     count.textContent=(at+1)+' / 5';
   }
   function stop(){
     if(timer!==null)remaining=Math.max(0,due-performance.now());
     clearTimeout(timer);timer=null;
     stage.classList.add('paused');
   }
   function schedule(){
     due=performance.now()+remaining;
     timer=setTimeout(()=>{
       timer=null;
       remaining=2000;
       if(at===4){done=true;stop()}
       else{at++;schedule()}
       render();
     },remaining);
   }
   function play(reset=false){
     stop();
     if(done||reset){at=0;remaining=2000;done=false}
     stage.classList.remove('paused');
     schedule();
     render();
   }
   function sync(){
     const on=slide.classList.contains('active');
     if(on!==active){
       active=on;stop();at=0;done=false;remaining=2000;
       if(on&&!matchMedia('(prefers-reduced-motion: reduce)').matches)play();
       else render();
     }
     if(on&&(document.hidden||document.body.classList.contains('ov'))){stop();render()}
   }
   const observer=new MutationObserver(sync);
   observer.observe(slide,{attributes:true,attributeFilter:['class']});
   observer.observe(document.body,{attributes:true,attributeFilter:['class']});
   document.addEventListener('visibilitychange',sync);
   stage.advanceCase=delta=>{
     stop();
     const n=at+delta;
     if(n<0||n>4){render();return false}
     at=n;done=false;remaining=2000;render();return true;
   };
   btn('back').onclick=()=>stage.advanceCase(-1);
   btn('next').onclick=()=>stage.advanceCase(1);
   btn('play').onclick=()=>{if(timer===null)play();else{stop();render()}};
   btn('reset').onclick=()=>play(true);
   render();sync();
 }
})();

(() => {
 document.querySelectorAll('.scene-stage image[data-asset]').forEach(el => el.setAttribute('href',IMG_ASSETS[el.dataset.asset]));
 const bridge=document.querySelector('[data-id="Ivcs"]');
 if(bridge){
   const frames=bridge.querySelectorAll('.dev-frame');
   const cue=document.getElementById('sectionCue');
   const text=cue.textContent;
   let at=0;
   const end=frames.length-1;
   function selectVersion(n){
     at=n;
     bridge.classList.toggle('break-open',n===end);
     frames.forEach((frame,i)=>frame.hidden=i!==n);
     cue.textContent=n===end?'จุดกำเนิดของ Git':n===end-1?'ทั้ง 4 รุ่นยังอยู่ในประวัติของ Git • กด → ไปที่จุดกำเนิดของ Git':text;
   }
   bridge.setDivider=visible=>selectVersion(visible?end:0);
   bridge.querySelector('.devcases').advanceCase=delta=>{
     if(at+delta<0||at+delta>end)return false;
     selectVersion(at+delta);return true;
   };
 }
 const chat=document.querySelector('[data-id="Iproblems"] .devcases');
 if(chat){
   const frames=chat.querySelectorAll('.dev-frame');
   const swap=document.getElementById('fileSwap');
   const cue=document.getElementById('fileCue');
   const initial=cue.textContent;
   let at=0;
   function selectFrame(n){
     at=n;
     frames.forEach((frame,i)=>frame.hidden=i!==n);
     swap.textContent=n?'← ดูไฟล์แนบอีกครั้ง':'ดู 4 ปัญหา →';
     cue.textContent=n?'กด ← เพื่อย้อนดูแชต หรือกด → เพื่อดูตัวอย่างทีละข้อ':initial;
   }
   swap.onclick=()=>selectFrame(1-at);
   chat.advanceCase=delta=>{
     if(at+delta<0||at+delta>1)return false;
     selectFrame(at+delta);return true;
   };
 }
 const stage=document.querySelector('[data-id="Icases"] .devcases');
 if(!stage)return;
 const frames=Array.from(stage.querySelectorAll('.dev-frame'));
 const button=a=>stage.querySelector('[data-case-action="'+a+'"]');
 let index=0;
 function show(n){
    index=n;
    frames.forEach((f,j)=>f.hidden=j!==index);
    const answer=index%2===1;
    button('back').disabled=index===0;
    button('next').textContent=!answer?'ดูว่า Git ช่วยอย่างไร →':index===7?'สรุปทั้ง 4 ข้อ →':'ปัญหาถัดไป →';
    stage.querySelector('[aria-live]').textContent='ปัญหา '+(Math.floor(index/2)+1)+' / 4 · '+(answer?'คำตอบ':'คำถาม');
 }
 stage.advanceCase=delta=>{
    const n=index+delta;
    if(n<0||n>=frames.length)return false;
    show(n);return true;
 };
 button('reset').onclick=()=>show(0);
 button('back').onclick=()=>stage.advanceCase(-1);
 button('next').onclick=()=>{if(!stage.advanceCase(1))document.getElementById('bn').click()};
 show(0);
})();
"""
