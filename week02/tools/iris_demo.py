"""JupyterLab walk-through. The editor, demo and copy buttons share one source."""
from html import escape


CODE = r'''from pathlib import Path
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
X, y = load_iris(return_X_y=True)
model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X, y)
result = f"train_accuracy={model.score(X, y):.2%}"
Path("train.log").write_text(result + "\n")
print(result)'''

STEPS = [
 ('เปิด Google Chrome','พิมพ์ http://localhost:8885/lab แล้วกด Enter พอร์ตนี้เป็นของ devtools ใน Week 01'),
 ('ดับเบิลคลิก workspace','ดูแถบไฟล์ทางซ้าย ถ้าเปิดมาใน workspace อยู่แล้ว ไปขั้นถัดไปได้เลย'),
 ('ดับเบิลคลิก git-local','เข้าโฟลเดอร์ที่สร้างไว้ด้วย git init ให้เห็น workspace / git-local ที่แถบด้านบน'),
 ('คลิกขวา → New Python File','คลิกใต้รายชื่อไฟล์ในแถบซ้าย แล้วเลือก New Python File ระวังอย่าเข้าไปแก้ข้อมูลใน .git'),
 ('เลือกชื่อเดิมทั้งหมด','ในช่องชื่อไฟล์ที่เปิดขึ้นอัตโนมัติ กด Ctrl+A เพื่อเลือกทั้งชื่อและนามสกุล'),
 ('ตั้งชื่อ test.py','เมื่อช่องชื่อ untitled.py เปิดขึ้น กด Ctrl+A พิมพ์ test.py แล้วกด Enter ถ้าไม่มีช่องชื่อให้คลิกขวาเลือก Rename'),
 ('ดับเบิลคลิก test.py','เปิดไฟล์ในตัวแก้ไขด้านขวา เช็กว่าเปิด test.py ในโฟลเดอร์ git-local'),
 ('คัดลอกโค้ดจากสไลด์','กดปุ่มคัดลอกโค้ด test.py ด้านล่างเพื่อรับโค้ดทั้งเก้าบรรทัด ชุดข้อมูล Iris มาพร้อม scikit-learn'),
 ('วางโค้ดด้วย Ctrl+V','คลิกบรรทัดแรกของ test.py แล้ววางโค้ด คำสั่ง fit ใช้ฝึกโมเดล ส่วน write_text จะเขียนผลลงไฟล์เมื่อรัน'),
 ('กด Ctrl+S เพื่อบันทึก','ตอนนี้ test.py มีโค้ดแล้ว ยังไม่มี train.log เพราะยังไม่ได้รันโปรแกรม'),
 ('คลิก + แล้วเลือก Terminal','ใน Launcher เลื่อนลงมาที่ Other แล้วเลือก Terminal'),
 ('ตรวจตำแหน่งด้วย pwd','กด + แล้วเลือก Terminal ตรวจด้วย pwd หากอยู่ผิดโฟลเดอร์ให้พิมพ์ cd /workspace/git-local'),
 ('พิมพ์ python test.py','กด Enter เพื่อเริ่มฝึกโมเดล จากนั้นรอให้โปรแกรมแสดงผล'),
 ('ตรวจผลใน Terminal','ฝึก Decision Tree ด้วยข้อมูล Iris แล้วเขียนความแม่นยำบนชุดฝึกลง train.log กด Refresh ในแถบไฟล์หากยังไม่เห็นไฟล์'),
 ('ดับเบิลคลิก train.log','ผลในไฟล์ตรงกับที่พิมพ์ใน Terminal ค่านี้วัดบนข้อมูลฝึก จึงยังสรุปผลกับข้อมูลใหม่ไม่ได้')
]
CSS = """
[data-id="LocalLaunch"] .net-controls .copy-btn{background:#17385d;color:#fff;border-color:#17385d}
[data-id="LocalLaunch"] .net-controls .copy-btn.done{background:#00786e}
[data-id="LocalLaunch"] .net-controls{gap:11px}
[data-id="LocalLaunch"] .net-controls button{padding:7px 17px}
[data-id="S84"] .shell-bar{align-items:center}
[data-id="S84"] .shell-bar .copy-btn{border-color:#8bd9d1}
[data-id="S84"].editing .shell-title span{font-size:23px}
[data-id="LocalCompare"] .branch-probe{position:absolute;bottom:12px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:22px;font:600 27px var(--mono);color:#006c63}
"""


# Actual browser captures in display order, including the slide copy action.
NAMES = ['1','2','3','new','4','5','copy','7','8','launcher','9','run','10','11']
FILES = ['jupyter-iris/'+name+'.png' for name in NAMES]
TIPS = ['http://localhost:8885/lab','ดูแถบไฟล์ด้านซ้าย','เข้าโฟลเดอร์ที่สร้างด้วย git init',
        'คลิกใต้รายชื่อไฟล์ทางซ้าย','Ctrl+A เลือก untitled.py','พิมพ์ชื่อแล้วกด Enter',
        'เปิดตัวแก้ไขทางขวา','ใช้ปุ่มด้านล่างหรือหน้า 23','คลิกบรรทัดแรกของ test.py',
        'บันทึกแล้ว ยังไม่ได้รัน','Launcher → Other → Terminal','ต้องเห็น /workspace/git-local',
        'กด Enter เพื่อฝึกโมเดล','train.log ปรากฏทางซ้าย','ความแม่นยำบนชุดฝึก Iris']
CSS += '''
[data-id="LocalLaunch"] .jp-shot{display:block;width:1416px;height:496px;object-fit:cover;object-position:top left;margin:0 auto}
[data-id="LocalLaunch"] .jp-action{display:flex;justify-content:space-between;align-items:center;background:#112948;color:white;font:700 31px var(--font);height:64px;padding:0 30px;margin:4px 22px 7px;border-radius:12px}
[data-id="LocalLaunch"] .jp-action span{font-size:26px;color:#9af4dc}
[data-id="LocalLaunch"] .jp-shot.address{object-position:top left}
[data-id="LocalLaunch"] .jp-shot.workspace{object-position:bottom left}
[data-id="LocalLaunch"] .jp-shot.copy{object-fit:contain}
[data-id="LocalLaunch"] .jp-shot{cursor:zoom-in}
[data-id="LocalLaunch"] .jp-shot:active{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff;z-index:3;cursor:zoom-out}
'''

def player(lab_setup,reg):
    keys=['setupAddress']
    for i,file in enumerate(FILES):
        key='irisShot'+str(i)
        reg.register(key,file,is_ai=False)
        reg.mark_used(key)
        keys.append(key)
    frames=[]
    for i,(key,(action,_),tip) in enumerate(zip(keys,STEPS,TIPS,strict=True)):
        cls='jp-shot '+{0:'address',1:'workspace',7:'copy'}.get(i,'')
        frames.append(f'<div class="jp-action">{escape(action)}<span>{escape(tip)}</span></div>'
                      f'<img class="{cls}" data-asset="{key}" alt="{escape(action)}">')
    button=f'<button class="copy-btn" type="button" data-copy="{escape(CODE)}">คัดลอกโค้ด test.py</button>'
    return lab_setup.player(frames,delay=3500).replace('<span class="net-count"',button+'<span class="net-count"')
