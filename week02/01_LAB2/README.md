# LAB 2 · เทรนซ้ำให้ได้ผลเดิม แล้วส่งโค้ดขึ้น GitHub

[← LAB 1](../00_LAB1/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 3 →](../03_LAB3/README.md)

ถ้าเทรนโค้ดเดียวกันสองครั้งแล้วได้ accuracy คนละค่า เราจะรู้ได้อย่างไรว่าผลต่างมาจากโมเดลหรือการแบ่งข้อมูล? แล็บนี้จะให้คุณทดลองทั้งสองรอบ แล้วเก็บโค้ดที่เพื่อนนำไปรันซ้ำได้ไว้บน GitHub

![ภาพรวม LAB 2 เทรนสองรอบ ล็อก seed ที่ 42 เลือกไฟล์และสร้าง commit แล้ว push ขึ้น GitHub](images/overview.png)

**เลือกวิธีเรียน** ทำตามขั้นตอนและ GIF ในหน้านี้ หรือ [ดาวน์โหลดชุด LAB 1–3 (.zip)](../assets/week02-labs.zip) แล้วแตกไฟล์ เปิด `START.md` ชุดนี้มี `make_data.py` สำหรับขั้นที่ 1 ด้วย

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–3](#train) | สร้างข้อมูลแล้วเทรนสองรอบ | จด accuracy แต่ละรอบก่อนรันใหม่ |
| [ขั้น 4](#seed) | ตั้ง `random_state=42` | รันสองรอบได้ `0.880` เท่ากันในสภาพแวดล้อมของแล็บ |
| [ขั้น 5–8](#commit) | ใช้ `git add` เลือกไฟล์ แล้วใช้ `git commit` บันทึกในเครื่อง | มีเพียง `make_data.py` และ `train.py` ใน commit ใหม่ |
| [ขั้น 9–10](#push) | ใช้ `git push` ส่ง commit | GitHub มี README กับสคริปต์ทั้งสอง รวมเป็น 3 ไฟล์ |

**ก่อนเริ่ม** เปิด [JupyterLab](http://localhost:8885/lab) ใน `devtools` จาก LAB 1 แล้วเลือก Terminal ภาพตัวอย่างใช้ธีมสีเข้ม หน้าจอจริงอาจเป็นสีขาว

<a id="train"></a>

## ขั้นที่ 1 สร้างไฟล์ข้อมูล

![ภาพเคลื่อนไหว พิมพ์ python make_data.py แล้วรัน python train.py สองครั้ง ได้ accuracy ไม่เท่ากัน](../assets/lab2-a-not-reproducible.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 1 และ 3 ผลในภาพคือ 0.880 กับ 0.907 ผลของผู้เรียนจะต่างจากนี้เพราะเป็นการสุ่ม (12 วินาที วนซ้ำ)*

เปิดโฟลเดอร์งานจาก LAB 1 ใน Terminal

```bash
cd /workspace/complaint-urgency
```

**เลือกวิธีนำเข้า `make_data.py` เพียงวิธีเดียว**

- **จาก ZIP** ในแถบไฟล์ JupyterLab เปิด `/workspace/complaint-urgency` แล้วลาก [`01_LAB2/make_data.py`](make_data.py) ที่แตกไฟล์แล้วมาวางในโฟลเดอร์นี้ ตรวจว่าชื่อไฟล์ตรงกัน จากนั้นข้ามคำสั่ง `curl`
- **จากเว็บ** รันคำสั่งนี้ใน Terminal เพื่อดาวน์โหลดสคริปต์รุ่นเดียวกับใน ZIP

```bash
curl -fO https://raw.githubusercontent.com/Tuchsanai/MLOps/d56d9fb690a262c1096b05ee58c6c3c6a811d9af/week02/starter/make_data.py
```

เมื่อมีไฟล์ในโฟลเดอร์งานแล้ว ให้รัน

```bash
python make_data.py
```

ผลที่ต้องได้

```text
saved complaints.csv  rows=2000  urgent=23.1%
```

สคริปต์ [`make_data.py`](https://raw.githubusercontent.com/Tuchsanai/MLOps/d56d9fb690a262c1096b05ee58c6c3c6a811d9af/week02/starter/make_data.py) สร้างข้อมูลสมมติด้วย seed คงที่ ทุกเครื่องจึงได้ `complaints.csv` เหมือนกัน

## ขั้นที่ 2 เขียนโค้ดเทรน

1. ในแถบไฟล์ด้านซ้ายของ JupyterLab ดับเบิลคลิกเข้าโฟลเดอร์ `workspace` แล้ว `complaint-urgency`
2. กดปุ่ม **+** สีน้ำเงินเหนือแถบไฟล์เพื่อเปิด Launcher แล้วคลิก **Python File** จะได้ไฟล์ `untitled.py` ในโฟลเดอร์นี้
3. คลิกขวาที่ `untitled.py` เลือก **Rename** แล้วพิมพ์ `train.py`
4. คัดลอกโค้ดด้านล่างไปวางในไฟล์ แล้วกด `Ctrl+S`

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

| ส่วนของโค้ด | ทำอะไร |
|---|---|
| `train_test_split(..., test_size=0.2)` | แบ่งข้อมูล 80% ไว้เทรน และ 20% ไว้วัดผล |
| `LogisticRegression()` | โมเดลจำแนกแบบพื้นฐานของ scikit-learn |
| `joblib.dump(model, "model.pkl")` | บันทึกโมเดลที่เทรนแล้วเป็นไฟล์ |
| `result.txt` | บันทึกผลวัดเป็นไฟล์ข้อความ เพื่อเก็บคู่กับโค้ดใน Git |

## ขั้นที่ 3 สถานการณ์: รันสองครั้ง ได้ผลไม่เท่ากัน

```bash
python train.py
python train.py
```

อ่านบรรทัดสุดท้ายของแต่ละรอบ ตัวเลขอาจต่างกันดังตัวอย่าง หรือบังเอิญเท่ากันได้ ให้จดทั้งสองค่าก่อนทำขั้นที่ 4

```text
accuracy = 0.865
```

```text
accuracy = 0.905
```

โค้ดและข้อมูลเหมือนเดิม แต่ `train_test_split` สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม

คำเตือนที่ขึ้นต้นด้วย `ConvergenceWarning: lbfgs failed to converge` ยังไม่ต้องแก้ในสัปดาห์นี้ เราจะแก้ใน Week 03

<a id="seed"></a>

## ขั้นที่ 4 ทำให้ผลทำซ้ำได้

![ภาพเคลื่อนไหว หลังเพิ่ม random_state=42 รัน python train.py สองครั้ง ได้ 0.880 เท่ากัน](../assets/lab2-b-fixed-seed.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (12 วินาที วนซ้ำ)*

เปิด `train.py` แก้บรรทัดที่แบ่งข้อมูล โดยเพิ่ม `random_state=42` แล้วกด `Ctrl+S`

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

รันสองครั้งอีกรอบ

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

## ขั้นที่ 5 ดูสถานะด้วย `git status`

![ภาพเคลื่อนไหว git status เห็น Untracked files แล้ว git add สองไฟล์ และ git status อีกครั้งเห็น Changes to be committed](../assets/lab2-c-status-add.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 5 และ 6 (10 วินาที วนซ้ำ)*

```bash
git status
```

```text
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

**Untracked files** คือไฟล์ที่อยู่ใน working directory แต่ Git ยังไม่ได้ติดตาม ตอนนี้ทั้ง 5 ไฟล์ยังไม่อยู่ในประวัติ

## ขั้นที่ 6 เลือกไฟล์เข้า staging area ด้วย `git add`

เราเลือกเฉพาะไฟล์โค้ด 2 ไฟล์

```bash
git add train.py make_data.py
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   make_data.py
	new file:   train.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints.csv
	model.pkl
	result.txt
```

**Changes to be committed** คือ staging area ไฟล์ 2 ตัวนี้จะเข้า commit ถัดไป ส่วนอีก 3 ไฟล์ยังอยู่ที่เดิม: ไฟล์ข้อมูลกับโมเดลไม่ควรเข้า Git และ `result.txt` เราจะเก็บใน LAB 3 พร้อมกับการตั้ง `.gitignore`

## ขั้นที่ 7 สร้าง commit

![ภาพเคลื่อนไหว git commit พร้อมข้อความ แล้ว git log --oneline และ git status](../assets/lab2-d-commit-log.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 7 และ 8 (12 วินาที วนซ้ำ)*

```bash
git commit -m "Add training script with fixed random_state"
```

```text
[main ed212b4] Add training script with fixed random_state
 2 files changed, 84 insertions(+)
 create mode 100644 make_data.py
 create mode 100644 train.py
```

ข้อความหลัง `-m` ควรบอกว่า commit นี้ทำอะไร คนที่อ่านประวัติภายหลังจะเห็นข้อความนี้ก่อนเห็นโค้ด

## ขั้นที่ 8 ดูประวัติ และดูว่ายังไม่ได้ส่งขึ้น GitHub

```bash
git log --oneline
git status
```

```text
ed212b4 (HEAD -> main) Add training script with fixed random_state
af1c8f3 (origin/main, origin/HEAD) Initial commit
```

```text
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

ป้ายใน `git log` บอกว่า `main` ในเครื่องเราอยู่ที่ commit ใหม่ ส่วน `origin/main` ยังอยู่ที่ commit เดิม ตรงกับข้อความ `ahead of 'origin/main' by 1 commit`: เครื่องเรามี commit ที่ GitHub ยังไม่มี 1 ตัว ถ้าเสียสำเนาในเครื่องก่อน push จะยังดึง commit นี้จาก GitHub กลับมาไม่ได้

ถ้าคำสั่งใดของ Git ค้างที่เครื่องหมาย `:` หรือ `(END)` แปลว่าผลยาวกว่าหน้าจอ ให้กด `q` เพื่อออก

<a id="push"></a>

## ขั้นที่ 9 ส่งขึ้น GitHub ด้วย `git push`

```bash
git push
```

บรรทัดสุดท้ายต้องเป็นรูปแบบนี้

```text
To https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git
   af1c8f3..ed212b4  main -> main
```

ถ้า Git ยังจำ token จากตอน clone ได้ จะส่งงานได้เลย ถ้า Git ถามอีกครั้ง ให้หยุดแชร์หน้าจอก่อน กรอกชื่อบัญชีแล้ววาง token เฉพาะที่ช่อง **Password** ตาม LAB 1 ขั้นที่ 10

## ขั้นที่ 10 ตรวจบน GitHub

เปิดหน้า repository บน GitHub แล้วกดรีเฟรช ต้องเห็น 3 ไฟล์: `README.md`, `make_data.py`, `train.py` และข้อความ commit ของเรา ต้อง **ไม่** เห็น `complaints.csv` และ `model.pkl`

**ก่อนเข้า LAB 3** เก็บ `result.txt`, `complaints.csv` และ `model.pkl` ไว้ในโฟลเดอร์เดิม ทั้งสามไฟล์ยังเป็น Untracked เราจะตัดสินใจในแล็บถัดไปว่าไฟล์ใดควรเก็บใน Git

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `FileNotFoundError: complaints.csv` | ยังไม่ได้รัน `python make_data.py` หรืออยู่ผิดโฟลเดอร์ |
| รันสองครั้งแล้วผลยังไม่เท่ากัน | ยังไม่ได้บันทึกไฟล์หลังเพิ่ม `random_state=42` |
| `Author identity unknown` ตอน commit | ยังไม่ได้ตั้ง `user.name` และ `user.email` ใน LAB 1 ขั้นที่ 8 |
| `nothing added to commit` | ยังไม่ได้ `git add` |
| `git push` ขึ้น 403 | ตรวจสิทธิ์เขียนของบัญชี และดูว่า Classic token ยังไม่หมดอายุและเลือก `repo` ตาม [LAB 1 ขั้นที่ 4–7](../00_LAB1/README.md#pat) หาก Git จำข้อมูลเก่า ให้ใช้ `git credential-cache exit` แล้วลองใหม่ |

---

[← LAB 1](../00_LAB1/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 3 →](../03_LAB3/README.md)
