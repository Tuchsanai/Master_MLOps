# LAB 1 · ตั้งค่า Git และทดลองบน branch แล้ว merge แบบ fast-forward

[ทฤษฎี Week 03](../README.md) · [LAB 2 →](../02_LAB2/README.md)

รุ่นจาก Week 02 ได้ accuracy `0.880` แต่ยังขึ้นคำเตือน `ConvergenceWarning` ตอนเทรนโมเดล แล็บนี้คุณจะตั้งค่า Git เพิ่มเติม แยก branch ใหม่เพื่อเพิ่ม `StandardScaler` โดยไม่กระทบ `main` ทดลองดูว่า Git ป้องกันการลบ branch ที่ยังไม่รวมอย่างไร แล้วรวมงานกลับเข้า `main` แบบ fast-forward

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–2](#setup) | ต่อ SSH ตรวจจุดเริ่มต้นจาก Week 02 และตั้งค่า `git config` | `main` สะอาด มี 5 commit (หรือ 6 commit หากเพิ่ม `.gitignore` ขั้น 1), `result.txt` เป็น `0.880` และ `pull.rebase` เป็น `false` |
| [ขั้น 3](#branch) | สร้าง branch สลับเข้าทำงาน และเปลี่ยนชื่อเป็น `fix/scaling` | `git branch` แสดงดอกจัน `*` หน้า `fix/scaling` |
| [ขั้น 4–5](#scaling) | เพิ่ม `StandardScaler` ใน `train.py` รัน ตรวจ diff และ commit | ได้ `accuracy = 0.877` ไม่มีคำเตือน และมี commit ใหม่บน `fix/scaling` |
| [ขั้น 6–8](#merge) | สลับกลับ `main` ลองลบ branch ก่อนรวม แล้ว merge แบบ fast-forward และ push | `main` มี 6 commit (หรือ 7 commit), `working tree clean` และ `result.txt` เป็น `0.877` |
| [แก้ปัญหา](#help) | ดูอาการที่พบบ่อยและวิธีแก้ไข | กลับไปทำขั้นที่ติดอยู่ได้ |

> **หมายเหตุก่อนเริ่ม**
> - รหัส commit ของแต่ละเครื่องต่างกัน ให้ตรวจข้อความและรูปกราฟเป็นหลัก
> - ตลอด Week 03 เราใช้สองหน้าต่างคู่กันบนโฟลเดอร์ `/workspace/complaint-urgency` เดียวกัน: **PowerShell (SSH)** สำหรับพิมพ์คำสั่งทั้งหมด และ **JupyterLab** (`http://localhost:8885/lab`) สำหรับแก้โค้ดเท่านั้น
> - **ปิดแท็บไฟล์ใน JupyterLab ทุกครั้ง** หลังจากกด `Ctrl+S` และก่อนใช้คำสั่ง `git switch`, `git merge` หรือ `git pull` ใน PowerShell (SSH)
> - รหัสผ่าน SSH ของ container `devtools` (`passwd`) กับ Personal Access Token (PAT) ของ GitHub เป็นคนละชุดกัน
> - หากผลคำสั่งยาว (เช่น `git diff`, `git log`) แล้วหน้าจอหยุดรอที่ `:` หรือ `(END)` ให้กดปุ่ม `q` เพื่อกลับสู่ prompt

<a id="setup"></a>

## ขั้นที่ 1 เชื่อมต่อ SSH และตรวจจุดเริ่มต้นจาก Week 02

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools พิมพ์ cd เข้าโฟลเดอร์ complaint-urgency ตามด้วย git status git log --oneline และ cat result.txt](images/lab1-01-start-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (21.5 วินาที วนซ้ำ)*

เปิด **PowerShell** (Windows) หรือ **Terminal** (macOS) แล้วเชื่อมต่อเข้า container `devtools` จาก Week 01

```bash
ssh root@localhost -p 2222
```

กรอกรหัสผ่าน `passwd` (หน้าจอจะไม่แสดงตัวอักษรขณะพิมพ์) แล้วกด Enter จากนั้นเข้าไปยังโฟลเดอร์โปรเจกต์และตรวจสถานะเริ่มต้น

```bash
cd /workspace/complaint-urgency
git status
git log --oneline
cat result.txt
```

ผลที่ควรเห็น

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
710cc99 (HEAD -> main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
1c5885f Experiment: train without days_late
abf09df Ignore data and model files, track result
d618f2a Add training script with fixed random_state
4690ddf Initial commit
```

```text
accuracy = 0.880
```

> **ถ้ายังไม่มีโฟลเดอร์งานหรือไฟล์ข้อมูลใน container**
> - หาก `cd /workspace/complaint-urgency` แจ้งว่าไม่พบโฟลเดอร์ ให้รัน `cd /workspace` แล้ว `git clone` URL HTTPS ของโปรเจกต์คุณตาม Week 02 จากนั้นสั่ง `cd /workspace/complaint-urgency` อีกครั้ง
> - หาก `ls` แล้วไม่พบ `complaints.csv` (เพราะไฟล์นี้อยู่ใน `.gitignore`) ให้ตรวจว่ามี `make_data.py` แล้วรัน `python make_data.py` เพื่อสร้างข้อมูลชุดเดิม

> **ถ้าอยู่บน `main` และมีเพียง `.ipynb_checkpoints/` ในหัวข้อ `Untracked files:` ให้ทำตามขั้นนี้ก่อน**
> โฟลเดอร์ `.ipynb_checkpoints/` เป็นโฟลเดอร์สำรองที่ JupyterLab สร้างขึ้นตั้งแต่ Week 02 หาก `git status` ข้างบนแสดงหัวข้อ `Untracked files:` ที่มีเพียง `.ipynb_checkpoints/` ให้จัดการบน `main` ทันทีก่อนเริ่มขั้นที่ 2 ดังนี้:
> 1. เปิดไฟล์ `.gitignore` ใน JupyterLab (`http://localhost:8885/lab` — หากไม่เห็นไฟล์ที่ขึ้นต้นด้วยจุด ให้เปิดเมนู `View` → `Show Hidden Files`) เพิ่มบรรทัด `.ipynb_checkpoints/` ต่อท้าย กด `Ctrl+S` แล้วปิดแท็บ `.gitignore`
> 2. ใน PowerShell (SSH) รันคำสั่งต่อไปนี้:
>
>    ```bash
>    git add .gitignore
>    git commit -m "Ignore Jupyter checkpoints"
>    git push
>    ```
>
> 3. ตรวจด้วย `git status` ว่าขึ้น `working tree clean` แล้วค่อยไปขั้นที่ 2 (หมายเหตุ: กรณีนี้ประวัติบน `main` ของคุณจะมีมากกว่าภาพตัวอย่าง **1 commit** ตลอดทั้งบท ซึ่งถือว่าถูกต้อง)

**ตรวจให้ครบ 3 จุดก่อนไปต่อ:** อยู่บน `main` แบบ `working tree clean` (หากมี `.ipynb_checkpoints/` ให้จัดการตามกรอบข้างบนจนสะอาดก่อน), มีประวัติครบ 5 commit จบที่ `Put days_late back: accuracy returns to 0.880` (หรือ 6 commit หากเพิ่งเพิ่ม commit `Ignore Jupyter checkpoints`) และ `result.txt` เป็น `accuracy = 0.880`

## ขั้นที่ 2 ตรวจค่า `git config` และตั้งค่า `pull.rebase`

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools แสดง git config --list การอ่านค่า user.name user.email init.defaultBranch และการตั้งค่า pull.rebase เป็น false](images/lab1-02-config-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (27.0 วินาที วนซ้ำ)*

อ่านค่าตั้งต้นทั้งหมดและตรวจค่าหลักทีละรายการ จากนั้นตั้งค่า `pull.rebase` เป็น `false`

```bash
git config --list
git config user.name
git config user.email
git config init.defaultBranch
git config --global pull.rebase false
git config pull.rebase
```

ผลที่ควรเห็น (ชื่อ อีเมล และ URL เป็นของบัญชีคุณเอง)

```text
user.name=Somchai Student
user.email=student@example.com
init.defaultbranch=main
credential.helper=cache --timeout=14400
core.repositoryformatversion=0
core.filemode=true
core.bare=false
core.logallrefupdates=true
remote.origin.url=https://github.com/student/complaint-urgency.git
remote.origin.fetch=+refs/heads/*:refs/remotes/origin/*
branch.main.remote=origin
branch.main.merge=refs/heads/main
```

```text
Somchai Student
```

```text
student@example.com
```

```text
main
```

```text
false
```

- หาก `user.name`, `user.email` หรือ `init.defaultBranch` ว่าง ให้ตั้งค่าแบบ `--global` ตาม Week 02 เช่น `git config --global user.name "ชื่อของคุณ"`, `git config --global user.email "อีเมลของคุณ"` และ `git config --global init.defaultBranch main`
- ค่า `user.name` และ `user.email` คือชื่อผู้เขียนที่บันทึกไว้ใน commit ไม่ใช่บัญชีที่ใช้ล็อกอินหรือให้สิทธิ์บน GitHub
- ค่า `init.defaultBranch` กำหนดชื่อ branch เริ่มต้นเวลาสร้าง repository ใหม่ในเครื่องให้เป็น `main` (แทนชื่อรุ่นเก่าอย่าง `master`)
- `git config --global pull.rebase false` ตั้งไว้เพื่อกำหนดให้ `git pull` ใช้วิธี merge เมื่อประวัติในเครื่องกับบน GitHub แตกแยกกันในอนาคต (ไม่ใช่วิธีบังคับสำหรับ `git pull` แบบ fast-forward ใน LAB 3 แต่ตั้งกันไว้เป็นมาตรฐานของทีม)

<a id="branch"></a>

## ขั้นที่ 3 สร้าง branch สลับเข้าทำงาน และเปลี่ยนชื่อ branch

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main` → `fix/model` → `fix/scaling`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สร้าง branch fix/model ตรวจดอกจัน สลับด้วย git switch แล้วเปลี่ยนชื่อเป็น fix/scaling](images/lab1-03-branch-switch-rename-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (19.8 วินาที วนซ้ำ)*

เริ่มจากสร้าง branch ชื่อ `fix/model`

```bash
git branch fix/model
```

ลองทายก่อนพิมพ์คำสั่งถัดไปว่าเครื่องหมายดอกจัน `*` (ตำแหน่งที่ `HEAD` ชี้อยู่) จะอยู่หน้า branch ใด จากนั้นตรวจด้วย `git branch`

```bash
git branch
```

```text
  fix/model
* main
```

การสร้างด้วย `git branch` เพียงอย่างเดียวจะยังไม่สลับเข้าไป ดอกจัน `*` จึงยังอยู่ที่ `main` ต่อไปสลับเข้า `fix/model` แล้วตรวจดอกจันอีกครั้งก่อนเปลี่ยนชื่อ

```bash
git switch fix/model
git branch
```

```text
Switched to branch 'fix/model'
```

```text
* fix/model
  main
```

เมื่อยืนยันแล้วว่าดอกจัน `*` อยู่หน้า `fix/model` (ไม่ใช่ `main` เพื่อป้องกันการเปลี่ยนชื่อ `main` ผิดพลาด) จึงเปลี่ยนชื่อให้สื่อถึงงานแก้ scaling

```bash
git branch -m fix/scaling
git branch
```

```text
* fix/scaling
  main
```

> ในคู่มือเก่าอาจพบคำสั่ง `git checkout <ชื่อ branch>` ซึ่งใช้สลับ branch ได้เช่นเดียวกัน แต่ในวิชานี้เราใช้ `git switch` เพราะทำหน้าที่สลับ branch อย่างเดียว ชัดเจนและพลาดน้อยกว่า

<a id="scaling"></a>

## ขั้นที่ 4 เพิ่ม `StandardScaler` ใน `train.py` แล้วรันและดู `git diff`

### 4.1 แก้ไฟล์ `train.py`

**หน้าต่าง:** JupyterLab · **branch:** `fix/scaling`

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิดไฟล์ train.py วางโค้ดที่เพิ่ม make_pipeline และ StandardScaler แล้วบันทึกจนขึ้น Saving completed](images/lab1-04-jl-scaling.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

1. เปิดเบราว์เซอร์ไปที่ `http://localhost:8885/lab`
2. ในแถบไฟล์ด้านซ้าย เข้าโฟลเดอร์ `workspace` → `complaint-urgency`
3. ดับเบิลคลิกไฟล์ `train.py`
4. กด `Ctrl+A` เพื่อเลือกข้อความทั้งหมด แล้ววางโค้ดเต็มด้านล่างลงแทนที่
5. กด `Ctrl+S` รอจนแถบด้านล่างขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

```python
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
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

accuracy = accuracy_score(y_test, model.predict(X_test))

joblib.dump(model, "model.pkl")
with open("result.txt", "w") as f:
    f.write(f"accuracy = {accuracy:.3f}\n")

print(f"accuracy = {accuracy:.3f}")
```

### 4.2 รันเทรนและตรวจความต่าง

**หน้าต่าง:** PowerShell (SSH) · **branch:** `fix/scaling`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ได้ 0.877 ไม่มีคำเตือน และแสดงผล git diff ของ result.txt กับ train.py](images/lab1-04-run-diff-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (18.8 วินาที วนซ้ำ)*

```bash
python train.py
git diff
```

*(หากผลของ `git diff` ยาวและหน้าจอหยุดรอที่ `:` หรือ `(END)` ให้กดปุ่ม `q` เพื่อกลับสู่ prompt ตาม Week 02)*

```text
accuracy = 0.877
```

```text
diff --git a/result.txt b/result.txt
index 47861fc..9a1060e 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.880
+accuracy = 0.877
diff --git a/train.py b/train.py
index dff7999..579c142 100755
--- a/train.py
+++ b/train.py
@@ -3,6 +3,8 @@ import pandas as pd
 from sklearn.linear_model import LogisticRegression
 from sklearn.metrics import accuracy_score
 from sklearn.model_selection import train_test_split
+from sklearn.pipeline import make_pipeline
+from sklearn.preprocessing import StandardScaler
 
 FEATURES = ["order_value", "days_late", "prev_complaints",
             "contact_count", "message_length", "is_vip"]
@@ -13,7 +15,7 @@ y = df["urgent"]
 
 X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
 
-model = LogisticRegression()
+model = make_pipeline(StandardScaler(), LogisticRegression())
 model.fit(X_train, y_train)
 
 accuracy = accuracy_score(y_test, model.predict(X_test))
```

สังเกตว่าคำเตือน `ConvergenceWarning` หายไปหมดแล้ว เพราะ `StandardScaler()` ปรับสเกลตัวแปรก่อนเข้า `LogisticRegression()` แม้ accuracy ลดลงเล็กน้อยจาก `0.880` เป็น `0.877` เป้าหมายรอบนี้คือทำให้โมเดลลู่เข้าอย่างถูกต้องเป็นฐานสำหรับการทดลองถัดไป

## ขั้นที่ 5 บันทึก commit บน `fix/scaling` และตรวจประวัติ

**หน้าต่าง:** PowerShell (SSH) · **branch:** `fix/scaling`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สั่ง git add สองไฟล์ git commit -m ตรวจ Author ด้วย git log -1 และดูกราฟด้วย git log --oneline --graph --all](images/lab1-05-commit-log-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (24.2 วินาที วนซ้ำ)*

```bash
git add train.py result.txt
git commit -m "Scale features to fix ConvergenceWarning"
git log -1
git log --oneline --graph --all
```

```text
[fix/scaling e57afb3] Scale features to fix ConvergenceWarning
 2 files changed, 4 insertions(+), 2 deletions(-)
```

```text
commit e57afb30f0633611c27ac74a3e1f78044195808b (HEAD -> fix/scaling)
Author: Somchai Student <student@example.com>
Date:   Sun Dec 13 13:10:01 2026 +0700

    Scale features to fix ConvergenceWarning
```

```text
* e57afb3 (HEAD -> fix/scaling) Scale features to fix ConvergenceWarning
* 710cc99 (origin/main, origin/HEAD, main) Put days_late back: accuracy returns to 0.880
* 1c5885f Experiment: train without days_late
* abf09df Ignore data and model files, track result
* d618f2a Add training script with fixed random_state
* 4690ddf Initial commit
```

`git log -1` ยืนยันชื่อ Author ของคุณใน commit ใหม่ และในหน้าต่างจริงจะเห็นป้าย `HEAD -> fix/scaling` นำหน้า `main` อยู่ 1 commit

<a id="merge"></a>

## ขั้นที่ 6 สลับกลับ `main` ตรวจไฟล์เดิม และลองลบ branch ที่ยังไม่รวม

**หน้าต่าง:** PowerShell (SSH) · **branch:** `fix/scaling` → `main`

> ตรวจก่อนว่าปิดแท็บ `train.py` และ `result.txt` ใน JupyterLab เรียบร้อยแล้ว

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สลับกลับ main ตรวจ result.txt ได้ 0.880 นับคำว่า StandardScaler ได้ 0 และลอง git branch -d fix/scaling จนได้ข้อความ not fully merged](images/lab1-06-switch-main-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (22.5 วินาที วนซ้ำ)*

สลับกลับ `main` แล้วตรวจไฟล์ `result.txt` และนับคำว่า `StandardScaler` ใน `train.py` ก่อน

```bash
git switch main
cat result.txt
grep -c StandardScaler train.py
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
accuracy = 0.880
```

```text
0
```

เมื่อเห็น `0` ยืนยันว่า `main` ยังเป็นโค้ดรุ่นเดิมแล้ว ให้ลองสั่งลบ branch `fix/scaling` ที่ยังไม่ได้รวม

```bash
git branch -d fix/scaling
```

```text
error: the branch 'fix/scaling' is not fully merged
```

เครื่องของคุณอาจแสดงบรรทัดคำแนะนำ (hint) ต่อท้าย ให้ข้ามไปและเก็บกิ่งไว้ เราจะไม่บังคับลบด้วย `-D` ในวิชานี้

- ทันทีที่สลับกลับ `main` ไฟล์ที่ Git ติดตาม (`train.py` และ `result.txt`) กลับเป็นรุ่น Week 02 (`0.880` และไม่มี `StandardScaler`) โดยอัตโนมัติ ส่วน `model.pkl` ที่ถูก ignore จะยังเป็นไฟล์จากรอบรันล่าสุดบนดิสก์ หากต้องการใช้โมเดลของ `main` จริงต้องรัน `python train.py` ใหม่
- เมื่อสั่ง `git branch -d fix/scaling` Git ปฏิเสธด้วยข้อความ `not fully merged` เพราะ commit `e57afb3` ยังไม่ได้รวมเข้า `main` นี่คือกลไกป้องกันการลบงานโดยไม่ตั้งใจ **ห้ามใช้ `-D` ในแล็บนี้** เพราะเราต้องการนำงานนี้มารวมเข้า `main` ในขั้นถัดไป

## ขั้นที่ 7 รวมงานแบบ Fast-forward แล้วลบ branch

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สั่ง git merge fix/scaling เห็นข้อความ Fast-forward แล้วลบ branch ด้วย git branch -d fix/scaling สำเร็จ](images/lab1-07-merge-ff-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (12.2 วินาที วนซ้ำ)*

อยู่บน branch ปลายทาง (`main`) แล้วสั่งรวม `fix/scaling` เข้ามา

```bash
git merge fix/scaling
```

```text
Updating 710cc99..e57afb3
Fast-forward
 result.txt | 2 +-
 train.py   | 4 +++-
 2 files changed, 4 insertions(+), 2 deletions(-)
```

เมื่อเห็น `Fast-forward` ยืนยันว่ารวมงานเข้า `main` สำเร็จแล้ว จึงลบป้าย branch `fix/scaling`

```bash
git branch -d fix/scaling
```

```text
Deleted branch fix/scaling (was e57afb3).
```

เพราะ `main` ไม่มี commit ใหม่เพิ่มระหว่างที่เราทำ `fix/scaling` Git จึงรวมแบบ **Fast-forward** คือเลื่อนป้าย `main` ไปชี้ที่ `e57afb3` โดยไม่สร้าง commit ใหม่ และเมื่อรวมแล้ว `git branch -d fix/scaling` จึงลบเฉพาะป้าย branch ได้สำเร็จโดยประวัติ commit ยังคงอยู่ใน `main`

## ขั้นที่ 8 ส่งขึ้น GitHub และตรวจผลสุดท้ายของ LAB 1

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สั่ง git push ตรวจกราฟตัวอย่าง 6 commit ตรวจ git status สะอาด และ cat result.txt ได้ 0.877](images/lab1-08-push-graph-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (23.2 วินาที วนซ้ำ)*

```bash
git push
git log --oneline --graph --all
git status
cat result.txt
```

```text
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 476 bytes | 476.00 KiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
   710cc99..e57afb3  main -> main
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`To ...` และ `710cc99..e57afb3  main -> main`) เพื่อยืนยันว่าส่งขึ้น `main` สำเร็จ

```text
* e57afb3 (HEAD -> main, origin/main, origin/HEAD) Scale features to fix ConvergenceWarning
* 710cc99 Put days_late back: accuracy returns to 0.880
* 1c5885f Experiment: train without days_late
* abf09df Ignore data and model files, track result
* d618f2a Add training script with fixed random_state
* 4690ddf Initial commit
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
accuracy = 0.877
```

**ตรวจผลจบ LAB 1:** บน `main` มีครบ 6 commit (หรือ 7 commit หากเพิ่ม commit ignore `.ipynb_checkpoints/` ในขั้นที่ 1), `git status` แสดง `working tree clean` และ `result.txt` เป็น `accuracy = 0.877` ไม่มีคำเตือน

<a id="help"></a>

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| JupyterLab ขึ้นกล่อง **File Changed** | ลืมปิดแท็บไฟล์ก่อน `git switch` หรือ `git merge` ให้กด **Revert** เพื่อโหลดไฟล์จากดิสก์ใหม่ แล้วปิดแท็บก่อนสลับ branch ครั้งถัดไป |
| `git status` เห็น `.ipynb_checkpoints/` ในหัวข้อ `Untracked files:` | หากอยู่บน `main` ตอนเริ่ม LAB 1 ขั้นที่ 1 และมีเพียง `.ipynb_checkpoints/` ให้จัดการก่อนสร้าง branch ตามคำแนะนำในขั้นที่ 1 (`main` จะมีมากกว่าภาพตัวอย่าง 1 commit) แต่หากพบระหว่างทางหลังสร้าง branch แล้ว **ห้ามแทรก commit เอง** ให้หยุดและถามผู้สอนก่อน |
| `cd /workspace/complaint-urgency` แจ้งว่าไม่พบโฟลเดอร์ | ไปที่ `cd /workspace` แล้ว `git clone <URL HTTPS ของคุณ>` ตาม Week 02 จากนั้นสั่ง `cd /workspace/complaint-urgency` อีกครั้ง |
| `FileNotFoundError: complaints.csv` | ไฟล์ข้อมูลอยู่ใน `.gitignore` จึงไม่ได้ติดมากับการ clone ให้รัน `python make_data.py` เพื่อสร้างไฟล์ใหม่ |
| เผลอเปลี่ยนชื่อ `main` เป็น `fix/scaling` ในขั้นที่ 3 | ลืมสลับเข้า `fix/model` ก่อนสั่ง `-m` ให้ตรวจด้วย `git branch` แล้วสั่ง `git branch -m main` เพื่อคืนชื่อ `main` จากนั้นจึง `git switch fix/model` แล้วค่อย `git branch -m fix/scaling` |
| `git push` ถามรหัสผ่านหรือขึ้น error 403 | หยุดแชร์หน้าจอก่อน พิมพ์ชื่อบัญชี GitHub ที่ช่อง Username และวาง **Personal Access Token (PAT)** จาก Week 02 ที่ช่อง Password (ไม่ใช่รหัสผ่าน SSH `passwd`) |

---

[ทฤษฎี Week 03](../README.md) · [LAB 2 →](../02_LAB2/README.md)
