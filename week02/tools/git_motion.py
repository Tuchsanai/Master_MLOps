"""Manual, reversible demonstrations, one action per click."""
CSS="""
.motion{padding:38px 44px;color:#102743}
.motion .topline{display:flex;align-items:center;gap:25px;height:76px}
.motion .topline b{background:#11294a;color:#8af2db;padding:14px 25px;border-radius:12px;font:27px var(--mono);flex:1}
.motion .topline span{font-size:25px;font-weight:700;color:#126966}
.motion .board{display:flex;justify-content:space-between;margin:42px 0 26px;position:relative}
.motion .box{width:296px;text-align:center;background:white;border-radius:15px;border:3px solid #cad9df;height:234px;padding:16px 4px}
.motion.local .box{width:370px}
.motion h3{font-size:27px;margin:0}
.motion .box small{font-size:22px;color:#516783}
.motion .tile,.motion .moving{display:flex;justify-content:center;align-items:center;font:700 25px/1.4 var(--mono);white-space:pre;text-align:center;background:#eaf1f6;width:252px;height:98px;border-radius:10px;margin:16px auto 0}
.motion .moving{position:absolute;z-index:3;background:#ffdfaa;color:#6b3109;box-shadow:0 7px 18px #12233e33;margin:0}
.motion .box.hit{border-color:#098074;background:#effdfa}
.motion .hit .tile{color:#005c54;background:#c9f5e8}
.motion .say{font-size:29px;line-height:1.5;height:101px;font-weight:600}
.motion .actions{display:flex;align-items:center;gap:16px}
.motion button{border:2px solid #216763;border-radius:10px;color:#135651;background:white;font:600 24px var(--font);padding:9px 22px;cursor:pointer}
.motion button[data-act="next"]{background:#066d65;color:white;min-width:255px}
.motion button:disabled{opacity:.4;cursor:default}
.motion button:focus-visible{outline:4px solid #d58015}
.motion .track{flex:1;display:flex;gap:8px;margin-left:25px}
.motion .track i{flex:1;height:10px;border-radius:7px;background:#c3d1dc}
.motion .track .done{background:#06827b}
"""
def stage(mode):
    return f"""<div class="scene-stage motion {mode}" data-mode="{mode}">
    <div class="topline"><span></span><b></b></div>
    <div class="board"></div>
    <div class="say" aria-live="polite"></div>
    <div class="actions"><button data-act="reset">เริ่มใหม่</button><button data-act="prev">← ย้อนหนึ่งขั้น</button>
    <button data-act="again">↻ เล่นขั้นนี้ซ้ำ</button><button data-act="next">ขั้นถัดไป →</button><div class="track"></div></div></div>"""

