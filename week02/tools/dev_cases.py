"""Two developers, one file, four questions. The teacher chooses when to reveal each answer."""
from git_intro import divider,label,rect,line,svg,TEAL,NAVY,AMBER,MUTED,LIGHT

ART='dev-cases'
CASES=[
 ('เลือกรุ่นไม่ถูก','มีไฟล์ชื่อ final หลายชุด','จะเลือกรุ่นที่ใช้เมื่อวานอย่างไร',
  'จะหารุ่นที่ให้คะแนน 80 ได้อย่างไร',
  ['มินเจอ train.py, train_final.py และ train_final2.py','ชื่อ final บอกไม่ได้ว่ารุ่นไหนใช้ทำรายงาน'],
  'คราวหน้าต้องจดอะไรคู่กับผลที่รายงาน',
  'commit  ·  บันทึกรุ่นพร้อมรหัส',
  ['Git เรียกรุ่นที่บันทึกว่า commit แต่ละรุ่นมีรหัสของตัวเอง','มินจดรหัสไว้ในรายงาน จึงเปิดโค้ดรุ่นที่ใช้จริงได้'],
  'รู้ว่ารายงานนี้ใช้โค้ดรุ่นไหน','จดรหัส commit คู่กับผลที่รายงาน'),
 ('แก้ทับงานเพื่อน','สองคนแก้ไฟล์เดียวกัน','คนส่งทีหลังทับงานเพื่อน',
  'ทำไมโค้ดของพลอยหายไป',
  ['พลอยเพิ่มการตรวจข้อมูล มินแก้สูตรในไฟล์เดียวกัน','มินส่งไฟล์ของตัวเองไปทับ ส่วนตรวจข้อมูลจึงหาย'],
  'จะเก็บงานของทั้งสองคนไว้ในไฟล์เดียวกันได้อย่างไร',
  'branch และ merge  ·  แยกงานแล้วรวมกัน',
  ['แต่ละคนทำงานในสาขาของตน แล้วนำการแก้มารวมกัน','ถ้าแก้ชนกัน Git จะแจ้งให้ทีมเลือกว่าจะเก็บส่วนไหน'],
  'รวมงานของคนสองคน','แยกสาขาแล้วตรวจส่วนที่แก้ชนกันตอนรวมงาน'),
 ('หาต้นเหตุไม่เจอ','ผลลัพธ์เปลี่ยนไป','ใครแก้บรรทัดไหน เมื่อไร',
  'คะแนนเปลี่ยนทั้งที่ใช้ข้อมูลเดิม',
  ['ทีมใช้ข้อมูลเดิม แต่คะแนนลดจาก 80 เหลือ 8','พลอยอยากรู้ว่าระหว่างสองรุ่น สูตรเปลี่ยนตรงไหน'],
  'จะเริ่มตรวจตรงไหน ถ้าไม่อยากอ่านโค้ดใหม่ทั้งไฟล์',
  'log และ diff  ·  ดูประวัติแล้วเทียบโค้ด',
  ['เปิดประวัติเพื่อดูผู้เขียนและเวลาของแต่ละรุ่น','พอเทียบสองรุ่นจึงเห็นว่าตัวหารเปลี่ยนจาก 10 เป็น 100'],
  'ตามหาจุดที่ทำให้ผลเปลี่ยน','ดูประวัติแล้วเปรียบเทียบบรรทัดที่แก้'),
 ('อยากย้อนแค่บางส่วน','รุ่นใหม่มีข้อผิดพลาด','จะย้อนเฉพาะส่วนที่ผิดได้ไหม',
  'จะแก้กลับโดยไม่ทิ้งงานเพื่อนได้ไหม',
  ['มินเปลี่ยนตัวหารในรุ่น 2 พลอยเพิ่มรายงานในรุ่น 3','ถ้าเอาไฟล์เก่ามาทับทั้งไฟล์ งานของพลอยอาจหายไปด้วย'],
  'ถ้าจะย้อนเฉพาะสูตรที่ผิด ควรเลือกย้อนรุ่นไหน',
  'revert  ·  ย้อนผลของการแก้ที่เลือก',
  ['ใช้ revert ย้อนผลของรุ่น 2 ได้รุ่น 4 ที่ใช้สูตรเดิม','ตรวจว่างานรุ่น 3 ยังอยู่ แล้วทดสอบรายงานอีกครั้ง'],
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
        +txt(120,'เมื่อวานได้ 80 วันนี้ได้ 8',37,TEAL)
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

def summary():
    body=label(728,67,'ประวัติของ train.py ใน Git',38)
    body+=line(180,213,1275,213,'#aec7c8',6)
    changes=[('รุ่น 1','สูตรเดิม','800 ÷ 10','คะแนน 80'),
             ('รุ่น 2','มินเปลี่ยนตัวหาร','800 ÷ 100','คะแนน 8'),
             ('รุ่น 3','พลอยเพิ่มรายงาน','800 ÷ 100','คะแนน 8 + รายงาน'),
             ('รุ่น 4','ทีมย้อนผลของรุ่น 2','800 ÷ 10','คะแนน 80 + รายงาน')]
    for i,(n,a,b,c) in enumerate(changes):
        x=188+360*i
        color=[NAVY,AMBER,NAVY,TEAL][i]
        body+=label(x,157,n,31,color)+f'<circle cx="{x}" cy="213" r="22" fill="{color}"/>'
        body+=label(x,302,a,29)+label(x,370,b,35,color)+label(x,440,c,27,color,False)
    body+=rect(43,501,1370,109,LIGHT)+label(728,569,'ได้คะแนน 80 กลับมา และยังเก็บรายงานของพลอยไว้ได้',35,TEAL)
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
      slide('Iproblems','สามไฟล์ในแชต รุ่นไหนให้คะแนน 80 เมื่อวาน',opening_frames,
        '<button type="button" id="fileSwap">ดู 4 ปัญหา →</button> <span id="fileCue" aria-live="polite">กด → เพื่อดูปัญหาที่ตามมา เมื่อทีมเก็บไฟล์หลายรุ่นไว้ในแชต</span>',['git-chat-files.png',path]),
      slide('Icases','Git ช่วยมินกับพลอยตามหาสาเหตุและแก้งานได้อย่างไร',frames+buttons,
        'กด → เพื่อดูคำตอบ แล้วกดอีกครั้งเพื่อไปปัญหาถัดไป • กด ← เพื่อย้อนดูทีละจังหวะ',[path]),
      slide('Ivcs','ไฟล์ชื่อเดิม แต่ประวัติบอกได้ว่าแต่ละรุ่นเปลี่ยนอะไร','<div class="dev-frame" data-index-case="0">'+summary()+'</div><div class="dev-frame intro-break" data-index-case="1" hidden>'+divider()+'</div>',
        '<span id="sectionCue">Git เป็นระบบควบคุมเวอร์ชัน (Version Control System หรือ VCS) ที่เก็บประวัติการแก้ไขของทีม</span>',['git-divider-intro.png'])]

CSS="""
[data-id="Ivcs"].break-open .stage-wrap {inset:0;width:1600px;height:900px;z-index:9}
[data-id="Ivcs"].break-open .devcases {width:1600px;height:900px;border-radius:0}
[data-id="Ivcs"].break-open .hd,[data-id="Ivcs"].break-open .caption-box{visibility:hidden}
.intro-break svg {display:block}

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
 document.querySelectorAll('.scene-stage image[data-asset]').forEach(el => el.setAttribute('href',IMG_ASSETS[el.dataset.asset]));
 const bridge=document.querySelector('[data-id="Ivcs"]');
 if(bridge){
   const frames=bridge.querySelectorAll('.dev-frame');
   const cue=document.getElementById('sectionCue');
   const text=cue.textContent;
   bridge.setDivider=visible=>{
     bridge.classList.toggle('break-open',visible);
     frames[0].hidden=visible;frames[1].hidden=!visible;
     cue.textContent=visible?'จุดกำเนิดของ Git':text;
   };
   bridge.querySelector('.devcases').advanceCase=delta=>{
     const visible=bridge.classList.contains('break-open');
     if((delta>0)===visible)return false;
     bridge.setDivider(!visible);return true;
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
