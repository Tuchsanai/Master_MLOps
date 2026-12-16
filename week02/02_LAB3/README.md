# LAB 3 · เทรนซ้ำให้ได้ผลเดิม แล้วส่งโค้ดขึ้น GitHub

[← LAB 2](../01_LAB2/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 4 →](../03_LAB4/README.md)

ถ้าเทรนโค้ดเดียวกันสองครั้งแล้วได้ accuracy คนละค่า เราจะรู้ได้อย่างไรว่าผลต่างมาจากโมเดลหรือการแบ่งข้อมูล? แล็บนี้จะให้คุณทดลองทั้งสองรอบ แล้วเก็บโค้ดที่เพื่อนนำไปรันซ้ำได้ไว้บน GitHub


*ภาพประกอบสร้างด้วย AI*

**เลือกวิธีเรียน** ทำตามขั้นตอนและ GIF ในหน้านี้ หรือ [ดาวน์โหลดชุด LAB 1–4 (.zip)](../assets/week02-labs.zip) แล้วแตกไฟล์ เปิด `START.md` ชุดนี้มี `make_data.py` สำหรับขั้นที่ 1 ด้วย

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–3](#train) | สร้างข้อมูลใน PowerShell สร้าง `train.py` ใน JupyterLab แล้วเทรนสองรอบ | จด accuracy แต่ละรอบก่อนรันใหม่ |
| [ขั้น 4](#seed) | ตั้ง `random_state=42` ใน JupyterLab แล้วกด `Ctrl+S` | รันสองรอบใน PowerShell ได้ `0.880` เท่ากันในสภาพแวดล้อมของแล็บ |
| [ขั้น 5–8](#commit) | ใช้ `git add` เลือกไฟล์ แล้วใช้ `git commit` บันทึกในเครื่อง | มีเพียง `make_data.py` และ `train.py` ใน commit ใหม่ |
| [ขั้น 9–10](#push) | ใช้ `git push` ส่ง commit | GitHub มี README กับสคริปต์ทั้งสอง รวมเป็น 3 ไฟล์ |

**ก่อนเริ่ม — เปิดสองหน้าต่างคู่กัน**

1. **หน้าต่าง PowerShell (Windows) หรือ Terminal (macOS/Linux)** — เชื่อมต่อ SSH เข้า `devtools` ด้วย `ssh root@localhost -p 2222` (รหัสผ่าน `passwd` ซึ่ง**คนละชุดกับ GitHub PAT**) แล้วย้ายเข้าโฟลเดอร์งานด้วย `cd /workspace/complaint-urgency` (ดูวิธีเข้า SSH ใน [LAB 1 ขั้นเตรียม Git](../00_LAB1/README.md#setup)) ใช้หน้าต่างนี้สำหรับพิมพ์คำสั่งทั้งหมด
2. **หน้าต่างเบราว์เซอร์เปิด JupyterLab** (`http://localhost:8885/lab`) — ใช้สร้างและแก้ไขไฟล์โค้ด `train.py` เท่านั้น ทั้งสองหน้าต่างมองเห็นไฟล์ชุดเดียวกันใน container `devtools` (**กด `Ctrl+S` บันทึกไฟล์ใน JupyterLab ทุกครั้งก่อนสลับกลับไปรันคำสั่งใน PowerShell**)

<a id="train"></a>

## ขั้นที่ 1 สร้างไฟล์ข้อมูล (PowerShell SSH)

[ดูสไลด์หน้า 88](../Week02_Git_Slides.html#88)

![สไลด์หน้า 88 ประกอบขั้นที่ 1](images/slide-88.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools สั่ง curl ดาวน์โหลด make_data.py ตรวจ ls และรัน python make_data.py](../assets/lab2-a1-make-data-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools*

เปิดโฟลเดอร์งานจาก LAB 2 ในหน้าต่าง PowerShell ที่ SSH เข้า `devtools`

```bash
cd /workspace/complaint-urgency
```

**เลือกวิธีนำเข้า `make_data.py` เพียงวิธีเดียว**

- **จากเว็บ (ใช้เมื่อเข้าถึงคลังต้นทางได้)** รันคำสั่งนี้ในหน้าต่าง PowerShell SSH เพื่อดาวน์โหลดสคริปต์รุ่นเดียวกับใน ZIP

```bash
curl -fO https://raw.githubusercontent.com/Tuchsanai/MLOps/d56d9fb690a262c1096b05ee58c6c3c6a811d9af/week02/starter/make_data.py
```

- **จากโฟลเดอร์ LAB 3 หรือ ZIP ที่แตกไฟล์แล้ว** เปิด **PowerShell / Terminal อีกหน้าต่างบนเครื่องของเรา** (ยังไม่ SSH) ย้ายไปยังโฟลเดอร์ `02_LAB3` ที่แตกไฟล์ไว้ แล้วคัดลอกไฟล์ [`02_LAB3/make_data.py`](make_data.py) เข้า container ด้วยคำสั่งด้านล่าง (ใส่รหัสผ่าน SSH `passwd`) จากนั้นข้ามคำสั่ง `curl`

```powershell
scp -P 2222 make_data.py root@localhost:/workspace/complaint-urgency/
```

ตรวจรายชื่อไฟล์แล้วรันในหน้าต่าง PowerShell SSH

```bash
ls
python make_data.py
```

ผลที่ต้องได้

```text
README.md  make_data.py
saved complaints.csv  rows=2000  urgent=23.1%
```

สคริปต์ [`make_data.py`](make_data.py) สร้างข้อมูลสมมติด้วย seed คงที่ ทุกเครื่องจึงได้ `complaints.csv` เหมือนกัน

## ขั้นที่ 2 เขียนโค้ดเทรน (JupyterLab)

[ดูสไลด์หน้า 88](../Week02_Git_Slides.html#88) · ใช้ภาพเดียวกับขั้นที่ 1

สลับไปที่หน้าต่าง **JupyterLab** (`http://localhost:8885/lab`) เพื่อสร้างไฟล์ `train.py`

![ภาพจริงจาก JupyterLab ใน devtools เปิดโฟลเดอร์ complaint-urgency กด Python File ใน Launcher วางโค้ด แล้วกด Ctrl+S เปลี่ยนชื่อเป็น train.py และบันทึก](../assets/lab2-jl-create-train.gif)

*ภาพจริงจาก JupyterLab ใน devtools*

1. ในแถบไฟล์ด้านซ้ายของ JupyterLab ดับเบิลคลิกโฟลเดอร์ `workspace` แล้วดับเบิลคลิก `complaint-urgency` (ตรงกับพาธ `/workspace/complaint-urgency`)
2. ในแท็บ **Launcher** คลิกไอคอน **Python File** (ใต้หมวด Other)
3. คัดลอกโค้ดด้านล่างทั้งหมดแล้ววางลงในไฟล์
4. กด **Ctrl+S** (macOS: **Cmd+S**) — หน้าต่าง **Rename file** จะเปิดขึ้นมา ให้พิมพ์ `train.py` แล้วคลิก **Rename and Save**
5. ตรวจแถบด้านล่างว่าขึ้น `Saving completed` และมี `train.py` ในแถบไฟล์ด้านซ้ายก่อนสลับกลับไปที่ PowerShell

```python
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]

df = pd.read_csv("complaints.csv")
X = df[FEATURES]
y = df["urgent"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))

joblib.dump(model, "model.pkl")
with open("result.txt", "w") as f:
    f.write(f"accuracy = {accuracy:.3f}\n")

print(f"accuracy = {accuracy:.3f}")
```

สามารถตรวจเนื้อหาไฟล์ในหน้าต่าง PowerShell SSH ด้วย `cat train.py` ก่อนรัน

| ส่วนของโค้ด | ทำอะไร |
|---|---|
| `train_test_split(..., test_size=0.2)` | แบ่งข้อมูล 80% ไว้เทรน และ 20% ไว้วัดผล |
| `LogisticRegression()` | โมเดลจำแนกแบบพื้นฐานของ scikit-learn |
| `joblib.dump(model, "model.pkl")` | บันทึกโมเดลที่เทรนแล้วเป็นไฟล์ |
| `result.txt` | บันทึกผลวัดเป็นไฟล์ข้อความ เพื่อเก็บคู่กับโค้ดใน Git |

## ขั้นที่ 3 สถานการณ์: รันสองครั้ง ได้ผลไม่เท่ากัน (PowerShell SSH)

[ดูสไลด์หน้า 89](../Week02_Git_Slides.html#89)

![สไลด์หน้า 89 ประกอบขั้นที่ 3](images/slide-89.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools รัน python train.py สองครั้ง ได้ accuracy = 0.902 และ 0.850](../assets/lab2-a2-not-reproducible-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · ผลในภาพคือ `0.902` กับ `0.850` ของผู้เรียนจะต่างจากนี้เพราะเป็นการสุ่ม*

กลับไปที่หน้าต่าง PowerShell SSH แล้วรันสองครั้งติดกัน

```bash
python train.py
python train.py
```

อ่านบรรทัดสุดท้ายของแต่ละรอบ ตัวเลขอาจต่างกันดังตัวอย่าง (หรือบังเอิญเท่ากันได้) ให้จดทั้งสองค่าก่อนทำขั้นที่ 4

```text
accuracy = 0.902
```

```text
accuracy = 0.850
```

โค้ดและข้อมูลเหมือนเดิม แต่ `train_test_split` สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม

คำเตือนที่ขึ้นต้นด้วย `ConvergenceWarning: lbfgs failed to converge` ยังไม่ต้องแก้ในสัปดาห์นี้ เราจะแก้ใน Week 03

<a id="seed"></a>

## ขั้นที่ 4 ทำให้ผลทำซ้ำได้ (JupyterLab → PowerShell SSH)

[ดูสไลด์หน้า 90](../Week02_Git_Slides.html#90)

![สไลด์หน้า 90 ประกอบขั้นที่ 4](images/slide-90.png)

**ส่วนที่ 4.1 แก้โค้ดใน JupyterLab**

![ภาพจริงจาก JupyterLab ใน devtools แก้บรรทัด train_test_split ใน train.py เพิ่ม random_state=42 แล้วกด Ctrl+S](../assets/lab2-jl-add-seed.gif)

*ภาพจริงจาก JupyterLab ใน devtools*

สลับไปที่หน้าต่าง JupyterLab ดับเบิลคลิกเปิด `train.py` แก้บรรทัดที่ 14 โดยเพิ่ม `, random_state=42` ก่อนวงเล็บปิดให้เป็นดังนี้ จากนั้น **กด `Ctrl+S` (macOS: `Cmd+S`) เพื่อบันทึกไฟล์ก่อนกลับไปรันใน PowerShell**

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

**ส่วนที่ 4.2 รันซ้ำสองครั้งใน PowerShell SSH**

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools รัน python train.py สองครั้งหลังเพิ่ม random_state=42 ได้ accuracy = 0.880 เท่ากันทั้งสองรอบ](../assets/lab2-b-fixed-seed-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools*

กลับไปที่หน้าต่าง PowerShell SSH แล้วรันสองครั้งอีกรอบ

```bash
python train.py
python train.py
```

ทั้งสองครั้งต้องได้ผลเท่ากัน และเท่ากับของเพื่อนทุกคน

```text
accuracy = 0.880
```

`random_state` คือเลขตั้งต้นของการสุ่ม เมื่อเลขเท่าเดิม การแบ่งข้อมูลก็เหมือนเดิม การล็อก seed ช่วยให้เราเปรียบเทียบโค้ดสองรุ่นบนชุดทดสอบเดียวกัน ค่า **0.880** เป็นผลของการแบ่งข้อมูลชุดนี้ ไม่ได้แปลว่าโมเดลแม่นขึ้นเพราะเลือกเลข 42

<a id="commit"></a>

## ขั้นที่ 5 ดูสถานะด้วย `git status` (PowerShell SSH)

[ดูสไลด์หน้า 97](../Week02_Git_Slides.html#97)

![สไลด์หน้า 97 ประกอบขั้นที่ 5](images/slide-97.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools สั่ง git status เห็น Untracked files รวม .ipynb_checkpoints/ แล้ว git add สองไฟล์ และ git status อีกครั้งเห็น Changes to be committed](../assets/lab2-c-status-add-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · หมายเหตุ: บรรทัดในวงเล็บ (use "git ...") เป็นคำแนะนำที่ Git พิมพ์เอง สัปดาห์นี้ยังไม่ใช้*

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.ipynb_checkpoints/
	complaints.csv
	make_data.py
	model.pkl
	result.txt
	train.py

nothing added to commit but untracked files present (use "git add" to track)
```

**Untracked files** คือไฟล์และโฟลเดอร์ที่อยู่ใน working directory แต่ Git ยังไม่ได้ติดตาม สังเกตว่ามีโฟลเดอร์ **`.ipynb_checkpoints/`** โผล่มาด้วย — โฟลเดอร์นี้ถูกสร้างโดย JupyterLab อัตโนมัติเพื่อเก็บจุดสำรองตอนบันทึกไฟล์ ไม่ใช่โค้ดของเรา จึงไม่ต้อง `git add` และเราจะกันออกด้วย `.gitignore` ใน LAB 4

## ขั้นที่ 6 เลือกไฟล์เข้า staging area ด้วย `git add`

[ดูสไลด์หน้า 99](../Week02_Git_Slides.html#99)

![สไลด์หน้า 99 ประกอบขั้นที่ 6](images/slide-99.png)

เราเลือกเฉพาะไฟล์โค้ด 2 ไฟล์

```bash
git add train.py make_data.py
git status
```

ตัวอย่างผล (คัดย่อ — คัดเฉพาะบรรทัดสถานะและชื่อไฟล์)

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
	new file:   make_data.py
	new file:   train.py

Untracked files:
	.ipynb_checkpoints/
	complaints.csv
	model.pkl
	result.txt
```

**Changes to be committed** คือ staging area ไฟล์ 2 ตัวนี้จะเข้า commit ถัดไป ส่วนอีก 4 รายการยังอยู่ที่เดิม: ไฟล์ข้อมูล โมเดล และ `.ipynb_checkpoints/` ไม่ควรเข้า Git ส่วน `result.txt` เราจะเก็บใน LAB 4 พร้อมกับการตั้ง `.gitignore`

## ขั้นที่ 7 สร้าง commit

[ดูสไลด์หน้า 100](../Week02_Git_Slides.html#100)

![สไลด์หน้า 100 ประกอบขั้นที่ 7](images/slide-100.png)

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools สั่ง git commit, git log --oneline, git status, git push และ git status](../assets/lab2-d-commit-push-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · จำลอง GitHub ด้วย bare repo ใน devtools (ปิดพาธปลายทางไว้ ของจริงจะเห็น URL GitHub ของคุณ) · รหัส commit ของแต่ละคนต่างกัน*

```bash
git commit -m "Add training script with fixed random_state"
```

ตัวอย่างผล (รหัสย่อ `331d87d` ของแต่ละคนต่างกัน)

```text
[main 331d87d] Add training script with fixed random_state
 2 files changed, 84 insertions(+)
 create mode 100644 make_data.py
 create mode 100644 train.py
```

ข้อความหลัง `-m` ควรบอกว่า commit นี้ทำอะไร คนที่อ่านประวัติภายหลังจะเห็นข้อความนี้ก่อนเห็นโค้ด

## ขั้นที่ 8 ดูประวัติ และดูว่ายังไม่ได้ส่งขึ้น GitHub

[ดูสไลด์หน้า 103](../Week02_Git_Slides.html#103)

![สไลด์หน้า 103 ประกอบขั้นที่ 8](images/slide-103.png)

```bash
git log --oneline
git status
```

ตัวอย่างผล (รหัสย่อของแต่ละคนต่างกัน)

```text
331d87d (HEAD -> main) Add training script with fixed random_state
933917c (origin/main, origin/HEAD) Initial commit
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.ipynb_checkpoints/
	complaints.csv
	model.pkl
	result.txt

nothing added to commit but untracked files present (use "git add" to track)
```

ป้ายใน `git log --oneline` บอกว่า `main` ในเครื่องเราอยู่ที่ commit ใหม่ ส่วน `origin/main` ยังอยู่ที่ commit เดิม ตรงกับข้อความ `ahead of 'origin/main' by 1 commit`: เครื่องเรามี commit ที่ GitHub ยังไม่มี 1 ตัว ถ้าเสียสำเนาในเครื่องก่อน push จะยังดึง commit นี้จาก GitHub กลับมาไม่ได้

ถ้าคำสั่งใดของ Git ค้างที่เครื่องหมาย `:` หรือ `(END)` แปลว่าผลยาวกว่าหน้าจอ ให้กด `q` เพื่อออก

<a id="push"></a>

## ขั้นที่ 9 ส่งขึ้น GitHub ด้วย `git push`

[ดูสไลด์หน้า 101](../Week02_Git_Slides.html#101)

![สไลด์หน้า 101 ประกอบขั้นที่ 9](images/slide-101.png)

```bash
git push
git status
```

บรรทัดสำคัญของ `git push` ต้องจบด้วย `main -> main` และ `git status` กลับมาเป็น `up to date` (รหัสย่อของแต่ละคนต่างกัน)

```text
To https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git
   933917c..331d87d  main -> main
```

ผลของ `git status` (คัดย่อ — ยังมี Untracked 4 รายการตามเดิม เป็นเรื่องปกติ):

```text
On branch main
Your branch is up to date with 'origin/main'.
```

ถ้า Git ยังจำ token จากตอน clone ได้ จะส่งงานได้เลย ถ้า Git ถามอีกครั้ง ให้หยุดแชร์หน้าจอก่อน กรอกชื่อบัญชีแล้ววาง **GitHub PAT** เฉพาะที่ช่อง **Password** (**ไม่ใช่รหัสผ่าน SSH `passwd`** · ใน PowerShell กด **คลิกขวา** หรือ **Ctrl+V** แล้ว Enter โดยไม่ขึ้นตัวอักษร) ตาม [LAB 2 ขั้นที่ 10](../01_LAB2/README.md#https-clone)

## ขั้นที่ 10 ตรวจบน GitHub

[ดูสไลด์หน้า 104](../Week02_Git_Slides.html#104)

![สไลด์หน้า 104 ประกอบขั้นที่ 10](images/slide-104.png)

เปิดหน้า repository บน GitHub แล้วกดรีเฟรช ต้องเห็น 3 ไฟล์: `README.md`, `make_data.py`, `train.py` และข้อความ commit ของเรา ต้อง **ไม่** เห็น `complaints.csv`, `model.pkl` และ `.ipynb_checkpoints/`

**ก่อนเข้า LAB 4** เก็บ `result.txt`, `complaints.csv` และ `model.pkl` ไว้ในโฟลเดอร์เดิม ไฟล์เหล่านี้ยังเป็น Untracked เราจะตัดสินใจในแล็บถัดไปว่าไฟล์ใดควรเก็บใน Git

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `Connection refused` / `Permission denied` / `REMOTE HOST IDENTIFICATION HAS CHANGED` ตอน SSH | ตรวจว่า `devtools` กำลังรันและเปิดพอร์ต `2222:22` ใช้รหัสผ่าน SSH `passwd` (คนละชุดกับ PAT) หาก host key เปลี่ยนให้หยุดและสอบถามผู้สอนตามคู่มือ Week 01 ดูรายละเอียดใน [LAB 2 แก้ปัญหา](../01_LAB2/README.md#help) |
| `FileNotFoundError: complaints.csv` | ยังไม่ได้รัน `python make_data.py` หรืออยู่ผิดโฟลเดอร์ (ตรวจด้วย `pwd` ต้องได้ `/workspace/complaint-urgency`) |
| รันสองครั้งแล้วผลยังไม่เท่ากัน | ยังไม่ได้กด **Ctrl+S** (macOS: **Cmd+S**) บันทึกไฟล์ `train.py` ใน JupyterLab หลังเพิ่ม `random_state=42` (ตรวจว่าไม่มีจุดสีเทาบนแท็บ `train.py` และตรวจโค้ดใน PowerShell ด้วย `cat train.py`) |
| `Author identity unknown` ตอน commit | ยังไม่ได้ตั้ง `user.name` และ `user.email` ตาม [ขั้นเตรียม Git ใน LAB 1](../00_LAB1/README.md#setup) |
| `nothing added to commit` | ยังไม่ได้ `git add` |
| `git push` ขึ้น 403 | ตรวจสิทธิ์เขียนของบัญชี และดูว่า Classic token ยังไม่หมดอายุและเลือก `repo` ตาม [LAB 2 ขั้นที่ 4–7](../01_LAB2/README.md#pat) หาก Git จำข้อมูลเก่า ให้ใช้ `git credential-cache exit` แล้วลองใหม่ |

---

[← LAB 2](../01_LAB2/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 4 →](../03_LAB4/README.md)
