import json
from pathlib import Path

STEPS={
'Icentral':[
('รุ่นก่อน ๆ อยู่ที่ไหน','SVN 1.0 เปิดตัวในปี 2004 เป็นตัวอย่างระบบรวมศูนย์ที่มีมาก่อน Git ปีนี้เป็นปีของ SVN 1.0 เท่านั้น มินและพลอยใช้ svn checkout รับสำเนาสำหรับแก้ไข ส่วนเซิร์ฟเวอร์เก็บคลังประวัติ V1 และ V2'),
('ถ้าติดต่อเซิร์ฟเวอร์ไม่ได้ ยังทำงานอะไรได้','มินแก้ train.py และกด Save ได้ ในโฟลเดอร์ .svn มีข้อมูลกำกับและสำเนาฐานไว้เทียบการแก้ไข จึงดูความต่างกับฐานได้แม้ออฟไลน์ แต่ไม่มีประวัติครบทั้งคลัง'),
('กด Save แล้วทำไมยังไม่มี V3','svn commit ต้องติดต่อคลังกลาง เมื่อขาดการเชื่อมต่อจึงส่งไม่สำเร็จ งานที่แก้ยังอยู่ในเครื่องมิน ให้ชี้ว่าจุด V3 ยังไม่เกิดขึ้นที่ใด'),
('ต่อเน็ตแล้ว V3 เกิดเองไหม','มินต้องสั่ง svn commit ใหม่ เมื่อเซิร์ฟเวอร์รับการเปลี่ยนแปลงสำเร็จจึงเกิดรุ่นใหม่ในคลังกลาง เรียก V3 เพื่อสอน ใน SVN ใช้เลข revision เช่น r3'),
('พลอยได้ไฟล์ใหม่พร้อมมินหรือยัง','พลอยต้องใช้ svn update เพื่อรับการเปลี่ยนแปลงจากคลังกลาง ในตัวอย่างนี้พลอยไม่มีงานที่แก้ค้างไว้ ลองถามว่าถ้าอยากสร้างรุ่นตอนออฟไลน์จะทำอย่างไร')],
'Idist':[
('git clone ให้อะไรเพิ่มจากไฟล์งาน','Git ออกแบบให้กระจายตั้งแต่ปี 2005 ตัวอย่างนี้ทั้งคู่ใช้ git clone แบบปกติจาก GitHub จึงได้ไฟล์งานและประวัติในโฟลเดอร์ซ่อน .git ของตัวเอง GitHub เป็นจุดแลกงานที่ทีมเลือกใช้ การโคลนแบบตื้นอาจมีประวัติจำกัด'),
('เมื่อออฟไลน์ ประวัติหายไปไหม','ทั้งสองคนยังเปิดดูประวัติเดิมได้ มินแก้ train.py แล้วกด Save จากนั้นใช้ git add train.py เลือกเนื้อหาที่จะบันทึก ประวัติยังจบที่ V2'),
('ใครเห็น V3 ก่อน','มินสั่ง git commit -m "Adjust spam threshold" ทำให้เกิด commit ใหม่ใน .git ของมินเท่านั้น เทียบกับ SVN ที่ต้องส่งถึงคลังกลางก่อน V1 ถึง V3 เป็นชื่อสมมติแทนรหัส commit'),
('เชื่อมต่ออีกครั้งแล้วเพื่อนเห็น V3 ทันทีไหม','มินใช้ git push ส่งสิ่งที่ปลายทางยังไม่มีไปอัปเดตสาขาบน GitHub เมื่อสำเร็จผู้มีสิทธิ์เปิดดู V3 บนเว็บได้ ส่วนพลอยยังมี V2 ในเครื่อง'),
('พลอยต้อง clone ซ้ำไหม','ใช้ git pull เพื่อดึงและรวมงานเข้ากับสาขาที่กำลังใช้ สมมติว่าพลอยไม่มีการแก้แยก จึงเลื่อนไป V3 ได้เลย หน้าถัดไปจะย้อนกลับไปดูช่วงก่อน push ทีละภาพ')],

'Ivcs':[
('เกณฑ์ 0.50 หมายความว่าอะไร','เราลองกรองอีเมลที่รู้ว่าเป็นสแปม 100 ฉบับ สมมติว่าโมเดลที่ฝึกแล้วให้คะแนนสแปมในคอลัมน์ที่สอง คะแนนตั้งแต่ 0.50 ขึ้นไปจะถูกกรอง สีเขียวคือกรองได้ สีส้มคือหลุด จุดบนเส้นเวลาเป็น commit ของไฟล์เดิม ลองให้ห้องทายผลก่อนกดต่อ'),
('ทำไมเปลี่ยนเลขเดียวแล้วสแปมหลุดเพิ่ม 72 ฉบับ','ลองเทียบ 0.82 กับเกณฑ์ทั้งสอง ในข้อมูลจำลองนี้มี 72 ฉบับที่ได้คะแนนตั้งแต่ 0.50 แต่ต่ำกว่า 0.95 จึงเปลี่ยนกลุ่มเมื่อมินแก้บรรทัด 2 ทั้งโมเดลและชุดทดสอบยังเหมือนเดิม'),
('จะเอาเกณฑ์เดิมกลับมาโดยเก็บรายงานไว้ได้อย่างไร','พลอยเพิ่มบรรทัด 5 เพื่อนับฉบับที่หลุดโดยตรง สังเกตว่าแผงภาพด้านขวาแสดงผลจำลองทุกครั้ง ส่วนข้อความ Missed เพิ่งมาจากโค้ดของพลอย ถ้าทับด้วยไฟล์รุ่น 1 บรรทัดนี้จะหายไป'),
('ทำไมรุ่น 4 กรองได้เท่ารุ่น 1 แต่โค้ดต่างกัน','มินใช้ git revert กับ commit รุ่น 2 แล้วทดสอบซ้ำ อีเมลหลุดลดจาก 92 เหลือ 20 และบรรทัด 5 ยังอยู่ ชุดนี้มีแต่สแปม จึงวัดได้ว่าจับสแปมได้กี่ฉบับ ถ้าจะเลือกเกณฑ์ใช้จริงต้องตรวจด้วยว่าเมลปกติถูกกรองผิดกี่ฉบับ'),
('ถ้านักพัฒนาหลายร้อยคนทำงานพร้อมกันจะเกิดอะไรขึ้น','พักให้ผู้เรียนจินตนาการถึงปัญหาเมื่อทีมใหญ่ขึ้น ก่อนพาไปดูว่าทีม Linux ต้องการเครื่องมือแบบใด กดลูกศรขวาเพื่อดูเส้นเวลา')],
'Iproblems':[
('เห็นคำว่า final แล้วมั่นใจไหมว่าเป็นไฟล์ที่ใช้จริง','ชี้ไฟล์แนบทีละไฟล์จากบนลงล่าง ให้ผู้เรียนสังเกตว่า .py คือไฟล์โค้ด Python ชื่อไฟล์บอกได้แค่ว่าคนส่งเรียกว่าอะไร ยังบอกไม่ได้ว่าทีมใช้รุ่นใดในรายงาน'),
('ถ้ามีแค่ไฟล์ในแชตจะเจอปัญหาอะไรอีก','ชวนเลือกภาพที่ตรงกับประสบการณ์ของผู้เรียน กดลูกศรขวาเพื่อดูเรื่องของมินกับพลอยทีละข้อ')],
'Icases':[
('ถ้าสองไฟล์เปิดได้ทั้งคู่ วันแก้ไขล่าสุดช่วยตัดสินได้ไหม','ขอให้ผู้เรียนยกตัวอย่างว่ามีใครแก้ไฟล์หลังส่งรายงานไปแล้วบ้าง'),
('แค่มี commit ก็รู้เลยไหมว่ารายงานใช้รุ่นใด','ต้องเก็บรหัสรุ่นคู่กับผลด้วย จึงตามกลับจากผลไปหาโค้ดได้'),
('ถ้ารับไฟล์ล่าสุดจากมินเพียงไฟล์เดียว ส่วนไหนจะหาย','ชี้การตรวจข้อมูลของพลอย ให้ลองนึกว่าทั้งสองคนแก้คนละบรรทัดหรือแก้ที่เดียวกัน'),
('Git ตัดสินแทนทีมได้ทุกกรณีไหม','Git รวมการแก้หลายกรณีให้ได้ แต่เมื่อชนกันทีมต้องตัดสินใจ แล้วทดสอบว่างานทั้งสองส่วนยังทำงานร่วมกัน'),
('จาก 80 เหลือ 8 ถ้าข้อมูลเดิมควรเริ่มตรวจอะไร','ชวนระบุรุ่นที่ผลยังถูกต้องกับรุ่นแรกที่พบปัญหาก่อนค่อยดูบรรทัดที่เปลี่ยน'),
('รู้ชื่อคนแก้แล้วพอหรือยัง','ใช้ประวัติเพื่อเข้าใจเหตุผล เปรียบเทียบเกณฑ์และทดสอบกับข้อมูลเดิมเพื่อยืนยันต้นเหตุ'),
('ถ้ากลับไปทั้งไฟล์ที่รุ่น 1 พลอยจะเสียอะไร','เขียนลำดับบนกระดาน รุ่น 1 ทำงานได้ รุ่น 2 เปลี่ยนเกณฑ์ รุ่น 3 เพิ่มรายงาน ถามว่าต้องการเก็บงานส่วนไหนไว้'),
('ทำไมย้อนรุ่น 2 แล้วได้รุ่น 4','revert เพิ่มการแก้กลับในประวัติเดิม ถ้างานภายหลังพึ่งเกณฑ์นั้น ให้แก้ส่วนที่ชนกันแล้วทดสอบ การนำขึ้นระบบจริงเป็นอีกขั้นหนึ่ง')],
'GanimateLocal':[
('ค่าตั้งต้นอยู่ที่ไหน','ชี้ไฟล์ซ้ายสุด ให้ทายผลของ git add ก่อนเดินต่อ'),
('ค่า 0.50 หายจากไฟล์ไหม','ดูสองช่องแรกพร้อมกัน Git เก็บเนื้อหาตอนเลือกไว้ และยังแก้ไฟล์เดิมได้'),
('ตอนนี้ commit จะได้ 0.50 หรือ 0.70','หยุดให้ยกมือ แล้วให้ชี้ช่องกลางก่อนเปิดคำตอบ'),
('ค่า 0.70 ยังอยู่ไหม','ชี้การแก้ที่ยังไม่ได้เลือกในช่องซ้าย แล้วถามว่าจะบันทึกต่ออย่างไร'),
('add อีกครั้งแล้ว C1 เปลี่ยนตามไหม','ช่องกลางเปลี่ยนก่อน ส่วน C1 ยังคงค่าเดิม'),
('ถ้าต้องตรวจรุ่น 0.50 จะหาได้ที่ไหน','ลองอ่าน C2 ย้อนกลับไปที่ C1 และย้ำว่ายังไม่มีการส่งขึ้น GitHub')],
'GanimateRemote':[
('ตอนนี้ทีมเห็น C2 บนเว็บหรือยัง','ให้ชี้ช่องที่เก็บประวัติของเราและช่อง GitHub ก่อนส่ง'),
('หลัง push เครื่องเพื่อนได้ไฟล์ใหม่แล้วไหม','ปลายทางได้รับ C2 แต่เพื่อนยังต้องรับงานเข้าเครื่องของตน'),
('ใครรู้จัก C3 แล้วบ้าง','ดู GitHub ด้านขวาสุด เทียบกับ origin/main ที่เครื่องเราจำไว้'),
('ถ้าเปิด rule.txt หลัง fetch จะเห็นอะไร','ให้ชี้ origin/main ที่ขยับไป C3 ขณะที่ main กับไฟล์ยังอยู่ C2'),
('ทำไมภาพยังไม่เปลี่ยน','นี่คือครึ่งแรกของ pull ครั้งเดียว ข้อมูลล่าสุดอยู่ในเครื่องแล้วเพราะเพิ่ง fetch'),
('ต้องสั่ง pull กี่ครั้ง','สั่งครั้งเดียว ภาพแบ่งให้เห็นสองช่วง เมื่อรวมแบบ fast-forward แล้วไฟล์จึงเปลี่ยนเป็น 0.80')]}
def data(slides):
    rows=[x.split('|') for x in Path(__file__).with_name('speaker_notes.txt').read_text('utf8').splitlines() if x.strip()]
    notes={i:[q,a] for i,q,a in rows}
    assert len(rows)==len(notes)==len(slides) and set(notes)=={s['id'] for s in slides}
    return json.dumps([notes,STEPS],ensure_ascii=False).replace('<','\\u003c')

