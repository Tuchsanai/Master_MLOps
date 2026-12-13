# LAB 2 · สองคนทำพร้อมกัน: 3-way merge และ conflict

[← LAB 1](../01_LAB1/README.md) · [ทฤษฎี Week 03](../README.md) · [LAB 3 →](../03_LAB3/README.md)

พี่เลี้ยงถามว่าโมเดลที่ได้ accuracy `0.877` พลาดคำร้องเร่งด่วนไปกี่เรื่อง ขณะเดียวกันเพื่อนร่วมทีมชื่อ **Nida** ก็กำลังเพิ่มคำอธิบายคอลัมน์ข้อมูลใน `README.md` แล็บนี้คุณจะแยกสอง branch จากฐานเดียวกันเพื่อฝึก **3-way merge** ที่ไม่ชนกัน จากนั้นจำลองการแก้ค่า `test_size` ชนกันสองฝั่งเพื่อฝึก `git merge --abort`, การแก้ **merge conflict** ใน `train.py` และการสร้างไฟล์ผลลัพธ์ใหม่จากโค้ดจริง

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–2](#recall) | สร้าง `metric/recall` เพิ่มการวัด `recall` ใน `train.py` แล้ว commit | ได้ `accuracy = 0.877` และ `recall = 0.625` บน `metric/recall` |
| [ขั้น 3–4](#nida) | สวมบท Nida ด้วย `--local` แก้ `README.md` บน `docs/data-columns` แล้วคืนชื่อเดิม | `git log -1` แสดง `Author: Nida Teammate` และกราฟแยก 2 กิ่งจากจุดเดียวกัน |
| [ขั้น 5–6](#threeway) | รวม `metric/recall` (Fast-forward) และ `docs/data-columns` (3-way) ลบ branch และ push | เห็น merge commit แรกในกราฟแบบไม่เกิด conflict |
| [ขั้น 7–9](#split) | ทดลอง `test_size=0.3` บน branch ใหม่ และตั้งข้อตกลงทีม `test_size=0.25` บน `main` | ได้ผล `0.882 / 0.636` กับ `0.882 / 0.627` และกราฟแยก 2 กิ่งอีกครั้ง |
| [ขั้น 10–13](#conflict) | ชน conflict สองไฟล์ ถอยด้วย `--abort` รวมซ้ำ แก้ `train.py` รันสร้างผลใหม่ และปิด merge | `git log -1` เห็น `Merge:` สอง parent, `result.txt` เป็น `0.882 / 0.627` และ push สำเร็จ |
| [แก้ปัญหา](#help) | ดูอาการที่พบบ่อยและวิธีแก้ไข | กลับไปทำขั้นที่ติดอยู่ได้ |

> **หมายเหตุก่อนเริ่ม**
> - รหัส commit ของแต่ละเครื่องต่างกัน ให้ตรวจข้อความและรูปกราฟเป็นหลัก
> - เริ่มจากจุดจบ LAB 1 บน branch `main` ที่สะอาด มี 6 commit (หรือ 7 commit หากเพิ่ม commit ignore `.ipynb_checkpoints/` ใน LAB 1 ขั้นที่ 1) และ `result.txt` เป็น `accuracy = 0.877`
> - **ปิดแท็บไฟล์ใน JupyterLab ทุกครั้ง** หลังกด `Ctrl+S` และก่อนสั่ง `git switch`, `git merge` หรือ `git pull` ใน PowerShell (SSH)

<a id="recall"></a>

## ขั้นที่ 1 สร้าง branch `metric/recall` และเพิ่มการคำนวณ recall

### 1.1 สร้างและสลับเข้า branch ด้วยคำสั่งเดียว

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main` → `metric/recall` · **บทบาท:** ผู้เรียน

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools พิมพ์ git switch -c metric/recall เพื่อสร้างและสลับเข้า branch ใหม่](images/lab2-01-branch-recall-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (4.5 วินาที วนซ้ำ)*

ใช้ `git switch -c` ซึ่งเป็นทางลัดสำหรับสร้างและสลับเข้า branch ใหม่ในขั้นตอนเดียว

```bash
git switch -c metric/recall
```

```text
Switched to a new branch 'metric/recall'
```

### 1.2 เพิ่ม `recall_score` ใน `train.py`

**หน้าต่าง:** JupyterLab · **branch:** `metric/recall` · **บทบาท:** ผู้เรียน

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิดไฟล์ train.py วางโค้ดที่เพิ่ม recall_score และเขียนผลสองบรรทัดลง result.txt แล้วบันทึก](images/lab2-01-jl-recall.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

1. เปิด `http://localhost:8885/lab` → `workspace/complaint-urgency`
2. ดับเบิลคลิกไฟล์ `train.py`
3. กด `Ctrl+A` แล้ววางโค้ดเต็มด้านล่างลงแทนที่
4. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

```python
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]

df = pd.read_csv("complaints.csv")
X = df[FEATURES]
y = df["urgent"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)

pred = model.predict(X_test)
accuracy = accuracy_score(y_test, pred)
recall = recall_score(y_test, pred)

joblib.dump(model, "model.pkl")
with open("result.txt", "w") as f:
    f.write(f"accuracy = {accuracy:.3f}\n")
    f.write(f"recall = {recall:.3f}\n")

print(f"accuracy = {accuracy:.3f}")
print(f"recall = {recall:.3f}")
```

## ขั้นที่ 2 รันเทรนและ commit ผล recall

**หน้าต่าง:** PowerShell (SSH) · **branch:** `metric/recall` · **บทบาท:** ผู้เรียน

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ได้ accuracy 0.877 และ recall 0.625 แล้ว git add และ git commit -m](images/lab2-02-commit-recall-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (21.0 วินาที วนซ้ำ)*

```bash
python train.py
git add train.py result.txt
git commit -m "Report recall next to accuracy"
```

```text
accuracy = 0.877
recall = 0.625
```

```text
[metric/recall 3875884] Report recall next to accuracy
 2 files changed, 7 insertions(+), 2 deletions(-)
```

แม้ accuracy จะดูสูงที่ `0.877` แต่ `recall = 0.625` หมายความว่าบนชุดทดสอบ 20% (คำร้องเร่งด่วนจริง 80 เรื่อง) โมเดลจับได้ 50 เรื่อง จึง**พลาด 30 จาก 80 เรื่อง** (เกือบ 4 ใน 10 เรื่อง)

<a id="nida"></a>

## ขั้นที่ 3 สลับกลับ `main` แตก `docs/data-columns` และตั้งค่า `--local` เป็น Nida

**หน้าต่าง:** PowerShell (SSH) · **branch:** `metric/recall` → `main` → `docs/data-columns` · **บทบาท:** ผู้เรียน → เปลี่ยนเป็น Nida (เพื่อนร่วมทีม)

> ตรวจว่าปิดแท็บ `train.py` ใน JupyterLab แล้ว และตรวจดูทั้งค่า `user.name` กับ `user.email` เดิมของคุณจาก LAB 1 ขั้นที่ 2 ไว้ให้พร้อมก่อนเปลี่ยนเป็น Nida เพื่อจะได้คืนค่าทั้งสองช่องได้ถูกต้อง

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สลับกลับ main สร้าง branch docs/data-columns ตั้งค่า --local เป็น Nida Teammate และเทียบกับค่า --global](images/lab2-03-nida-config-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (28.8 วินาที วนซ้ำ)*

สลับกลับ `main` ก่อนแตก `docs/data-columns` เพื่อให้ทั้งสอง branch แตกออกจาก commit ฐาน `e57afb3` เดียวกัน และตรวจชื่อเดิมของคุณก่อนเปลี่ยนบทบาท (หากจำอีเมลเดิมไม่ได้ให้ตรวจด้วย `git config user.email` ด้วย)

```bash
git switch main
git switch -c docs/data-columns
git config user.name
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
Switched to a new branch 'docs/data-columns'
```

```text
Somchai Student
```

จากนั้นเปลี่ยนบทบาทเป็น Nida โดยตั้งค่า `--local` **ทั้ง `user.name` และ `user.email`** แล้วตรวจเทียบค่าที่มีผลจริงกับค่า `--global`

```bash
git config --local user.name "Nida Teammate"
git config --local user.email nida@example.com
git config user.name
git config --global user.name
```

```text
Nida Teammate
```

```text
Somchai Student
```

สังเกตสองบรรทัดท้าย: `git config user.name` อ่านค่าที่มีผลใน repository นี้ได้ `Nida Teammate` เพราะค่า `--local` ทับค่า `--global` แต่ `git config --global user.name` ยังคงเป็นชื่อเดิมของคุณ

## ขั้นที่ 4 แก้ `README.md` ในบทบาท Nida, commit และคืนชื่อเดิม

### 4.1 เพิ่มตารางอธิบายคอลัมน์ใน `README.md`

**หน้าต่าง:** JupyterLab · **branch:** `docs/data-columns` · **บทบาท:** Nida

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิด README.md ต่อท้ายข้อความและตารางอธิบายคอลัมน์ order_value days_late และ urgent แล้วบันทึก](images/lab2-04-jl-readme.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

1. ใน JupyterLab เปิด `workspace/complaint-urgency` แล้วดับเบิลคลิกไฟล์ `README.md`
2. คงบรรทัดแรก `# complaint-urgency` ไว้ เว้น 1 บรรทัดว่าง แล้ววางข้อความด้านล่างต่อท้าย
3. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `README.md`**

```markdown
ทำนายว่าคำร้องของลูกค้าเรื่องใดเร่งด่วน

| คอลัมน์ | ความหมาย |
|---|---|
| order_value | มูลค่าคำสั่งซื้อ (บาท) |
| days_late | จำนวนวันที่ส่งของช้า |
| urgent | คำตอบ: 1 = เร่งด่วน |
```

### 4.2 commit ในชื่อ Nida ตรวจ Author แล้วคืนค่า `--local` เป็นชื่อเดิม

**หน้าต่าง:** PowerShell (SSH) · **branch:** `docs/data-columns` · **บทบาท:** Nida → คืนเป็น ผู้เรียน

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สั่ง git add README.md และ git commit -m ตรวจ Author Nida Teammate ด้วย git log -1 คืนค่า --local เป็นชื่อเดิม แล้วดูกราฟสองกิ่ง](images/lab2-04-commit-nida-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (26.0 วินาที วนซ้ำ)*

เริ่มจาก commit งานในชื่อ Nida แล้วตรวจช่อง `Author` ด้วย `git log -1`

```bash
git add README.md
git commit -m "Describe data columns in README"
git log -1
```

```text
[docs/data-columns f3bce06] Describe data columns in README
 1 file changed, 8 insertions(+)
```

```text
commit f3bce06cf8d92bd3dc7f443944ebf552fa1936f1 (HEAD -> docs/data-columns)
Author: Nida Teammate <nida@example.com>
Date:   Sun Dec 13 13:13:10 2026 +0700

    Describe data columns in README
```

เมื่อเห็น `Author: Nida Teammate <nida@example.com>` เรียบร้อยแล้ว ให้คืนบทบาทกลับเป็นผู้เรียนโดยตั้งค่า `--local` กลับ **ทั้งชื่อและอีเมล** (แทน `"Somchai Student"` และ `student@example.com` ด้วยชื่อและอีเมลเดิมของคุณจาก LAB 1 ขั้นที่ 2) แล้วตรวจค่าและดูกราฟสองกิ่ง

```bash
git config --local user.name "Somchai Student"
git config --local user.email student@example.com
git config user.name
git log --oneline --graph --all
```

```text
Somchai Student
```

```text
* f3bce06 (HEAD -> docs/data-columns) Describe data columns in README
| * 3875884 (metric/recall) Report recall next to accuracy
|/
* e57afb3 (origin/main, origin/HEAD, main) Scale features to fix ConvergenceWarning
* 710cc99 Put days_late back: accuracy returns to 0.880
* 1c5885f Experiment: train without days_late
* abf09df Ignore data and model files, track result
* d618f2a Add training script with fixed random_state
* 4690ddf Initial commit
```

ตรวจให้แน่ใจว่า `git config user.name` (และ `git config user.email` หากตรวจเพิ่ม) กลับมาเป็นข้อมูลของคุณเองแล้ว (แม้ค่าจะเท่ากับ `--global` แล้ว ค่า `--local` ยังคงถูกเก็บอยู่ใน repository นี้) ลองดูกราฟท้ายสุด: สองกิ่งแยกออกจาก `e57afb3` เดียวกัน ลองทายก่อนทำขั้นที่ 5 ว่าการรวมแต่ละกิ่งจะเป็นแบบใด

<a id="threeway"></a>

## ขั้นที่ 5 รวม `metric/recall` (Fast-forward) และ `docs/data-columns` (3-way merge)

**หน้าต่าง:** PowerShell (SSH) · **branch:** `docs/data-columns` → `main` · **บทบาท:** ผู้เรียน

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สลับกลับ main รวม metric/recall แบบ Fast-forward แล้วรวม docs/data-columns แบบ 3-way merge พร้อมดูกราฟ](images/lab2-05-merge-ff-3way-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (25.2 วินาที วนซ้ำ)*

สลับกลับไปที่ `main` แล้วรวมกิ่งแรก `metric/recall` ก่อน

```bash
git switch main
git merge metric/recall
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
Updating e57afb3..3875884
Fast-forward
 result.txt | 1 +
 train.py   | 8 ++++++--
 2 files changed, 7 insertions(+), 2 deletions(-)
```

เมื่อเห็น `Fast-forward` แล้ว จึงรวมกิ่งที่สอง `docs/data-columns` แบบ 3-way merge และดูกราฟประวัติ

```bash
git merge docs/data-columns -m "Merge branch docs/data-columns"
git log --oneline --graph --all
```

```text
Merge made by the 'ort' strategy.
 README.md | 8 ++++++++
 1 file changed, 8 insertions(+)
```

```text
*   bc60ae1 (HEAD -> main) Merge branch docs/data-columns
|\
| * f3bce06 (docs/data-columns) Describe data columns in README
* | 3875884 (metric/recall) Report recall next to accuracy
|/
* e57afb3 (origin/main, origin/HEAD) Scale features to fix ConvergenceWarning
* 710cc99 Put days_late back: accuracy returns to 0.880
* 1c5885f Experiment: train without days_late
* abf09df Ignore data and model files, track result
* d618f2a Add training script with fixed random_state
* 4690ddf Initial commit
```

- กิ่งแรก `metric/recall` รวมแบบ **Fast-forward** เพราะตอนนั้น `main` ยังอยู่ที่ฐาน `e57afb3`
- กิ่งที่สอง `docs/data-columns` รวมแบบ **3-way merge** (`Merge made by the 'ort' strategy.`) เพราะ `main` เดินไปที่ `3875884` แล้ว ส่วน `docs/data-columns` แยกไปอีกทางที่ `f3bce06` Git จึงรวมงานทั้งสองฝั่งเข้าเป็น merge commit ใหม่ (`bc60ae1`) ได้อัตโนมัติโดยไม่เกิด conflict เพราะแก้คนละไฟล์ (`train.py`/`result.txt` กับ `README.md`) การระบุ `-m "..."` ช่วยกำหนดข้อความ merge commit โดยไม่ต้องเปิดโปรแกรมแก้ข้อความใน terminal

## ขั้นที่ 6 ลบ branch ที่รวมแล้วและส่งขึ้น GitHub

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main` · **บทบาท:** ผู้เรียน

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools ลบ branch metric/recall และ docs/data-columns ด้วย git branch -d แล้วส่งขึ้น GitHub ด้วย git push](images/lab2-06-delete-push-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (19.0 วินาที วนซ้ำ)*

```bash
git branch -d metric/recall
git branch -d docs/data-columns
git push
```

```text
Deleted branch metric/recall (was 3875884).
```

```text
Deleted branch docs/data-columns (was f3bce06).
```

```text
Enumerating objects: 13, done.
Counting objects: 100% (13/13), done.
Delta compression using up to 32 threads
Compressing objects: 100% (8/8), done.
Writing objects: 100% (9/9), 1.27 KiB | 1.27 MiB/s, done.
Total 9 (delta 3), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
   e57afb3..bc60ae1  main -> main
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`To ...` และ `e57afb3..bc60ae1  main -> main`) เพื่อยืนยันว่าส่งขึ้น `main` สำเร็จ

<a id="split"></a>

## ขั้นที่ 7 สร้าง branch `exp/test-size-30` และเปลี่ยน `test_size=0.3`

### 7.1 แตก branch ทดลอง

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main` → `exp/test-size-30`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools พิมพ์ git switch -c exp/test-size-30](images/lab2-07-branch-test30-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (4.8 วินาที วนซ้ำ)*

```bash
git switch -c exp/test-size-30
```

```text
Switched to a new branch 'exp/test-size-30'
```

### 7.2 แก้บรรทัดแบ่งชุดข้อมูลเป็น `test_size=0.3`

**หน้าต่าง:** JupyterLab · **branch:** `exp/test-size-30`

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิด train.py แก้บรรทัดที่ 16 จาก test_size=0.2 เป็น test_size=0.3 แล้วบันทึก](images/lab2-07-jl-split30.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

1. ใน JupyterLab ดับเบิลคลิก `train.py`
2. แก้เฉพาะบรรทัดที่ 16 จาก `test_size=0.2` เป็น `test_size=0.3` ให้เหมือนบรรทัดด้านล่าง
3. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
```

## ขั้นที่ 8 รันและ commit ผล 30% แล้วสลับกลับ `main`

**หน้าต่าง:** PowerShell (SSH) · **branch:** `exp/test-size-30` → `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ได้ 0.882 และ 0.636 แล้ว commit บน exp/test-size-30 และสลับกลับ main](images/lab2-08-commit-test30-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (22.5 วินาที วนซ้ำ)*

```bash
python train.py
git add train.py result.txt
git commit -m "Try test_size 0.3"
git switch main
```

```text
accuracy = 0.882
recall = 0.636
```

```text
[exp/test-size-30 19b7a6e] Try test_size 0.3
 2 files changed, 3 insertions(+), 3 deletions(-)
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

## ขั้นที่ 9 บันทึกข้อตกลงทีม `test_size=0.25` บน `main`

### 9.1 แก้บรรทัดแบ่งชุดข้อมูลเป็น `test_size=0.25`

**หน้าต่าง:** JupyterLab · **branch:** `main`

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิด train.py บน branch main แก้บรรทัดที่ 16 จาก test_size=0.2 เป็น test_size=0.25 แล้วบันทึก](images/lab2-09-jl-split25.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

ระหว่างที่คุณทดลอง 30% ทีมตกลงใช้สัดส่วนทดสอบกลางที่ `test_size=0.25` บน `main`

1. ใน JupyterLab ดับเบิลคลิก `train.py` (ตรวจชื่อ branch `main` ที่แถบล่างสุดของหน้าต่าง หรือใช้ `git branch` ใน PowerShell (SSH) แทนหากแถบสถานะไม่แสดงชื่อ branch และตรวจว่าบรรทัดที่ 16 เป็น `test_size=0.2`)
2. แก้เฉพาะบรรทัดที่ 16 เป็น `test_size=0.25`
3. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
```

### 9.2 รันและ commit บน `main` แล้วดูกราฟ

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ได้ 0.882 และ 0.627 commit บน main และดูกราฟที่แยกสองกิ่ง](images/lab2-09-commit-test25-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (24.5 วินาที วนซ้ำ)*

```bash
python train.py
git add train.py result.txt
git commit -m "Use test_size 0.25 as agreed by the team"
git log --oneline --graph --all
```

```text
accuracy = 0.882
recall = 0.627
```

```text
[main b649391] Use test_size 0.25 as agreed by the team
 2 files changed, 3 insertions(+), 3 deletions(-)
```

```text
* b649391 (HEAD -> main) Use test_size 0.25 as agreed by the team
| * 19b7a6e (exp/test-size-30) Try test_size 0.3
|/
*   bc60ae1 (origin/main, origin/HEAD) Merge branch docs/data-columns
|\
| * f3bce06 Describe data columns in README
* | 3875884 Report recall next to accuracy
|/
* e57afb3 Scale features to fix ConvergenceWarning
* 710cc99 Put days_late back: accuracy returns to 0.880
* 1c5885f Experiment: train without days_late
* abf09df Ignore data and model files, track result
* d618f2a Add training script with fixed random_state
* 4690ddf Initial commit
```

ทั้ง `main` และ `exp/test-size-30` แก้บรรทัดเดียวกันใน `train.py` และเปลี่ยนตัวเลขใน `result.txt` ลองทายก่อนทำขั้นที่ 10 ว่าจะเกิด conflict กี่ไฟล์

<a id="conflict"></a>

## ขั้นที่ 10 รวมให้เกิด conflict ตรวจสถานะ และถอยด้วย `git merge --abort`

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

> ตรวจว่าปิดแท็บ `train.py` และ `result.txt` ใน JupyterLab แล้วก่อนสั่ง merge

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สั่ง git merge exp/test-size-30 เกิด conflict ใน result.txt และ train.py ดู git status และ cat result.txt แล้วถอยด้วย git merge --abort](images/lab2-10-conflict-abort-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (26.0 วินาที วนซ้ำ)*

สั่งรวม `exp/test-size-30` เข้า `main` แล้วตรวจรายการไฟล์ที่ชนและเครื่องหมาย conflict ใน `result.txt` ก่อน

```bash
git merge exp/test-size-30
git status
cat result.txt
```

```text
Auto-merging result.txt
CONFLICT (content): Merge conflict in result.txt
Auto-merging train.py
CONFLICT (content): Merge conflict in train.py
Automatic merge failed; fix conflicts and then commit the result.
```

```text
Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   result.txt
	both modified:   train.py
```

*(แสดงเฉพาะส่วนรายการไฟล์ที่ชนจากผล `git status` — บนหน้าจอจริงและในภาพเคลื่อนไหวจะมีคำแนะนำให้ใช้ `git merge --abort` ด้วย ส่วนบรรทัดในวงเล็บที่ Git แนะนำ `git commit` หรือ `git commit -a` ให้ข้ามไป เราใช้ `git add` แล้ว `git commit -m` ตามขั้นนี้)*

```text
accuracy = 0.882
<<<<<<< HEAD
recall = 0.627
=======
recall = 0.636
>>>>>>> exp/test-size-30
```

เมื่อเห็นจุดชนในทั้ง 2 ไฟล์แล้ว ให้ฝึกถอยกลับสภาพเดิมด้วย `git merge --abort` แล้วตรวจด้วย `git status`

```bash
git merge --abort
git status
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

- `git status` แสดง `both modified` ทั้ง 2 ไฟล์ (`result.txt` และ `train.py`)
- ใน `result.txt` บรรทัด `accuracy = 0.882` เหมือนกันทั้งสองฝั่งจึงไม่ชน แต่บรรทัด `recall` ต่างกัน (`0.627` ฝั่ง `HEAD` กับ `0.636` ฝั่ง `exp/test-size-30`) Git จึงใส่เครื่องหมายบอกจุดชนไว้
- เมื่อสั่ง `git merge --abort` Git ยกเลิกการรวมและคืนไฟล์ทั้งหมดกลับสู่สภาพก่อนเริ่ม merge (เมื่อเริ่มจากสถานะสะอาดจึงกลับมา `working tree clean` ตามเดิม) ทำให้เราถอยออกมาตั้งหลักได้อย่างปลอดภัยทุกเมื่อ

## ขั้นที่ 11 สั่ง merge ซ้ำแล้วแก้ conflict ใน `train.py`

### 11.1 สั่ง merge ซ้ำ

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สั่ง git merge exp/test-size-30 ซ้ำเพื่อเข้าสู่โหมดแก้ conflict](images/lab2-11-merge-again-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (15.0 วินาที วนซ้ำ)*

```bash
git merge exp/test-size-30
```

```text
Auto-merging result.txt
CONFLICT (content): Merge conflict in result.txt
Auto-merging train.py
CONFLICT (content): Merge conflict in train.py
Automatic merge failed; fix conflicts and then commit the result.
```

### 11.2 แก้ conflict ใน `train.py` ให้เหลือบรรทัด `0.25`

**หน้าต่าง:** JupyterLab · **branch:** `main` (กำลัง merging)

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิด train.py เห็น conflict marker บรรทัดที่ 16 ถึง 20 แล้วลบ 4 บรรทัดออกให้เหลือเพียงบรรทัด test_size=0.25 จากนั้นบันทึก](images/lab2-11-jl-resolve.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (10.5 วินาที วนซ้ำ)*

1. ใน JupyterLab ดับเบิลคลิกเปิด `train.py` จะเห็นเครื่องหมาย conflict marker ที่บรรทัดที่ 16–20 ดังนี้:

```python
<<<<<<< HEAD
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
=======
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
>>>>>>> exp/test-size-30
```

2. ลบออก **4 บรรทัด** ได้แก่ `<<<<<<< HEAD`, `=======`, บรรทัด `test_size=0.3` และ `>>>>>>> exp/test-size-30` ให้เหลือเพียงบรรทัดเดียวตามข้อตกลงทีม (`test_size=0.25` และ `random_state=42`):

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
```

3. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

> **ไม่ต้องแก้ `result.txt` ด้วยมือ** เพราะไฟล์ผลวัดต้องเกิดจากการรันโค้ดที่แก้แล้วจริง เราจะสั่ง `python train.py` ในขั้นถัดไปเพื่อให้สคริปต์เขียน `result.txt` ทับใหม่ทั้งหมด

## ขั้นที่ 12 รัน `python train.py` สร้าง `result.txt` ใหม่ แล้วปิด merge commit

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main` (กำลัง merging → ปิด merge)

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ตรวจ cat result.txt สั่ง git add ตรวจ git status ที่บอกว่ายัง merging อยู่ แล้ว git commit -m และ git log -1 เห็น Merge สอง parent](images/lab2-12-run-commit-merge-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (28.5 วินาที วนซ้ำ)*

รัน `python train.py` เพื่อสร้าง `result.txt` ใหม่ ตรวจผล สั่ง `git add` แล้วตรวจ `git status` ก่อนปิด merge

```bash
python train.py
cat result.txt
git add train.py result.txt
git status
```

```text
accuracy = 0.882
recall = 0.627
```

```text
accuracy = 0.882
recall = 0.627
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

All conflicts fixed but you are still merging.
```

*(ในภาพเคลื่อนไหวและบนหน้าจอจริง บรรทัดในวงเล็บที่ Git แนะนำ `git commit` หรือ `git commit -a` ให้ข้ามไป เราใช้ `git add` แล้ว `git commit -m` ตามขั้นนี้)*

เมื่อตรวจแล้วว่า `result.txt` เป็น `0.882 / 0.627` และ `git status` แสดง `All conflicts fixed but you are still merging.` จึงปิด merge commit และตรวจ 2 parent ด้วย `git log -1`

```bash
git commit -m "Merge exp/test-size-30: keep test_size 0.25"
git log -1
```

```text
[main 8f3a519] Merge exp/test-size-30: keep test_size 0.25
```

```text
commit 8f3a519ae32f9428ae21bfdf777687e35d9ef806 (HEAD -> main)
Merge: b649391 19b7a6e
Author: Somchai Student <student@example.com>
Date:   Sun Dec 13 13:17:10 2026 +0700

    Merge exp/test-size-30: keep test_size 0.25
```

- หลัง `git add` ดูผลของ `git status`: ข้อความ `All conflicts fixed but you are still merging.` บอกว่าเราแก้ conflict ครบแล้วแต่ยังต้องสั่ง `git commit -m` เพื่อจบการ merge
- หลัง commit ดูผลของ `git log -1`: บรรทัด `Merge: b649391 19b7a6e` ยืนยันว่า commit นี้มี **2 parent** คือฝั่ง `main` และฝั่ง `exp/test-size-30`

## ขั้นที่ 13 ลบ branch ทดลอง ส่งขึ้น GitHub และตรวจกราฟรวม

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools ลบ branch exp/test-size-30 ส่งขึ้น GitHub ด้วย git push และแสดงกราฟประวัติที่มี merge commit สองจุด](images/lab2-13-delete-push-graph-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (21.2 วินาที วนซ้ำ)*

```bash
git branch -d exp/test-size-30
git push
git log --oneline --graph --all
```

```text
Deleted branch exp/test-size-30 (was 19b7a6e).
```

```text
Enumerating objects: 12, done.
Counting objects: 100% (12/12), done.
Delta compression using up to 32 threads
Compressing objects: 100% (7/7), done.
Writing objects: 100% (9/9), 808 bytes | 808.00 KiB/s, done.
Total 9 (delta 6), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
   bc60ae1..8f3a519  main -> main
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`To ...` และ `bc60ae1..8f3a519  main -> main`) เพื่อยืนยันว่าส่งขึ้น `main` สำเร็จ

```text
*   8f3a519 (HEAD -> main, origin/main, origin/HEAD) Merge exp/test-size-30: keep test_size 0.25
|\
| * 19b7a6e Try test_size 0.3
* | b649391 Use test_size 0.25 as agreed by the team
|/
*   bc60ae1 Merge branch docs/data-columns
|\
| * f3bce06 Describe data columns in README
* | 3875884 Report recall next to accuracy
|/
* e57afb3 Scale features to fix ConvergenceWarning
* 710cc99 Put days_late back: accuracy returns to 0.880
* 1c5885f Experiment: train without days_late
* abf09df Ignore data and model files, track result
* d618f2a Add training script with fixed random_state
* 4690ddf Initial commit
```

**ตรวจผลจบ LAB 2:** บน `main` มี merge commit 2 จุด (จุดรวม `docs/data-columns` แบบไม่ชน และจุดรวม `exp/test-size-30` ที่แก้ conflict), `result.txt` เป็น `0.882 / 0.627` และส่งขึ้น GitHub เรียบร้อยแล้ว

<a id="help"></a>

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| JupyterLab ขึ้นกล่อง **File Changed** | ลืมปิดแท็บก่อน `git switch` หรือ `git merge` ให้กด **Revert** เพื่อโหลดไฟล์ล่าสุดจากดิสก์ แล้วปิดแท็บก่อนสลับ branch ครั้งถัดไป |
| `git status` เห็นโฟลเดอร์ `.ipynb_checkpoints/` | **ห้ามแทรก commit แก้ปัญหาเองกลางทางหรือระหว่าง merge** ให้หยุดและถามผู้สอนก่อน (การเพิ่ม `.ipynb_checkpoints/` ลง `.gitignore` ทำเฉพาะบน `main` ใน LAB 1 ขั้นที่ 1 ก่อนสร้าง branch) |
| รัน `python train.py` ในขั้นที่ 12 แล้วขึ้น `SyntaxError` | ยังลบ conflict marker (`<<<<<<<`, `=======`, `>>>>>>>`) ใน `train.py` ออกไม่หมด ให้เปิดไฟล์ใน JupyterLab ลบให้ครบ เหลือบรรทัด `test_size=0.25` บรรทัดเดียว แล้วบันทึก |
| ลืมใส่ `-m` ตอนสั่ง `git merge docs/data-columns` แล้วหน้าจอเปิดโปรแกรม `nano` | กด `Ctrl+O` → Enter เพื่อบันทึกข้อความ merge เริ่มต้น แล้วกด `Ctrl+X` เพื่อออก |
| commit หลังขั้นที่ 4 ยังขึ้น `Author: Nida Teammate` | ลืมคืนค่า `--local` ในขั้นที่ 4.2 ให้สั่ง `git config --local user.name "ชื่อของคุณ"` และ `git config --local user.email "อีเมลของคุณ"` ทันที แล้วตรวจด้วย `git config user.name` |
| สั่ง `git switch` ไม่ได้เพราะขึ้นว่ายังอยู่ในสถานะ merge | หากยังไม่อยากแก้ตอนนี้ให้สั่ง `git merge --abort` หรือหากแก้ครบแล้วให้ `git add train.py result.txt` แล้ว `git commit -m "..."` |

---

[← LAB 1](../01_LAB1/README.md) · [ทฤษฎี Week 03](../README.md) · [LAB 3 →](../03_LAB3/README.md)
