# LAB 2 · commit แรก: โค้ดเทรนที่ทำซ้ำได้

[← LAB 1](../00_LAB1/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 3 →](../03_LAB3/README.md)

ทำต่อจาก LAB 1 ใน repository เดิม เปิด **Terminal ของ JupyterLab** ที่ `localhost:8885/lab` ใน container `devtools`

> ภาพ Terminal ใช้ธีมสีเข้ม หน้าจอจริงอาจเป็นพื้นขาวตามค่าเริ่มต้น

**สถานการณ์** พี่เลี้ยงถามว่าระหว่าง 0.905 กับ 0.865 ตัวเลขไหนคือของจริง

**ผลที่ต้องได้** `train.py` ที่รันกี่ครั้งก็ได้ `accuracy = 0.880` อยู่บน GitHub เป็น commit ของเรา

## ขั้นที่ 1 สร้างไฟล์ข้อมูล

![ภาพเคลื่อนไหว พิมพ์ python make_data.py แล้วรัน python train.py สองครั้ง ได้ accuracy ไม่เท่ากัน](../assets/lab2-a-not-reproducible.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 1 และ 3 ผลในภาพคือ 0.880 กับ 0.907 ผลของผู้เรียนจะต่างจากนี้เพราะเป็นการสุ่ม (12 วินาที วนซ้ำ)*

```bash
cd /workspace/complaint-urgency
curl -fO https://raw.githubusercontent.com/Tuchsanai/MLOps/d56d9fb690a262c1096b05ee58c6c3c6a811d9af/week02/starter/make_data.py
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

แต่ละครั้งพิมพ์คำเตือนหลายบรรทัด แล้วจบด้วยบรรทัดผล ผลของแต่ละคนและแต่ละครั้งไม่เท่ากัน เช่น

```text
accuracy = 0.865
```

```text
accuracy = 0.905
```

นี่คือสิ่งที่เกิดกับคุณในวันศุกร์และวันจันทร์ โค้ดและข้อมูลเหมือนเดิม แต่ `train_test_split` สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม

คำเตือนที่ขึ้นต้นด้วย `ConvergenceWarning: lbfgs failed to converge` ยังไม่ต้องแก้ในสัปดาห์นี้ เราจะแก้ใน Week 03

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

`random_state` คือเลขตั้งต้นของการสุ่ม เมื่อเลขเท่าเดิม การแบ่งข้อมูลก็เหมือนเดิม คำตอบของพี่เลี้ยงข้อ 1 คือ: ทั้ง 0.905 และ 0.865 ไม่ใช่ตัวเลขที่ใช้อ้างอิงได้ ตัวเลขที่ทำซ้ำได้คือ **0.880**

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

ป้ายใน `git log` บอกว่า `main` ในเครื่องเราอยู่ที่ commit ใหม่ ส่วน `origin/main` ยังอยู่ที่ commit เดิม ตรงกับข้อความ `ahead of 'origin/main' by 1 commit`: เครื่องเรามี commit ที่ GitHub ยังไม่มี 1 ตัว ถ้าลบ container ตอนนี้ commit นี้จะหาย

ถ้าคำสั่งใดของ Git ค้างที่เครื่องหมาย `:` หรือ `(END)` แปลว่าผลยาวกว่าหน้าจอ ให้กด `q` เพื่อออก

## ขั้นที่ 9 ส่งขึ้น GitHub ด้วย `git push`

```bash
git push
```

บรรทัดสุดท้ายต้องเป็นรูปแบบนี้

```text
To https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git
   af1c8f3..ed212b4  main -> main
```

Git ไม่ถาม token อีก เพราะจำไว้จากขั้น clone ถ้าเกิน 4 ชั่วโมงแล้ว Git จะถามใหม่ ให้วาง token เดิม

## ขั้นที่ 10 ตรวจบน GitHub

เปิดหน้า repository บน GitHub แล้วกดรีเฟรช ต้องเห็น 3 ไฟล์: `README.md`, `make_data.py`, `train.py` และข้อความ commit ของเรา ต้อง **ไม่** เห็น `complaints.csv` และ `model.pkl`

คำถามของพี่เลี้ยงข้อ 2 และ 3 มีคำตอบแล้ว: โค้ดอยู่บน GitHub และถ้า container ถูกลบ เรา clone กลับมาได้

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `FileNotFoundError: complaints.csv` | ยังไม่ได้รัน `python make_data.py` หรืออยู่ผิดโฟลเดอร์ |
| รันสองครั้งแล้วผลยังไม่เท่ากัน | ยังไม่ได้บันทึกไฟล์หลังเพิ่ม `random_state=42` |
| `Author identity unknown` ตอน commit | ยังไม่ได้ตั้ง `user.name` และ `user.email` ใน LAB 1 ขั้นที่ 8 |
| `nothing added to commit` | ยังไม่ได้ `git add` |
| `git push` ขึ้น 403 | token ไม่ได้ตั้งสิทธิ์ Contents เป็น Read and write ให้สร้าง token ใหม่ตาม LAB 1 ขั้นที่ 3–7 แล้วสั่ง `git credential-cache exit` เพื่อให้ Git ลืม token เดิม จากนั้น `git push` และวาง token ใหม่ |

---

[← LAB 1](../00_LAB1/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 3 →](../03_LAB3/README.md)