BUTTON='<button id="notesToggle" aria-controls="teacher" aria-expanded="false" aria-keyshortcuts="N" title="เปิดหรือซ่อนคำอธิบาย (N)">คำอธิบาย <kbd>N</kbd></button>'
PANEL="""<aside id="teacher" aria-label="คำอธิบายสำหรับผู้สอน" hidden>
<header><b>คำอธิบายผู้สอน</b><button id="notesHide" aria-label="ซ่อนคำอธิบาย" title="ซ่อน (N)">×</button></header>
<div id="notesBody" tabindex="0" aria-live="polite">
<div id="notesPos"></div><h2 id="notesTitle"></h2>
<h3>ชวนคิด</h3><p id="notesQ"></p>
<h3>แนวอธิบาย</h3><p id="notesA"></p>
<div id="notesCmd" hidden><h3>คำสั่งในหน้านี้</h3><code></code></div>
</div><footer>กด N เพื่อซ่อน · ผู้ชมที่เห็นหน้าจอนี้จะเห็นคำอธิบายด้วย</footer>
</aside>"""
CSS="""
:root{--noteWidth:clamp(320px,27vw,450px)}
#teacher[hidden]{display:none}
#teacher{position:fixed;inset:0 0 0 auto;width:var(--noteWidth);background:#f7fafb;color:#122a44;display:flex;flex-direction:column;z-index:17;border-left:1px solid #ced9df}
#teacher header{display:flex;align-items:center;justify-content:space-between;background:#112948;color:white;padding:12px 20px;font-size:18px}
#teacher button{background:none;border:0;color:white;cursor:pointer;font-size:28px;line-height:1.2;width:36px;border-radius:5px}
#teacher button:hover{background:#086f68}
#notesBody{overflow:auto;padding:24px;flex:1;overflow-wrap:anywhere}
#notesPos{color:#08746b;font-weight:700;font-size:15px}
#teacher h2{margin:10px 0 24px;font-size:21px;line-height:1.48}
#teacher h3{font-size:15px;color:#006e64;margin:22px 0 6px;border-top:1px solid #cfdbde;padding-top:18px}
#teacher p{font-size:18px;line-height:1.72;margin:0}
#notesQ{font-weight:600}
#teacher code{display:block;font:15px/1.5 var(--mono);background:#112948;color:#c1fff3;padding:12px;border-radius:8px;white-space:pre-wrap}
#teacher footer{padding:12px 20px;color:#52667b;border-top:1px solid #cfdbde;font-size:13px}
#hud #notesToggle{font:600 15px var(--font);background:#076660;white-space:nowrap}
#hud{opacity:.82}
#hud kbd{font:13px var(--mono);border:1px solid #adcecd;border-radius:4px;padding:1px 4px}
body.notes-on #viewport{right:var(--noteWidth);bottom:50px}
body.notes-on #hud{right:calc(var(--noteWidth) + 10px)}
body.notes-on #notesToggle{display:none}
@media(max-width:780px){
 body.notes-on #teacher{inset:auto 0 0 0;width:100%;height:46vh}
 body.notes-on #viewport{right:0;bottom:calc(46vh + 48px)}
 body.notes-on #hud{right:8px;bottom:calc(46vh + 7px)}
 #notesBody{padding:12px 18px} #teacher header{padding:4px 16px}
 #teacher footer{padding:5px 15px} #hud kbd{display:none}
 #hud #notesToggle{font-size:13px;padding:0 5px}
 #hud button{min-width:28px;padding:0 5px} #count{min-width:60px;font-size:13px}
}
@media print{#teacher{display:none!important}}
"""
JS="""
(() => {
 const [notes,steps]=teacherNotes;
 const el=id=>document.getElementById(id);
 const pane=el('teacher'),toggle=el('notesToggle');
 function refresh(){
   if(pane.hidden)return;
   const slide=document.querySelector('.slide.active');
   if(!slide)return;
   const id=slide.dataset.id;
   const n=slide.querySelector('.network-demo')?Number(slide.querySelector('.net-frame:not([hidden])').dataset.indexCase):(id==='Icases'||id==='Iproblems'||id==='Ivcs')?Number(slide.querySelector('.dev-frame:not([hidden])').dataset.indexCase):slide.querySelectorAll('.motion .track .done').length-1;
   const [q,a]=steps[id]?.[n]||notes[id];
   const step=steps[id]?'  ·  จังหวะ '+(n+1)+' / '+steps[id].length:'';
   el('notesPos').textContent='หน้า '+el('count').textContent+step;
   el('notesTitle').textContent=slide.classList.contains('break-open')?'จุดกำเนิดของ Git':slide.querySelector('h2,.dark-title')?.innerText||slide.dataset.title.split(' · ').slice(1).join(' · ');
   el('notesQ').textContent=q;
   el('notesA').textContent=a;
   const cmd=slide.querySelector('.cmd-text')?.textContent;
   el('notesCmd').hidden=!cmd;
   el('notesCmd').querySelector('code').textContent=cmd||'';
   el('notesBody').scrollTop=0;
 }
 function show(on){
   pane.hidden=!on;
   toggle.setAttribute('aria-expanded',String(on));
   document.body.classList.toggle('notes-on',on);
   refresh();
   window.dispatchEvent(new Event('resize'));
   if(on)el('notesHide').focus({preventScroll:true});
   else toggle.focus({preventScroll:true});
 }
 toggle.onclick=()=>show(true);
 el('notesHide').onclick=()=>show(false);
 document.addEventListener('keydown',e=>{
   if(e.ctrlKey||e.metaKey||e.altKey||document.body.classList.contains('ov')||document.querySelector('#lb.on'))return;
   if(e.code==='KeyN'||e.key.toLowerCase()==='n'||(e.key==='Escape'&&!pane.hidden)){
     e.preventDefault();e.stopImmediatePropagation();if(!e.repeat)show(pane.hidden);
   }else if((e.key==='Enter'||e.key===' ')&&e.target.matches?.('#notesHide,#notesToggle')){
     e.stopImmediatePropagation();
   }
 },true);
 const observer=new MutationObserver(refresh);
 for(const item of document.querySelectorAll('#count,#sectionCue,#fileCue,.motion .topline span,.dev-controls span,.net-count'))observer.observe(item,{subtree:true,childList:true,characterData:true});
})();
"""
