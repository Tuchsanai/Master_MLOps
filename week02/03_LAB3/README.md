# LAB 3 · หาว่าอะไรเปลี่ยน และกันไฟล์ที่ไม่ควรขึ้น repository

[← LAB 2](../01_LAB2/README.md) · [ทฤษฎี Week 02](../README.md) · [สิ่งที่ต้องส่ง](#สิ่งที่ต้องส่ง)

เมื่อ accuracy ลดลงจาก `0.880` คุณจะใช้ Git หาบรรทัดที่เปลี่ยน เทียบผลก่อนและหลัง แล้วนำตัวแปรกลับมาโดยยังเก็บประวัติการทดลองทั้งสองรุ่นไว้

![ภาพรวม LAB 3 กันไฟล์ด้วย .gitignore ดูบรรทัดที่เปลี่ยนด้วย git diff เทียบผลสอง commit แล้วใส่ตัวแปรกลับและ push](images/overview.png)

**เลือกวิธีเรียน** ทำตามขั้นตอนและ GIF ในหน้านี้ หรือ [ดาวน์โหลดชุด LAB 1–3 (.zip)](../assets/week02-labs.zip) แล้วแตกไฟล์ เปิด `START.md`

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–3](#ignore) | กันข้อมูลกับโมเดลออกจาก Git แล้วเก็บ `result.txt` | `git status` สะอาด แต่ไฟล์ข้อมูลและโมเดลยังอยู่ในเครื่อง |
| [ขั้น 4–5](#diff) | ตัด `days_late` ออก รันใหม่ แล้วใช้ `git diff` | เห็นทั้งบรรทัดโค้ดและผลวัดที่เปลี่ยน |
| [ขั้น 6–8](#compare) | บันทึกการทดลองแล้วเทียบสอง commit | ผลเปลี่ยนจาก `0.880` เป็น `0.858` ลดลง 2.2 จุดเปอร์เซ็นต์ |
| [ขั้น 9–10](#restore) | ใส่ `days_late` กลับ เทรนใหม่ แล้ว commit และ push | ผลกลับเป็น `0.880` บน GitHub มี 5 ไฟล์และ 5 commit ถ้าทำตามลำดับ |

**ก่อนเริ่ม** เปิด Terminal ใน [JupyterLab](http://localhost:8885/lab) ของ `devtools` แล้วตรวจโฟลเดอร์เดิมจาก LAB 2

```bash
cd /workspace/complaint-urgency
git status --short
```

ควรเห็น `??` หน้า `complaints.csv`, `model.pkl` และ `result.txt` หมายถึงไฟล์ที่ Git ยังไม่ได้ติดตาม ถ้าไฟล์เหล่านี้หายไป ให้กลับไปสร้างข้อมูลและรัน `train.py` ตาม LAB 2 ก่อน

<a id="ignore"></a>

## ขั้นที่ 1 สร้าง `.gitignore`

![ภาพเคลื่อนไหว สร้างไฟล์ .gitignore ดูเนื้อหา แล้ว git status git add และ git commit](../assets/lab3-a-gitignore.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 1 ถึง 3 (16 วินาที วนซ้ำ)*

ในโฟลเดอร์ `/workspace/complaint-urgency` สร้างไฟล์ชื่อ `.gitignore` (มีจุดนำหน้า) ด้วยคำสั่งนี้

```bash
printf 'complaints.csv\nmodel.pkl\n__pycache__/\n' > .gitignore
cat .gitignore
```

```text
complaints.csv
model.pkl
__pycache__/
```

แต่ละบรรทัดคือชื่อไฟล์หรือโฟลเดอร์ที่ Git ไม่ต้องติดตาม ส่วน `__pycache__/` คือโฟลเดอร์ที่ Python สร้างเองเมื่อรันโค้ด ไม่ใช่งานของเรา

## ขั้นที่ 2 ดูผลของ `.gitignore`

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore
	result.txt

nothing added to commit but untracked files present (use "git add" to track)
```

`complaints.csv` และ `model.pkl` หายไปจากรายการ ไฟล์ยังอยู่ในโฟลเดอร์ แต่ Git ไม่สนใจแล้ว

## ขั้นที่ 3 commit `.gitignore` พร้อมผลวัด

```bash
git add .gitignore result.txt
git commit -m "Ignore data and model files, track result"
```

```text
[main bfc8b3e] Ignore data and model files, track result
 2 files changed, 4 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 result.txt
```

เราเก็บ `result.txt` เพราะเป็นไฟล์ข้อความขนาดเล็ก และทำให้แต่ละ commit บอกได้ว่าโค้ดรุ่นนั้นได้ผลเท่าไร

<a id="diff"></a>

## ขั้นที่ 4 สถานการณ์: ลองแก้แล้วลืม

จำลองเหตุการณ์เย็นวันศุกร์: คุณอยากรู้ว่าถ้าไม่ใช้จำนวนวันที่ส่งช้า โมเดลจะเป็นอย่างไร

เปิด `train.py` ลบ `"days_late", ` ออกจาก `FEATURES` ให้เหลือแบบนี้ แล้วกด `Ctrl+S`

```python
FEATURES = ["order_value", "prev_complaints",
            "contact_count", "message_length", "is_vip"]
```

```bash
python train.py
```

บรรทัดสุดท้าย

```text
accuracy = 0.858
```

สมมติว่าคุณปิดเครื่องกลับบ้าน และวันจันทร์จำไม่ได้แล้วว่าแก้อะไร รู้แค่ว่าผลไม่ใช่ 0.880

## ขั้นที่ 5 หาสิ่งที่เปลี่ยนด้วย `git status` และ `git diff`

![ภาพเคลื่อนไหว รัน python train.py ได้ 0.858 แล้ว git status เห็น modified และ git diff เห็นบรรทัดที่เปลี่ยน](../assets/lab3-b-status-diff.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 4 และ 5 (12 วินาที วนซ้ำ)*

```bash
git status
```

```text
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   result.txt
	modified:   train.py
```

`modified` บอกว่าสองไฟล์นี้ต่างจาก commit ล่าสุด ดูต่อว่าต่างตรงไหน

```bash
git diff
```

```text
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

| สัญลักษณ์ | ความหมาย |
|---|---|
| บรรทัดที่ขึ้นต้นด้วย `-` | ของเดิมใน commit ล่าสุด |
| บรรทัดที่ขึ้นต้นด้วย `+` | ของใหม่ใน working directory |
| `@@ -4,7 +4,7 @@` | ตำแหน่งบรรทัดที่เปลี่ยนในไฟล์ |

คำตอบชัดเจน: `days_late` ถูกลบออกจาก `FEATURES` และ accuracy ลดจาก 0.880 เป็น 0.858

<a id="compare"></a>

## ขั้นที่ 6 เก็บการทดลองนี้เป็น commit

![ภาพเคลื่อนไหว git add สองไฟล์ git commit แล้ว git log --oneline และ git diff HEAD~1 HEAD -- result.txt](../assets/lab3-c-log-compare.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 6 ถึง 8 (14 วินาที วนซ้ำ)*

ผลการทดลองมีค่า แม้จะแย่ลง เราเก็บไว้เป็นหลักฐานว่าเคยลองแล้ว

```bash
git add train.py result.txt
git commit -m "Experiment: train without days_late"
```

```text
[main b0a5430] Experiment: train without days_late
 2 files changed, 2 insertions(+), 2 deletions(-)
```

## ขั้นที่ 7 อ่านประวัติด้วย `git log`

```bash
git log --oneline
```

```text
b0a5430 (HEAD -> main) Experiment: train without days_late
bfc8b3e Ignore data and model files, track result
ed212b4 (origin/main, origin/HEAD) Add training script with fixed random_state
af1c8f3 Initial commit
```

commit ล่าสุดอยู่บนสุด ป้าย `origin/main` อยู่ที่ commit ที่สอง แปลว่า GitHub ยังไม่มี 2 commit บนสุด ถ้าต้องการเห็นผู้ทำและเวลา ใช้ `git log -1` เพื่อดู commit ล่าสุดแบบเต็ม

```bash
git log -1
```

```text
commit b0a543066689d0ddec508b4a3aa58b496a4cf8f4 (HEAD -> main)
Author: Somchai Student <student@example.com>
Date:   Wed Dec 9 08:03:18 2026 +0700

    Experiment: train without days_late
```

## ขั้นที่ 8 เทียบผลของสอง commit

`HEAD` คือ commit ที่เราเปิดใช้อยู่ ตอนนี้เป็นรุ่นที่ตัด `days_late` ออก ส่วน `HEAD~1` คือรุ่นก่อนหน้าที่มีตัวแปรนี้อยู่ คำสั่งด้านล่างเรียงจากรุ่นเก่าไปใหม่ โดย `-- result.txt` จำกัดให้เทียบเฉพาะไฟล์ผลวัด

```bash
git diff HEAD~1 HEAD -- result.txt
```

```text
diff --git a/result.txt b/result.txt
index 47861fc..c93b5bb 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.880
+accuracy = 0.858
```

เพราะเราเก็บ `result.txt` ไว้ใน Git เราจึงถามได้ว่าผลของสองรุ่นต่างกันเท่าไรโดยไม่ต้องเทรนใหม่

<a id="restore"></a>

## ขั้นที่ 9 ใส่ feature กลับ แล้วส่งขึ้น GitHub

เปิด `train.py` ใส่ `"days_late", ` กลับเข้าไปใน `FEATURES` ให้เหมือนเดิม แล้วกด `Ctrl+S`

```python
FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]
```

```bash
python train.py
```

บรรทัดสุดท้ายต้องกลับเป็น `accuracy = 0.880` ถ้ายังไม่ใช่ ให้ตรวจ `FEATURES` อีกครั้งก่อนไปต่อ เมื่อได้ 0.880 แล้วจึง commit และส่งขึ้น GitHub

```bash
git add train.py result.txt
git commit -m "Put days_late back: accuracy returns to 0.880"
git push
```

`git push` ต้องจบด้วย `main -> main`

## ขั้นที่ 10 ตรวจผลบน GitHub

```bash
git log --oneline
```

```text
f1f4b8a (HEAD -> main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
b0a5430 Experiment: train without days_late
bfc8b3e Ignore data and model files, track result
ed212b4 Add training script with fixed random_state
af1c8f3 Initial commit
```

ป้าย `origin/main` กลับมาอยู่ที่ commit บนสุด แปลว่า GitHub มีครบทั้ง 5 commit แล้ว

เปิดหน้า repository บน GitHub ต้องเห็น 5 ไฟล์: `.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py` และไม่มี `complaints.csv` กับ `model.pkl` กดที่ข้อความ **5 Commits** จะเห็นประวัติตรงกับ `git log --oneline`

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `git status` ยังเห็น `complaints.csv` | ชื่อใน `.gitignore` สะกดไม่ตรง หรือไฟล์ชื่อ `gitignore` ไม่มีจุดนำหน้า ถ้าเคย `git add` ไฟล์นั้นไปแล้ว `.gitignore` จะไม่มีผลกับไฟล์นั้น |
| `git diff` ไม่แสดงอะไร | ยังไม่ได้บันทึกไฟล์ หรือ `git add` ไปแล้ว ให้ใช้ `git diff --staged` |
| accuracy ไม่กลับเป็น 0.880 | `FEATURES` ยังไม่เหมือนเดิม ใช้ `git diff HEAD~2 -- train.py` เทียบกับรุ่นที่ถูก |
| `fatal: bad revision 'HEAD~1'` หรือ `fatal: ambiguous argument 'HEAD~1'` | repository มี commit เดียว จึงไม่มี commit ก่อนหน้าให้เทียบ ให้ตรวจด้วย `git log --oneline` |

---

## สิ่งที่ต้องส่ง

ก่อนส่งภาพให้ตรวจว่าไม่มีชื่อบัญชี อีเมล URL ส่วนตัว หรือ token ติดอยู่ในภาพ

1. ลิงก์ repository `complaint-urgency` (ผู้สอนจะแจ้งวิธีเชิญเข้า repository)
2. ภาพหน้าจอผลของ `git log --oneline` ที่มี 5 commit
3. คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม `model.pkl` จึงไม่ควรอยู่ใน Git (ข) ถ้าเพื่อนรัน `train.py` ของเราแล้วได้ 0.880 เท่ากัน แปลว่าอะไร

### เมื่อจบการใช้งาน

ถ้าไม่ต้องใช้ token นี้ต่อ ให้เปิด [Fine-grained tokens](https://github.com/settings/personal-access-tokens) ตรวจชื่อ `devtools-mlops` และวันสร้างให้ตรงกับ LAB 1 แล้วเพิกถอนเฉพาะรายการที่เลิกใช้ จากนั้นใช้ `git credential-cache exit` ใน Terminal ส่วนตัวเพื่อล้างข้อมูลยืนยันตัวตนที่ Git จำไว้ในหน่วยความจำ การล้าง cache อย่างเดียวจะไม่ยกเลิก token บน GitHub

---

[← LAB 2](../01_LAB2/README.md) · [ทฤษฎี Week 02](../README.md) · [Week 03 →](../../week03/README.md)
