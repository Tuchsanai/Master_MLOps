# Week 02 — เริ่มใช้ Git กับ GitHub ในงาน ML

**ภาคทฤษฎี · Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 1 จาก 3

**ถ้าแก้ `train.py` วันนี้ แล้วอยากรู้ว่าเมื่อวานใช้โค้ดรุ่นไหน จะดูจากอะไร** Git ช่วยบันทึกประวัติเป็นรุ่น ๆ เรียกว่า commit ส่วน GitHub เป็นที่เก็บโปรเจกต์พร้อมประวัติให้ทีมเข้าถึงตามสิทธิ์ เราจะใช้โปรเจกต์คัดแยกคำร้องเร่งด่วน `complaint-urgency` ตั้งแต่เริ่มต้นจนส่งงาน

**[เปิดสไลด์ทฤษฎี: Week02_Git_Slides.html](Week02_Git_Slides.html)** · เปิดไฟล์ HTML ในเบราว์เซอร์ ใช้ลูกศรเปลี่ยนหน้า กด `O` เปิดสารบัญ กด `N` เปิดหรือซ่อน[คำอธิบายผู้สอน](TEACHING.md) กด `F` เต็มจอ และคลิกภาพเพื่อขยาย

> **คู่มือปฏิบัติแยกตามลำดับ (เริ่มด้วย SSH หรือ Terminal ใน JupyterLab แล้วใช้ตัวแก้ไฟล์ของ JupyterLab ใน LAB 2–3)**
>
> [LAB 1 · เชื่อม GitHub กับ devtools](00_LAB1/README.md) → [LAB 2 · เทรนโมเดลและบันทึกโค้ด](01_LAB2/README.md) → [LAB 3 · ตรวจความต่างและส่งงาน](03_LAB3/README.md) · [ข้ามไปส่วนลงมือทำ (ส่วน 7)](#sec-7)

## เรียนตามสไลด์

| หน้า | กิจกรรม | ตรวจผลก่อนทำต่อ |
|---|---|---|
| 1–4 | ไฟล์สามชื่อในแชตกับปัญหาสี่ข้อของมินและพลอย | อธิบายว่าเหตุใดการเก็บประวัติช่วยย้อนการแก้เกณฑ์โดยยังเก็บรายงานไว้ได้ |
| 5–7 | จากทีม Linux สู่ Git และ GitHub | ดูมินบันทึกสองรุ่นในหน้า 6 แล้วติดตามการรวมงานของก้องกับพลอยเป็น V3 ในหน้า 7 |
| 8–13 | [ตรวจ devtools และเข้าเครื่องฝึก](00_LAB1/README.md#setup) | ตรวจ Docker Desktop แล้วลอง SSH และ Terminal ใน JupyterLab ทั้งสองทางต้องได้ `/workspace` และเลขรุ่น Git |
| 14–17 | เตรียม Git สำหรับ Week 02 | หน้า 15 ตั้งชื่อ อีเมล และสาขาเริ่มต้น หน้า 16 เทียบ master กับ main หน้า 17 ตั้ง main ชื่อ และอีเมล แล้วตรวจผล |
| 18–21 | [เริ่มใช้ Git ในเครื่อง](00_LAB1/README.md#offline) | สร้าง repo ในเครื่อง ตรวจโฟลเดอร์ .git อ่าน git status และดูชื่อสาขาปัจจุบัน |
| 22–34 | [จากสามไฟล์สู่ห้า commit](00_LAB1/README.md#local-sequence) | เลือกทีละไฟล์และเลือกพร้อมกัน ตรวจ git status ทุกขั้น แล้วอ่าน git log --oneline บน main |
| 35–48 | [เลือก Private](00_LAB1/README.md#repo) แล้ว [สร้าง PAT](00_LAB1/README.md#pat) | อธิบายได้ว่าใคร clone ได้ และจะวาง token ที่ไหน |
| 49–52 | [clone และทดลองอ่านสถานะ](00_LAB1/README.md#clone) | เห็น Initial commit และกลับมาที่ working tree clean |
| 53–71 | [สาธิต Git ด้วยไฟล์เดียว](00_LAB1/README.md#practice) | ดูแอนิเมชันหน้า 62 และ 70 กด → ทีละขั้น หรือกด ← ย้อนกลับ |
| 72–100 | [LAB 2](01_LAB2/README.md) เทรนและบันทึกรุ่น | รีเฟรช GitHub แล้วเห็นสคริปต์ทั้งสองไฟล์ |
| 101–122 | [LAB 3](03_LAB3/README.md) เปรียบเทียบผล | อธิบายความต่างจาก diff และตรวจประวัติที่ส่งขึ้น GitHub |
| 123–154 | ทบทวนการรับงาน สาธิตการเริ่มจากเครื่อง และตอบคำถามพี่เลี้ยง | แยกสิ่งที่เปลี่ยนในเครื่องกับสิ่งที่เปลี่ยนบน GitHub |

**เริ่มลงมือครั้งแรก** ให้เปิด [LAB 1 ขั้นเตรียม Git](00_LAB1/README.md#setup) ควบคู่กับหน้า 14 ก่อนสร้าง repo บนเว็บ

## สารบัญเนื้อหาอ้างอิงตามหัวข้อ

| ส่วน | เรื่อง | เมื่ออ่านจบ |
|---|---|---|
| [1](#sec-1) | คำถามจากพี่เลี้ยง | เข้าใจโจทย์ `complaint-urgency` โครงสร้างข้อมูล และคำถาม 3 ข้อของพี่เลี้ยง |
| [2](#sec-2) | อะไรทำให้เทรนซ้ำได้ | อธิบายปัจจัย 4 ด้านของ reproducibility และแยก seed ของข้อมูลออกจาก `random_state` ของการแบ่งชุดทดสอบ |
| [3](#sec-3) | ไฟล์ในเครื่องไปถึงทีมได้อย่างไร | เข้าใจ VCS, กำเนิด Git/GitHub, `clone` กับ `init`, พื้นที่ 3 ส่วนในเครื่อง และวงจร `add → commit → push` |
| [4](#sec-4) | เก็บการทดลองให้ตรวจย้อนกลับได้ | คัดแยกสิ่งที่ควรเก็บใน Git เขียน `.gitignore` ใช้ `git diff` กับ `git log --oneline` และอ่านรายละเอียดด้วย `git log -1` |
| [5](#sec-5) | รับงานและเชื่อมปลายทาง | ตามตำแหน่งป้าย `main`/`origin/main`, ใช้ `git fetch`/`git pull` และเชื่อมโปรเจกต์จาก `git init` |
| [6](#sec-6) | เตรียมสิทธิ์และตั้งค่า Git ก่อนทำ LAB | เลือกและป้องกัน Personal Access Token (PAT) และตั้งค่า `git config` กับ `credential.helper` ได้ถูกต้อง |
| [7](#sec-7) | ลงมือ LAB 1 → 2 → 3 | รู้วิธีใช้ PowerShell SSH คู่กับ JupyterLab, ขั้นลงมือ, จุดตรวจออก, สิ่งที่ต้องคงไว้, สิ่งที่ต้องส่ง และการเลิกใช้ token |
| [8](#sec-8) | กลับไปตอบพี่เลี้ยง | ตอบคำถามทั้ง 3 ข้อและคำถามผลตกด้วยหลักฐานจริง ทบทวนคำสั่งพื้นฐานทั้งหมด และรับโจทย์ต่อไปใน Week 03 |

ข้อมูล ณ วันที่ 13 ธันวาคม 2026 · ผลได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` · Git 2.56.1 · Python 3.12.3 · scikit-learn 1.9.1 · remote ในตัวอย่างจำลองด้วย bare repo · ข้อมูลคำร้องเป็นข้อมูลสมมติที่สร้างด้วยสคริปต์ `make_data.py` (seed 2569) และพาธ `/workspace/w02/canonical/...` ในบล็อกผลลัพธ์เป็นพาธจากการจำลองรันจริงใน `devtools` (เมื่อลงมือทำใน LAB นักศึกษาจะเชื่อมต่อ SSH เข้า `devtools` ทำงานใน `/workspace/complaint-urgency` และเชื่อมต่อกับ GitHub ผ่าน HTTPS)

---

<a id="sec-1"></a>

## 1. คำถามจากพี่เลี้ยง

เราต่อเรื่องจาก Week 01: ร้านค้าออนไลน์ได้รับคำร้องจากลูกค้าวันละหลายพันเรื่อง ทีม ML ต้องการโมเดลที่ทำนายว่า **คำร้องเรื่องใดเร่งด่วน** เพื่อส่งให้เจ้าหน้าที่ดูแลก่อน โดยคุณรับบทเป็นนักศึกษาฝึกงานในทีม ML และทำงานใน container `devtools`

![ระบบคัดแยกคำร้องลูกค้าเข้าสู่โมเดล LogisticRegression เพื่อแยกเคสเร่งด่วนกับคิวปกติ](assets/w02-story-triage.jpg)
*ภาพประกอบสร้างด้วย AI*

> คุณเขียนสคริปต์ `train.py` เทรนโมเดลใน `devtools` รอบแรกได้ accuracy **0.890** และรายงานพี่เลี้ยงไปแล้ว
>
> พี่เลี้ยงเดินมาขอดูการรันซ้ำ คุณรันสคริปต์เดิมอีกครั้งบนข้อมูลเดิม กลับได้ **0.885**
>
> พี่เลี้ยงถามสามข้อ
>
> 1. ตัวเลขไหนคือของจริง
> 2. โค้ดอยู่ที่ไหน นอกจากในเครื่องของคุณ
> 3. ถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร

ข้อมูลที่ใช้ในบทนี้คือ `complaints.csv` จำนวน 2,000 แถว (หนึ่งแถวคือหนึ่งคำร้อง) สร้างจากสคริปต์ `make_data.py` ซึ่งกำหนด `SEED = 2569` ไว้ภายในเพื่อให้ทุกเครื่องสร้างตารางข้อมูลเริ่มต้นได้ตรงกัน

![การรัน python make_data.py สร้างตาราง complaints.csv จำนวน 2,000 แถว มีคำร้องเร่งด่วน 23.1% ด้วย seed 2569](assets/w02-f-01.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ python make_data.py
saved complaints.csv  rows=2000  urgent=23.1%
```

คอลัมน์ใน `complaints.csv` มี 8 คอลัมน์ โดย `train.py` ในสัปดาห์นี้ใช้ 6 feature และทำนายคอลัมน์ `urgent`

- **6 feature ที่ใช้เทรนในสัปดาห์นี้**: `order_value` (มูลค่าคำสั่งซื้อ เป็นบาท), `days_late` (จำนวนวันที่ส่งของช้า), `prev_complaints` (จำนวนครั้งที่ลูกค้าคนนี้เคยร้องเรียน), `contact_count` (จำนวนครั้งที่ติดต่อเข้ามาเรื่องนี้), `message_length` (ความยาวข้อความเป็นตัวอักษร), `is_vip` (ลูกค้า VIP หรือไม่, `1` = ใช่)
- **คอลัมน์ที่ยังไม่ใช้ในสัปดาห์นี้**: `refund_approved` (อนุมัติคืนเงินแล้วหรือไม่ — เจ้าหน้าที่กรอกหลังจัดความเร่งด่วนแล้ว)
- **คำตอบ (target)**: `urgent` (`1` = เร่งด่วน คิดเป็น 23.1% ของทั้งหมด)

---

<a id="sec-2"></a>

## 2. อะไรทำให้เทรนซ้ำได้ (Reproducibility)

ในซอฟต์แวร์ทั่วไป โค้ดรุ่นเดียวกันมักให้ผลลัพธ์เหมือนเดิมทุกครั้ง แต่ในงาน Machine Learning ผลของการเทรนขึ้นกับปัจจัยหลัก 4 ด้าน ร่วมกับลำดับแถวของข้อมูลและสภาพแวดล้อมที่ใช้รัน (`tuchsanai/devtools:2569_2`, Python 3.12.3, scikit-learn 1.9.1)

![ภาพประกอบปัจจัย 4 ด้านที่กำหนดผลลัพธ์ของโมเดล ML ได้แก่ โค้ด ค่าที่ตั้ง ข้อมูล และการสุ่ม](assets/w02-four-factors.jpg)
*ภาพประกอบสร้างด้วย AI*

1. **โค้ด** (`train.py`, `make_data.py`) — เก็บรุ่นด้วย Git
2. **ค่าที่ตั้ง** (`test_size=0.2`, รายชื่อ `FEATURES`, `random_state=42`) — เก็บรุ่นด้วย Git (อยู่ในโค้ด)
3. **ข้อมูล** (`complaints.csv`) — เก็บรุ่นด้วย DVC ในบทถัดไปหลังจบหัวข้อ Git (ในบทนี้สร้างซ้ำจาก `make_data.py` ที่ตรึง `SEED = 2569` ไว้)
4. **การสุ่ม** (การแบ่งชุดฝึก 80% และชุดทดสอบ 20% ใน `train_test_split`) — ควบคุมด้วยการตั้ง `random_state` ให้คงที่

**Reproducibility** คือการที่ตัวเราในวันอื่นหรือเพื่อนร่วมทีมสามารถรันซ้ำแล้วได้ผลเท่าเดิม หากทำซ้ำไม่ได้ เราจะแยกไม่ออกเลยว่าโมเดลรุ่นใหม่ดีขึ้นจริง หรือเป็นเพราะการสุ่มแบ่งข้อมูลรอบนั้นเข้าข้าง

### ก่อนตั้ง `random_state`: โค้ดเดิม ข้อมูลเดิม แต่ผลแกว่ง

สังเกตว่าแม้ `complaints.csv` จะถูกสร้างด้วย `SEED = 2569` คงที่แล้ว แต่หาก `train_test_split(X, y, test_size=0.2)` ไม่ได้กำหนด `random_state` การรัน `python train.py` สองครั้งติดกันจะสุ่มชุดทดสอบคนละชุดกัน

![กราฟ accuracy ของการรันสองรอบก่อนตั้ง random_state โดยมีจุดรอบแรก 0.890 และรอบสอง 0.885 บนสัดส่วนแบ่ง 80/20 ที่เปลี่ยนสมาชิกตัวอย่าง](assets/w02-f-03.png)
*ภาพประกอบสร้างด้วย AI*

รอบที่ 1 (แสดงคำเตือน `ConvergenceWarning` เต็มครั้งแรก):

```text
$ python train.py
/usr/local/lib/python3.12/dist-packages/sklearn/linear_model/_logistic.py:599: ConvergenceWarning: lbfgs failed to converge after 100 iteration(s) (status=1):
STOP: TOTAL NO. OF ITERATIONS REACHED LIMIT

Increase the number of iterations to improve the convergence (max_iter=100).
You might also want to scale the data as shown in:
    https://scikit-learn.org/stable/modules/preprocessing.html
Please also refer to the documentation for alternative solver options:
    https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression
  n_iter_i = _check_optimize_result(
accuracy = 0.890
```

รอบที่ 2 (รัน `$ python train.py` ซ้ำโดยมีคำเตือนเดียวกัน — *คัดเฉพาะบรรทัดผลลัพธ์ที่เกี่ยวข้อง*):

```text
accuracy = 0.885
```

> **หมายเหตุเรื่องคำเตือน**: คำเตือน `ConvergenceWarning: lbfgs failed to converge after 100 iteration(s)` จะยังปรากฏทุกครั้งที่รันในสัปดาห์นี้ เรายังไม่แก้ใน Week 02 เพื่อคงโจทย์ไว้ทำบน branch แยกใน Week 03

### หลังตั้ง `random_state=42`: ได้ค่าฐาน `0.880` ซ้ำทุกครั้ง

ต้องแยกหน้าที่ของเลขสุ่มสองตัวออกจากกันให้ชัด: `SEED = 2569` ใน `make_data.py` คุมการสร้างข้อมูล `complaints.csv` ส่วน `random_state=42` ใน `train.py` คุมการแบ่งข้อมูล 80/20 ใน `train_test_split` เมื่อใส่ `random_state=42` แล้วรันซ้ำสองรอบพร้อมอ่านไฟล์ `result.txt` จะได้ค่าเท่ากันทุกครั้ง

![การรันซ้ำหลังตั้ง random_state=42 ได้จุด 0.880 ตรงกันสองรอบพร้อมยืนยันค่าใน result.txt บนชุดทดสอบชุดเดิม](assets/w02-f-05.png)
*ภาพประกอบสร้างด้วย AI*

รันรอบที่ 1 หลังเพิ่ม `random_state=42` ใน `train_test_split(X, y, test_size=0.2, random_state=42)` (*คัดเฉพาะบรรทัดผลลัพธ์ หลังคำเตือน ConvergenceWarning เดิม*):

```text
$ python train.py
```

```text
accuracy = 0.880
```

รันรอบที่ 2 (`$ python train.py`) และตรวจไฟล์ `result.txt` (*คัดเฉพาะบรรทัดที่เกี่ยวข้อง*):

```text
accuracy = 0.880
$ cat result.txt
accuracy = 0.880
```

**ข้อควรระวังในการตีความ**:
- เลข `42` ไม่ได้ทำให้โมเดลแม่นยำขึ้น แต่ล็อกชุดฝึก (1,600 แถว) และชุดทดสอบ (400 แถว) ให้เป็นชุดเดิมเมื่อข้อมูล ลำดับแถว โค้ด ค่าที่ตั้ง และสภาพแวดล้อมคงเดิม ค่า `0.880` จึงใช้เป็น **ค่าฐานอ้างอิง (baseline)** สำหรับเทียบกับการทดลองถัดไป
- ลองคิด: หากสองรอบที่ไม่ได้ตั้ง `random_state` บังเอิญได้ `0.880` เท่ากัน แปลว่าใช้ชุดทดสอบชุดเดียวกันแล้วหรือไม่? **ไม่จำเป็น** เพราะสัดส่วนการทายถูกอาจเท่ากันโดยบังเอิญแม้สมาชิกในชุดทดสอบจะเป็นคนละชุดกัน การทำซ้ำได้จริงจึงต้องล็อกทั้งข้อมูล ลำดับแถว โค้ด ค่าที่ตั้ง และ `random_state` ควบคู่กัน

---

<a id="sec-3"></a>

## 3. ไฟล์ในเครื่องไปถึงทีมได้อย่างไร

การตั้ง `random_state=42` ช่วยให้เราเทรนซ้ำในเครื่องเดิมได้ แต่ยังไม่ตอบคำถามพี่เลี้ยงว่าโค้ดอยู่ที่ไหนนอกเครื่อง และหาก container ถูกลบจะเหลืออะไร ส่วนนี้เริ่มจากปัญหาของการเก็บรุ่นด้วยชื่อไฟล์ ที่มาของ Git กับ GitHub แล้วค่อยดูว่าไฟล์เดินทางจากโฟลเดอร์งานขึ้นไปยัง repository ปลายทางอย่างไร

### 3.1 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์, Version Control และกำเนิดของ Git

![ภาพจำลองนักศึกษานั่งกุมศีรษะหน้าจอที่มีไฟล์ train.py, train_v2.py, train_v2_fix.py, train_final.py และ train_final_ใช้อันนี้.py](assets/git-01-pain.jpg)
*ภาพประกอบสร้างด้วย AI*

หากเราเทรนโมเดลต่อเนื่องสองสัปดาห์แล้วคัดลอกไฟล์เก็บไว้ก่อนแก้ทุกครั้ง โฟลเดอร์งานจะเต็มไปด้วยชื่อไฟล์อย่าง `train.py`, `train_v2.py`, `train_v2_fix.py`, `train_final.py` และ `train_final_ใช้อันนี้.py` วิธีนี้คือ **การเก็บรุ่นด้วยชื่อไฟล์** ซึ่งก่อปัญหา 3 ข้อทันทีเมื่องานโตขึ้นหรือทำร่วมกับทีม

![ภาพ 3 ช่องแสดงปัญหาของการเก็บรุ่นด้วยชื่อไฟล์ ได้แก่ ไม่รู้ว่าไฟล์ใดตรงกับรายงาน ไม่รู้ว่าต่างกันตรงบรรทัดใด และงานทั้งหมดอยู่ในเครื่องเดียว](assets/w02-three-problems.jpg)
*ภาพประกอบสร้างด้วย AI*

1. **ไม่รู้ว่าไฟล์ใดคือรุ่นที่ให้ผลในรายงาน**: รายงาน `accuracy = 0.880` ไปแล้ว แต่บอกไม่ได้ว่าได้จาก `train_v2_fix.py` หรือ `train_final.py`
2. **ไม่รู้ว่าสองไฟล์ต่างกันตรงบรรทัดใด**: ต้องเปิดไฟล์สองชื่อมาไล่เทียบด้วยตาทีละบรรทัด
3. **งานทั้งหมดอยู่ในเครื่องเดียว**: เครื่องเสียหรือ container ถูกลบ งานสองสัปดาห์หายไปทั้งหมด

แนวคิดการแก้ปัญหาเปรียบได้กับจุดบันทึกในวิดีโอเกม (**save point**) เครื่องมือที่ช่วยเปรียบเทียบสิ่งที่แก้ไขและเก็บรุ่นของไฟล์ไว้ตรวจย้อนหลังเมื่อเราสั่งบันทึกเรียกว่า **Version Control System (VCS)** ในกรณีของ Git เราจะมี `train.py` เพียงไฟล์เดียวในโฟลเดอร์ แต่ตรวจย้อนดูทุกรุ่นเก่าได้ผ่าน `commit`, รู้ว่าใครแก้อะไรเมื่อไรผ่านข้อความ commit และ `git diff`, เลือกไฟล์ที่จะบันทึกได้ผ่าน staging area และ `.gitignore`, และมีสำเนานอกเครื่องผ่าน remote repository (`origin`)

**Git เป็นระบบควบคุมเวอร์ชันแบบกระจาย (Distributed VCS)** เมื่อ clone แบบเต็ม แต่ละคนมีไฟล์งานและประวัติในเครื่อง จึงบันทึก commit ได้แม้ออฟไลน์ ทีมใช้ GitHub เป็นจุดแลกงานผ่าน push และ pull รหัสของ commit เดิมจะเหมือนกันทุกเครื่อง

หน้า 6 มินบันทึก `train.py` ในเครื่องสองครั้ง V1 กรองสแปม ส่วน V2 นับจำนวนสแปม หน้า 7 มินส่งทั้งสองรุ่นขึ้น GitHub ครั้งเดียว ก้องกับพลอยใช้ `git clone` รับโครงการ แล้วแยกสาขา `report` และ `chart` จาก V2 มินใช้ `git fetch origin` รับทั้งสองสาขา แล้วรวมรายงานและกราฟเข้า `main` เป็น V3 ก่อนส่งให้เพื่อนทั้งคู่

[เปิดภาพสรุปประวัติบนรีโมตและข้อความ commit](assets/git-team-summary.png)

**กำเนิดของ Git และ GitHub**: **Git** ถูกสร้างขึ้นในเดือนเมษายน ค.ศ. 2005 โดย Linus Torvalds ผู้ริเริ่มพัฒนา **Linux kernel** ตั้งแต่ปี ค.ศ. 1991 เดิมชุมชนพัฒนา Linux kernel ใช้ระบบ distributed เชิงพาณิชย์ชื่อ **BitKeeper** ตั้งแต่ปี ค.ศ. 2002 แต่เมื่อบริษัทผู้พัฒนา BitKeeper ยุติการให้สิทธิ์ใช้งานฟรีในปี ค.ศ. 2005 Linus Torvalds จึงพัฒนา Git ขึ้นเป็นซอฟต์แวร์ open source ที่ทำงานรวดเร็ว กระจายศูนย์สมบูรณ์ และตรวจสอบความถูกต้องของประวัติได้ด้วยรหัสแฮช ต่อมาในปี ค.ศ. 2008 มีบริการคลาวด์ **GitHub** สำหรับฝาก Git repository และในปี ค.ศ. 2018 บริษัท Microsoft เข้าซื้อกิจการ GitHub ปัจจุบัน Git เป็นฐานของระบบนิเวศ DevOps และ MLOps เช่น GitHub, GitLab และ Bitbucket

![ไทม์ไลน์กำเนิด Git และ GitHub แสดง 5 เหตุการณ์ตั้งแต่ 1991 Linux kernel, 2002 BitKeeper, เม.ย. 2005 Git, 2008 GitHub และ 2018 Microsoft ซื้อ GitHub](assets/git-06-git-origin-timeline.jpg)
*ภาพประกอบสร้างด้วย AI*

ในงาน ML ทีมมักเทรนโมเดลข้ามหลายสภาพแวดล้อม ทั้งเครื่องส่วนตัว container `devtools` และเครื่องเซิร์ฟเวอร์ GPU โครงสร้างแบบ distributed ของ Git ช่วยให้บันทึกการทดลองในเครื่องได้ทันที และส่งประวัติขึ้น remote repository เพื่อแบ่งปันกับเครื่องอื่นในทีม

![สภาพแวดล้อมงาน ML แบบกระจายศูนย์ระหว่างแล็ปท็อป คอนเทนเนอร์ devtools และเครื่อง GPU ที่เชื่อมผ่าน repository กลาง](assets/w02-distributed-ml.jpg)
*ภาพประกอบสร้างด้วย AI*

### 3.2 Git กับ GitHub และสองเส้นทางเริ่มโปรเจกต์ (`clone` กับ `init`)

**Git** คือโปรแกรม open source ที่ติดตั้งและทำงานในเครื่องของเรา (ในวิชานี้คือใน container `devtools`) ส่วน **GitHub** คือบริการคลาวด์สำหรับเก็บ Git repository บนอินเทอร์เน็ตเพื่อให้ทีมเข้าถึงร่วมกันได้ (GitHub ไม่ใช่ open source โดยมีทั้งแผนฟรีและแบบชำระเงิน)

![เปรียบเทียบ Git (Local) ใน devtools กับ GitHub (Remote: origin) ที่เก็บ Private repository ชื่อ complaint-urgency เชื่อมต่อกันด้วย git clone และ git push ผ่าน HTTPS และ token](assets/git-07-git-vs-github.jpg)
*ภาพประกอบสร้างด้วย AI*

คำสำคัญที่ต้องแยกให้ชัด:
- **local repository**: repository ในเครื่องของเรา (ในโฟลเดอร์ซ่อน `.git` ภายใน `devtools`)
- **remote repository**: repository อีกแห่งหนึ่งที่เชื่อมต่อด้วย โดยชื่อเริ่มต้นที่ `git clone` ตั้งให้ปลายทางคือ `origin`
- **private repository**: repository ที่มองเห็นได้เฉพาะเจ้าของและผู้ที่ได้รับเชิญ เช่น `complaint-urgency`
- **ข้อควรจำ**: commit ที่สร้างในเครื่องแต่ยังไม่ได้ `git push` จะอยู่ใน `devtools` เท่านั้น หาก container ถูกลบโดยที่พื้นที่เก็บงานไม่ได้คงอยู่ภายนอก งานส่วนที่ยังไม่ส่งขึ้น GitHub จะหายไป

การเริ่มใช้ Git กับ GitHub มี **2 เส้นทาง** ต่างกันที่จุดตั้งต้น:

**เส้นทางสาธิตแยก · เริ่มจากโฟลเดอร์ที่มีโค้ดในเครื่อง (`git init`)**: หากเรามี `make_data.py` และ `train.py` อยู่ในเครื่องแล้วแต่ยังไม่มี repository เลย จะใช้ `git init` ซึ่งสร้างโครงสร้าง `.git` ขึ้นมาแล้ว แต่ยังไม่มี commit ใด ๆ และยังไม่ผูก remote ตัวอย่างนี้จำลองเครื่องเก่าที่ค่าเริ่มต้นเป็นชื่อ `master` และเราจะกลับมาเชื่อม remote กับส่งงานของตัวอย่างแยกนี้ให้ครบในส่วน 5.4

![เส้นทางสาธิตแยกเมื่อสั่ง git init ในเครื่องที่มีสคริปต์อยู่แล้ว เกิดโครงสร้าง .git สถานะ No commits yet และยังไม่มีสายเชื่อมปลายทาง](assets/w02-a-02.png)
*ภาพประกอบสร้างด้วย AI*

*(จำลองชื่อสาขาเริ่มต้นแบบเก่า `master`)*

```text
Initialized empty Git repository in /workspace/w02/canonical/init_demo/complaint-urgency-local/.git/
$ git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	make_data.py
	train.py

nothing added to commit but untracked files present (use "git add" to track)
```

**เส้นทางหลักของ LAB 1–3 · เริ่มสร้าง repository บน GitHub แล้ว `git clone`**: ใน LAB 1 เราสร้าง private repository `complaint-urgency` บน GitHub พร้อมเปิด Add README เพื่อให้เกิด commit แรก (`0a2f7fc Initial commit`) ไว้ที่ปลายทาง จากนั้นใช้คำสั่ง `git clone <url>` (เช่น `git clone https://github.com/<username>/complaint-urgency.git`) เพียงคำสั่งเดียวลงใน `devtools` โดยไม่ต้องสั่ง `git init` ซ้ำ Git จะสร้างโฟลเดอร์ชื่อเดียวกับชื่อ repository ท้าย URL พร้อมคัดลอก `README.md`, ประวัติ C1 และผูกชื่อ `origin` ให้อัตโนมัติ (ผลรันตัวอย่างด้านล่างจำลอง GitHub ด้วย bare repo `/workspace/w02/canonical/main_lab/origin.git` ใน devtools)

![เส้นทางหลักของ LAB เมื่อนักศึกษาสั่ง git clone <url> จากปลายทางที่มี README.md รุ่น 0a2f7fc ได้ไฟล์ ประวัติ C1 และชื่อ origin อัตโนมัติ](assets/w02-a-04.png)
*ภาพประกอบสร้างด้วย AI*

*(ผลหลัง `git clone` ภายในโฟลเดอร์โปรเจกต์ — คัดเฉพาะบรรทัดที่เกี่ยวข้องของ `git status` และ `git log --oneline`)*

```text
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

ผลจาก `git log --oneline`:

```text
0a2f7fc (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

ตรวจดูปลายทางที่ `git clone` ผูกไว้ให้ด้วย `git remote -v`:

```text
$ git remote -v
origin	/workspace/w02/canonical/main_lab/origin.git (fetch)
origin	/workspace/w02/canonical/main_lab/origin.git (push)
```

### 3.3 พื้นที่ 3 ส่วนในเครื่องและวงจรสู่ Remote

หาก Git บันทึกทุกไฟล์ในโฟลเดอร์โดยอัตโนมัติ ไฟล์ข้อมูล `complaints.csv` และไฟล์โมเดล `model.pkl` จะติดเข้าประวัติไปด้วย Git จึงแบ่งพื้นที่ทำงานในเครื่องออกเป็น **3 ส่วน** และเชื่อมต่อไปยังพื้นที่ที่ 4 คือ **Remote repository (`origin`)**:

1. **Working directory (โฟลเดอร์งาน)**: โฟลเดอร์ที่เราเปิดดูและแก้ไขไฟล์จริง ตรวจสถานะด้วย `git status`
2. **Staging area / index (ถาดเตรียมบันทึก)**: พื้นที่เตรียมสภาพไฟล์ทั้งหมดสำหรับ commit ถัดไป **ข้อสำคัญคือ staging area ไม่ได้ว่างเปล่าหลัง commit** แต่เริ่มต้นมีสภาพเท่ากับ commit ล่าสุด (`HEAD`) และ `git add` จะคัดลอกเนื้อหารุ่นใหม่ของไฟล์ที่เลือกเข้าไปแทนหรือเพิ่มเติมในถาดนี้ ตรวจความต่างจาก `HEAD` ด้วย `git diff --staged`
3. **Local repository (`.git`)**: คลังเก็บภาพถ่าย (commit) ทั้งหมดในเครื่อง ดูประวัติด้วย `git log --oneline` และ `git log -1`
4. **Remote repository (`origin`)**: คลังเก็บที่ปลายทาง (GitHub ใน LAB หรือ bare repo ในตัวอย่างจำลอง) ส่งงานขึ้นด้วย `git push`

หลังจากนักศึกษาสร้าง `make_data.py`, `train.py` (ตั้ง `random_state=42`) และรันเทรนตามส่วน 2 โฟลเดอร์จะมีไฟล์ใหม่ 5 ไฟล์ที่ Git ยังไม่ติดตาม ขณะที่ใน index ยังมีเพียง `README.md` ของ C1 และ `git diff --staged` ว่างเปล่า:

```text
$ git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints.csv
	make_data.py
	model.pkl
	result.txt
	train.py

nothing added to commit but untracked files present (use "git add" to track)
```

```text
$ git diff --staged
```

#### ขั้นที่ 1: เลือกเฉพาะไฟล์โค้ดเข้า staging area ด้วย `git add`

เราระบุชื่อไฟล์ทีละชื่อ (`git add train.py make_data.py`) หลีกเลี่ยงการเลือกทั้งโฟลเดอร์ เพื่อไม่ให้เผลอส่งข้อมูลหรือโมเดลเข้าประวัติ ไฟล์จริงในโฟลเดอร์ไม่ได้ย้ายหายไปไหน ส่วนใน index จะมี 3 ไฟล์ (`README.md` เดิม + สคริปต์ใหม่ 2 ไฟล์) และอีก 3 ไฟล์ยังคงเป็น Untracked

![ผลหลังสั่ง git add train.py make_data.py มีสคริปต์สองใบสว่างในถาด staging รวมเป็นสามไฟล์กับ README.md ขณะที่ complaints.csv, model.pkl และ result.txt ยังเป็น untracked](assets/w02-b-04.png)
*ภาพประกอบสร้างด้วย AI*

แสดงผล `git status` (คัดย่อ — คัดเฉพาะบรรทัดสถานะและชื่อไฟล์; บรรทัดในวงเล็บ (use "git ...") ที่เห็นในเครื่องจริงเป็นคำแนะนำที่ Git พิมพ์เอง สัปดาห์นี้ยังไม่ใช้):

```text
$ git add train.py make_data.py
$ git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
	new file:   make_data.py
	new file:   train.py

Untracked files:
	complaints.csv
	model.pkl
	result.txt
```

> **ลองทายก่อน commit**: หากสั่ง `git commit` ตอนนี้ ภาพถ่ายใหม่จะมีกี่ไฟล์? คำตอบคือ **3 ไฟล์** (`README.md`, `make_data.py`, `train.py`) เพราะ commit ถ่ายภาพทั้งถาด index ไม่ใช่เฉพาะสองไฟล์ที่เพิ่ง add

#### ขั้นที่ 2: บันทึกภาพถ่ายลง Local repository ด้วย `git commit`

เมื่อสั่ง `git commit -m` จะเกิด commit C2 (`c71c7b3`) ใน local repository สังเกต 3 จุดจากผลจริงด้านล่าง:
- ป้าย `HEAD -> main` ขยับมาที่ `c71c7b3` แต่ `origin/main` ยังอยู่ที่ `0a2f7fc` (`ahead of 'origin/main' by 1 commit`) — **ปลายทางยังไม่มีโค้ดสองไฟล์นี้**
- ถาด index ยังคงเก็บทั้ง 3 ไฟล์ตรงกับ `HEAD` สิ่งที่หายไปคือส่วนต่างรอ commit (`git diff --staged` ว่าง)
- อีก 3 ไฟล์ (`complaints.csv`, `model.pkl`, `result.txt`) ยังคงสถานะ Untracked อยู่ในโฟลเดอร์งานและไม่ได้เข้าไปใน C2

![ผลหลังสั่ง git commit เกิดภาพถ่าย C2 รหัส c71c7b3 เก็บทั้ง README.md, make_data.py และ train.py สถานะขึ้น ahead 1 โดยปลายทางยังอยู่ที่ C1](assets/w02-b-05.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ git commit -m 'Add training script with fixed random_state'
[main c71c7b3] Add training script with fixed random_state
 2 files changed, 84 insertions(+)
 create mode 100644 make_data.py
 create mode 100644 train.py
$ git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints.csv
	model.pkl
	result.txt

nothing added to commit but untracked files present (use "git add" to track)
```

ผลจาก `git log --oneline`:

```text
c71c7b3 (HEAD -> main) Add training script with fixed random_state
0a2f7fc (origin/main, origin/HEAD) Initial commit
```

#### ขั้นที่ 3: ส่ง commit ขึ้นปลายทางด้วย `git push`

เมื่อสั่ง `git push` (การส่งครั้งที่ 1 ใน LAB 2) ปลายทางจะขยับจาก `0a2f7fc` เป็น `c71c7b3` และมี 3 ไฟล์ (`README.md`, `make_data.py`, `train.py`) ส่วนในโฟลเดอร์งานของนักศึกษายังคงมีทั้ง 6 ไฟล์ตามเดิม (รวม `complaints.csv`, `model.pkl` และ `result.txt` ที่ยังไม่ได้ส่ง)

![การสั่ง git push ครั้งแรก ส่ง C2 รหัส c71c7b3 ขึ้นปลายทางให้มีสามไฟล์ ส่วนโฟลเดอร์ในเครื่องนักศึกษายังคงมีหกไฟล์ตามเดิม](assets/w02-b-06.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ git push
To /workspace/w02/canonical/main_lab/origin.git
   0a2f7fc..c71c7b3  main -> main
```

ผลจาก `git log --oneline` หลัง push (ป้าย `origin/main` เลื่อนตามมาตรงกับ `main` แล้ว):

```text
c71c7b3 (HEAD -> main, origin/main, origin/HEAD) Add training script with fixed random_state
0a2f7fc Initial commit
```

ณ จังหวะจบ LAB 2 นี้ สมมติว่าเพื่อนในทีม ML บนเครื่อง GPU สั่ง `git clone <url>` (ใช้ URL ของรีโปเดียวกัน) ลงเครื่องของตนเอง เพื่อนจะได้รับ 3 ไฟล์ (`README.md`, `make_data.py`, `train.py`) และประวัติถึง `c71c7b3` ทันที (เราจะกลับไปดูเครื่องของเพื่อนอีกครั้งในส่วน 5.2) ผลจาก `git log --oneline` บนเครื่องเพื่อน:

```text
c71c7b3 (HEAD -> main, origin/main, origin/HEAD) Add training script with fixed random_state
0a2f7fc Initial commit
```

---

<a id="sec-4"></a>

## 4. เก็บการทดลองให้ตรวจย้อนกลับได้

กลับสู่เครื่องนักศึกษาหลังจบ LAB 2 (ที่ C2 `c71c7b3`): โค้ดอยู่บนปลายทางแล้ว แต่ในโฟลเดอร์ยังมี `complaints.csv`, `model.pkl` และ `result.txt` ค้างอยู่ ส่วนนี้จะแยกให้ชัดว่าไฟล์ใดควรอยู่ใน Git ไฟล์ใดควรถูกกันด้วย `.gitignore` และเราจะบันทึกการทดลองพร้อมไล่หาความต่างรายบรรทัดด้วย `git diff` กับ `git log` อย่างไร

### 4.1 อะไรควรอยู่ใน Git และกฎของ `.gitignore`

![กล่อง Git รับไฟล์โค้ด ผลวัดขนาดเล็ก และ .gitignore ส่วนไฟล์ข้อมูล โมเดล และความลับถูกแยกไว้ข้างนอก](assets/story-02.jpg)
*ภาพประกอบสร้างด้วย AI*

เกณฑ์การคัดแยกไฟล์ในงาน ML:
- **ควรเก็บใน Git**: โค้ด (`train.py`, `make_data.py`), เอกสาร (`README.md`), กฎกันไฟล์ (`.gitignore`) และผลวัดขนาดเล็ก (`result.txt`) เพราะเป็นไฟล์ข้อความขนาดเล็ก อ่านความต่างรายบรรทัดได้ และทำให้แต่ละ commit บอกได้ว่าโค้ดรุ่นนั้นได้ผลเท่าไร
- **ไม่ควรเก็บใน Git**: ข้อมูล (`complaints.csv` — ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน **100 MiB** ผ่าน Git ปกติ จึงเก็บรุ่นด้วย DVC ในบทหลัง) และไฟล์โมเดล (`model.pkl` — สร้างใหม่ได้จากโค้ดกับข้อมูล และ Git แสดงความต่างรายบรรทัดของไฟล์ไบนารีไม่ได้)
- **ห้ามเก็บใน Git เด็ดขาด (คำเตือนด้านความปลอดภัยแยกต่างหาก)**: ความลับ เช่น token หรือไฟล์ `.env` เพราะทุกคนที่เข้าถึง repository จะมองเห็น และลบออกจากประวัติย้อนหลังได้ยาก อย่าพึ่ง `.gitignore` เป็นเกราะป้องกันความลับเพียงอย่างเดียว

เราใช้ไฟล์ **`.gitignore`** เพื่อบอก Git ว่าไฟล์หรือโฟลเดอร์ใดที่ยังไม่ได้ติดตามไม่ต้องถูกแสดงเป็น untracked (เขียนหนึ่งกฎต่อหนึ่งบรรทัด โดยเครื่องหมาย `/` ท้ายชื่อหมายถึงโฟลเดอร์ เช่น `__pycache__/`)

![ภาพประกอบตะแกรง .gitignore ที่กรองเฉพาะไฟล์ข้อมูล CSV ไฟล์โมเดล และ __pycache__ ออกจากการติดตามของ Git โดยไม่รวมความลับ](assets/w02-gitignore-filter.jpg)
*ภาพประกอบสร้างด้วย AI*

ในตัวอย่างภาคทฤษฎีเราสร้าง `.gitignore` 3 บรรทัด (ส่วนใน LAB 3 เมื่อใช้ตัวแก้ไฟล์ของ JupyterLab เราจะเพิ่ม `.ipynb_checkpoints/` เป็นบรรทัดที่ 4 ด้วย) จากนั้นตรวจด้วย `cat .gitignore` และ `git status`:

![ผลหลังสร้างไฟล์ .gitignore ไฟล์ complaints.csv และ model.pkl ยังอยู่ในโฟลเดอร์แต่ถูกกันออกจากรายการของ git status เหลือเพียง .gitignore และ result.txt](assets/w02-b-08.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ cat .gitignore
complaints.csv
model.pkl
__pycache__/
$ git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore
	result.txt

nothing added to commit but untracked files present (use "git add" to track)
```

สังเกตสองประเด็นสำคัญจากผลรันข้างต้น:
1. `complaints.csv` และ `model.pkl` ยังอยู่ในโฟลเดอร์ให้ `train.py` ใช้งานได้ตามเดิม แต่หายไปจากรายการ `Untracked files` ของ `git status` ส่วนไฟล์ความลับอย่าง `.env` ไม่ได้ถูกกันด้วยกฎชุดนี้ จึงต้องระวังไม่สร้างหรือนำไฟล์ความลับเข้าโปรเจกต์ตั้งแต่แรก
2. **`.gitignore` มีผลเฉพาะกับไฟล์ที่ Git ยังไม่ได้ติดตามเท่านั้น**: หากไฟล์ใดถูก `git add` และ `git commit` เข้าประวัติไปแล้ว การเพิ่มชื่อไฟล์นั้นลงใน `.gitignore` ทีหลังจะไม่หยุดการติดตามของ Git

**กลับสู่เครื่องนักศึกษาที่ C2**: เราเลือก `.gitignore` และ `result.txt` เข้า staging area แล้วบันทึกเป็น commit C3 (`da3d5ae`) — ตอนนี้เครื่องนักศึกษาขึ้น `ahead of 'origin/main' by 1 commit` และ `working tree clean` แต่เรายังไม่ `git push` เพราะจะทดลองต่ออีกสองรอบ

![ผลหลังสั่ง git add และ commit C3 รหัส da3d5ae เก็บ .gitignore และ result.txt รุ่น 0.880 ถาด staging มีครบห้าไฟล์ โฟลเดอร์สะอาดและสถานะขึ้น ahead 1](assets/w02-b-10.png)
*ภาพประกอบสร้างด้วย AI*

*(คัดเฉพาะบรรทัดที่เกี่ยวข้อง)*

```text
$ git add .gitignore result.txt
```

```text
$ git commit -m 'Ignore data and model files, track result'
[main da3d5ae] Ignore data and model files, track result
 2 files changed, 4 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 result.txt
$ git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

### 4.2 ทดลองตัด `days_late` และไล่ความต่างด้วย `git diff`

ลองจำลองการทดลอง: เราลบ `"days_late"` ออกจากรายการ `FEATURES` ใน `train.py` แล้วรัน `$ python train.py` ใหม่ พบว่า accuracy ลดลงจาก `0.880` เหลือ `0.858` (*คัดเฉพาะบรรทัดผลลัพธ์ หลังคำเตือน ConvergenceWarning เดิม*):

```text
accuracy = 0.858
```

#### ดูความต่างก่อน `git add` (Working directory เทียบ Staging area)

เมื่อ `HEAD` อยู่ที่ C3 (`da3d5ae`) และยังไม่ได้สั่ง `git add` คำสั่ง `git status` จะแจ้งว่า `result.txt` และ `train.py` ถูกแก้ไข (`modified`) ส่วน `git diff` จะแสดงความต่างรายบรรทัดระหว่าง working directory กับ staging area โดยบรรทัด `-` คือของเดิม และ `+` คือของใหม่

![สถานะหลังตัด days_late และรันเทรนได้ 0.858 ที่ HEAD=C3 คำสั่ง git diff เทียบโฟลเดอร์งานกับถาด staging เห็นทั้งบรรทัด FEATURES และผลวัดที่เปลี่ยน](assets/w02-b-11.png)
*ภาพประกอบสร้างด้วย AI*

*(แสดงผล `git diff` เต็มครั้งแรก)*

```text
$ git diff
diff --git a/result.txt b/result.txt
index 47861fc..c93b5bb 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.880
+accuracy = 0.858
diff --git a/train.py b/train.py
index dff7999..acef22b 100644
--- a/train.py
+++ b/train.py
@@ -4,7 +4,7 @@ from sklearn.linear_model import LogisticRegression
 from sklearn.metrics import accuracy_score
 from sklearn.model_selection import train_test_split
 
-FEATURES = ["order_value", "days_late", "prev_complaints",
+FEATURES = ["order_value", "prev_complaints",
             "contact_count", "message_length", "is_vip"]
 
 df = pd.read_csv("complaints.csv")
```

#### ดูความต่างหลัง `git add` (Staging area เทียบ `HEAD`)

ทันทีที่เราสั่ง `git add train.py result.txt` เนื้อหาใน working directory กับ staging area จะตรงกัน ทำให้ `git diff` (ไม่ใส่ตัวเลือก) **ว่างเปล่า** หากต้องการตรวจดูสิ่งที่จะเข้า commit ถัดไปเทียบกับ `HEAD` (C3) ต้องใช้ `git diff --staged`

![ผลหลังสั่ง git add train.py result.txt ทำให้ git diff ว่างเปล่า แต่ git diff --staged ยังแสดงความต่างของผลวัดและบรรทัด FEATURES เทียบกับ C3](assets/w02-b-12.png)
*ภาพประกอบสร้างด้วย AI*

*(คัดเฉพาะบรรทัดที่เกี่ยวข้อง — เห็น `git diff` ว่าง และ `git diff --staged` แสดงคู่ที่เปลี่ยนทั้งสองไฟล์)*

```text
$ git add train.py result.txt
```

```text
$ git diff
```

```text
$ git diff --staged
```

```text
-accuracy = 0.880
+accuracy = 0.858
```

```text
-FEATURES = ["order_value", "days_late", "prev_complaints",
+FEATURES = ["order_value", "prev_complaints",
```

#### บันทึกการทดลองที่ผลลดลงเป็น C4 และเทียบคู่ commit ด้วย `HEAD~1`

ผลการทดลองที่แย่ลงก็มีค่าเพราะเป็นหลักฐานว่าเราเคยลองตัดตัวแปรนี้แล้ว จึงบันทึกเป็น C4 (`ef030d6`) ตอนนี้นำ `origin/main` อยู่ 2 commits และเมื่อ **`HEAD` อยู่ที่ C4** คำสั่ง `git diff HEAD~1 HEAD -- result.txt` จะเทียบจาก C3 (`HEAD~1`) ไปยัง C4 (`HEAD`) เห็นผลลดจาก `0.880` เป็น `0.858` โดยไม่ต้องเทรนใหม่

![ผลหลัง commit C4 รหัส ef030d6 สถานะขึ้น ahead 2 และเมื่อ HEAD อยู่ที่ C4 คำสั่ง git diff HEAD~1 HEAD -- result.txt แสดงผลลดจาก 0.880 เป็น 0.858](assets/w02-b-13.png)
*ภาพประกอบสร้างด้วย AI*

*(คัดเฉพาะบรรทัดที่เกี่ยวข้อง — ยืนยัน `HEAD` ที่ C4 ด้วย `git log -1` แล้วเทียบคู่ C3→C4)*

```text
$ git commit -m 'Experiment: train without days_late'
[main ef030d6] Experiment: train without days_late
 2 files changed, 2 insertions(+), 2 deletions(-)
```

```text
$ git log -1
commit ef030d68cea048e7bed4eb6a572dd33b572c2a81
Author: Somchai Student <student@example.com>
Date:   Sun Dec 13 09:15:00 2026 +0700

    Experiment: train without days_late
$ git diff HEAD~1 HEAD -- result.txt
diff --git a/result.txt b/result.txt
index 47861fc..c93b5bb 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.880
+accuracy = 0.858
```

#### คืน `days_late` กลับเป็น C5 และสังเกตตำแหน่ง `HEAD` ที่เลื่อนไป

จากนั้นเราใส่ `"days_late"` กลับเข้าไปใน `FEATURES` แล้วรัน `python train.py` ผลจะกลับเป็น `accuracy = 0.880` เมื่อ `git add` และ `git commit` เป็น C5 (`35cc479`) เครื่องจะนำ `origin/main` อยู่ 3 commits

ข้อสำคัญคือ **ตัวชี้ `HEAD` เลื่อนมาที่ C5 แล้ว** ดังนั้นคำสั่งเดิม `git diff HEAD~1 HEAD -- result.txt` จึงเปลี่ยนเป็นเทียบ C4 → C5 (`0.858` → `0.880`) ยืนยันว่าผลกลับมาเท่าค่าฐานแล้ว:

```text
$ git add train.py result.txt
$ git commit -m 'Put days_late back: accuracy returns to 0.880'
[main 35cc479] Put days_late back: accuracy returns to 0.880
 2 files changed, 2 insertions(+), 2 deletions(-)
```

```text
$ git diff HEAD~1 HEAD -- result.txt
diff --git a/result.txt b/result.txt
index c93b5bb..47861fc 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.858
+accuracy = 0.880
```

#### ส่งทั้ง 3 commit (C3–C5) ขึ้นปลายทางในการ `git push` ครั้งที่สอง

เมื่อสั่ง `git push` รอบนี้ Git จะส่ง C3, C4 และ C5 ขึ้นปลายทางพร้อมกัน (`c71c7b3..35cc479`) ปลายทางจึงมีครบ 5 commit และ 5 ไฟล์ (`.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py`) ส่วน `complaints.csv` กับ `model.pkl` ยังคงอยู่ในเครื่องนักศึกษาเท่านั้น

![การสั่ง git push ครั้งที่สอง ส่ง C3 ถึง C5 ขึ้นปลายทางครบห้า commit และห้าไฟล์ ขณะที่ complaints.csv กับ model.pkl ยังอยู่เฉพาะในเครื่องนักศึกษา](assets/w02-b-17.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ git push
To /workspace/w02/canonical/main_lab/origin.git
   c71c7b3..35cc479  main -> main
```

### 4.3 อ่านประวัติและข้อมูลใน commit ด้วย `git log --oneline` และ `git log -1`

เมื่อส่งครบทั้ง 5 รุ่นแล้ว เราใช้ **`git log --oneline`** ดูสายประวัติย่อจากรุ่นล่าสุด (`HEAD`) ย้อนลงไปจนถึง `Initial commit` (ประวัติสายเดียวในบทนี้ไล่จากลูกกลับไปหา commit ก่อนหน้า หรือ `parent` จนถึง commit แรก ส่วนใน Week 03 เมื่อรวมสาขาแบบ merge หนึ่ง commit จะมี parent ได้ 2 ตัว):

```text
35cc479 (HEAD -> main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
ef030d6 Experiment: train without days_late
da3d5ae Ignore data and model files, track result
c71c7b3 Add training script with fixed random_state
0a2f7fc Initial commit
```

หากต้องการดูรายละเอียดเต็มของ 1 commit (รหัสแฮช **SHA-1** เต็ม 40 ตัวอักษร, ชื่อและอีเมลผู้บันทึก `Author`, วันเวลา `Date` และข้อความอธิบาย) ใช้ **`git log -1`** (ตัวอย่างเมื่อ `HEAD` อยู่ที่ C4 ในส่วน 4.2):

```text
$ git log -1
commit ef030d68cea048e7bed4eb6a572dd33b572c2a81
Author: Somchai Student <student@example.com>
Date:   Sun Dec 13 09:15:00 2026 +0700

    Experiment: train without days_late
```

ภายในแต่ละ commit Git เก็บทั้งสภาพไฟล์ทั้งหมด (snapshot), ตัวชี้กลับไปหา commit ก่อนหน้า (`parent`), ผู้บันทึก, วันเวลา และข้อความ โดยรหัส SHA-1 คำนวณจากข้อมูลทั้งหมดนี้รวมกัน ทำให้ commit ที่สร้างแล้วแก้ไขย้อนหลังไม่ได้

> **จุดสังเกตเรื่องประวัติการทดลอง**: C3 (`da3d5ae`) กับ C5 (`35cc479`) มีเนื้อหาไฟล์ทั้ง 5 ไฟล์เหมือนกันทุกบรรทัด แต่มีรหัส commit ต่างกันเพราะ C5 ต่อยอดมาจาก C4 (`ef030d6`) — นี่คือเหตุผลที่การเก็บผลทดลองที่แย่ลงไว้ในประวัติมีคุณค่า เพราะบอกทีมได้ว่าเคยลองตัด `days_late` แล้วผลตกจริง

**ขอบเขตของ Git ในงาน ML**: Git ตอบได้ว่าโค้ดอยู่ที่ไหน รุ่นใดให้ผลเท่าไร และบรรทัดใดเปลี่ยนระหว่างรุ่น แต่ Git **ไม่ได้** เก็บรุ่นของไฟล์ข้อมูล (`complaints.csv`) และไฟล์โมเดล (`model.pkl`) หากข้อมูลถูกเปลี่ยนโดยไม่ผ่านสคริปต์ Git จะไม่รู้ ซึ่งเราจะใช้ DVC แก้ปัญหานี้หลังจบหัวข้อ Git

---

<a id="sec-5"></a>

## 5. รับงานและเชื่อมปลายทาง

ในส่วนนี้เรากลับไปมองประวัติชุดเดิมตั้งแต่จบ LAB 2 (C2) โดยจับตาป้ายบอกตำแหน่งทั้ง 3 จุด จากนั้นย้ายไปดูเครื่องของเพื่อนทีม ML เพื่อเข้าใจ `git fetch` กับ `git pull` บนท่อ 4 พื้นที่ และปิดท้ายด้วยเส้นทาง `git init` สำหรับกรณีเริ่มจากโฟลเดอร์โค้ดในเครื่อง

### 5.1 ป้าย `main`, `origin/main` และสถานะ `ahead` ทีละขั้น

ใน local repository มีป้ายบอกตำแหน่งสำคัญ 2 ตัวที่ต้องแยกออกจากตำแหน่งจริงบนปลายทาง:
- **`main` (ในเครื่อง)**: ป้ายของ branch ที่เรากำลังทำงานอยู่ ขยับไปข้างหน้าทุกครั้งที่สั่ง `git commit`
- **`origin/main` (ในเครื่อง)**: **remote-tracking branch** (รูปแบบ `<remote>/<branch>`) ที่เก็บค่าจากครั้งที่ Git อัปเดตป้ายล่าสุด (เช่น `clone`, `push`, `fetch`, `pull`)
- **`main` (ปลายทาง)**: ตำแหน่งจริงบน GitHub (หรือ bare repo ในตัวอย่างนี้)

หลังจบ LAB 2 (Push 1) ทั้งสามป้ายตรงกันที่ C2 (`c71c7b3`) จากนั้นบนเครื่องนักศึกษา เมื่อสร้าง C3 → C4 → C5 โดยยังไม่ส่ง ป้าย `main` ในเครื่องจะขยับนำหน้าทีละขั้น ทำให้ `git status` แสดง `Your branch is ahead of 'origin/main' by 1 commit.` → `by 2 commits.` → `by 3 commits.` ขณะที่ `origin/main` ในเครื่องและ `main` ปลายทางยังหยุดอยู่ที่ C2 ตลอด

![มุมมองเครื่องนักศึกษาหลัง commit C4 ป้าย main อยู่ที่ ef030d6 นำหน้า origin/main และปลายทางซึ่งยังอยู่ที่ c71c7b3 เป็นสถานะ ahead by 2 commits](assets/w02-d-03.png)
*ภาพประกอบสร้างด้วย AI*

หลังสั่ง `git push` ครั้งที่สอง `git status` กลับมาเป็น `Your branch is up to date with 'origin/main'.` (ป้ายทั้งสามชี้ `35cc479` เหมือนกัน ส่วนเครื่องเพื่อนยังอยู่ที่ C2)

![มุมมองเครื่องนักศึกษาหลังสั่ง git push ครั้งที่สอง ป้าย main ในเครื่อง origin/main และ main ปลายทางขยับตรงกันที่ 35cc479 ทั้งสามตำแหน่ง](assets/w02-d-05.png)
*ภาพประกอบสร้างด้วย AI*

### 5.2 ทำไมเพื่อนเห็นว่าเป็นรุ่นล่าสุดทั้งที่เราส่งงานแล้ว (`git fetch` กับ `git pull`)

เปลี่ยนมุมมองมาที่เครื่อง GPU ของเพื่อนทีม ML ซึ่งเคย `git clone` ไว้ตั้งแต่ตอนจบ LAB 2 (C2) ตัวอย่างนี้จำลองปลายทางด้วย bare repo `/workspace/w02/canonical/main_lab/origin.git`

#### ก่อน `git fetch`: เครื่องเพื่อนยังเข้าใจว่าตัวเองเป็นรุ่นล่าสุด

แม้ปลายทางจะไปถึง C5 (`35cc479`) แล้ว แต่ `git status` เทียบเฉพาะข้อมูลที่มีอยู่ในเครื่องเพื่อน (คือ `main` เทียบกับ `origin/main` ที่เครื่องจำไว้) ไม่ได้ออกอินเทอร์เน็ต จึงรายงานว่า `up to date`

![มุมมองเครื่องเพื่อนก่อน fetch ป้าย main และ origin/main ในเครื่องเพื่อนยังอยู่ c71c7b3 ทำให้ status แจ้ง up to date ขณะที่ปลายทางไปถึง 35cc479 แล้ว](assets/w02-d-07.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

> **ลองทายก่อนรับประวัติ**: หากเพื่อนสั่ง `git fetch` ตอนนี้ ในโฟลเดอร์งานของเพื่อนจะมี `result.txt` โผล่มาหรือยัง?

#### หลัง `git fetch`: ได้ประวัติใหม่และรู้ว่า `behind 3` แต่ไฟล์ในโฟลเดอร์ยังไม่เปลี่ยน

คำสั่ง `git fetch` ดึง commit ใหม่จากปลายทางมาเก็บใน `.git` และขยับป้าย `origin/main` ไปที่ `35cc479` แต่ **ไม่แตะ `main` และไม่แก้ไฟล์ใน working directory** จึงปลอดภัยสำหรับใช้ตรวจดูความเปลี่ยนแปลงจากทีมได้ทุกเมื่อ

![มุมมองเครื่องเพื่อนหลัง git fetch ป้าย origin/main เลื่อนไป 35cc479 และ status แจ้ง behind by 3 commits ส่วนป้าย main ยังอยู่ c71c7b3 และไฟล์ในโฟลเดอร์ยังมีเพียงสามชื่อเดิม](assets/w02-d-08.png)
*ภาพประกอบสร้างด้วย AI*

*(หลัง `git fetch` โฟลเดอร์งานของเพื่อนยังมี 3 ไฟล์เดิมคือ `README.md`, `make_data.py`, `train.py`)*

```text
$ git fetch
From /workspace/w02/canonical/main_lab/origin
   c71c7b3..35cc479  main       -> origin/main
$ git status
On branch main
Your branch is behind 'origin/main' by 3 commits, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

#### หลัง `git pull`: เลื่อน `main` ตามมาและอัปเดตไฟล์ในโฟลเดอร์แบบ Fast-forward

เมื่อ `main` ตามหลัง `origin/main` อยู่ในสายเดียวและโฟลเดอร์งานสะอาด เพื่อนสั่ง `git pull` เพื่อนำความเปลี่ยนแปลงเข้ามาใช้งาน Git จะเลื่อน `main` ไปที่ `35cc479` แบบ **Fast-forward** (ไม่มี commit ที่ 6 เกิดขึ้น) และเพิ่ม `.gitignore` กับ `result.txt` ลงในโฟลเดอร์ (จาก 3 ไฟล์เป็น 5 ไฟล์)

![มุมมองเครื่องเพื่อนหลัง git pull ป้าย main ขยับตรงกับ origin/main และปลายทางที่ 35cc479 แบบ Fast-forward และเพิ่มไฟล์ .gitignore กับ result.txt ลงในโฟลเดอร์](assets/w02-d-09.png)
*ภาพประกอบสร้างด้วย AI*

*(ไฟล์ในโฟลเดอร์เพิ่มจาก 3 เป็น 5 ไฟล์คือ `.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py`)*

```text
$ git pull
Updating c71c7b3..35cc479
Fast-forward
 .gitignore | 3 +++
 result.txt | 1 +
 2 files changed, 4 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 result.txt
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

### 5.3 ท่อ 4 พื้นที่และสูตร `git pull = git fetch + รวมเข้า main แบบ Fast-forward`

เมื่อมองคำสั่งทั้งหมดบนท่อเดียวกัน (Working directory ↔ Staging area ↔ Local repository ↔ Remote repository) จะเห็นขอบเขตของแต่ละคำสั่งชัดเจน:
- **ขาส่งออก**: `git add` (Working dir → Staging), `git commit` (Staging → Local repo), `git push` (Local repo → Remote)

![ท่อขาส่งออกครบทั้งสามขั้น ได้แก่ git add จากโฟลเดอร์เข้าถาด staging, git commit ลง Local Repo และ git push ส่ง C1 ถึง C2 ขึ้น Remote](assets/w02-e-05.png)
*ภาพประกอบสร้างด้วย AI*

- **ขารับเข้า**: `git fetch` ดึงประวัติจาก Remote มาหยุดที่ Local repository (อัปเดตเฉพาะที่คั่น `origin/main`) ส่วน `git pull` ทำ `fetch` แล้วต่อด้วยการรวมเข้า `main`, index และ working directory

![ท่อขารับเข้าเมื่อใช้ git fetch ดึงประวัติใหม่มาหยุดเฉพาะที่ Local Repo โดยไม่แตะถาด staging และโฟลเดอร์งาน](assets/w02-e-06.png)
*ภาพประกอบสร้างด้วย AI*

![ท่อขารับเข้าเมื่อใช้ git pull แยกเป็นสองช่วง คือ fetch ลงที่คั่นใน Local Repo แล้วรวมเข้า main แบบ Fast-forward พร้อมอัปเดต index และโฟลเดอร์งาน](assets/w02-e-07.png)
*ภาพประกอบสร้างด้วย AI*

![หน้าสูตร git pull = git fetch + รวมเข้า main แบบ Fast-forward ในกรณีสายเดียวและงานสะอาด](assets/w02-e-08.png)
*ภาพประกอบสร้างด้วย AI*

ในสัปดาห์นี้ทำงานบนสาขา `main` สายเดียวและโฟลเดอร์สะอาด การสั่ง `git pull` จึงเลื่อน `main` ขึ้นไปหา `origin/main` แบบ **Fast-forward** โดยอัตโนมัติ (การแตกสาขา, การรวมแบบ 3-way และการแก้ conflict จะเรียนใน Week 03)

### 5.4 เส้นทางสร้าง repository จากโค้ดในเครื่อง (`git init` และคำสั่ง `remote`)

> **สาธิตแยก · ไม่ทำใน LAB 1–3**: ตัวอย่างต่อไปนี้ใช้ repository แยก (`/workspace/w02/canonical/init_demo/complaint-urgency-local`) และ bare repo เปล่า (`/workspace/w02/canonical/init_demo/origin.git`) เพื่อแสดงวิธีนำโฟลเดอร์โค้ดที่มีอยู่แล้วขึ้นปลายทางเปล่า ไม่มีไฟล์หรือรหัส commit ปะปนกับสาย C1–C5

ต่อจากขั้น `git init` ในส่วน 3.2 ขั้นแรกให้เลือกไฟล์และสร้าง commit แรก — ตัวอย่างนี้ได้รหัส `10b193c` บนสาขา `master` (รหัสที่คุณได้อาจต่างกัน ให้ตรวจชื่อสาขา จำนวน commit และรายชื่อไฟล์แทน):

```text
$ git add make_data.py train.py
$ git commit -m 'Initial commit'
[master (root-commit) 10b193c] Initial commit
 2 files changed, 84 insertions(+)
 create mode 100644 make_data.py
 create mode 100644 train.py
```

#### จัดการชื่อปลายทางด้วย `git remote`

เมื่อเริ่มจาก `git init` เครื่องจะยังไม่มี remote ใด ๆ (`git remote -v` ว่างเปล่า) เราใช้กลุ่มคำสั่ง `git remote` เพื่อผูกชื่อ เปลี่ยนชื่อ หรือถอดการตั้งค่าปลายทางในเครื่อง (คำสั่ง `git remote -v` อ่านค่าตั้งใน `.git/config` เท่านั้น ไม่ได้ทดสอบการเชื่อมต่อเครือข่าย และ `git remote remove` ลบเฉพาะชื่ออ้างอิงในเครื่อง ไม่ได้ลบ repository บน GitHub)

![การผูกชื่อปลายทางด้วย git remote add origin และตรวจด้วย git remote -v เห็นทั้งทิศ fetch และ push](assets/w02-c-03.png)
*ภาพประกอบสร้างด้วย AI*

![สภาพตัวอย่างที่มีป้ายชื่อเสริม backup ผูกไว้คู่กับ origin เมื่อตรวจด้วย git remote -v](assets/w02-c-04.png)
*ภาพประกอบสร้างด้วย AI*

![การเปลี่ยนชื่อป้าย backup เป็น upstream ด้วย git remote rename โดยปลายทางจริงและป้าย origin ไม่กระทบ](assets/w02-c-05.png)
*ภาพประกอบสร้างด้วย AI*

![การถอดป้ายเสริม upstream ด้วย git remote remove เหลือเฉพาะ origin และสาขาในเครื่องยังเป็น master](assets/w02-c-06.png)
*ภาพประกอบสร้างด้วย AI*

*(คัดเฉพาะบรรทัดที่เกี่ยวข้อง — ผูก `origin` แล้วดูสภาพตัวอย่างที่มีป้ายเสริม `backup` ผูกไว้แล้ว จากนั้น `rename` และ `remove`)*

```text
$ git remote -v
$ git remote add origin "/workspace/w02/canonical/init_demo/origin.git"
$ git remote -v
origin	/workspace/w02/canonical/init_demo/origin.git (fetch)
origin	/workspace/w02/canonical/init_demo/origin.git (push)
```

ในสภาพตัวอย่างที่มีป้ายชื่อเสริม `backup` ผูกไว้คู่กับ `origin` แล้ว เมื่อตรวจด้วย `git remote -v` จะเห็นชื่อ remote ทั้งสองคู่ จากนั้นลองเปลี่ยนชื่อด้วย `rename` และถอดออกด้วย `remove`:

```text
$ git remote -v
backup	/workspace/w02/canonical/init_demo/origin.git (fetch)
backup	/workspace/w02/canonical/init_demo/origin.git (push)
origin	/workspace/w02/canonical/init_demo/origin.git (fetch)
origin	/workspace/w02/canonical/init_demo/origin.git (push)
$ git remote rename backup upstream
$ git remote -v
origin	/workspace/w02/canonical/init_demo/origin.git (fetch)
origin	/workspace/w02/canonical/init_demo/origin.git (push)
upstream	/workspace/w02/canonical/init_demo/origin.git (fetch)
upstream	/workspace/w02/canonical/init_demo/origin.git (push)
$ git remote remove upstream
$ git remote -v
origin	/workspace/w02/canonical/init_demo/origin.git (fetch)
origin	/workspace/w02/canonical/init_demo/origin.git (push)
```

#### ปัญหาชื่อ branch ไม่ตรง (`master` กับ `main`) และการส่งครั้งแรกด้วย `-u`

ตั้งแต่ 1 ตุลาคม 2020 GitHub ใช้ `main` เป็นชื่อ branch เริ่มต้นของ repository ใหม่ หาก branch ในเครื่องยังชื่อ `master` แล้วเราสั่ง `git push -u origin main` คำสั่งจะล้มเหลวด้วย `src refspec main does not match any` เพราะในเครื่องยังไม่มี branch ชื่อ `main` ให้ส่ง

![ป้ายห้ามบนคำสั่ง git push -u origin main ใน repo สาธิตแยกที่ branch ในเครื่องยังชื่อ master ทำให้เกิด error: src refspec main does not match any](assets/w02-c-07.png)
*ภาพประกอบสร้างด้วย AI*

```text
$ git push -u origin main
error: src refspec main does not match any
error: failed to push some refs to '/workspace/w02/canonical/init_demo/origin.git'
[exit_code=1]
```

*(หมายเหตุ: บรรทัด `[exit_code=1]` เป็นป้ายจากเครื่องมือบันทึกผลเพื่อบอกว่าคำสั่งล้มเหลว ใน PowerShell จริงจะไม่พิมพ์บรรทัดนี้)*

**วิธีแก้**: ในรีโปสาธิตที่เพิ่งสร้าง เราทราบตั้งแต่ต้นว่ามีเพียง `master` ใช้ `git status` ดูชื่อสาขาปัจจุบันเท่านั้น ถ้าไม่แน่ใจว่ามี `main` เดิมที่ต้องเก็บให้หยุด (เพราะ `-M` จะบังคับแทนที่ชื่อเดิมที่มีอยู่) ผู้ที่เริ่มจาก `git clone` ได้ `main` อยู่แล้วข้ามขั้นนี้ได้ จากนั้นเปลี่ยนชื่อสาขาปัจจุบันเป็น `main` ด้วย `git branch -M main` แล้วส่งขึ้นปลายทางครั้งแรกด้วย `git push -u origin main` โดย `-u` ผูก `main` กับ `origin/main` เพื่อให้ครั้งถัดไปพิมพ์เพียง `git push` ได้

![การเปลี่ยนชื่อสาขาในเครื่องจาก master เป็น main ด้วย git branch -M main โดยคงรหัส commit 10b193c เดิมไว้](assets/w02-c-08.png)
*ภาพประกอบสร้างด้วย AI*

![ผลหลังส่งสำเร็จด้วย git push -u origin main ป้ายในเครื่องและปลายทางตรงกันที่ 10b193c พร้อมผูกคู่ติดตาม origin/main](assets/w02-c-09.png)
*ภาพประกอบสร้างด้วย AI*

*(คัดเฉพาะบรรทัดที่เกี่ยวข้อง)*

```text
$ git branch -M main
```

```text
$ git push -u origin main
To /workspace/w02/canonical/init_demo/origin.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

```text
$ git branch -r
  origin/main
```

ผลจาก `git log --oneline`:

```text
10b193c (HEAD -> main, origin/main) Initial commit
```

ใน LAB 1–3 เราเลือกสร้าง repository พร้อม `README.md` บน GitHub แล้วใช้ `git clone` ลงมาแทน เพื่อให้ได้สาขา `main` และชื่อ `origin` พร้อมใช้งานตั้งแต่ต้น

---

<a id="sec-6"></a>

## 6. เตรียมสิทธิ์และตั้งค่า Git ก่อนทำ LAB

ก่อนเริ่มลงมือใน LAB 1 เราต้องเข้าใจสองเรื่องที่มือใหม่มักสับสน คือ **การยืนยันตัวตนกับ GitHub ด้วย Personal Access Token (PAT)** กับ **การตั้งค่าชื่อผู้สร้าง commit ใน `git config`** ซึ่งเป็นคนละกลไกกัน (และต่างจาก **รหัสผ่าน SSH `passwd`** ที่ใช้เข้า container `devtools` ด้วย)

### 6.1 Personal Access Token (PAT) สำหรับ HTTPS

**ทำไม GitHub ไม่รับรหัสผ่านบัญชี**: เมื่อใช้ Git ผ่านโปรโตคอล HTTPS GitHub ไม่อนุญาตให้ใช้รหัสผ่านของบัญชีหลักโดยตรง แต่ให้ใช้ **Personal Access Token (PAT)** แทน เพื่อจำกัดสิทธิ์และเพิกถอนเฉพาะ token ได้ทันทีหากหลุดรอดโดยไม่ต้องเปลี่ยนรหัสผ่านหลัก

![เส้นทางจาก devtools ไป GitHub สองเส้น เส้นบนรหัสผ่านบัญชีถูกกั้น ส่วนเส้นล่างใช้ personal access token ผ่าน HTTPS ไปยัง complaint-urgency](assets/git-13-pat-why.jpg)
*ภาพประกอบสร้างด้วย AI*

**Fine-grained PAT จำกัดความเสี่ยงได้ 3 ด้าน** (เหมาะสำหรับงานจริงที่ต้องการแยกสิทธิ์รายโปรเจกต์):

![บัตร Fine-grained PAT เชื่อมกับ 3 ขอบเขตจำกัด ได้แก่ เฉพาะ repository complaint-urgency สิทธิ์ Contents: Read and write และอายุ 90 วัน](assets/git-14-pat-fine-grained.jpg)
*ภาพประกอบสร้างด้วย AI*

- **จำกัด repository ที่เข้าถึงได้**: เลือกเฉพาะ `complaint-urgency` เพื่อไม่ให้กระทบ repository อื่นหาก token หลุด
- **จำกัดสิทธิ์**: เลือก **Contents: Read and write** ซึ่งพอดีสำหรับ `clone` และ `push` (หากตั้ง Read-only จะ `push` ไม่ผ่าน)
- **จำกัดอายุ**: เช่น 90 วัน ให้หมดอายุเองเมื่อจบช่วงใช้งาน

**สิ่งที่ใช้ใน LAB 1 คือ Tokens (classic)**: ตัวอย่างใน LAB 1 เลือก Note `devtools-mlops`, อายุ **30 วัน** และ scope **`repo`** เนื่องจากสิทธิ์ `repo` ของ Classic ครอบคลุม repository ทั้งหมดที่บัญชีเข้าถึงได้ (เลือกจำกัดเฉพาะ `complaint-urgency` ไม่ได้) **จึงควรใช้บัญชีฝึกที่ไม่มีงานสำคัญ** และตรวจเช็กว่าไม่ได้เลือกกลุ่มสิทธิ์เกินจำเป็น (เช่น `workflow`, `delete_repo`, `admin:...`)

**token มีค่าเท่ากับรหัสผ่าน — ห้าม 3 อย่างเด็ดขาด**:

![ป้ายห้าม 3 ข้อสำหรับ token ได้แก่ ห้ามใส่ใน URL คำสั่ง ห้ามเขียนลงไฟล์เช่น .env และห้ามถ่ายภาพหน้าจอหรือส่งในแชต](assets/git-15-pat-dont.jpg)
*ภาพประกอบสร้างด้วย AI*

1. **ห้ามใส่ token ใน URL** เช่น `https://<token>@github.com/...` เพราะ Git จะบันทึกลงใน `.git/config` และคำสั่งจะค้างอยู่ในประวัติของ shell
2. **ห้ามเขียน token ลงในไฟล์ของโปรเจกต์** เช่น โค้ด Python หรือไฟล์ `.env`
3. **ห้ามส่ง token ให้ผู้อื่นหรือถ่ายภาพหน้าจอที่เห็น token** — ต้องหยุดแชร์หน้าจอและปิดการบันทึกวิดีโอก่อนกด Generate token และก่อนวาง token ที่ช่อง Password ทุกครั้ง

หาก token หลุดหรือหาย ให้เข้าไปเพิกถอนทันทีที่ **GitHub → Settings → Developer settings → Personal access tokens** แล้วสร้างใหม่

### 6.2 การตั้งค่า Git (`git config`) และตัวจำ token ชั่วคราว

ค่าตั้งของ Git ที่ใช้บ่อยมี 2 ระดับ ได้แก่ ระดับ **`--global`** (เก็บใน `~/.gitconfig` มีผลกับทุก repository ของผู้ใช้ใน container `devtools` ส่วนตัว) และระดับ **local** (เก็บใน `.git/config` มีผลเฉพาะ repository นั้น และหากตั้งค่าเดียวกันทั้งสองระดับ ระดับ local จะมีผลเหนือกว่า)

- **`user.name` และ `user.email`** คือชื่อและอีเมลที่ Git เขียนกำกับลงใน commit เท่านั้น **ไม่ใช่** บัญชีที่ใช้ยืนยันตัวตนกับ GitHub (ควรใช้อีเมลที่ตรงกับบัญชี GitHub หรืออีเมล `noreply` จาก GitHub เพื่อผูกประวัติให้ถูกต้อง)
- **`init.defaultBranch main`** กำหนดให้ repository ที่สร้างใหม่ด้วย `git init` ในเครื่องใช้ชื่อ branch หลักว่า `main`
- **`credential.helper "cache --timeout=14400"`** ให้ Git จำ token ไว้ในหน่วยความจำชั่วคราว **4 ชั่วโมง** (14,400 วินาที) โดยไม่เขียนลงดิสก์ — **ต้องแยกอายุ cache 4 ชั่วโมง ออกจากอายุ token 30 วันบน GitHub** เมื่อ cache หมดเวลาหรือสั่ง `git credential-cache exit` เพื่อล้างความจำทันที จะเป็นเพียงการให้ Git ลืมในเครื่อง **ไม่ได้เพิกถอน token บน GitHub**

คำสั่งตั้งค่าและตรวจเช็กทีละรายการก่อนเริ่ม clone ใน LAB 1 (**เปลี่ยนชื่อและอีเมลตัวอย่างเป็นข้อมูลของคุณเองก่อนรันระดับ `--global` บนเครื่องส่วนตัว** — ในเครื่องทดสอบ `git config --global --list` แสดง `user.name=Somchai Student`, `user.email=student@example.com`, `init.defaultbranch=main`):

```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
git config --global init.defaultBranch main
git config --global credential.helper "cache --timeout=14400"
```

ตรวจค่าทีละรายการ (เวลาสาธิตให้ตรวจเฉพาะ `credential.helper` เพื่อหลีกเลี่ยงการฉายอีเมลส่วนตัว):

```bash
git config --global --get credential.helper
```

คำสั่งเสริมสำหรับตรวจค่าและล้าง cache: `git config --global --list` (ดูค่าตั้งระดับ `--global` ทั้งหมดเมื่อไม่ได้แชร์หน้าจอ), `git config --global --get <key>` (ดูทีละรายการ) และ `git credential-cache exit` (ล้าง token ออกจากหน่วยความจำทันที)

---

<a id="sec-7"></a>

## 7. ลงมือ LAB 1 → 2 → 3

ก่อนเริ่ม LAB 1 ให้ตรวจใน **Docker Desktop → Containers** ว่า `devtools` กำลังรัน จากนั้นลองเข้าเครื่องฝึกทั้งสองทาง

1. **SSH** เปิด PowerShell หรือ Terminal แล้วพิมพ์ `ssh root@localhost -p 2222` ครั้งแรกตรวจลายนิ้วมือก่อนตอบ `yes` รหัสฝึก `passwd` จะไม่ปรากฏบนจอ และใช้คนละส่วนกับ GitHub PAT
2. **JupyterLab** เปิด [หน้าแล็บ](http://localhost:8885/lab) ดับเบิลคลิก **workspace** ทางซ้าย กด **+** แล้วเลือก **Other → Terminal** ใน Launcher

ใช้ `cd /workspace` ใน SSH ส่วน Terminal ใหม่ของ JupyterLab ให้ตรวจตำแหน่งได้เลย ทั้งสองทางใช้ `pwd` และ `git --version` เมื่อได้ตำแหน่งและเลขรุ่นเดียวกัน ให้เลือกหน้าต่างหนึ่งเพื่อตั้งค่า Git ใน LAB 2–3 ให้เปิดตัวแก้ไฟล์ของ JupyterLab คู่กันแล้วกด `Ctrl+S` ก่อนรันโค้ดทุกครั้ง

รหัสย่อ commit ของแต่ละคนจะต่างจากตัวอย่างในภาคทฤษฎีและในคู่มือได้ตามเวลาที่สร้างและชื่อผู้ทำ ให้ตรวจความถูกต้องจากลำดับงาน จำนวนไฟล์ และข้อความ commit เป็นหลัก

### LAB 1 · เชื่อม GitHub กับ `devtools` ([00_LAB1/README.md](00_LAB1/README.md))

- **จุดเข้า**: มีบัญชี GitHub ส่วนตัว (แนะนำบัญชีฝึก), container `devtools` เปิดพอร์ต `2222:22` และ `8885:8888` อยู่ตาม Week 01 และเปิด **PowerShell** (Windows) หรือ **Terminal** (macOS/Linux)
- **ขั้นที่ลงมือ**:
  - [เริ่มที่นี่ · SSH และ git config](00_LAB1/README.md#setup) ตรวจ Git ตั้งชื่อ อีเมล สาขา และตัวช่วยจำข้อมูล แล้วอ่านแต่ละค่าด้วย `--get`
  1. [ช่วง ก · สร้างที่เก็บโค้ด](00_LAB1/README.md#repo) — สร้าง repository ชื่อ `complaint-urgency` แบบ **Private** เปิด **Add README** คง No `.gitignore` และ No license แล้วเปิดแท็บ **Code → HTTPS** ค้างไว้ (ภาพชี้ปุ่มในคู่มือถ่ายตอนมี 8 commits ใช้ดูตำแหน่งปุ่มเท่านั้น)
  2. [ช่วง ข · สร้าง Personal access token (classic)](00_LAB1/README.md#pat) — หยุดแชร์และปิดบันทึกวิดีโอก่อนสร้าง ตั้ง Note `devtools-mlops` อายุ `30 days` เลือก scope `repo` แล้วเก็บในที่ปลอดภัย
  3. [ช่วง ค · กลับไปที่ SSH และ clone](00_LAB1/README.md#clone) ตรวจค่าที่ตั้งไว้แล้ว [clone ผ่าน HTTPS](00_LAB1/README.md#https-clone) วาง PAT เฉพาะเมื่อ Git ถาม Password
  4. [ช่วง ง · ทดลอง 4 ชุด](00_LAB1/README.md#experiments) — (1) `ls` กับ `ls -a` เห็น `.git` (2) `git log --oneline` เทียบหน้า GitHub + `cat README.md` (3) `git remote -v` และ `git branch -r` (4) สร้าง `notes.txt` (`echo "practice" > notes.txt`) → `git status` → ตรวจหน้า GitHub → `rm notes.txt` → `git status` สะอาด (หากติดขัดเรื่อง SSH เช่น `Connection refused`, `Permission denied` หรือ `REMOTE HOST IDENTIFICATION HAS CHANGED` ให้ดู [แก้ปัญหา LAB 1](00_LAB1/README.md#help))
- **จุดตรวจออก**: อยู่ที่ `/workspace/complaint-urgency` บน `main`, `git status` สะอาด (`working tree clean`), `git log --oneline` มี 1 commit (`Initial commit`) และมีไฟล์ `README.md` ตรงกับบน GitHub
- **สิ่งที่ต้องคงไว้ให้ LAB 2**: โฟลเดอร์ `/workspace/complaint-urgency` ที่สะอาดพร้อม `origin` และ token ที่เก็บไว้ส่วนตัว

### LAB 2 · เทรนซ้ำให้ได้ผลเดิม แล้วส่งโค้ดขึ้น GitHub ([01_LAB2/README.md](01_LAB2/README.md))

- **จุดเข้า**: เปิดสองหน้าต่างคู่กัน — PowerShell SSH ที่ `/workspace/complaint-urgency` และ JupyterLab ที่ `http://localhost:8885/lab`
- **ขั้นที่ลงมือ**:
  1. [ขั้น 1–3 · สร้างข้อมูล สร้าง `train.py` และเทรนสองรอบ](01_LAB2/README.md#train) — ใน PowerShell SSH ดึง [`make_data.py`](01_LAB2/make_data.py) ด้วย `curl -fO <url>` (หรือกรณี ZIP ใช้ `scp -P 2222 make_data.py root@localhost:/workspace/complaint-urgency/` จาก PowerShell เครื่องผู้เรียน) แล้วรัน `python make_data.py` · จากนั้นสลับไป **JupyterLab** (`Launcher → Python File` → วางโค้ด → `Ctrl+S` → Rename `train.py` → `Rename and Save`) · กลับ PowerShell รัน `python train.py` สองรอบและจดค่า accuracy ก่อนล็อก seed
  2. [ขั้น 4 · ตั้ง `random_state=42`](01_LAB2/README.md#seed) — แก้บรรทัด `train_test_split` ใน JupyterLab แล้ว **กด `Ctrl+S`** ก่อนกลับไปรัน `python train.py` สองรอบใน PowerShell ให้ได้ `0.880` เท่ากัน
  3. [ขั้น 5–8 · เลือกไฟล์และสร้าง commit](01_LAB2/README.md#commit) — ใช้ `git status` (จะเห็น `.ipynb_checkpoints/` จาก JupyterLab เป็น untracked ด้วย ไม่ต้อง add), `git add train.py make_data.py`, `git commit -m "Add training script with fixed random_state"`, ตรวจ `git log --oneline` และตรวจสถานะ `ahead of 'origin/main' by 1 commit`
  4. [ขั้น 9–10 · ส่งขึ้น GitHub](01_LAB2/README.md#push) — สั่ง `git push` (วาง GitHub PAT ด้วยคลิกขวา/`Ctrl+V` หาก Git ถาม) แล้วรีเฟรชตรวจหน้า GitHub
- **จุดตรวจออก**: บน GitHub มี 3 ไฟล์ (`README.md`, `make_data.py`, `train.py`), มี 2 commits และ**ไม่มี** `complaints.csv`, `model.pkl` หรือ `.ipynb_checkpoints/`
- **สิ่งที่ต้องคงไว้ให้ LAB 3**: เก็บ `complaints.csv`, `model.pkl` และ `result.txt` (ซึ่งยังเป็น untracked) ไว้ใน `/workspace/complaint-urgency` ตามเดิม

### LAB 3 · หาว่าอะไรเปลี่ยน และกันไฟล์ที่ไม่ควรขึ้น repository ([03_LAB3/README.md](03_LAB3/README.md))

- **จุดเข้า**: สองหน้าต่างคู่กันจาก LAB 2 — PowerShell SSH ที่ `/workspace/complaint-urgency` (ตรวจด้วย `git status` เห็น `.ipynb_checkpoints/`, `complaints.csv`, `model.pkl` และ `result.txt`) และ JupyterLab
- **ขั้นที่ลงมือ**:
  1. [ขั้น 1–3 · สร้าง `.gitignore` และเก็บผลฐาน](03_LAB3/README.md#ignore) — สร้าง `.gitignore` 4 บรรทัด (`complaints.csv`, `model.pkl`, `__pycache__/`, `.ipynb_checkpoints/`) ด้วย `printf` ใน PowerShell SSH ตรวจ `cat .gitignore` และ `git status` แล้ว `git add .gitignore result.txt` และ commit C3 (`Ignore data and model files, track result`)
  2. [ขั้น 4–5 · ตัด `days_late` และตรวจ `git diff`](03_LAB3/README.md#diff) — ใน JupyterLab เปิด `train.py` ลบ `"days_late", ` แล้ว **กด `Ctrl+S`** · กลับ PowerShell รัน `python train.py` ได้ `0.858` แล้วตรวจบรรทัดที่เปลี่ยนด้วย `git status` และ `git diff`
  3. [ขั้น 6–8 · บันทึกการทดลองและเทียบสอง commit](03_LAB3/README.md#compare) — `git add train.py result.txt`, ตรวจ `git diff --staged`, commit C4 (`Experiment: train without days_late`), ตรวจ `git log --oneline`, `git log -1` และ `git diff HEAD~1 HEAD -- result.txt`
  4. [ขั้น 9–10 · ใส่ feature กลับและส่งงาน](03_LAB3/README.md#restore) — ใน JupyterLab ใส่ `"days_late", ` กลับแล้ว **กด `Ctrl+S`** · กลับ PowerShell รัน `python train.py` ให้ได้ `0.880` จากนั้น `git add train.py result.txt`, commit C5 (`Put days_late back: accuracy returns to 0.880`) และ `git push`
- **จุดตรวจออก**: บน GitHub มีครบ **5 ไฟล์** (`.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py`) และ **5 commits** ตรงกับ `git log --oneline` และไม่มี `complaints.csv`, `model.pkl` และ `.ipynb_checkpoints/`
- **สิ่งที่ต้องคงไว้ให้ Week 03**: คงโฟลเดอร์ `/workspace/complaint-urgency` ไว้บน `main` ที่ C5 (`accuracy = 0.880`) ในสถานะสะอาด

### สิ่งที่ต้องส่ง ([รายละเอียดใน LAB 3](03_LAB3/README.md#สิ่งที่ต้องส่ง))

ก่อนส่งภาพหน้าจอทุกครั้ง ให้ตรวจว่าไม่มีชื่อบัญชี อีเมล URL ส่วนตัว หรือ token ติดอยู่ในภาพ

1. ลิงก์ repository `complaint-urgency` (ผู้สอนจะแจ้งวิธีเชิญเข้า repository)
2. ภาพหน้าจอผลของ `git log --oneline` ที่มีครบ 5 commit
3. คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม `model.pkl` จึงไม่ควรอยู่ใน Git (ข) ถ้าเพื่อนรัน `train.py` ของเราแล้วได้ `0.880` เท่ากัน แปลว่าอะไร

### การเลิกใช้ token เมื่อจบการใช้งาน

- หากจะใช้งานต่อใน Week 03 สามารถเก็บ token เดิมไว้ในที่ปลอดภัยได้ (สั่ง `git credential-cache exit` เพื่อล้างหน่วยความจำใน `devtools` แล้วพิมพ์ `exit` ออกจาก SSH)
- หากไม่ต้องใช้ token นี้ต่อแล้ว ให้เปิด [Tokens (classic)](https://github.com/settings/tokens) ตรวจ Note `devtools-mlops` และวันสร้างให้ตรงกับ LAB 1 แล้วกด **Delete** เฉพาะ token ที่เลิกใช้ จากนั้นค่อยสั่ง `git credential-cache exit` และ `exit` ในหน้าต่าง PowerShell SSH — **ย้ำอีกครั้งว่าการล้าง cache อย่างเดียวไม่ได้เพิกถอน token บน GitHub** และหากเผลอเปิดเผย token ให้กดเพิกถอนบน GitHub ทันที

---

<a id="sec-8"></a>

## 8. กลับไปตอบพี่เลี้ยง

### 8.1 คำตอบของคำถามพี่เลี้ยง 3 ข้อ และคำถามผลตกจาก LAB 3

1. **ตัวเลขไหนคือของจริง?**
   ทั้ง `0.890` และ `0.885` เกิดขึ้นจริงจากการรันก่อนตั้ง `random_state` เพราะ `train_test_split` สุ่มชุดทดสอบใหม่ทุกรอบ เมื่อเราตรึง `random_state=42` ภายใต้ข้อมูลเดิม ลำดับแถวเดิม โค้ด/ค่าที่ตั้งเดิม และสภาพแวดล้อมเดิม เราเลือก **`0.880`** เป็นค่าฐานอ้างอิงที่ทำซ้ำได้ (ไม่ใช่เพราะเลข 42 ทำให้โมเดลดีขึ้น แต่เพื่อเปรียบเทียบรุ่นถัดไปบนชุดทดสอบเดียวกัน)
2. **โค้ดอยู่ที่ไหน นอกจากในเครื่องของคุณ?**
   อยู่ใน private repository **`complaint-urgency`** บน GitHub หลังสั่ง `git push` โดยเก็บครบทั้ง 5 commit และ 5 ไฟล์ (`.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py`)
3. **ถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร?**
   ทุก commit ที่ `git push` แล้วจะยังคงอยู่บน GitHub เมื่อเปิดเครื่องใหม่หรือ container ใหม่ (เช่น เครื่องเพื่อนทีม ML) เรา `git clone` กลับคืนได้ทันที แต่ต้องรัน `python make_data.py` สร้างข้อมูลสมมติซ้ำก่อนเทรน เพราะ `complaints.csv` และ `model.pkl` ไม่ได้อยู่ใน Git — หลักฐานการกู้คืนจริงแสดงด้านล่าง (*คัดเฉพาะบรรทัดที่เกี่ยวข้อง — ก่อนสร้างข้อมูลพบ `FileNotFoundError` พอสร้างข้อมูลแล้วรันใหม่จะได้ `0.880` ตรงกับที่บันทึกไว้*):

```text
$ python train.py
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'complaints.csv'
[exit_code=1]
$ python make_data.py
saved complaints.csv  rows=2000  urgent=23.1%
$ python train.py
```

```text
accuracy = 0.880
```

4. **คำถามเพิ่มจาก LAB 3 — ทำไม accuracy ลดจาก `0.880` เป็น `0.858`?**
   ในรอบทฤษฎี (รหัส C3 `da3d5ae` → C4 `ef030d6` → C5 `35cc479`; ส่วนรอบ LAB ของแต่ละคนรหัสจะต่างกัน เช่น `b0c6c3e` → `02760e5` → `9348b24` ในภาพจับจริง) เมื่อ `HEAD` ยังเป็น C3 ก่อน `git add` คำสั่ง `git diff` ชี้ได้ทั้งการตัด `"days_late"` ใน `train.py` และผลที่เปลี่ยน หลัง `git add` ตรวจด้วย `git diff --staged` ก่อนบันทึก C4 และหลังบันทึกจึงเทียบ `result.txt` ระหว่างสอง commit ด้วย `git diff HEAD~1 HEAD -- result.txt` เห็น `0.880 → 0.858` เมื่อคืน `"days_late"` กลับแล้วทำซ้ำที่ C5 คำสั่ง `git diff HEAD~1 HEAD -- result.txt` ยืนยันว่าผลกลับจาก `0.858 → 0.880`

### 8.2 สรุปคำสั่ง Git พื้นฐานของสัปดาห์นี้

| กลุ่ม | คำสั่ง / ไฟล์ | หน้าที่ | สอนในส่วน |
|---|---|---|---|
| ตั้งค่า | `git --version` | ตรวจว่าติดตั้ง Git แล้วและดูเลขรุ่น | [7](#sec-7) |
| ตั้งค่า | `git config --global` (`user.name`, `user.email`, `init.defaultBranch`, `credential.helper`, `--get <key>`, `--list`) | ตั้งค่าและตรวจดูชื่อผู้สร้าง commit ชื่อสาขาเริ่มต้น และตัวจำ token ชั่วคราว | [6.2](#sec-6) |
| ตั้งค่า | `git credential-cache exit` | ล้าง token ที่ Git จำไว้ในหน่วยความจำทันที (ไม่ได้เพิกถอน token บน GitHub) | [6.2](#sec-6), [7](#sec-7) |
| เริ่ม repo | `git clone <url>` | คัดลอก repository พร้อมประวัติจากปลายทางลงเครื่องและผูก `origin` ให้อัตโนมัติ | [3.2](#sec-3) |
| เริ่ม repo | `git init`, `git branch -M main` | สร้าง local repository ใหม่ในเครื่อง (ยังไม่มี commit) และเปลี่ยนชื่อ branch ปัจจุบันเป็น `main` | [3.2](#sec-3), [5.4](#sec-5) |
| บันทึกงาน | `git status` | ดูสถานะไฟล์ใน working directory, staging area และเทียบ `main` กับ `origin/main` ที่เครื่องจำไว้ | [3.3](#sec-3), [5.1](#sec-5) |
| บันทึกงาน | `git add <ชื่อไฟล์>` | คัดลอกเนื้อหาของไฟล์ที่เลือก ณ ตอนที่สั่งเข้า staging area (ระบุชื่อไฟล์ทีละชื่อ หลีกเลี่ยงการเลือกทั้งโฟลเดอร์) | [3.3](#sec-3) |
| บันทึกงาน | `git commit -m "<ข้อความ>"` | บันทึกภาพถ่ายของสิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit เป็น commit ใหม่ใน local repository | [3.3](#sec-3), [4.3](#sec-4) |
| บันทึกงาน | ไฟล์ `.gitignore` | กำหนดรายชื่อหรือรูปแบบไฟล์ที่ยังไม่ได้ติดตามเพื่อกันไม่ให้เข้า Git (ไม่มีผลกับไฟล์ที่ติดตามอยู่แล้ว) | [4.1](#sec-4) |
| ดูประวัติ | `git log --oneline` | ดูประวัติ commit แบบย่อหนึ่งบรรทัดต่อหนึ่ง commit | [3.3](#sec-3), [4.3](#sec-4) |
| ดูประวัติ | `git log -1` | ดูรายละเอียดเต็มของ commit ล่าสุด 1 รายการ (รหัส SHA-1 เต็ม, ผู้สร้าง, วันเวลา, ข้อความ) | [4.2](#sec-4), [4.3](#sec-4) |
| ดูประวัติ | `git diff` | ดูความต่างรายบรรทัดระหว่าง working directory กับ staging area | [4.2](#sec-4) |
| ดูประวัติ | `git diff --staged` | ดูความต่างรายบรรทัดของเนื้อหาที่เตรียมไว้ใน staging area เทียบกับ commit ล่าสุด (`HEAD`) | [4.2](#sec-4) |
| ดูประวัติ | `git diff HEAD~1 HEAD -- result.txt` | ดูความต่างรายบรรทัดของไฟล์ที่ระบุระหว่าง commit ก่อนหน้า (`HEAD~1`) กับ commit ปัจจุบัน (`HEAD`) | [4.2](#sec-4) |
| เชื่อม remote | `git remote -v`, `git remote add origin <url>`, `git remote rename <เก่า> <ใหม่>`, `git remote remove <ชื่อ>` | แสดง URL ที่ตั้งไว้ (ไม่ได้ทดสอบเครือข่าย) เพิ่ม เปลี่ยนชื่อ หรือลบการตั้งค่า remote ออกจากเครื่อง (ไม่ได้ลบ repo บน GitHub) | [5.4](#sec-5) |
| เชื่อม remote | `git branch -r` | แสดงรายชื่อ remote-tracking branch ที่เครื่องจำไว้ (`origin/main`) | [5.4](#sec-5), [7](#sec-7) |
| ส่งและรับ | `git push`, `git push -u origin main` | ส่ง commit จากเครื่องขึ้น `origin` (`-u` ใช้ครั้งแรกเพื่อผูก `main` กับ `origin/main` ครั้งถัดไปใช้เพียง `git push`) | [3.3](#sec-3), [5.4](#sec-5) |
| ส่งและรับ | `git fetch`, `git pull` | `fetch` ดึงประวัติมาอัปเดต `origin/main` โดยไม่แตะไฟล์งาน ส่วน `pull` ทำ `fetch` แล้วรวมเข้า `main` | [5.2](#sec-5), [5.3](#sec-5) |

สัปดาห์นี้ทำงานบน branch `main` สายเดียว ยังไม่ใช้การแตก branch การรวมสาขาแบบ 3-way หรือการแก้ conflict (เรียนใน Week 03)

### 8.3 โจทย์ต่อไปใน Week 03

เราตอบคำถามของพี่เลี้ยงได้ครบและเทรนซ้ำได้แล้ว แต่ยังมีสองเรื่องสำคัญที่ค้างอยู่:

1. คำเตือน **`ConvergenceWarning: lbfgs failed to converge after 100 iteration(s)`** ยังคงปรากฏทุกครั้งที่รัน `train.py`
2. ค่า **`accuracy = 0.880`** ยังไม่ได้บอกว่าโมเดลจับคำร้องเร่งด่วนได้จริงกี่เรื่อง (recall)

ใน Week 03 เราจะคงรุ่นที่ใช้งานได้ (`0.880`) ไว้บน `main` แล้วแตก branch แยกเพื่อแก้คำเตือนและวัด recall โดยไม่ทำให้รุ่นหลักเสียหาย

### 8.4 อ้างอิง

- Pro Git, [About Version Control](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
- GitHub Docs, [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- GitHub Docs, [About large files on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
- Git, [git-branch](https://git-scm.com/docs/git-branch), [git-credential-cache](https://git-scm.com/docs/git-credential-cache) และ [gitignore](https://git-scm.com/docs/gitignore)
- scikit-learn, [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html)
