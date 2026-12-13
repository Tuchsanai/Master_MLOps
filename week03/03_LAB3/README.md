# LAB 3 · Pull request ดักจับ data leakage

[← LAB 2](../02_LAB2/README.md) · [ทฤษฎี Week 03](../README.md) · [สิ่งที่ต้องส่ง](#สิ่งที่ต้องส่ง)

หลัง LAB 2 ทีมมีฐานวัดผลร่วมกันบนชุดทดสอบ 25% ที่ `accuracy = 0.882` และ `recall = 0.627` (พลาดคำร้องเร่งด่วน 38 เรื่อง) แล็บนี้คุณจะทดลองเพิ่ม recall บน branch ใหม่แล้วเปิด **Pull Request (PR)** บน GitHub เพื่อตรวจโค้ดก่อนรวมเข้า `main` ฝึกจับความผิดพลาด **data leakage** ในหน้า `Files changed` เขียนความเห็นแนบบรรทัดโค้ด แก้ไขด้วย `class_weight="balanced"` บน branch เดิม แล้วรวมงานผ่าน PR และดึงผลกลับเข้าเครื่อง

| ช่วง | ลองทำอะไร | ตรวจผลอย่างไร |
|---|---|---|
| [ขั้น 1–2](#leak) | สร้าง `exp/oversample` วางโค้ดที่คัดลอกแถวเร่งด่วน รัน commit และ push branch | ได้ `0.937 / 0.991` และสร้าง remote branch `origin/exp/oversample` |
| [ขั้น 3–4](#pr) | เปิด PR บน GitHub ตรวจ `Files changed` และเขียน Comment ดักจับ data leakage | เห็นความเห็นติดอยู่ใต้บรรทัดที่ 12 (`pd.concat` ก่อน `train_test_split`) |
| [ขั้น 5](#fix) | แก้โค้ดเป็น `class_weight="balanced"` บน branch เดิม รัน commit และ `git push` | ได้ `accuracy = 0.854` และ `recall = 0.843` แล้ว commit ใหม่เข้า PR เดิม |
| [ขั้น 6](#merge-web) | ตรวจ diff ซ้ำใน PR เลือก Create a merge commit ยืนยัน และลบ branch บนเว็บ | สถานะ PR เป็น **Merged** และกด **Delete branch** บน GitHub แล้ว |
| [ขั้น 7](#pull) | สลับกลับ `main` สั่ง `git pull` ตรวจผล `0.854 / 0.843` แล้วลบ branch ในเครื่อง | กราฟเห็น merge commit ของ PR, `working tree clean` และเหลือเฉพาะ `main` |
| [แก้ปัญหา](#help) | ดูอาการที่พบบ่อยและวิธีแก้ไข | กลับไปทำขั้นที่ติดอยู่ได้ |
| [สิ่งที่ต้องส่ง](#สิ่งที่ต้องส่ง) | เตรียมลิงก์ PR ภาพหลักฐาน และคำตอบสั้น 3 ข้อ | ครบทุกข้อและปิดข้อมูลส่วนตัวในภาพแล้ว |

> **หมายเหตุก่อนเริ่ม**
> - รหัส commit ของแต่ละเครื่องต่างกัน ให้ตรวจข้อความและรูปกราฟเป็นหลัก
> - ภาพหน้าจอ GitHub ในคู่มือนี้จับจากรอบทดสอบ (ปิดชื่อบัญชีเป็นชื่อสมมติ `student` แล้ว) เลข PR (เช่น `#2` หรือ `#1`) จำนวนไฟล์บนป้ายแท็บ และจำนวน commit ในหน้า PR อาจต่างจากหน้าจอของผู้เรียน ให้ยึดตำแหน่งปุ่มและเนื้อหาที่เปลี่ยนเป็นหลัก
> - **ปิดแท็บไฟล์ใน JupyterLab ทุกครั้ง** หลังกด `Ctrl+S` และก่อนสั่ง `git switch`, `git merge` หรือ `git pull` ใน PowerShell (SSH)

<a id="leak"></a>

## ขั้นที่ 1 สร้าง branch `exp/oversample` และวางโค้ดทดลอง

### 1.1 สร้างและสลับเข้า branch ทดลอง

**หน้าต่าง:** PowerShell (SSH) · **branch:** `main` → `exp/oversample`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools พิมพ์ git switch -c exp/oversample](images/lab3-01-branch-oversample-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (4.5 วินาที วนซ้ำ)*

เริ่มจากรัน `git status` ให้เห็น `On branch main` และ `working tree clean` ก่อน ใช้ `cat result.txt` ตรวจว่าได้ `0.882 / 0.627` จาก LAB 2 (หากสถานะไม่สะอาดให้หยุดตรวจก่อนวางโค้ด) แล้วจึงสร้าง branch ใหม่สำหรับทดลองเพิ่ม recall

```bash
git switch -c exp/oversample
```

```text
Switched to a new branch 'exp/oversample'
```

### 1.2 วางโค้ดที่คัดลอกแถวคำร้องเร่งด่วนใน `train.py`

**หน้าต่าง:** JupyterLab · **branch:** `exp/oversample`

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิดไฟล์ train.py วางโค้ดรุ่นที่คัดลอกแถวเร่งด่วนด้วย pd.concat และใช้ RandomForestClassifier แล้วบันทึก](images/lab3-01-jl-oversample.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

1. เปิด `http://localhost:8885/lab` → `workspace/complaint-urgency`
2. ดับเบิลคลิกไฟล์ `train.py`
3. กด `Ctrl+A` แล้ววางโค้ดเต็มด้านล่างลงแทนที่
4. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

```python
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split

FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]

df = pd.read_csv("complaints.csv")
urgent_rows = df[df["urgent"] == 1]
df = pd.concat([df, urgent_rows, urgent_rows, urgent_rows], ignore_index=True)
X = df[FEATURES]
y = df["urgent"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = RandomForestClassifier(random_state=42)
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

สังเกตตำแหน่งบรรทัดที่ 11–12 (`urgent_rows` และ `pd.concat`) เทียบกับบรรทัดที่ 16 (`train_test_split`) และโมเดล `RandomForestClassifier` ที่บรรทัดที่ 18

## ขั้นที่ 2 รันเทรน commit และ push branch ขึ้น GitHub

**หน้าต่าง:** PowerShell (SSH) · **branch:** `exp/oversample`

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ได้ accuracy 0.937 และ recall 0.991 แล้ว git add git commit -m และ git push -u origin exp/oversample](images/lab3-02-commit-push-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (25.5 วินาที วนซ้ำ)*

```bash
python train.py
git add train.py result.txt
git commit -m "Oversample urgent rows and use RandomForest"
git push -u origin exp/oversample
```

```text
accuracy = 0.937
recall = 0.991
```

```text
[exp/oversample 8a0b5c8] Oversample urgent rows and use RandomForest
 2 files changed, 6 insertions(+), 6 deletions(-)
```

```text
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 533 bytes | 533.00 KiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
 * [new branch]      exp/oversample -> exp/oversample
branch 'exp/oversample' set up to track 'origin/exp/oversample'.
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`* [new branch]      exp/oversample -> exp/oversample` และ `branch 'exp/oversample' set up to track 'origin/exp/oversample'.`) เพื่อยืนยันว่าสร้าง branch ใหม่บน GitHub และผูกการติดตามแล้ว

- ตัวเลข `recall = 0.991` สูงขึ้นผิดปกติจาก `0.627` ในงานจริงผลที่ดีเกินคาดควรส่งผ่าน Pull Request ให้ทีมตรวจโค้ดก่อนเสมอ
- การ push branch ใหม่ครั้งแรกใช้ `-u origin exp/oversample` เพื่อสร้าง branch บน GitHub และผูกการติดตามไว้ ครั้งถัดไปในขั้นที่ 5 จึงพิมพ์เพียง `git push` ได้ทันที

<a id="pr"></a>

## ขั้นที่ 3 เปิด Pull Request บน GitHub

**หน้าต่าง:** GitHub (เบราว์เซอร์) · **ทิศทางรวม:** `base: main` ← `compare: exp/oversample` · **บทบาท:** เจ้าของกิ่ง

ดูภาพรวมทั้ง 3 จังหวะจากภาพเคลื่อนไหวด้านล่าง แล้วทำตามภาพนิ่งทีละข้อ

![ภาพเคลื่อนไหว 3 จังหวะบนหน้าเว็บ GitHub ตั้งแต่กด Compare & pull request กรอกชื่อและคำอธิบาย จนเปิด PR สถานะ Open](images/pr-open.gif)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว ครอบคลุมขั้นที่ 3.1 ถึง 3.3 (12.0 วินาที วนซ้ำ)*

### 3.1 กดปุ่ม Compare & pull request

เปิดหน้า repository `complaint-urgency` บน GitHub จะเห็นแถบสีเหลืองแจ้งว่า `exp/oversample had recent pushes` คลิกปุ่มสีเขียว **Compare & pull request** (วงเลข 1) หากแถบเหลืองไม่แสดง ให้เปิดแท็บ **Pull requests** → **New pull request** แล้วเลือก `base: main` ← `compare: exp/oversample`

![หน้า repository บน GitHub หลัง push branch ขึ้นแถบสีเหลืองและกรอบแดงชี้ปุ่ม Compare & pull request](images/pr-01-banner.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

### 3.2 กรอกชื่อและคำอธิบายแล้วสร้าง PR

ตรวจแถบด้านบนว่าขึ้น `base: main ← compare: exp/oversample` และ `Able to merge` จากนั้นตรวจชื่อในช่อง **Add a title** (วงเลข 1) เขียนผลและวิธีทดลองในช่อง **Add a description** (วงเลข 2) เช่น

- `recall ของคำร้องเร่งด่วนเพิ่มจาก 0.627 เป็น 0.991`
- `accuracy เพิ่มจาก 0.882 เป็น 0.937`
- `วิธีทำ: คัดลอกแถวคำร้องเร่งด่วนเพิ่ม 3 เท่า แล้วเปลี่ยนโมเดลเป็น RandomForest`

แล้วกดปุ่มสีเขียว **Create pull request** (วงเลข 3)

![แบบฟอร์มเปิด Pull Request แสดง base: main และ compare: exp/oversample ช่อง Add a title ช่อง Add a description และปุ่ม Create pull request](images/pr-02-form.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

### 3.3 ตรวจสถานะ Open และเปิดแท็บ Files changed

เมื่อสร้างสำเร็จ หน้า PR จะขึ้นป้ายสีเขียว **Open** (วงเลข 1) แสดงข้อความว่าต้องการรวม commit เข้า `main` จาก `exp/oversample` ให้คลิกแท็บ **Files changed** (วงเลข 2) เพื่อตรวจโค้ดที่เปลี่ยน (ในงานของคุณจะมี 2 ไฟล์คือ `result.txt` และ `train.py`)

![หน้า Pull Request สถานะ Open วงเลข 1 ชี้ป้าย Open และวงเลข 2 ชี้แท็บ Files changed](images/pr-03-created.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

## ขั้นที่ 4 ตรวจ `Files changed` และเขียน Comment ดักจับ data leakage

**หน้าต่าง:** GitHub (เบราว์เซอร์) · **แท็บ:** `Files changed` · **บทบาท:** ผู้ตรวจโค้ด (ซ้อมบทบาทบนบัญชีเดียว)

![ภาพเคลื่อนไหว 3 จังหวะบนหน้าเว็บ GitHub ดูจุดรั่วใน Files changed เขียนความเห็นที่บรรทัด R12 และดูความเห็นที่บันทึกติดกับบรรทัดโค้ด](images/pr-review.gif)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว ครอบคลุมขั้นที่ 4.1 ถึง 4.3 (12.0 วินาที วนซ้ำ)*

### 4.1 ชี้จุดที่เกิด data leakage

ในแท็บ **Files changed** สีแดงคือบรรทัดที่ถูกลบ สีเขียวคือบรรทัดที่เพิ่ม ตรวจทั้ง `result.txt` และ `train.py` ดูกรอบแดง (วงเลข 1) ที่บรรทัดที่ 11–12 ของ `train.py`:

- บรรทัดที่ 11–12 คัดลอกแถวคำร้องเร่งด่วนเพิ่ม 3 ชุดด้วย `pd.concat` **ก่อน** ถึงบรรทัดที่ 16 (`train_test_split`)
- แถวคำร้องต้นทางเดียวกันถูกแบ่งไปอยู่ทั้งใน `X_train` และ `X_test` (เกิด data leakage) และชุดทดสอบยังขยายจาก 500 เป็น 846 แถว จึงใช้ `accuracy = 0.937` และ `recall = 0.991` ตัดสินว่าโมเดลดีขึ้นไม่ได้ ต้องวัดใหม่บนชุดทดสอบดิบ 25% เดิม

![หน้า Files changed ของ PR แสดงความต่างของ result.txt และ train.py โดยมีกรอบแดงชี้บรรทัดที่ 11 และ 12 ที่ทำ pd.concat ก่อน train_test_split](images/pr-04-files.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

### 4.2 เขียน Comment แนบบรรทัดที่ 12

เลื่อนเมาส์ไปที่เลขบรรทัด `12` (`+ df = pd.concat(...)`) แล้วคลิกปุ่มเครื่องหมายบวกสีน้ำเงิน (`+`) จะเปิดกล่อง **Add a comment on line R12** พิมพ์เหตุผลที่พบในช่องข้อความ (วงเลข 1) เช่น

> บรรทัดนี้คัดลอกแถวคำร้องเร่งด่วนก่อน train_test_split แถวเดียวกันจึงไปอยู่ทั้งใน train และ test โมเดลเคยเห็นคำตอบของชุดทดสอบแล้ว recall 0.991 จึงสูงเกินจริง (data leakage)

แล้วคลิกปุ่ม **Comment** (วงเลข 2) ไม่ต้องกด Start a review เพราะเรากำลังซ้อมตรวจบนบัญชีเจ้าของ PR เอง

![กล่อง Add a comment on line R12 มีข้อความอธิบาย data leakage ในกรอบวงเลข 1 และปุ่ม Comment ในกรอบวงเลข 2](images/pr-05-comment.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

### 4.3 ตรวจว่าความเห็นติดอยู่กับบรรทัดโค้ด

ความเห็นจะปรากฏใต้บรรทัด R12 (วงเลข 1) พร้อมช่องตอบกลับและปุ่ม **Resolve comment** เพื่อเก็บหลักฐานการตรวจโค้ดก่อนแก้ไข (หากต้องแนบภาพแทนลิงก์ PR ให้เก็บภาพหน้าจอแท็บ **Files changed** ช่วงก่อนแก้นี้ไว้ทันที)

![ความเห็นที่โพสต์แล้วติดอยู่ใต้บรรทัด R12 ของ train.py พร้อมปุ่ม Resolve comment](images/pr-06-posted.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

<a id="fix"></a>

## ขั้นที่ 5 แก้ไขด้วย `class_weight="balanced"` บน branch เดิม แล้ว push

### 5.1 ยืนยันว่ายังอยู่บน branch `exp/oversample`

**หน้าต่าง:** PowerShell (SSH) · **branch:** `exp/oversample` · **บทบาท:** เจ้าของกิ่ง (กลับจากบทผู้ตรวจ)

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools พิมพ์ git branch ตรวจว่าดอกจันอยู่ที่ exp/oversample](images/lab3-05-check-branch-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (13.8 วินาที วนซ้ำ)*

ตรวจก่อนแก้ไฟล์ว่าดอกจัน `*` ยังอยู่ที่ `exp/oversample` (เราแก้ต่อใน branch เดิมเพื่อให้ commit ใหม่ไหลเข้า PR เดิมอัตโนมัติ)

```bash
git branch
```

```text
* exp/oversample
  main
```

### 5.2 วางโค้ดรุ่นที่แก้ leakage แล้วใน `train.py`

**หน้าต่าง:** JupyterLab · **branch:** `exp/oversample` · **บทบาท:** เจ้าของกิ่ง

![ภาพเคลื่อนไหวตัวแก้ไฟล์ JupyterLab เปิด train.py วางโค้ดที่ลบ pd.concat ออกและใช้ LogisticRegression พร้อม class_weight balanced แล้วบันทึก](images/lab3-05-jl-balanced.gif)

*ภาพจริงจากตัวแก้ไฟล์ JupyterLab (7.5 วินาที วนซ้ำ)*

1. ใน JupyterLab เปิด `workspace/complaint-urgency` แล้วดับเบิลคลิก `train.py`
2. กด `Ctrl+A` แล้ววางโค้ดเต็มด้านล่าง ซึ่งตัดการคัดลอกแถวออก แบ่งข้อมูลดิบที่ `test_size=0.25` ตามข้อตกลงทีม แล้วใช้ `LogisticRegression(class_weight="balanced")` เพื่อถ่วงน้ำหนักคลาสเร่งด่วนเฉพาะตอนฝึกโมเดล
3. กด `Ctrl+S` รอจนขึ้น **Saving completed** แล้ว **ปิดแท็บ `train.py`**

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

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced"))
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

### 5.3 รันเทรน commit และ `git push` เข้า PR เดิม

**หน้าต่าง:** PowerShell (SSH) · **branch:** `exp/oversample` · **บทบาท:** เจ้าของกิ่ง

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools รัน python train.py ได้ accuracy 0.854 และ recall 0.843 แล้ว git add git commit -m และ git push](images/lab3-05-commit-push-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (24.5 วินาที วนซ้ำ)*

รันเทรนก่อน แล้วตรวจผล

```bash
python train.py
```

```text
accuracy = 0.854
recall = 0.843
```

ถ้ามีข้อผิดพลาด หรือได้ตัวเลขไม่ใช่ `0.854` / `0.843` ให้หยุดตรวจ `train.py` ก่อน ยังไม่ต้อง commit เมื่อได้ผลตรงแล้วจึงบันทึกและส่งขึ้น PR เดิม

```bash
git add train.py result.txt
git commit -m "Remove leakage: use class_weight balanced instead of oversampling"
git push
```

```text
[exp/oversample b569843] Remove leakage: use class_weight balanced instead of oversampling
 2 files changed, 6 insertions(+), 6 deletions(-)
```

```text
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 545 bytes | 545.00 KiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
   8a0b5c8..b569843  exp/oversample -> exp/oversample
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`To ...` และ `8a0b5c8..b569843  exp/oversample -> exp/oversample`) เพื่อยืนยันว่าส่ง commit ใหม่ขึ้น `exp/oversample` แล้ว

- บนชุดทดสอบ 25% เดียวกัน (500 คำร้อง) รุ่นใหม่นี้ลดคำร้องเร่งด่วนที่พลาดจาก **38 เรื่อง เหลือ 16 เรื่อง** (`recall` เพิ่มจาก `0.627` เป็น `0.843`) แลกกับการแจ้งเตือนเกินที่เพิ่มจาก **21 เรื่อง เป็น 57 เรื่อง** (`accuracy` ลดจาก `0.882` เป็น `0.854`) ตัวเลขนี้วัดบนชุดทดสอบที่ไม่มี leakage จึงนำไปตัดสินใจร่วมกับทีมได้จริง
- `git push` ส่ง commit ใหม่ขึ้น `origin/exp/oversample` อัตโนมัติโดยไม่ต้องระบุ `-u` ซ้ำ

<a id="merge-web"></a>

## ขั้นที่ 6 ตรวจ diff ซ้ำใน PR แล้ว Merge และลบ branch บน GitHub

**หน้าต่าง:** GitHub (เบราว์เซอร์) · **หน้า PR เดิม** · **บทบาท:** ผู้ตรวจโค้ด (ตรวจซ้ำก่อนรวม)

![ภาพเคลื่อนไหว 3 จังหวะบนหน้าเว็บ GitHub เห็น commit ใหม่ใน PR เดิม กด Merge pull request กด Confirm merge และเห็นสถานะ Merged พร้อมปุ่ม Delete branch](images/pr-merge.gif)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว ครอบคลุมขั้นที่ 6.1 ถึง 6.3 (12.0 วินาที วนซ้ำ)*

### 6.1 ตรวจ commit ใหม่ ตรวจ `Files changed` ซ้ำ และกด Merge pull request

รีเฟรชหน้า PR เดิมจะเห็น commit ที่เพิ่ง push เพิ่มเข้ามาด้านล่างโดยอัตโนมัติ (วงเลข 1) ก่อนกดรวมให้ทำ 3 อย่าง:

1. เปิดแท็บ **Files changed** อีกครั้งเพื่อยืนยันว่ามีเฉพาะไฟล์ที่เกี่ยวข้อง (`train.py` และ `result.txt` ไม่มีไฟล์นอกขอบเขตอย่าง `.ipynb_checkpoints/` ปนมา) ไม่มี `pd.concat` ก่อน `train_test_split` แล้ว และโค้ด `train.py` ต่างจาก `main` เพียงการเพิ่ม `class_weight="balanced"` คู่กับผลใหม่ `0.854 / 0.843` ใน `result.txt` (หากต้องแนบภาพแทนลิงก์ PR ให้เก็บภาพหน้าจอแท็บ **Files changed** หลังแก้นี้ไว้ก่อนกดรวม)
2. กลับไปแท็บ **Conversation** ตอบกลับความเห็นว่าแก้แล้วและกด **Resolve comment** (ถ้ามี)
3. ตรวจว่าขึ้นเครื่องหมายถูกสีเขียว `No conflicts with base branch` ตรวจเมนูลูกศรข้างปุ่มสีเขียวให้เลือก **Create a merge commit** แล้วคลิก **Merge pull request** (วงเลข 2)

![หน้า PR หลัง push commit แก้ไข วงเลข 1 ชี้ commit ใหม่ที่เข้ามาใน PR เดิม และวงเลข 2 ชี้ปุ่มสีเขียว Merge pull request](images/pr-07-updated.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

### 6.2 กด Confirm merge

ตรวจข้อความในช่อง **Commit message** (เช่น `Merge pull request #1 from ...`) สามารถแก้คำอธิบายเพิ่มเติมให้ตรงกับรุ่น `class_weight="balanced"` ที่รับจริง แล้วคลิกปุ่มสีเขียว **Confirm merge** (วงเลข 1)

![กล่องยืนยันการรวม PR แสดงช่อง Commit message ช่อง Extended description และวงเลข 1 ชี้ปุ่ม Confirm merge](images/pr-08-confirm.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

### 6.3 ตรวจสถานะ Merged และกด Delete branch

ตรวจว่าขึ้นไอคอนสีม่วงและข้อความ **Pull request successfully merged and closed** (วงเลข 1) จากนั้นกดปุ่ม **Delete branch** (วงเลข 2) เพื่อลบ branch `exp/oversample` บน GitHub การลบปุ่มนี้จะลบเฉพาะบน remote เรายังต้องดึงงานกลับและลบ branch ในเครื่องในขั้นที่ 7

![หน้า PR หลังรวมสำเร็จ วงเลข 1 ชี้ข้อความ Pull request successfully merged and closed และวงเลข 2 ชี้ปุ่ม Delete branch](images/pr-09-merged.png)

*ภาพจริงจากหน้าเว็บ GitHub ที่ปิดชื่อบัญชีแล้ว*

<a id="pull"></a>

## ขั้นที่ 7 ดึงผลจาก GitHub กลับเข้า `main` ตรวจผล แล้วลบ branch ในเครื่อง

**หน้าต่าง:** PowerShell (SSH) · **branch:** `exp/oversample` → `main`

> ตรวจก่อนว่าปิดแท็บไฟล์ทั้งหมดใน JupyterLab เรียบร้อยแล้ว

![ภาพเคลื่อนไหวหน้าต่าง PowerShell ที่ SSH เข้า container devtools สลับกลับ main สั่ง git pull ตรวจ result.txt ได้ 0.854 และ 0.843 ดูกราฟประวัติทั้งหมด แล้วลบ branch exp/oversample และตรวจ git status](images/lab3-07-pull-graph-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า container `devtools` (30.5 วินาที วนซ้ำ)*

### 7.1 สลับกลับ `main` ดึงผล และตรวจกราฟก่อนลบ branch

สลับกลับ `main` ดึง commit ที่เพิ่งรวมบน GitHub ลงเครื่อง แล้วตรวจไฟล์ผลลัพธ์และกราฟทั้งหมดให้ครบก่อนสั่งลบ branch

```bash
git switch main
git pull
cat result.txt
git log --oneline --graph --all
```

*(หากผลของ `git log` ยาวและหน้าจอหยุดรอที่ `:` หรือ `(END)` ให้กดปุ่ม `q` เพื่อกลับสู่ prompt)*

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
remote: Enumerating objects: 1, done.
remote: Counting objects: 100% (1/1), done.
remote: Total 1 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Unpacking objects: 100% (1/1), 263 bytes | 263.00 KiB/s, done.
From https://github.com/student/complaint-urgency
   8f3a519..fd0acef  main       -> origin/main
Updating 8f3a519..fd0acef
Fast-forward
 result.txt | 4 ++--
 train.py   | 2 +-
 2 files changed, 3 insertions(+), 3 deletions(-)
```

สำหรับผลของ `git pull` บรรทัดที่ต้องดูคือตั้งแต่ `From ...` ลงมา (`8f3a519..fd0acef  main -> origin/main` และ `Fast-forward`) เพื่อยืนยันว่าดึงอัปเดตจาก GitHub ลง `main` สำเร็จ แต่ `Fast-forward` เพียงอย่างเดียวยังไม่ยืนยันว่าได้ merge commit ของ PR ต้องตรวจทั้งค่าใน `result.txt` และกราฟด้านล่างควบคู่กัน

```text
accuracy = 0.854
recall = 0.843
```

```text
*   fd0acef (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1 from student/exp/oversample
|\
| * b569843 (origin/exp/oversample, exp/oversample) Remove leakage: use class_weight balanced instead of oversampling
| * 8a0b5c8 Oversample urgent rows and use RandomForest
|/
*   8f3a519 Merge exp/test-size-30: keep test_size 0.25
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

*(กราฟข้างบนเป็นกราฟตรวจขั้น 7.1 **ก่อนลบ branch ในเครื่อง** จึงยังเห็นทั้งป้ายในเครื่อง `exp/oversample` และป้ายติดตาม remote `origin/exp/oversample` บน `b569843`)*

> **จุดตรวจก่อนลบ branch (หยุดตรวจทุกข้อก่อนทำขั้น 7.2)**
> - อยู่บน `main` และ `cat result.txt` แสดง `accuracy = 0.854` กับ `recall = 0.843` (สามารถรัน `python train.py` บน `main` เพิ่มเพื่อยืนยันผลซ้ำก่อนลบได้)
> - ในกราฟ `git log --oneline --graph --all` เห็นจุดรวม PR (`Merge pull request ...`) และประวัติสอง commit ของกิ่งทดลอง (`8a0b5c8` และ `b569843`) ครบถ้วน
> - **หากขาดจุดรวม PR หรือเผลอเลือก Squash and merge บนเว็บ ให้หยุดทันทีและเก็บ branch ไว้ปรึกษาผู้สอน** (อย่ารีบสั่ง `git branch -d` เพราะกิ่งที่เคยผูก upstream ไว้ด้วย `-u` อาจถูกลบพร้อมคำเตือนได้แม้ยังไม่ได้รวมเข้า `main` ด้วย merge commit)

### 7.2 ลบ branch ในเครื่องและตรวจสถานะสุดท้าย

เมื่อตรวจจุดตรวจข้างบนครบแล้ว จึงลบป้าย branch ในเครื่องด้วย `git branch -d` (**ห้ามใช้ `-D`**) แล้วตรวจรายชื่อ branch ในเครื่อง (`git branch` จะเหลือเฉพาะ `* main` แยกจากป้ายติดตาม remote) และสถานะสุดท้าย

```bash
git branch -d exp/oversample
git branch
git status
```

```text
Deleted branch exp/oversample (was b569843).
```

```text
* main
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

<a id="help"></a>

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| JupyterLab ขึ้นกล่อง **File Changed** | ลืมปิดแท็บไฟล์ก่อน `git switch` หรือ `git pull` ให้กด **Revert** เพื่อโหลดไฟล์ล่าสุดจากดิสก์ แล้วปิดแท็บก่อนสลับ branch ครั้งถัดไป |
| `git status` เห็นโฟลเดอร์ `.ipynb_checkpoints/` | **ห้ามแทรก commit แก้ปัญหาเองบนกิ่ง PR หรือระหว่างทำ LAB 3** ให้หยุดและถามผู้สอนก่อนเพื่อไม่ให้มีไฟล์นอกขอบเขตปนเข้า Pull Request |
| หน้า GitHub ไม่ขึ้นแถบเหลือง `Compare & pull request` | คลิกแท็บ **Pull requests** → **New pull request** แล้วเลือก `base: main` ← `compare: exp/oversample` ด้วยตนเอง |
| กด **Approve** ในหน้า Review ไม่ได้ | GitHub ไม่อนุญาตให้เจ้าของ PR อนุมัติงานของตัวเอง ในการฝึกบัญชีเดียวให้ใช้ปุ่ม **Comment** ตามขั้นที่ 4.2 |
| หลัง `git pull` ไม่มีจุดรวม PR ในกราฟ หรือเลือก **Squash and merge** หรือ `git branch -d` แจ้งเตือน `not yet merged to HEAD` / `not fully merged` | ตรวจก่อนว่าอยู่บน `main` และสั่ง `git pull` แล้ว หากขาดจุดรวม PR หรือเผลอเลือก Squash ให้ **เก็บ branch ไว้** ไม่ต้องสั่ง `-d` หรือ `-D` (กิ่งที่มี upstream อาจยอมลบพร้อมคำเตือนได้ จึงต้องตรวจกราฟก่อนเสมอ) แล้วตรวจร่วมกับผู้สอน |
| เผลอวางโค้ดขั้นที่ 5 ลงบน `main` แทน `exp/oversample` | ตรวจด้วย `git branch` ก่อนแก้ไฟล์เสมอ หากยังไม่ได้ commit ให้แก้กลับหรือปรึกษาผู้สอนก่อน commit |

---

## สิ่งที่ต้องส่ง

ก่อนส่งภาพหน้าจอทุกใบ ให้ตรวจว่าปิดชื่อบัญชี อีเมล URL ส่วนตัว และไม่มี token ติดอยู่ในภาพ

1. **ลิงก์ Pull Request ที่สถานะ Merged** ใน repository `complaint-urgency` (สำหรับ repository แบบ Private ให้เชิญผู้สอนเข้าดูตามวิธีใน Week 02 — หากเปิดลิงก์ไม่ได้ ให้แนบภาพหน้า **Conversation** และหน้า **Files changed** ทั้งก่อนแก้และหลังแก้ที่ปิดข้อมูลส่วนตัวแล้ว)
2. **ภาพหน้าจอกราฟสุดท้าย** จากคำสั่ง `git log --oneline --graph --all` บน `main` หลัง `git pull` ที่เห็นจุดรวมทั้ง 3 ช่วงจนถึง merge commit ของ PR
3. **ภาพหน้าจอผลสุดท้าย** จากคำสั่ง `cat result.txt` บน `main` ที่แสดง `accuracy = 0.854` และ `recall = 0.843`
4. **คำตอบสั้น ๆ 3 ข้อ**
   - (ก) การตั้งค่าด้วย `git config --local` ต่างจาก `--global` อย่างไร ส่งผลต่อช่อง `Author` ของ commit อย่างไร และเปลี่ยนบัญชีหรือสิทธิ์บน GitHub หรือไม่
   - (ข) เหตุใดผล `recall = 0.991` จากรอบแรกจึงนำไปใช้ตัดสินใจเลือกโมเดลไม่ได้ และเมื่อเกิด conflict ในไฟล์ `result.txt` ควรแก้ด้วยวิธีใด
   - (ค) คำตอบถึงพี่เลี้ยง: บนชุดทดสอบ 25% เดียวกัน รุ่น `class_weight="balanced"` ลดจำนวนคำร้องเร่งด่วนที่พลาดจากกี่เรื่องเหลือกี่เรื่อง แลกกับการแจ้งเตือนเกินที่เพิ่มจากกี่เรื่องเป็นกี่เรื่อง และทีมควรพิจารณาอะไรก่อนนำขึ้นใช้งานจริง

---

[← LAB 2](../02_LAB2/README.md) · [ทฤษฎี Week 03](../README.md) · [สิ่งที่ต้องส่ง](#สิ่งที่ต้องส่ง)
