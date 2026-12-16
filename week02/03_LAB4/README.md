# LAB 4 · หาว่าอะไรเปลี่ยน และกันไฟล์ที่ไม่ควรขึ้น repository

[← LAB 3](../02_LAB3/README.md) · [ทฤษฎี Week 02](../README.md) · [สิ่งที่ต้องส่ง](#สิ่งที่ต้องส่ง)

เมื่อ accuracy ลดลงจาก `0.880` คุณจะใช้ Git หาบรรทัดที่เปลี่ยน เทียบผลก่อนและหลัง แล้วนำตัวแปรกลับมาโดยยังเก็บประวัติการทดลองทั้งสองรุ่นไว้


*ภาพประกอบสร้างด้วย AI*

**เลือกวิธีเรียน** ทำตามขั้นตอนและ GIF ในหน้านี้ หรือ [ดาวน์โหลดชุด LAB 1–4 (.zip)](../assets/week02-labs.zip) แล้วแตกไฟล์ เปิด `START.md`

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–3](#ignore) | กันข้อมูล โมเดล และ `.ipynb_checkpoints/` ออกจาก Git แล้วเก็บ `result.txt` | `git status` สะอาด แต่ไฟล์ข้อมูลและโมเดลยังอยู่ในเครื่อง |
| [ขั้น 4–5](#diff) | ตัด `days_late` ใน JupyterLab กด `Ctrl+S` รันใหม่แล้วใช้ `git diff` | เห็นทั้งบรรทัดโค้ดและผลวัดที่เปลี่ยน |
| [ขั้น 6–8](#compare) | ตรวจ `git diff --staged` บันทึกการทดลองแล้วเทียบสอง commit | ผลเปลี่ยนจาก `0.880` เป็น `0.858` ลดลง 2.2 จุดเปอร์เซ็นต์ |
| [ขั้น 9–10](#restore) | ใส่ `days_late` กลับใน JupyterLab เทรนใหม่ แล้ว commit และ push | ผลกลับเป็น `0.880` บน GitHub มี 5 ไฟล์และ 5 commit ถ้าทำตามลำดับ |

**ก่อนเริ่ม — เปิดสองหน้าต่างคู่กันเหมือน LAB 3**

1. **PowerShell (Windows) / Terminal (macOS/Linux)** ที่ SSH เข้า `devtools` (`ssh root@localhost -p 2222`, รหัสผ่าน SSH `passwd` คนละชุดกับ GitHub PAT) สำหรับรันคำสั่งทั้งหมด
2. **JupyterLab** (`http://localhost:8885/lab`) สำหรับแก้โค้ด `train.py` (**กด `Ctrl+S` ทุกครั้งก่อนกลับไปรันใน PowerShell**)

ย้ายเข้าโฟลเดอร์เดิมจาก LAB 3 และตรวจสถานะในหน้าต่าง PowerShell SSH (ดูวิธีเข้า SSH ใน [LAB 1 ขั้นเตรียม Git](../00_LAB1/README.md#setup))

```bash
cd /workspace/complaint-urgency
git status
```

ควรเห็น `.ipynb_checkpoints/`, `complaints.csv`, `model.pkl` และ `result.txt` อยู่ในรายการ `Untracked files` ถ้าไฟล์ข้อมูลหรือผลวัดหายไป ให้กลับไปสร้างข้อมูลและรัน `train.py` ตาม LAB 3 ก่อน

<a id="ignore"></a>

## ขั้นที่ 1 สร้าง `.gitignore` (PowerShell SSH)

[ดูสไลด์หน้า 120](../Week02_Git_Slides.html#120)

![สไลด์หน้า 120 ประกอบขั้นที่ 1](images/slide-120.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools สร้างไฟล์ .gitignore 4 บรรทัด ตรวจ cat และ git status แล้ว git add และ git commit](../assets/lab3-a-gitignore-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · รหัส commit ของแต่ละคนต่างกัน*

ในโฟลเดอร์ `/workspace/complaint-urgency` สร้างไฟล์ชื่อ `.gitignore` (มีจุดนำหน้า) ด้วยคำสั่งนี้

```bash
printf 'complaints.csv\nmodel.pkl\n__pycache__/\n.ipynb_checkpoints/\n' > .gitignore
cat .gitignore
```

```text
complaints.csv
model.pkl
__pycache__/
.ipynb_checkpoints/
```

แต่ละบรรทัดคือชื่อไฟล์หรือโฟลเดอร์ที่ Git ไม่ต้องติดตาม โดย `__pycache__/` คือโฟลเดอร์ที่ Python สร้างเองเมื่อรันโค้ด และ `.ipynb_checkpoints/` คือโฟลเดอร์สำรองที่ JupyterLab สร้างเองเมื่อบันทึกไฟล์

> [!IMPORTANT]
> กฎ 4 บรรทัดชุดนี้กันเฉพาะข้อมูล โมเดล และไฟล์ชั่วคราว — **ไม่ได้กัน token หรือไฟล์ความลับอย่าง `.env`** ห้ามวาง PAT หรือรหัสลับลงในโฟลเดอร์ repository เด็ดขาด

## ขั้นที่ 2 ดูผลของ `.gitignore`

[ดูสไลด์หน้า 108](../Week02_Git_Slides.html#108)

![สไลด์หน้า 108 ประกอบขั้นที่ 2](images/slide-108.png)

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

`complaints.csv`, `model.pkl` และ `.ipynb_checkpoints/` หายไปจากรายการ ไฟล์ยังอยู่ในโฟลเดอร์ แต่ Git ไม่สนใจแล้ว

## ขั้นที่ 3 commit `.gitignore` พร้อมผลวัด

[ดูสไลด์หน้า 110](../Week02_Git_Slides.html#110)

![สไลด์หน้า 110 ประกอบขั้นที่ 3](images/slide-110.png)

```bash
git add .gitignore result.txt
git commit -m "Ignore data and model files, track result"
```

ตัวอย่างผล (รหัสย่อ `b0c6c3e` ของแต่ละคนต่างกัน)

```text
[main b0c6c3e] Ignore data and model files, track result
 2 files changed, 5 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 result.txt
```

เราเก็บ `result.txt` เพราะเป็นไฟล์ข้อความขนาดเล็ก และทำให้แต่ละ commit บอกได้ว่าโค้ดรุ่นนั้นได้ผลเท่าไร

<a id="diff"></a>

## ขั้นที่ 4 สถานการณ์: ลองแก้แล้วลืม (JupyterLab → PowerShell SSH)

[ดูสไลด์หน้า 111](../Week02_Git_Slides.html#111)

![สไลด์หน้า 111 ประกอบขั้นที่ 4](images/slide-111.png)

จำลองเหตุการณ์เย็นวันศุกร์: คุณอยากรู้ว่าถ้าไม่ใช้จำนวนวันที่ส่งช้า โมเดลจะเป็นอย่างไร

![ภาพจริงจาก JupyterLab ใน devtools เปิด train.py ลบ "days_late", ออกจาก FEATURES แล้วกด Ctrl+S](../assets/lab3-jl-cut-days-late.gif)

*ภาพจริงจาก JupyterLab ใน devtools*

สลับไปที่หน้าต่าง **JupyterLab** เปิด `train.py` แล้วลบ `"days_late", ` ออกจากรายการ `FEATURES` ให้เหลือแบบนี้ จากนั้น **กด `Ctrl+S` (macOS: `Cmd+S`) เพื่อบันทึกไฟล์ก่อนกลับไปรันใน PowerShell**

```python
FEATURES = ["order_value", "prev_complaints",
            "contact_count", "message_length", "is_vip"]
```

กลับไปที่หน้าต่าง PowerShell SSH แล้วรันเทรนใหม่

```bash
python train.py
```

บรรทัดสุดท้าย

```text
accuracy = 0.858
```

สมมติว่าคุณปิดเครื่องกลับบ้าน และวันจันทร์จำไม่ได้แล้วว่าแก้อะไร รู้แค่ว่าผลไม่ใช่ 0.880

## ขั้นที่ 5 หาสิ่งที่เปลี่ยนด้วย `git status` และ `git diff` (PowerShell SSH)

[ดูสไลด์หน้า 121](../Week02_Git_Slides.html#121)

![สไลด์หน้า 121 ประกอบขั้นที่ 5](images/slide-121.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools รัน python train.py ได้ 0.858 แล้ว git status เห็น modified และ git diff เห็นบรรทัดที่เปลี่ยน](../assets/lab3-b-status-diff-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · หมายเหตุ: บรรทัดในวงเล็บ (use "git ...") เป็นคำแนะนำที่ Git พิมพ์เอง สัปดาห์นี้ยังไม่ใช้*

```bash
git status
```

ตัวอย่างผล (คัดย่อ — คัดเฉพาะบรรทัดสถานะและชื่อไฟล์)

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.

Changes not staged for commit:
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

## ขั้นที่ 6 ตรวจ `git diff --staged` แล้วเก็บการทดลองนี้เป็น commit

[ดูสไลด์หน้า 112](../Week02_Git_Slides.html#112)

![สไลด์หน้า 112 ประกอบขั้นที่ 6](images/slide-112.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools สั่ง git add สองไฟล์ ตรวจ git diff --staged แล้ว git commit, git log --oneline และ git diff HEAD~1 HEAD -- result.txt](../assets/lab3-c-diff-log-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · รหัส commit ของแต่ละคนต่างกัน*

ผลการทดลองมีค่า แม้จะแย่ลง เราเก็บไว้เป็นหลักฐานว่าเคยลองแล้ว เลือกไฟล์เข้าถาดแล้วตรวจสิ่งที่จะเข้า commit ด้วย `git diff --staged` ก่อนสั่ง commit

```bash
git add train.py result.txt
git diff --staged
git commit -m "Experiment: train without days_late"
```

ตัวอย่างผลหลัง commit (รหัสย่อ `02760e5` ของแต่ละคนต่างกัน)

```text
[main 02760e5] Experiment: train without days_late
 2 files changed, 2 insertions(+), 2 deletions(-)
```

## ขั้นที่ 7 อ่านประวัติด้วย `git log --oneline` และ `git log -1`

[ดูสไลด์หน้า 119](../Week02_Git_Slides.html#119)

![สไลด์หน้า 119 ประกอบขั้นที่ 7](images/slide-119.png)

```bash
git log --oneline
```

ตัวอย่างผล (รหัสย่อของแต่ละคนต่างกัน)

```text
02760e5 (HEAD -> main) Experiment: train without days_late
b0c6c3e Ignore data and model files, track result
331d87d (origin/main, origin/HEAD) Add training script with fixed random_state
933917c Initial commit
```

commit ล่าสุดอยู่บนสุด ป้าย `origin/main` อยู่ที่บรรทัดที่ 3 จากบน (commit ที่ 2 นับจากเก่าสุด) แปลว่า GitHub ยังไม่มี 2 commit บนสุด ถ้าต้องการเห็นรหัสเต็ม ผู้ทำ และเวลา ใช้ `git log -1` เพื่อดู commit ล่าสุด 1 รายการ

```bash
git log -1
```

จุดที่ต้องสังเกตในผลลัพธ์ของ `git log -1` (รหัส ชื่อ และวันเวลาของแต่ละคนจะต่างกันตามรอบที่ทำจริง):

- **`commit ... (HEAD -> main)`**: รหัส SHA-1 เต็ม 40 ตัวอักษรของ commit ล่าสุด (7 ตัวแรกตรงกับที่เห็นใน `git log --oneline`)
- **`Author:`**: ชื่อและอีเมลผู้บันทึกตามที่ตั้งไว้ด้วย `git config` ใน LAB 2
- **`Date:`**: วันและเวลาจริงที่สั่ง `git commit`
- **บรรทัดข้อความด้านล่าง**: ข้อความ commit (`Experiment: train without days_late`)

## ขั้นที่ 8 เทียบผลของสอง commit

[ดูสไลด์หน้า 122](../Week02_Git_Slides.html#122)

![สไลด์หน้า 122 ประกอบขั้นที่ 8](images/slide-122.png)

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

## ขั้นที่ 9 ใส่ feature กลับ แล้วส่งขึ้น GitHub (JupyterLab → PowerShell SSH)

[ดูสไลด์หน้า 123](../Week02_Git_Slides.html#123)

![สไลด์หน้า 123 ประกอบขั้นที่ 9](images/slide-123.png)

**ส่วนที่ 9.1 แก้โค้ดใน JupyterLab**

![ภาพจริงจาก JupyterLab ใน devtools เปิด train.py ใส่ "days_late", กลับเข้าไปใน FEATURES แล้วกด Ctrl+S](../assets/lab3-jl-put-back.gif)

*ภาพจริงจาก JupyterLab ใน devtools*

สลับไปที่หน้าต่าง **JupyterLab** เปิด `train.py` แล้วใส่ `"days_late", ` กลับเข้าไปใน `FEATURES` ให้เหมือนเดิม จากนั้น **กด `Ctrl+S` (macOS: `Cmd+S`) เพื่อบันทึกไฟล์ก่อนกลับไปรันใน PowerShell**

```python
FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]
```

**ส่วนที่ 9.2 เทรนใหม่, commit และส่งขึ้น GitHub ใน PowerShell SSH**

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools รัน python train.py ได้ 0.880 แล้ว git add, git commit, git push และ git log --oneline ครบ 5 commits](../assets/lab3-d-commit-push-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · จำลอง GitHub ด้วย bare repo ใน devtools (ปิดพาธปลายทางไว้ ของจริงจะเห็น URL GitHub ของคุณ) · รหัส commit ของแต่ละคนต่างกัน*

กลับไปที่หน้าต่าง PowerShell SSH แล้วรันเทรนใหม่

```bash
python train.py
```

บรรทัดสุดท้ายต้องกลับเป็น `accuracy = 0.880` ถ้ายังไม่ใช่ ให้ตรวจ `FEATURES` และกด `Ctrl+S` ใน JupyterLab อีกครั้งก่อนไปต่อ เมื่อได้ `0.880` แล้วจึง commit และส่งขึ้น GitHub

```bash
git add train.py result.txt
git commit -m "Put days_late back: accuracy returns to 0.880"
git push
```

`git push` ต้องจบด้วย `main -> main` (หาก Git ถามรหัสผ่าน ให้วาง **GitHub PAT** ใน PowerShell ด้วย **คลิกขวา** หรือ **Ctrl+V** แล้วกด Enter — ไม่ใช่รหัสผ่าน SSH `passwd`)

## ขั้นที่ 10 ตรวจผลบน GitHub (PowerShell SSH → หน้าเว็บ)

[ดูสไลด์หน้า 124](../Week02_Git_Slides.html#124)

![สไลด์หน้า 124 ประกอบขั้นที่ 10](images/slide-124.png)

พิมพ์คำสั่งด้านล่างในหน้าต่าง **PowerShell (SSH)** ก่อนเปิดหน้าเว็บ GitHub

```bash
git log --oneline
```

ตัวอย่างผล (รหัสย่อของแต่ละคนต่างกัน)

```text
9348b24 (HEAD -> main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
02760e5 Experiment: train without days_late
b0c6c3e Ignore data and model files, track result
331d87d Add training script with fixed random_state
933917c Initial commit
```

ป้าย `origin/main` กลับมาอยู่ที่ commit บนสุด แปลว่า GitHub มีครบทั้ง 5 commit แล้ว

เปิดหน้า repository บน GitHub ต้องเห็น 5 ไฟล์: `.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py` และไม่มี `complaints.csv`, `model.pkl` และ `.ipynb_checkpoints/` กดที่ข้อความ **5 Commits** จะเห็นประวัติตรงกับ `git log --oneline`

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `Connection refused` / `Permission denied` / `REMOTE HOST IDENTIFICATION HAS CHANGED` ตอน SSH | ตรวจว่า `devtools` กำลังรันและเปิดพอร์ต `2222:22` ใช้รหัสผ่าน SSH `passwd` (คนละชุดกับ PAT) หาก host key เปลี่ยนให้หยุดและสอบถามผู้สอนตามคู่มือ Week 01 ดูรายละเอียดใน [LAB 2 แก้ปัญหา](../01_LAB2/README.md#help) |
| `git status` ยังเห็น `complaints.csv` หรือ `.ipynb_checkpoints/` | ชื่อใน `.gitignore` สะกดไม่ตรง หรือไฟล์ชื่อ `gitignore` ไม่มีจุดนำหน้า ตรวจด้วย `cat .gitignore` ถ้าเคย `git add` ไฟล์นั้นไปแล้ว `.gitignore` จะไม่มีผลกับไฟล์นั้น |
| `git diff` ไม่แสดงอะไร | ยังไม่ได้กด **Ctrl+S** (macOS: **Cmd+S**) บันทึกไฟล์ใน JupyterLab หรือสั่ง `git add` ไปแล้ว ให้ใช้ `git diff --staged` |
| accuracy ไม่กลับเป็น 0.880 | `FEATURES` ยังไม่เหมือนเดิม เปิด `train.py` ใน JupyterLab ตรวจให้ครบทั้ง 6 ตัวแปรตามขั้นที่ 9 กด **Ctrl+S** แล้วรัน `python train.py` ใหม่ |
| `fatal: bad revision 'HEAD~1'` หรือ `fatal: ambiguous argument 'HEAD~1'` | repository มี commit เดียว จึงไม่มี commit ก่อนหน้าให้เทียบ ให้ตรวจด้วย `git log --oneline` |

---

## สิ่งที่ต้องส่ง

ก่อนส่งภาพให้ตรวจว่าไม่มีชื่อบัญชี อีเมล URL ส่วนตัว หรือ token ติดอยู่ในภาพ

1. ลิงก์ repository `complaint-urgency` (ผู้สอนจะแจ้งวิธีเชิญเข้า repository)
2. ภาพหน้าจอผลของ `git log --oneline` ที่มี 5 commit
3. คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม `model.pkl` จึงไม่ควรอยู่ใน Git (ข) ถ้าเพื่อนรัน `train.py` ของเราแล้วได้ 0.880 เท่ากัน แปลว่าอะไร

### เมื่อจบการใช้งาน

ถ้าไม่ต้องใช้ token นี้ต่อ ให้เปิด [Tokens (classic)](https://github.com/settings/tokens) ตรวจ Note `devtools-mlops` และวันสร้างให้ตรงกับ LAB 2 แล้วกด **Delete** เฉพาะ token ที่เลิกใช้ จากนั้นใช้ `git credential-cache exit` ในหน้าต่าง PowerShell SSH ของ `devtools` เพื่อล้างข้อมูลยืนยันตัวตนที่ Git จำไว้ในหน่วยความจำ แล้วพิมพ์ `exit` เพื่อออกจาก SSH การล้าง cache อย่างเดียวจะไม่ยกเลิก token บน GitHub

---

[← LAB 3](../02_LAB3/README.md) · [ทฤษฎี Week 02](../README.md) · [Week 03 →](../../week03/README.md)