JS=r"""
(() => {
 const local=[
  ['เริ่มต้น · rule.txt','บันทึกไฟล์ในเครื่องแล้ว ลองทายว่าค่าใดจะไปอยู่ในพื้นที่เตรียมบันทึกเมื่อเราสั่ง add',['0.50','—','—']],
  ['git add rule.txt','Git คัดลอกเนื้อหาตอนนี้ไปที่ Staging Area ไฟล์ต้นทางยังอยู่ที่เดิม',['0.50','0.50','—'],0,1],
  ['แก้ rule.txt แล้วกด Save','แก้ค่าเป็น 0.70 เฉพาะในไฟล์ ลองทายว่าถ้า commit ตอนนี้เราจะได้ค่าไหน',['0.70','0.50','—'],0,0],
  ['git commit -m "Set threshold to 0.50"','C1 เก็บค่า 0.50 จาก Staging Area ส่วน 0.70 ในไฟล์ยังรอให้เราเลือก',['0.70','0.50','C1 · 0.50'],1,2],
  ['git add rule.txt','เลือกเนื้อหาล่าสุดอีกครั้ง ตอนนี้พร้อมบันทึก 0.70 แล้ว',['0.70','0.70','C1 · 0.50'],0,1],
  ['git commit -m "Raise threshold to 0.70"','C2 เก็บค่าใหม่และชี้กลับไปหา C1 ทั้งสองรุ่นยังอยู่ในเครื่องของเรา',['0.70','0.70','C1 ← C2\n0.70'],1,2]
 ];
 const remote=[
  ['ก่อนส่ง · ตั้ง origin แล้ว','ในเครื่องมีสอง commit ปลายทางยังว่าง ลองสังเกตว่า push เปลี่ยนฝั่งไหน',['0.70','C2 · 0.70','—','—']],
  ['git push -u origin main','ส่งประวัติไป GitHub เมื่อสำเร็จ Git อัปเดต origin/main ในเครื่องให้ชี้ที่ C2 ด้วย',['0.70','C2 · 0.70','C2','C2 · 0.70'],1,3],
  ['เพื่อนแก้เป็น 0.80 แล้ว commit และ push','GitHub มี C3 แล้ว แต่เครื่องเรายังไม่รู้เรื่องนี้ ลองทายว่า fetch จะเปลี่ยนไฟล์ไหม',['0.70','C2 · 0.70','C2','C3 · 0.80'],3,3],
  ['git fetch','รับ C3 เข้ามาในเครื่องและเลื่อน origin/main ส่วน main กับไฟล์ยังอยู่ที่รุ่นเดิม',['0.70','C2 · 0.70','C3','C3 · 0.80'],3,2],
  ['git pull  ·  1/2','ช่วงแรกของ pull คือ fetch อีกครั้ง คราวนี้ไม่มี commit ใหม่ เพราะเราเพิ่งรับ C3 มาแล้ว',['0.70','C2 · 0.70','C3','C3 · 0.80'],2,2],
  ['git pull  ·  2/2','คำสั่งเดิมทำงานต่อแบบ fast-forward เลื่อน main ไป C3 และปรับไฟล์ให้เป็น 0.80',['0.80','C3 · 0.80','C3','C3 · 0.80'],2,1]
 ];
 for(const root of document.querySelectorAll('.motion')){
  const isLocal=root.dataset.mode==='local', steps=isLocal?local:remote;
  const titles=isLocal?[['Working Directory','ไฟล์ที่เปิดแก้'],['Staging Area','เนื้อหาที่เลือก'],['Local Repository','ประวัติในเครื่อง']]:
    [['rule.txt','ไฟล์ในเครื่อง'],['main','สาขาในเครื่อง'],['origin/main','ข้อมูลล่าสุดที่เครื่องรู้'],['GitHub','สาขา main บนเว็บ']];
  const board=root.querySelector('.board');
  board.innerHTML=titles.map(([a,b])=>'<div class="box"><h3>'+a+'</h3><small>'+b+'</small><div class="tile"></div></div>').join('');
  const tiles=[...board.querySelectorAll('.tile')], button=a=>root.querySelector('[data-act="'+a+'"]');
  let i=0,anim=null;
  function paint(vals,to){
   tiles.forEach((t,n)=>{t.textContent=vals[n];t.parentElement.classList.toggle('hit',n===to)});
  }
  function show(n,play){
   if(anim){anim.cancel();anim=null}
   board.querySelector('.moving')?.remove();
   i=n;
   const [cmd,say,vals,from,to]=steps[i];
   root.querySelector('.topline span').textContent='จังหวะ '+(i+1)+' / '+steps.length;
   root.querySelector('.topline b').textContent=cmd;
   root.querySelector('.say').textContent=say;
   root.querySelector('.track').innerHTML=steps.map((_,j)=>'<i class="'+(j<=i?'done':'')+'"></i>').join('');
   button('again').disabled=button('prev').disabled=i===0;
   button('next').disabled=i===steps.length-1;
   button('next').textContent=i===steps.length-1?'ครบทุกขั้นแล้ว':(isLocal?['เลือกไฟล์','แก้ไฟล์','บันทึก C1','เลือกอีกครั้ง','บันทึก C2']:['ส่งงาน','เพื่อนส่งงาน','รับประวัติ','เริ่ม pull','ดูผลของ pull'])[i]+' →';
   if(!play||!i||matchMedia('(prefers-reduced-motion: reduce)').matches){paint(vals,to);return}
   paint(steps[i-1][2],from);
   const token=document.createElement('div');token.className='moving';
   token.textContent=from===to?vals[to]:steps[i-1][2][from];
   board.append(token);
   const x=j=>tiles[j].offsetLeft,y=tiles[from].offsetTop;
   token.style.left=x(from)+'px';token.style.top=y+'px';
   const dx=x(to)-x(from);
   anim=token.animate([{transform:'translate(0,0)'},{transform:'translate('+dx/2+'px,-16px)',offset:.48},{transform:'translate('+dx+'px,0)'}],{duration:1550,easing:'ease-in-out'});
   anim.onfinish=()=>{token.remove();paint(vals,to);anim=null};
  }
  root.step=dir=>{
   if(anim&&dir>0){anim.finish();return true}
   const n=i+dir;if(n<0||n>=steps.length)return false;
   show(n,dir>0);return true;
  };
  root.addEventListener('click',e=>{
   const act=e.target.closest('button')?.dataset.act;
   if(act==='next'||act==='prev')root.step(act==='next'?1:-1);
   if(act==='reset')show(0,false);
   if(act==='again')show(i,true);
  });
  show(0,false);
 }
 for(const [id,d] of [['bn',1],['bp',-1]]){
  document.getElementById(id).addEventListener('click',e=>{
   if(document.querySelector('.slide.active .motion')?.step(d))e.stopImmediatePropagation();
  },true);
 }
 document.addEventListener('keydown',e=>{
  const m=document.querySelector('.slide.active .motion');
  if(!m||document.querySelector('body.ov,#lb.on')||e.ctrlKey||e.altKey||e.metaKey)return;
  if((e.key==='Enter'||e.key===' ')&&e.target.closest?.('.motion button,#notesHide,#notesToggle')){e.stopImmediatePropagation();return}
  const d=['ArrowRight','PageDown',' ','Enter'].includes(e.key)?1:['ArrowLeft','PageUp','Backspace'].includes(e.key)?-1:0;
  if(!d)return;
  if(e.repeat||m.step(d)){e.stopImmediatePropagation();e.preventDefault()}
 },true);
})();
"""
