# LAB 1 · เริ่มใช้ Git ตั้งแต่ git config จนถึง git status

[เตรียม devtools ใน Week 01](../../week01/01_Docker_VSCode_Setup/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 2 →](../01_LAB2/README.md)

พี่เลี้ยงถามว่า “เมื่อวานเราใช้โค้ดรุ่นไหน ใครเป็นคนแก้?” ถ้าเรามีแค่ `train.py` กับ `train_final.py` ชื่อไฟล์คงตอบไม่ได้ เราจึงใช้ **Git** เก็บประวัติไว้ในโปรเจกต์ แต่ละครั้งที่เราบันทึกรุ่นเรียกว่า **commit** มีรหัส ผู้เขียน และข้อความบอกว่าเปลี่ยนอะไร

**GitHub** เป็นบริการฝากโปรเจกต์พร้อมประวัติบนเว็บ ที่เก็บโปรเจกต์เรียกว่า **repository** หรือ **repo** ในแล็บนี้เราจะตั้งชื่อผู้เขียนใน Git ก่อน แล้วสร้าง repo บน GitHub และรับสำเนาลงมาใน `devtools` ด้วย `git clone` ผ่าน HTTPS

**เลือกวิธีเรียน** ทำตามภาพด้านล่างทีละข้อ หรือ [ดาวน์โหลดชุด LAB 1–3 (.zip)](../assets/week02-labs.zip) ถ้า GitHub เปิดหน้าไฟล์ให้กด **Download raw file** แล้วแตกไฟล์และเปิด `START.md` ใน VS Code กด `Ctrl+Shift+V` เพื่อดูภาพพร้อมคำอธิบาย

> ZIP เป็นคู่มือพร้อมสื่อและไฟล์ตั้งต้น แยกไว้จากโฟลเดอร์งาน นักศึกษายังต้องใช้ GitHub และ `git clone` ในขั้นที่ 10 เพื่อให้ได้ประวัติและเชื่อมกับโปรเจกต์ของตนเอง

| ช่วง | เปิดที่ไหน | ผ่านเมื่อ |
|---|---|---|
| [เริ่มที่นี่ · ตั้งค่า Git](#setup) | SSH หรือ Terminal ใน JupyterLab | เห็นเลขรุ่น Git และอ่านค่าชื่อกับอีเมลกลับมาได้ |
| [ก · สร้างที่เก็บโค้ด](#repo) | GitHub ในเบราว์เซอร์ | เห็นป้าย Private และไฟล์ `README.md` |
| [ข · สร้าง token](#pat) | Settings ของบัญชี GitHub | เลือก Tokens (classic) กำหนดอายุและ scope `repo` แล้วเก็บรหัสไว้ส่วนตัว |
| [ค · กลับมาที่ SSH แล้ว clone](#clone) | PowerShell / Terminal (SSH เข้า `devtools`) | เห็น `main` และ `Initial commit` |
| [ง · ทดลอง 4 ชุด](#experiments) | PowerShell / Terminal (SSH) และหน้าโปรเจกต์ | อธิบายได้ว่าโฟลเดอร์ `.git` ประวัติ ปลายทาง และไฟล์ในเครื่องเกี่ยวข้องกันอย่างไร |
| [สาธิต Git ก่อน LAB 2](#practice) | สไลด์หน้า 54–72 | อธิบาย add, commit, push, fetch และ pull ได้ |
| [แก้ปัญหา](#help) | ดูตามข้อความที่พบ | กลับไปทำขั้นที่ติดอยู่ได้ |

> [!CAUTION]
> **หยุดแชร์หน้าจอก่อนสร้าง token** ปิดการบันทึกวิดีโอและอย่าถ่ายภาพหน้าที่แสดงรหัส ห้ามส่ง token ให้เพื่อน ผู้สอน หรือแชต ห้ามใส่ใน URL คำสั่ง หรือไฟล์งาน หากเผลอเผยแพร่ ให้เพิกถอน token นั้นใน GitHub ทันที แล้วสร้างใหม่

## ก่อนเริ่ม

- เตรียมบัญชี GitHub ส่วนตัว ถ้ายังไม่มี ให้เปิด [github.com](https://github.com/) เลือก **Sign up** แล้วทำตามคำแนะนำเพื่อยืนยันบัญชี ผู้ที่มีบัญชีแล้วเลือก **Sign in** และยืนยันตัวตนด้วยตนเอง
- เตรียม container `devtools` จาก Week 01 ให้ทำงานอยู่ (ตรวจใน Docker Desktop ว่า `devtools` มีจุดสีเขียว เปิดพอร์ต `2222:22` สำหรับ SSH และพอร์ต `8885:8888` สำหรับ JupyterLab ที่ `http://localhost:8885/lab`)
- ลองเข้าเครื่องฝึกได้ทั้ง SSH และ Terminal ใน JupyterLab ทั้งสองหน้าต่างเห็นไฟล์ชุดเดียวกัน ส่วน LAB 2–3 ใช้ตัวแก้ไฟล์ของ JupyterLab สำหรับแก้โค้ด
- **แยกให้ชัด**: รหัสผ่านเข้า SSH (`passwd`) เป็นคนละชุดกับ **GitHub Personal Access Token (PAT)** ที่จะสร้างในช่วง ข และใช้ตอน `git clone`/`git push`
- เริ่มดูจาก **วงเลขสีแดง** ที่ตรงกับข้อในคู่มือ แล้วตามเส้นไปยังปุ่มในกรอบแดง ภาพแสดงหน้า GitHub ตั้งแต่แถบด้านบนถึงท้ายหน้า ถ้าหน้าจอคุณสั้นกว่า ให้เลื่อนลงตามตำแหน่งในภาพ คลิกภาพเพื่อขยายได้
- แถบทึบปิดชื่อบัญชี รูปโปรไฟล์ และข้อมูลส่วนตัว ภาพหน้าที่ยาวประกอบจากภาพหน้าจอหลายช่วง จึงเห็นเมนูด้านซ้ายและส่วนล่างพร้อมกัน

<a id="setup"></a>

## เริ่มที่นี่ · ตั้งค่า Git ครั้งแรกใน devtools

### ตรวจ Docker Desktop ก่อนเริ่ม

เปิด **Containers** ค้นหา `devtools` ดูจุดเขียวข้างชื่อ ถ้าเป็น Stopped ให้กด **Start** แล้วรอให้รัน ตรวจพอร์ต `2222:22` กับ `8885:8888` ถ้าไม่พบ container ให้ล้างตัวกรองและตรวจตาม [Week 01](../../week01/01_Docker_VSCode_Setup/README.md)

### วิธีที่ 1 เข้า `devtools` ด้วย SSH

![ภาพจริงจากหน้าต่าง PowerShell พิมพ์ ssh root@localhost -p 2222 ใส่รหัสผ่าน แล้ว prompt เปลี่ยนเป็น root@devtools:~#](../assets/lab1-ssh-login.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · จบที่ prompt `root@devtools:~#` หลังใส่รหัสผ่าน (จากนั้นพิมพ์ `cd /workspace` และ `pwd` เอง ไม่อยู่ใน GIF นี้) · รหัสผ่าน SSH (`passwd`) เป็นคนละชุดกับ GitHub PAT*

1. เปิด **PowerShell** จาก Start menu (macOS และ Linux ใช้ **Terminal**)
2. พิมพ์คำสั่งด้านล่างแล้วกด Enter

```powershell
ssh root@localhost -p 2222
```

3. ครั้งแรก `ssh` จะถามยืนยันตัวตนของเครื่องปลายทาง หลังตรวจลายนิ้วมือของเครื่องตาม Week 01 แล้วจึงพิมพ์ `yes` แล้วกด Enter
4. ใส่รหัสผ่าน `passwd` แล้วกด Enter ขณะพิมพ์รหัสผ่านจะไม่มีตัวอักษรหรือดอกจันขึ้นบนจอ (**รหัสผ่านนี้คือรหัสผ่าน SSH ของ `devtools` คนละชุดกับ GitHub PAT**)
5. เมื่อเห็น prompt `root@devtools:~#` แปลว่าเข้ามาอยู่ใน container `devtools` แล้ว จากนั้นพิมพ์คำสั่งด้านล่างเพื่อย้ายเข้า `/workspace` และตรวจตำแหน่งเอง (ไม่ได้แสดงใน GIF ด้านบน · พิมพ์ `exit` เมื่อต้องการออกจาก SSH)

```bash
cd /workspace
pwd
```

ผลที่ควรเห็นคือ `/workspace` และ prompt เปลี่ยนเป็น `root@devtools:/workspace#`

> ถ้าเชื่อมต่อ SSH ไม่ได้ หรือเห็น `REMOTE HOST IDENTIFICATION HAS CHANGED` ให้ดูวิธีแก้ในตาราง [หากผลไม่ตรงตัวอย่าง](#help) ท้ายหน้านี้

**อ่านคำสั่งก่อนพิมพ์** ข้อความหน้าตำแหน่งพิมพ์ เช่น `root@devtools:/workspace#` เรียกว่า prompt ไม่ต้องพิมพ์ตาม ให้พิมพ์เฉพาะคำสั่งทีละบรรทัดแล้วกด Enter คำสั่ง `cd` เปลี่ยนโฟลเดอร์ ส่วน `pwd` แสดงว่าเราอยู่ที่ไหน

### ตรวจว่า Git พร้อมใช้งานผ่าน SSH

```bash
git --version
```

ถ้าเห็น `git version 2.56.1` หรือเลขรุ่นอื่น แสดงว่า Git พร้อมใช้งาน ถ้าเห็น `git: command not found` ให้ตรวจว่า SSH เข้า `devtools` ตาม Week 01 แล้ว และตรวจ image ที่ใช้ก่อนทำต่อ

### วิธีที่ 2 เปิด Terminal ใน JupyterLab

1. เปิด [JupyterLab](http://localhost:8885/lab) แล้วดับเบิลคลิก **workspace** ในแถบไฟล์ด้านซ้าย ถ้าอยู่ในโฟลเดอร์นี้แล้วให้ทำขั้นถัดไป
2. กด **+** เพื่อเปิด Launcher จากนั้นเลือก **Other → Terminal** เพื่อเปิดหน้าต่างใหม่
3. มองหา `root@devtools:/workspace#` แล้วพิมพ์ทีละบรรทัด

```bash
pwd
git --version
```

ถ้า `pwd` แสดง `/workspace` ก็พร้อมใช้งาน หากได้ตำแหน่งอื่น ให้พิมพ์ `cd /workspace` แล้วตรวจด้วย `pwd` อีกครั้ง การเลือกโฟลเดอร์ในแถบไฟล์จะไม่เปลี่ยนตำแหน่งของ Terminal ที่เปิดค้างไว้

เทียบเลขรุ่น Git กับ SSH แล้วเลือกหน้าต่างใดหน้าต่างหนึ่งเพื่อตั้งค่า Git ครั้งเดียว

### อ่านคำสั่ง git config ให้เป็น

ใน `git config --global user.name "Somchai Student"` แต่ละส่วนทำหน้าที่ต่างกัน

| ส่วนของคำสั่ง | ความหมาย |
|---|---|
| `git` | เรียกโปรแกรม Git |
| `config` | อ่านหรือตั้งค่า |
| `--global` | ใช้เป็นค่าเริ่มต้นของผู้ใช้คนนี้ใน container ทุก repo ใช้ค่านี้ได้ เว้นแต่ตั้งทับไว้เฉพาะ repo |
| `user.name` | ชื่อค่าที่จะตั้ง ในที่นี้คือชื่อผู้เขียน commit |
| `"Somchai Student"` | ค่าตัวอย่าง เครื่องหมายคำพูดช่วยให้ชื่อที่มีช่องว่างเป็นค่าเดียว |

ใช้ `--global` ใน **devtools ส่วนตัว** หากใช้บัญชีระบบร่วมกันให้แยกสภาพแวดล้อมก่อน ตั้งครั้งเดียวแล้วใช้ต่อได้ เมื่อสร้าง container ใหม่ให้ตรวจซ้ำ

### ตั้งชื่อและอีเมลผู้เขียน แล้วตรวจทั้งสองค่า

แทนตัวอย่างด้วยชื่อของคุณและอีเมลที่ผูกกับ GitHub ชื่อนี้จะต่างจากชื่อบัญชี GitHub ก็ได้ ผู้ที่อ่านประวัติจะเห็นอีเมลนี้ หากต้องการความเป็นส่วนตัวให้ใช้ **noreply** จาก [Settings → Emails](https://github.com/settings/emails)

```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
```

คำสั่งตั้งค่าอาจไม่แสดงผล ลองอ่านกลับแล้วเทียบกับข้อมูลที่พิมพ์

```bash
git config --global --get user.name
git config --global --get user.email
```

ตัวอย่างผลคือ `Somchai Student` และ `student@example.com` หากค่าใดผิด ให้ตั้งค่านั้นใหม่แล้วตรวจซ้ำ ค่าทั้งสองใช้ระบุผู้เขียน commit ส่วนการเข้าถึง GitHub ต้องยืนยันตัวตนแยกกัน

### ตั้งชื่อสาขาเริ่มต้น

สาขา (branch) คือสายงานที่เก็บประวัติชุดหนึ่ง วิชานี้ใช้สาขาหลักชื่อ `main`

```bash
git config --global init.defaultBranch main
git config --global --get init.defaultBranch
```

ควรเห็น `main` ค่านี้ใช้เมื่อเริ่ม repo ใหม่ด้วย `git init` ในเครื่อง เมื่อรับสำเนาด้วย `git clone` สาขาเริ่มต้นจะอิงตาม GitHub

<a id="offline"></a>

## สาธิตก่อน LAB 1 · เริ่มใช้ Git ในเครื่องโดยไม่ต้องต่ออินเทอร์เน็ต

ทำตามหน้า 18–21 ใน devtools หลังตั้งค่าตามหน้า 15–17 ใช้โฟลเดอร์ใหม่ ถ้ามี git-local อยู่แล้ว ให้ใช้ชื่อใหม่ตลอดตัวอย่าง

หน้า 17 ใช้ `git var GIT_DEFAULT_BRANCH` ดูค่าเริ่มต้น แล้วใช้ `git config --global init.defaultBranch main` และตรวจอีกครั้ง ถ้าเคยตั้งแล้วจะได้ main ตั้งแต่ครั้งแรก จากนั้นตั้ง user.name และ user.email ตามหน้า 15 แล้วใช้ `git config --global --get user.name` และ `git config --global --get user.email` ตรวจทั้งสองค่า

### 1. เริ่มจากโฟลเดอร์ว่าง

`cd` เข้าโฟลเดอร์ ส่วน `mkdir` สร้างโฟลเดอร์ใหม่ จากนั้น `git init` สร้างที่เก็บประวัติในโฟลเดอร์ปัจจุบันได้แม้ออฟไลน์

```bash
cd /workspace
mkdir git-local
cd git-local
git init
```

`ls -la` แสดงรายการแบบละเอียด รวมชื่อที่ขึ้นต้นด้วยจุด เช่นโฟลเดอร์ `.git` ส่วน `git status` บอกสาขาและสถานะงาน

```bash
ls -la
git status
git branch
git branch --show-current
```

อ่าน `On branch main` และ `No commits yet` ใน devtools ที่ตั้งค่าแล้ว ถ้ายังไม่ตั้งค่า Git 2.56.1 ที่ทดลองเริ่มที่ master ก่อน commit แรก git branch อาจยังว่าง ให้เติม --show-current เพื่อดูชื่อสาขา

<a id="local-sequence"></a>

### หน้า 22–35 · จากสามไฟล์สู่ห้า commit บน main

ถ้ารัน git init ตามหน้า 21 แล้ว ให้ข้ามบรรทัดแรกและเริ่มที่ git status ทำต่อใน `/workspace/git-local` ที่เพิ่งสร้างไว้ ตรวจว่าไม่มีไฟล์งานอื่นก่อนเริ่ม เพราะ `>` เขียนทับไฟล์ชื่อเดิมได้

```bash
git init
git status
```

**หน้า 25 เขียนทีละบรรทัด** ทดลองใน Bash ที่ git-local คำสั่งแรกแสดงข้อความบนจอ ส่วนอีกสองคำสั่งเขียนลง train.py โดย `>` สร้างหรือเขียนทับ และ `>>` ต่อท้าย

```bash
echo 'Iris'
echo 'print("Iris")' > train.py
echo 'print("Rose")' >> train.py
```

**หน้า 26 เขียนหลายบรรทัดในไฟล์เดียว** วางแต่ละชุดครั้งเดียว อัญประกาศเดี่ยวเริ่มที่บรรทัดแรกและปิดที่บรรทัดสุดท้ายของแต่ละชุด ตัวอย่างนี้ใช้ได้เมื่อโค้ดไม่มีอัญประกาศเดี่ยวอยู่ภายใน

```bash
echo 'scores = [80, 90, 100]
total = sum(scores)' > train.py
echo 'mean = total / len(scores)
print("Mean:", mean)' >> train.py
python train.py
```

ผลที่ได้คือ `Mean: 90.0` จากโค้ด 4 บรรทัดใน train.py

**หน้า 27 เริ่มแบบฝึก Git** คำสั่งแรกเขียนทับ train.py ที่ใช้ฝึกเมื่อครู่ แล้วสร้างอีกสองไฟล์ในโฟลเดอร์เดิม

```bash
echo 'dataset = "Iris"
print(dataset)' > train.py
echo 'SEED = 42
MAX_DEPTH = 3' > config.py
echo '# Iris
Train a decision tree.' > README.md
git status
git add train.py
git status
git commit -m "Add Iris script"
git status
```

ตอนนี้รุ่นแรกมี train.py เท่านั้น ตรวจว่าเหลือเฉพาะ config.py และ README.md ที่ยังไม่ติดตาม ก่อนเลือกการเปลี่ยนแปลงในโฟลเดอร์ปัจจุบันและโฟลเดอร์ย่อยด้วย `git add .`

```bash
git add .
git status
git commit -m "Add config and README"
git status
echo 'Run python train.py' >> README.md
git status --short
git add README.md
git status --short
git commit -m "Add run instructions"
git status
```

รุ่นที่ 4 โหลดข้อมูล Iris จาก scikit-learn คัดลอกชุด echo เพียงครั้งเดียวเพราะ >> เขียนต่อท้ายไฟล์ ตรวจว่าได้ (150, 4) ก่อนบันทึก

```bash
echo 'from sklearn.datasets import load_iris
X, y = load_iris(return_X_y=True)
print(X.shape)' >> train.py
python train.py
git status --short
git add train.py
git status --short
git commit -m "Load Iris data"
git status
```

รุ่นที่ 5 ใช้ข้อมูลเดิมฝึกต้นไม้ตัดสินใจ บรรทัดสุดท้ายแสดงความลึก 3 ขั้น เราบันทึกโค้ดฝึกโมเดลลง Git

```bash
echo 'from sklearn import tree
model = tree.DecisionTreeClassifier(
    max_depth=3, random_state=42)
model.fit(X, y)
print(model.get_depth())' >> train.py
python train.py
git status --short
git add train.py
git status --short
git commit -m "Train Iris tree"
git status
git log --oneline
git status
cd /workspace
```

ข้อความหลัง `-m` อธิบายสิ่งที่เปลี่ยนไป รุ่นที่สองเพิ่มสองไฟล์และยังมี train.py จากรุ่นแรก ใช้รหัสย่อของแต่ละ commit ในเครื่องตนเอง รหัสอาจต่างจากภาพในสไลด์ รุ่นที่สามเพิ่มวิธีรันใน README.md ด้วย >> ซึ่งเขียนต่อท้ายไฟล์ เมื่อเลือกไฟล์ด้วย git add ตัว M จะเปลี่ยนจากคอลัมน์ขวาไปอยู่คอลัมน์ซ้ายในผลแบบย่อ ทั้งห้ารุ่นอยู่ในเครื่องบน main ลองไล่จากรุ่นที่ 5 ย้อนไปรุ่นที่ 1 ด้วย git log --oneline

ไปที่ [เตรียมเชื่อมต่อ GitHub](#เตรียมเชื่อมต่อ-github) เพื่อเริ่ม LAB 1 ข้อ 2–4 ต่อไปนี้เป็นแบบฝึกเสริมแยกต่างหาก เมื่อจะฝึกให้เริ่มด้วย repo ว่างตามข้อ 1 โดยใช้ชื่อโฟลเดอร์ใหม่

### 2. สร้างไฟล์ใน JupyterLab

เปิด Chrome เข้า http://localhost:8885/lab เปิด workspace → git-local (ถ้าอยู่ใน workspace แล้วเปิด git-local ได้เลย) คลิกขวาบริเวณว่างในแถบไฟล์ เลือก New Python File กด Ctrl+A ในช่องชื่อแล้วพิมพ์ `test.py` กด Enter ดับเบิลคลิกเปิดไฟล์ วางโค้ดแล้วกด Ctrl+S

```python
from pathlib import Path
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
X, y = load_iris(return_X_y=True)
model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X, y)
result = f"train_accuracy={model.score(X, y):.2%}"
Path("train.log").write_text(result + "\n")
print(result)

```

ใน Terminal เดิมใช้ pwd ตรวจว่าอยู่ใน /workspace/git-local แล้วเปรียบเทียบสถานะก่อนและหลังรัน

```bash
pwd
git status
python test.py
git status
```

ครั้งแรกพบ test.py ใต้ Untracked files เมื่อรันแล้วจะมี train.log เพิ่มขึ้น เปิด train.log จะพบ `train_accuracy=96.00%` เป็นความแม่นยำของ Decision Tree บนชุดฝึก Iris เท่านั้น

### 3. ข้ามผลลัพธ์ที่สร้างซ้ำได้

สร้างไฟล์ `.gitignore` ใน JupyterLab โดยคลิกขวาเลือก New File แล้ว Rename ใส่ `train.log` และ `.ipynb_checkpoints/` คนละบรรทัดเพื่อข้าม log และสำเนาที่ JupyterLab อาจสร้างแล้วกด Ctrl+S ถ้ามีไฟล์อยู่แล้วให้เพิ่มกฎต่อท้าย ใช้ View → Show Hidden Files เพื่อดูไฟล์ที่ซ่อน

```bash
git status
git status --ignored
```

ตอนนี้ test.py กับ .gitignore อยู่ใน Untracked files ส่วน train.log อยู่ใน Ignored files และยังเปิดได้ กฎนี้ไม่หยุดติดตามไฟล์ที่ติดตามอยู่แล้ว

### 4. เลือกเนื้อหาก่อนบันทึกรุ่น

`git add` เลือกเนื้อหาปัจจุบัน ตรวจ Changes to be committed ให้ครบสองไฟล์แล้วใช้ `git commit` บันทึกรุ่นแรกในเครื่อง

```bash
git add test.py .gitignore
git status
git commit -m "Log Iris training accuracy"
git branch
git status
cd /workspace
```

ดาวหน้า main บอกสาขาปัจจุบัน ส่วน working tree clean หมายถึงไม่มีการเปลี่ยนแปลงค้างที่ Git รายงาน ประวัติชุดนี้ยังอยู่ในเครื่อง

## เตรียมเชื่อมต่อ GitHub

### ตั้งตัวช่วยจำข้อมูลยืนยันตัวตน

เมื่อเข้าถึงโปรเจกต์ส่วนตัวผ่าน HTTPS ในช่วง ค เราจะใช้รหัสที่เรียกว่า Personal Access Token (PAT) แทนรหัสผ่านบัญชี บนเครื่องส่วนตัวเลือกตั้ง `credential.helper` ล่วงหน้าได้ (ข้ามขั้นนี้เมื่อใช้เครื่องร่วมกัน)เพื่อให้ Git จำข้อมูลชั่วคราวหลังยืนยันสำเร็จ

ตรวจด้วย `git config --show-origin --get-all credential.helper` ก่อน หากมีตัวช่วยเดิมให้ข้ามการตั้งค่าด้านล่าง ตรวจซ้ำใน repo ก่อนใช้ PAT ถ้าเห็น `store` ให้หยุดตรวจการตั้งค่าก่อน เพราะตัวช่วยนี้อาจเขียนข้อมูลลงดิสก์ เวลา 4 ชั่วโมงมีผลเฉพาะ `cache`

```bash
git config --global credential.helper "cache --timeout=14400"
git config --global --get credential.helper
```

ตรวจว่าผลบรรทัดสุดท้ายเป็น `cache --timeout=14400` คำสั่งนี้ตั้งเวลาไว้ **4 ชั่วโมง** เมื่อ Git รับรหัสสำเร็จจึงเริ่มจำรหัสในหน่วยความจำ ยังไม่ต้องพิมพ์ token ในขั้นนี้ ถ้า cache หมดเวลาก่อน token หมดอายุ ให้ใช้ token เดิมที่ช่อง Password ได้อีก การล้าง cache ไม่ได้เพิกถอน token บน GitHub

<details>
<summary>ดูภาพสาธิตการตั้งค่า Git ด้วยบัญชีตัวอย่างและวิธีตรวจค่าทีละรายการ</summary>

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools ตั้งชื่อ อีเมล branch และเวลาเก็บ token ด้วยข้อมูลสมมติ แล้วตรวจด้วย git config --global --get credential.helper](../assets/lab1-e-git-config-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · แสดงด้วยข้อมูลสมมติ ในเครื่องจริงให้ใช้ชื่อและอีเมลของคุณเอง และอย่าแชร์ภาพที่มีอีเมลส่วนตัว*

```bash
git config --global --get user.name
git config --global --get user.email
git config --global --get init.defaultBranch
```

สองบรรทัดแรกควรตรงกับที่ตั้งไว้ บรรทัดสุดท้ายควรเป็น `main` (หรือดูทุกรายการพร้อมกันด้วย `git config --global --list` เมื่อไม่ได้แชร์หน้าจอ)

</details>

เมื่อใช้เสร็จแล้ว หากต้องการให้ Git ลืมข้อมูลทั้งหมดที่เก็บใน cache ของผู้ใช้คนนี้ก่อนครบเวลา ใช้ `git credential-cache exit` แล้วครั้งต่อไปค่อยยืนยันตัวตนใหม่ การล้าง cache ไม่ได้เพิกถอน token บน GitHub ดู [คู่มือ git-credential-cache](https://git-scm.com/docs/git-credential-cache)

เปิดหน้าต่าง SSH ค้างไว้ แล้วสลับไปที่เบราว์เซอร์ ต่อไปเราจะสร้าง repo ที่ให้เฉพาะผู้มีสิทธิ์อ่านได้

<a id="repo"></a>

## ก · สร้างที่เก็บโค้ดบน GitHub

### ทำไมงานนี้จึงเลือก Private

ทีมกำลังทดลองโค้ดคัดแยกคำร้องของร้านค้าออนไลน์ เรายังไม่ต้องการเผยแพร่โค้ดระหว่างพัฒนา จึงต้องตัดสินใจก่อนว่าใครควรอ่านได้

| การมองเห็นบน GitHub | ใครอ่านได้ | เมื่อ clone ผ่าน HTTPS |
|---|---|---|
| Public | ทุกคน เช่น ตัวอย่างที่ตั้งใจแจกผู้เรียน | โดยทั่วไป clone ได้โดยไม่ต้องใช้ token |
| Private | เจ้าของและผู้ที่ได้รับสิทธิ์ | ต้องมีสิทธิ์อ่านและยืนยันตัวตน แล็บนี้เลือกใช้ PAT |

การอ่านได้ไม่ได้แปลว่าส่งงานกลับได้ การ `push` ต้องมีสิทธิ์เขียนทั้งสองแบบ แม้เลือก Private ก็ห้ามใส่ token รหัสผ่าน หรือข้อมูลลูกค้าจริงใน repo

**ลองตอบก่อนคลิก** ถ้าเพื่อนรู้ URL ของ Private repo แต่ยังไม่มีสิทธิ์ เพื่อนจะ clone ได้ไหม

<details><summary>ดูคำตอบ</summary>

ไม่ได้ เจ้าของต้องให้สิทธิ์ก่อน แล้วเพื่อนยืนยันตัวตนด้วยบัญชีของตนเอง ห้ามส่ง token ให้กัน

</details>

### ขั้นที่ 1 เริ่มจากหน้าแรก

**1.1 หาเมนูสร้างโปรเจกต์** พิมพ์ `github.com` ในแถบที่อยู่แล้วกด Enter เมื่อเข้าสู่ระบบแล้ว ให้มองหาแถบด้านบนที่มีโลโก้ GitHub และคำว่า **Dashboard** เนื้อหาด้านล่างของแต่ละคนอาจต่างกัน คลิกปุ่ม **+ ▾** ด้านขวาบน

![ข้อ 1.1 · แถบ Dashboard ของ GitHub กรอบแดงชี้ปุ่มบวกทางขวา](images/01-dashboard.png)

**1.2 เลือก New repository** คำว่า repository หรือ repo หมายถึงที่เก็บไฟล์พร้อมประวัติการแก้ไขของโปรเจกต์หนึ่ง

![ข้อ 1.2 · เมนูปุ่มบวก เลือก New repository ระหว่าง New issue และ Import repository](images/02-new-repository.png)

ถ้าหาปุ่มบวกไม่เจอ ให้เปิด [หน้าสร้าง repository](https://github.com/new) โดยตรง

**1.3 ตั้งชื่อ** เมื่อเห็นหัวข้อ **Create a new repository** ให้ตรวจว่า **Owner** เป็นบัญชีส่วนตัวของคุณ ในช่อง **Repository name** พิมพ์ `complaint-urgency` ให้ตรงทั้งตัวสะกดและขีดกลาง เว้น **Description** ว่างได้

![ข้อ 1.3 · ช่อง Owner ถูกปิดไว้ ส่วนช่อง Repository name มีชื่อ complaint-urgency และข้อความสีเขียว](images/03-general.png)

รอเครื่องหมายถูกและข้อความ **complaint-urgency is available.** หากชื่อนี้มีอยู่แล้วในบัญชีคุณ ให้เปิดดูโปรเจกต์เดิมก่อน หากเป็นงานเดิมของแล็บนี้ให้ตรวจตามขั้นที่ 2 โดยไม่ลบหรือสร้างซ้ำ

**1.4 กำหนดว่าใครเห็นงานได้** เลื่อนลงมาที่ **Configuration** ดูค่าด้านขวาของ **Choose visibility** ภาพนี้แสดงค่าเริ่มต้น ให้คลิก **Public ▾** เพื่อเปิดรายการ

![ข้อ 1.4 · ค่าก่อนเปลี่ยนในแบบฟอร์มแสดง Public และ Add README เป็น Off](images/04-configuration.png)

| ตัวเลือกใน Choose visibility | ใครเห็นโค้ดบน GitHub |
|---|---|
| **Public** | ทุกคนบนอินเทอร์เน็ตเปิดดูและคัดลอกโค้ดได้ การแก้ไขต้นฉบับยังต้องมีสิทธิ์เขียน |
| **Private** | สำหรับบัญชีส่วนตัว เจ้าของและคนที่ได้รับสิทธิ์จึงจะเปิดดูได้ ผู้สอนที่ได้แค่ลิงก์ยังเปิดไม่ได้ |

**1.5 เลือก Private** ที่มีรูปกุญแจ เพื่อจำกัดผู้ที่เข้าถึงงานได้ หากหน้าของคุณแสดง Private อยู่แล้ว ให้ข้ามไปข้อ 1.6

![ข้อ 1.5 · ตัวเลือก Private พร้อมไอคอนกุญแจอยู่ใต้ Public](images/05-private.png)

**1.6 เปิด Add README** คลิกสวิตช์ด้านขวาให้ขึ้น **On** เพื่อให้ GitHub สร้างไฟล์แนะนำโปรเจกต์และบันทึกประวัติครั้งแรก หรือ *Initial commit* ตรวจว่าแถวบนขึ้น Private และสวิตช์ในกรอบแดงขึ้น On

![ข้อ 1.6 · ตรวจ Choose visibility เป็น Private และ Add README เป็น On](images/06-readme.png)

**1.7 สร้างโปรเจกต์** คงค่า **No .gitignore** และ **No license** ไว้ ถ้ามี **Choose hash algorithm** ให้คงค่า **SHA-1** ตามตัวอย่าง **No .gitignore** ให้เราเขียนกฎกันไฟล์ข้อมูลและโมเดลเองใน LAB 3 ส่วน **No license** ยังไม่เพิ่มไฟล์กำหนดเงื่อนไขการนำโค้ดไปใช้ต่อ จากนั้นกด **Create repository** เพียงครั้งเดียว

![ข้อ 1.7 · ส่วนท้ายแบบฟอร์มพร้อมค่าตัวอย่างและปุ่ม Create repository สีเขียว](images/07-create.png)

### ขั้นที่ 2 ตรวจผลและเก็บที่อยู่สำหรับ clone

**2.1 ตรวจชื่อและป้าย Private** ในแท็บ **Code** ดูชื่อ `complaint-urgency` ที่มุมซ้ายบนและป้าย **Private** ข้างชื่อ

**2.2 ตรวจไฟล์แรก** ใต้ปุ่มเลือก branch `main` ให้มองหาไฟล์ **README.md** งานที่เพิ่งสร้างควรมีเพียง 1 commit ชื่อ `Initial commit`

![หน้า Code ของโปรเจกต์ตัวอย่าง วง 2.1 ชี้ Private วง 2.2 ชี้ README.md และวง 2.3 ชี้ปุ่ม Code](images/07b-code.png)

*ภาพหน้า Code จากสื่อเดิมใช้ชื่อสมมติ student และถ่ายตอนโปรเจกต์มี 8 commits แล้ว ใช้ดูตำแหน่งปุ่มเท่านั้น ในขั้นนี้คุณยังไม่ต้องมี `train.py` หรือ `result.txt`*

**2.3 ดูที่อยู่สำหรับ clone** คลิกปุ่มสีเขียว **Code ▾** เลือก **Local → HTTPS** ดูที่อยู่ที่ลงท้ายด้วย `/complaint-urgency.git` นี่คือ URL ที่จะใช้ในขั้นที่ 10 ให้เปิดแท็บนี้ค้างไว้ แล้วเปิด [GitHub หน้าแรก](https://github.com/) ในอีกแท็บสำหรับช่วง ข

> **ลองคิดก่อนทำต่อ** ถ้าสลับไปดูใน `devtools` ตอนนี้ จะเห็นโปรเจกต์ใหม่แล้วหรือยัง
>
> ตอนนี้ GitHub มีโปรเจกต์แล้ว ส่วนใน `devtools` จะมีสำเนาเมื่อเราใช้ `git clone`

[วิธีสร้าง repository ในคู่มือ GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

<a id="pat"></a>

## ข · สร้าง Personal access token (classic)

**ทำไมเปิดโปรเจกต์ใน Chrome ได้ แต่ Git ใน `devtools` ยังถามรหัสผ่าน?** นักศึกษาคนหนึ่งสร้าง `complaint-urgency` เป็น Private เรียบร้อยแล้ว พอจะดึงงานลง `devtools` กลับพบว่า Git ใน container ยังไม่ได้ยืนยันตัวตนกับ GitHub เราจะเตรียม personal access token (PAT) สำหรับใช้แทนรหัสผ่านบัญชีตอนที่ Git ถามผ่าน HTTPS

![เรื่องราวสี่ฉากของนักศึกษาที่เลือก Tokens (classic) ตั้งอายุ 30 วัน เลือก repo แล้วใช้ token ที่ช่อง Password](images/classic-story.png)

*ภาพประกอบสร้างด้วย AI*

| ฉาก | สิ่งที่ต้องตัดสินใจ | ไปทำที่ไหน |
|---|---|---|
| 1 · เปิดเมนู | เลือก **Tokens (classic)** จาก Settings ของบัญชี | [ขั้นที่ 3](#classic-menu) |
| 2 · ตั้งเวลา | ใช้ชื่อที่จำได้ และให้อายุครอบคลุมวันฝึก | [ขั้นที่ 4](#classic-note) |
| 3 · เลือกสิทธิ์ | ใช้ `repo` สำหรับงาน Private ตรวจสิทธิ์ แล้วหยุดแชร์จอก่อนสร้าง | [ขั้นที่ 5–7](#classic-scope) |
| 4 · นำไปใช้ | รอให้ Git ถาม **Password** แล้วจึงวาง token | [ขั้นที่ 10](#https-clone) |

> [!WARNING]
> **ใช้บัญชีฝึกที่ไม่มีงานสำคัญ** สิทธิ์ `repo` ของ Classic ใช้ได้กว้างถึง repository ส่วนตัวและของทีมที่บัญชีเข้าถึงได้ตามสิทธิ์และนโยบายขององค์กร เลือกจำกัดเฉพาะ `complaint-urgency` หรือแยกอ่านอย่างเดียวไม่ได้ GitHub [แนะนำ Fine-grained เมื่อต้องการจำกัดสิทธิ์](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#types-of-personal-access-tokens) สำหรับแล็บนี้เราใช้ Classic

**ดูรอบสาธิตก่อนลงมือ** GIF ยาว 18 วินาที มีคำบรรยายไทยและวนซ้ำ เริ่มจาก Developer settings แล้วหยุดที่ปุ่ม Generate token หากยังอยู่หน้าแรก ให้ทำตามภาพนิ่งตั้งแต่ข้อ 3.1 ด้านล่าง

![GIF สาธิต 7 จังหวะ ตั้งแต่เปิด Tokens (classic) จนถึงหยุดแชร์หน้าจอก่อนสร้าง token](images/classic-walkthrough.gif)

<a id="classic-menu"></a>

### ขั้นที่ 3 เดินจากหน้าแรกไปยังแบบฟอร์ม token

**3.1 เปิดเมนูบัญชี** คลิกรูปโปรไฟล์ที่มุมขวาบนของ GitHub ตรงตำแหน่งแถบทึบในภาพ

![ข้อ 3.1 · ตำแหน่งรูปโปรไฟล์ด้านขวาของไอคอนกล่องข้อความ](images/08-avatar.png)

**3.2 เลือก Settings** ในเมนูที่เปิดออกมา หากยังไม่เห็น ให้เลื่อนลงจนพบรูปเฟืองและคำว่า **Settings** ใช้เมนูของบัญชีตรงนี้ เพราะแท็บ Settings ในหน้า repository ใช้ตั้งค่าเฉพาะโปรเจกต์

![ข้อ 3.2 · เมนูบัญชีแสดง Settings เหนือ Copilot settings](images/09-settings.png)

**3.3 เปิด Developer settings** มองที่เมนูฝั่งซ้าย เลื่อนลงจนถึงท้ายรายการใต้ **Archives** แล้วคลิก **Developer settings**

![ข้อ 3.3 · ตำแหน่ง Developer settings ใต้รายการ Security log และ Sponsorship log](images/10-developer.png)

**3.4 เปิดหมวด Personal access tokens** ในเมนูด้านซ้ายใต้ OAuth Apps ถ้ามองเห็นตัวเลือกย่อยทั้งสองอยู่แล้ว ให้ไปข้อ 3.5

**3.5 คลิก Tokens (classic)** แถวล่าง ตรวจว่าด้านขวาขึ้น **Personal access tokens (classic)** หากเห็น **Fine-grained tokens** ให้กลับมาเลือกแถวล่าง

**3.6 คลิก Generate new token ▾** ด้านขวาบนเพื่อเปิดเมนู แถบทึบในภาพปิดรายการส่วนตัวไว้ บัญชีใหม่อาจเห็นหน้าว่าง ให้มองหาปุ่มชื่อเดียวกัน

![ข้อ 3.4–3.6 เปิด Personal access tokens เลือก Tokens (classic) แล้วเปิดเมนู Generate new token](images/classic-01.png)

**3.7 เลือก Generate new token (classic)** รายการล่างที่มีคำว่า **For general use** รายการบนจะพาไปฟอร์มคนละแบบ

![ข้อ 3.7 เลือกรายการล่าง Generate new token (classic)](images/classic-02.png)

หาก GitHub ขอให้ยืนยันตัวตน ให้หยุดแชร์หน้าจอแล้วทำด้วยตนเอง หากหาเมนูไม่พบ ให้เปิด [หน้า Tokens (classic)](https://github.com/settings/tokens) แล้วเริ่มที่ข้อ 3.6

<a id="classic-note"></a>

### ขั้นที่ 4 ตั้งชื่อและวันหมดอายุ

**4.1 ดูหัวข้อ New personal access token (classic)** แล้วพิมพ์ `devtools-mlops` ในช่อง **Note** ชื่อนี้ใช้หาว่าต้องเพิกถอนรายการไหนเมื่อจบวิชา ห้ามใส่รหัสลับลงในช่องนี้

![ข้อ 4.1 ช่อง Note ในฟอร์ม Classic มีชื่อ devtools-mlops](images/classic-03.png)

**4.2 เปิด Expiration** เลือก **30 days** ตามภาพ แล้วตรวจวันที่ในวงเล็บ วันที่ของแต่ละคนจะต่างกันตามวันที่สร้าง

![ข้อ 4.2 รายการวันหมดอายุและเครื่องหมายถูกหน้า 30 days](images/classic-04.png)

| ตัวเลือก | ใช้เมื่อใด |
|---|---|
| **7 days** | ฝึกเสร็จภายในสัปดาห์และไม่ต้องใช้งานต่อ |
| **30 days** | ตัวอย่างของแล็บนี้ เผื่อเวลาทำ LAB 2–3 และส่งงาน |
| **60 days / 90 days** | งานใช้เวลาหลายเดือน หากรหัสหลุดก็มีเวลาถูกนำไปใช้ได้นานขึ้น |
| **Custom** | ระบุวันสิ้นสุดเอง เช่น หลังวันส่งงาน |
| **No expiration** | ไม่กำหนดวันหมดอายุไว้ล่วงหน้า ให้หลีกเลี่ยงสำหรับงานฝึก |

เมื่อหมดอายุ GitHub จะไม่รับรหัสนี้อีก ไฟล์กับประวัติเดิมยังอยู่ ถ้ายังต้องใช้ Git ผ่าน HTTPS ให้สร้างรหัสใหม่แล้วใช้เมื่อ Git ถาม

<a id="classic-scope"></a>

### ขั้นที่ 5 เลือกสิทธิ์ใน Select scopes

**ติ๊กช่องหลัก `repo`** บรรทัดแรกที่เขียนว่า **Full control of private repositories** เพื่อให้ Git อ่านโค้ดตอน `clone` และส่ง commit ตอน `push` ได้ตามสิทธิ์บัญชี ตัวเลือก **All repositories** กับ **Contents** อยู่ในฟอร์ม Fine-grained จึงไม่ต้องหาในหน้านี้

![ข้อ 5 ตำแหน่งช่องหลัก repo ก่อนเลือกในหัวข้อ Select scopes](images/classic-05.png)

| เลือกอะไร | มีผลอย่างไรกับแล็บ |
|---|---|
| ไม่เลือก scope | เข้าถึงข้อมูลสาธารณะได้ แต่ใช้กับโปรเจกต์ Private นี้ไม่ได้ |
| `public_repo` อย่างเดียว | ให้สิทธิ์ทำงานกับ repository สาธารณะตามสิทธิ์บัญชี ยังเข้า Private ไม่ได้ |
| **`repo`** | ครอบคลุมงานใน repository ทั้ง Public และ Private รวมถึงสิทธิ์ที่กว้างกว่าการส่งโค้ด เช่น การจัดการ issues |

### ขั้นที่ 6 ตรวจว่าช่องใดถูกเลือกตาม

เมื่อติ๊ก `repo` แล้ว GitHub จะเลือกช่องย่อยในกลุ่มให้อัตโนมัติ บางช่องจึงแสดงเครื่องหมายถูกสีจาง ให้ตรวจว่า **ช่องหลัก `repo` มีเครื่องหมายถูก** แล้วเลื่อนลงตรวจว่ากลุ่มอื่นยังว่าง

![ข้อ 6 ช่องหลัก repo มีเครื่องหมายถูกสีน้ำเงินและช่องย่อยในกลุ่มถูกเลือกตาม](images/classic-06.png)

| ชื่อที่เห็น | ความหมาย |
|---|---|
| `repo:status` และ `repo_deployment` | สถานะของ commit และข้อมูลการนำโค้ดขึ้นใช้งาน |
| `public_repo` และ `repo:invite` | งานใน repository สาธารณะและคำเชิญเข้าร่วม repository |
| `security_events` | ข้อมูลเหตุการณ์ด้านความปลอดภัย เช่น ผลตรวจโค้ด |
| `workflow` | เพิ่มหรือแก้ไฟล์ GitHub Actions workflow แล็บนี้ไม่ต้องเลือกเพิ่ม |
| `delete_repo` | สิทธิ์ลบ repository ให้ปล่อยว่าง |
| `admin:org` และกลุ่ม `admin:…` | สิทธิ์ดูแลงานอื่น เช่น องค์กรหรือ webhook ให้ปล่อยว่าง |

<details>
<summary>ลองคิด · ถ้าเลือกเฉพาะ public_repo แล้วเปลี่ยนชื่อ Note ให้ตรงกับโปรเจกต์ จะ clone งานนี้ได้ไหม</summary>

ไม่ได้ เพราะ Note เป็นเพียงป้ายชื่อ ส่วน scope กำหนดสิทธิ์ โปรเจกต์ของเราเป็น Private จึงต้องใช้ `repo` และบัญชีที่เข้าถึงโปรเจกต์ได้ การเลือก scope ไม่เปลี่ยนสถานะ Private ของงาน

</details>

### ขั้นที่ 7 ตรวจครั้งสุดท้ายแล้วเก็บ token ส่วนตัว

- [ ] Note เป็น `devtools-mlops` และ Expiration ตรงกับวันที่ต้องการ
- [ ] เลือกกลุ่มหลัก `repo` เท่านั้น พร้อมช่องย่อยที่ GitHub เลือกให้
- [ ] หยุดแชร์หน้าจอ ปิดการบันทึก และเตรียมที่เก็บรหัสส่วนตัวแล้ว

![ข้อ 7 ปุ่ม Generate token สีเขียวด้านล่างซ้ายของแบบฟอร์ม ก่อนแสดงรหัส](images/classic-07.png)

1. เมื่ออยู่ในที่ส่วนตัว ให้กด **Generate token** ท้ายฟอร์ม ภาพสาธิตหยุดก่อนกดปุ่มนี้
2. ใช้ปุ่มคัดลอกแล้วเก็บรหัสในโปรแกรมจัดการรหัสผ่านทันที GitHub จะแสดงรหัสเต็มครั้งเดียว ชื่อ `devtools-mlops` ใช้แทนรหัสไม่ได้
3. ปิดหน้าที่แสดงรหัสก่อนแชร์หน้าจออีกครั้ง ถ้าลืมเก็บหรือเผลอเปิดเผย ให้ไปที่ [Tokens (classic)](https://github.com/settings/tokens) ตรวจชื่อและวันที่ ลบเฉพาะ token นั้น แล้วสร้างใหม่ ห้ามเก็บด้วยการถ่ายภาพ

อ่านเพิ่มเติมใน [วิธีสร้าง Classic PAT ของ GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token-classic) และ [รายละเอียดแต่ละ scope](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps)

<a id="clone"></a>

## ค · กลับไปที่ devtools แล้วรับสำเนาโปรเจกต์

### ขั้นที่ 8 ตรวจชื่อผู้เขียนและอีเมลก่อนเริ่มงาน

กลับไปหน้าต่าง SSH เดิม ถ้าปิดไปแล้วให้ [เข้า devtools ตามขั้นเตรียม](#setup) และใช้ `cd /workspace` จากนั้นตรวจค่าที่ตั้งไว้เมื่อเริ่มแล็บในหน้าต่างส่วนตัว

```bash
git config --global --get user.name
git config --global --get user.email
```

ถ้าค่าใดว่างหรือผิด ให้กลับไป [ตั้งค่านั้นอีกครั้ง](#setup) ชื่อและอีเมลนี้จะใช้บันทึกงานใน LAB 2

### ขั้นที่ 9 ตรวจตัวช่วยจำข้อมูลยืนยันตัวตน

```bash
git config --global --get credential.helper
```

ควรเห็น `cache --timeout=14400` ตอนนี้ยังไม่ต้องวาง token ให้รอคำถาม Password หลังสั่ง clone

<a id="https-clone"></a>

### ขั้นที่ 10 คัดลอก repository ลงในเครื่อง

กลับไปที่แท็บ GitHub จากขั้นที่ 2 กด **Code → HTTPS** แล้วคัดลอก URL กลับมาที่หน้าต่าง PowerShell / Terminal ที่ SSH เข้า `devtools` อยู่ พิมพ์ `git clone` เว้นวรรคหนึ่งครั้ง แล้ววาง URL ของคุณ (ใน PowerShell กด **คลิกขวา** หรือ **Ctrl+V** · macOS ใช้ **Cmd+V** · Linux ใช้ **Ctrl+Shift+V**) ตัวอย่างด้านล่างใช้ชื่อสมมติ `student`

```bash
cd /workspace
git clone https://github.com/student/complaint-urgency.git
```

หาก Git ถามข้อมูล ให้กรอกทีละช่องโดยหยุดแชร์หน้าจอไว้ก่อน

```text
Cloning into 'complaint-urgency'...
Username for 'https://github.com':
Password for 'https://student@github.com':
```

1. ที่ **Username** พิมพ์ชื่อผู้ใช้ GitHub ของคุณแล้วกด Enter
2. รอให้เห็น **Password** ก่อน จึงคัดลอก **GitHub PAT** จากที่เก็บส่วนตัว (**ไม่ใช่รหัสผ่าน SSH `passwd`**) วางใน PowerShell ด้วย **คลิกขวา** หรือ **Ctrl+V** (macOS ใช้ **Cmd+V** / Linux ใช้ **Ctrl+Shift+V**) แล้วกด Enter ครั้งเดียว ช่องนี้ไม่แสดงตัวอักษรหรือดอกจัน
3. ถ้าเห็นพรอมต์ปกติ เช่น `root@devtools:/workspace#` อย่าวาง token ที่ตรงนั้น หาก clone สำเร็จโดยไม่ถามรหัส อาจมีข้อมูลยืนยันตัวตนอยู่แล้ว ให้ตรวจขั้นที่ 11 ต่อได้เลย

> เคย clone สำเร็จแล้วให้เข้าโฟลเดอร์เดิมในขั้นที่ 11 ไม่ต้อง clone ซ้ำทุกครั้งที่เปิด SSH ใหม่

### ขั้นที่ 11 ตรวจว่าได้โปรเจกต์ถูกตัว

```bash
cd /workspace/complaint-urgency
pwd
git status
git log --oneline
```

ตัวอย่างผลสำหรับโปรเจกต์ที่เพิ่งสร้าง (รหัสย่อ `933917c` เป็นตัวอย่างจากรอบจับภาพ ของแต่ละคนจะต่างกัน)

```text
/workspace/complaint-urgency
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
933917c (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools สั่ง git clone เข้าโฟลเดอร์ complaint-urgency แล้วตรวจ pwd, git status และ git log --oneline](../assets/lab1-f-clone-check-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · จำลอง GitHub ด้วย bare repo ใน devtools (ปิดพาธปลายทางไว้ ของจริงจะเห็น URL GitHub ของคุณ) · รหัส commit ของแต่ละคนต่างกัน*

| จุดที่ต้องดู | สิ่งที่บอกเรา |
|---|---|
| `/workspace/complaint-urgency` | เปิดโฟลเดอร์ถูกที่ |
| `On branch main` | กำลังทำงานบน branch หลักตามตัวอย่าง |
| `up to date with 'origin/main'` | ประวัติในเครื่องตรงกับสถานะล่าสุดที่ Git รับรู้จาก GitHub |
| `working tree clean` | ไม่มีการเปลี่ยนแปลงที่ Git รอให้บันทึก |
| `Initial commit` | มีประวัติแรกจากการเปิด Add README รหัสย่อของแต่ละคนต่างกันได้ |

หากผลลัพธ์หยุดที่ `(END)` ให้กด **q** เพื่อกลับไปพิมพ์คำสั่ง

<a id="experiments"></a>

## ง · ทดลอง 4 ชุดก่อนเริ่ม LAB 2

ใช้หน้าต่าง PowerShell / Terminal ที่ SSH อยู่ใน `/workspace/complaint-urgency` ลองทายผลก่อนพิมพ์ แล้วเปิดเฉลยเทียบกับหน้าจอของตนเอง ทั้งสี่ชุดไม่ต้องสร้าง commit หรือ push

![ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools แสดงการทดลองทั้ง 4 ชุด ได้แก่ ls/ls -a, git log --oneline/cat README.md, git remote -v/git branch -r และสร้างแล้วลบ notes.txt](../assets/lab1-x-experiments-ssh.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · จำลอง GitHub ด้วย bare repo ใน devtools (ปิดพาธปลายทางไว้ ของจริงจะเห็น URL GitHub ของคุณ) · รหัส commit ของแต่ละคนต่างกัน*

### ทดลอง 1 · Git เก็บประวัติไว้ที่ไหน

หน้า GitHub มีไฟล์เดียว ลองดูว่าในโฟลเดอร์เครื่องเรามีสิ่งอื่นซ่อนอยู่หรือไม่

```bash
ls
ls -a
```

ตัวอย่างผล

```text
README.md
.  ..  .git  README.md
```

<details>
<summary>ตรวจผล · ทำไมผลของ ls กับ ls -a ต่างกัน</summary>

- `ls` แสดงเฉพาะไฟล์ปกติ (`README.md`) ส่วน `ls -a` แสดงชื่อที่ขึ้นต้นด้วยจุดด้วย จึงเห็นโฟลเดอร์ซ่อน `.git`
- `.git` คือโฟลเดอร์ที่ Git ใช้จัดเก็บประวัติ commit และการตั้งค่าเฉพาะโปรเจกต์ **อย่าแก้หรือลบไฟล์ข้างใน**

</details>

### ทดลอง 2 · ไฟล์ที่เปิดอยู่เป็นรุ่นเดียวกับบน GitHub ไหม

เปิดหน้า **Code** ใน GitHub ดูรหัสย่อข้าง **Initial commit** แล้วเทียบกับผลจากหน้าต่าง SSH

```bash
git log --oneline
cat README.md
```

ตัวอย่างผล (รหัสย่อของแต่ละคนต่างกัน)

```text
933917c (HEAD -> main, origin/main, origin/HEAD) Initial commit
# complaint-urgency
```

<details>
<summary>ตรวจผล · อะไรควรตรงกัน</summary>

- รหัสย่อ 7 ตัวอักษรจาก `git log --oneline` ตรงกับรหัส commit บนหน้า Code ของ GitHub
- `cat README.md` แสดงเนื้อหาไฟล์จริงในโฟลเดอร์ (`# complaint-urgency`) เครื่องหมาย `#` ใน Markdown ทำให้ GitHub แสดงเป็นหัวเรื่อง

</details>

### ทดลอง 3 · เครื่องเชื่อมกับปลายทางไหนอยู่

ลองตรวจว่าเครื่องนี้จำชื่อปลายทางและป้ายสาขาจากตอน `git clone` ไว้อย่างไร

```bash
git remote -v
git branch -r
```

ตัวอย่างผล (ของจริงจะแสดง URL GitHub ของคุณ)

```text
origin	https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git (fetch)
origin	https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git (push)
  origin/HEAD -> origin/main
  origin/main
```

<details>
<summary>ตรวจผล · คำสั่งสองบรรทัดนี้บอกอะไร</summary>

- `git remote -v` แสดงชื่อเล่นปลายทาง `origin` และ URL ที่ `git clone` ผูกไว้ให้ทั้งทิศ `(fetch)` และ `(push)` โดยอ่านจากค่าตั้งในเครื่อง ไม่ได้ต่ออินเทอร์เน็ต
- `git branch -r` แสดงป้ายสาขาปลายทางที่เครื่องจำไว้ (`origin/main`) ซึ่งเราจะติดตามการขยับของป้ายนี้ใน LAB 2 และ LAB 3

</details>

### ทดลอง 4 · สร้างไฟล์ใหม่ในเครื่องแล้ว GitHub จะเปลี่ยนตามไหม

ถ้ามี `notes.txt` อยู่แล้ว ให้หยุดก่อนเพื่อไม่ให้ทับงานเดิม หากยังไม่มี ให้ลองสร้างไฟล์ข้อความเล็ก ๆ ชื่อ `notes.txt` ในเครื่อง ตรวจด้วย `git status` แล้วรีเฟรชหน้า GitHub ดูว่ามีไฟล์นี้ขึ้นไปหรือไม่ จากนั้นลบไฟล์ฝึกออก

```bash
echo "practice" > notes.txt
git status
```

ตัวอย่างผลหลังสร้างไฟล์

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	notes.txt

nothing added to commit but untracked files present (use "git add" to track)
```

เมื่อดูบนหน้า GitHub แล้ว ให้ลบเฉพาะไฟล์ฝึกที่สร้างขึ้นในข้อนี้และตรวจสถานะอีกครั้ง

```bash
rm notes.txt
git status
```

ตัวอย่างผลหลังลบไฟล์

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

<details>
<summary>ตรวจผล · ทำไมหน้า GitHub ไม่มี notes.txt</summary>

| จุดที่ตรวจ | ผลที่ควรเห็น |
|---|---|
| `git status` หลังสร้าง `notes.txt` | ขึ้น `Untracked files: notes.txt` (Git เห็นไฟล์ใหม่แต่ยังไม่ติดตาม) |
| หน้า GitHub | ไม่มี `notes.txt` เพราะเรายังไม่ได้ `git add`, `git commit` และ `git push` |
| `git status` หลัง `rm notes.txt` | กลับมาเป็น `nothing to commit, working tree clean` พร้อมเริ่ม LAB 2 |

</details>

<a id="help"></a>

## หากผลไม่ตรงตัวอย่าง

| อาการ | ตรวจจุดนี้ก่อน |
|---|---|
| `Connection refused` ตอนสั่ง `ssh` | container `devtools` ยังไม่ได้รัน หรือระบุพอร์ตไม่ตรงกับ Week 01 (ตรวจใน Docker Desktop ว่า `devtools` มีจุดสีเขียวและเปิดพอร์ต `2222:22`) |
| `Permission denied` ตอนใส่รหัสผ่าน SSH | รหัสผ่านไม่ถูกต้อง รหัสผ่านเข้า SSH ของ `devtools` คือ `passwd` ตัวพิมพ์เล็กทั้งหมด (ขณะพิมพ์จะไม่ขึ้นตัวอักษรบนจอ และ**คนละชุดกับ GitHub PAT**) |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | เคยลบแล้วสร้าง container `devtools` ใหม่ หรือ host key เปลี่ยน ให้หยุดและตรวจสอบกับผู้สอนตามคู่มือ Week 01 ก่อนเชื่อมต่อใหม่ |
| เห็น Token name และ Resource owner แทน Note | เปิดฟอร์มผิดแบบ ให้กลับไปข้อ 3.7 แล้วเลือกรายการที่ลงท้ายด้วย (classic) |
| `Authentication failed` หรือ `Invalid username or token` | ตรวจชื่อผู้ใช้ อายุ token และช่อง Password (ต้องวาง **GitHub PAT** ไม่ใช่ `passwd`) หาก cache จำค่าเก่า ใช้ `git credential-cache exit` แล้วลองใหม่ |
| `Repository not found` | คัดลอก URL จาก Code → HTTPS อีกครั้ง ตรวจว่าบัญชีเปิดโปรเจกต์ได้และ Classic token มี scope `repo` |
| `destination path ... already exists` | อย่าลบโฟลเดอร์ เข้าไปตรวจ `pwd`, `git status` และประวัติในขั้นที่ 11 ก่อน |
| `not a git repository` | ตรวจ `pwd` แล้วใช้ `cd /workspace/complaint-urgency` |
| `You appear to have cloned an empty repository` | อาจลืมเปิด Add README ให้สร้าง README บนหน้า GitHub แล้วกลับมาใช้ `git pull` ในโฟลเดอร์ที่ clone แล้วถ้ายังไม่มีงานในเครื่อง |
| `git push` ใน LAB 2 ขึ้น `403` | ตรวจ `repo` ตามขั้นที่ 5–6 สิทธิ์เขียนของบัญชี และนโยบายองค์กรที่อาจจำกัด Classic |

<a id="practice"></a>

## สาธิตก่อน LAB 2 · ไฟล์เดียว สามพื้นที่ และประวัติสามรุ่น

**ช่วงนี้เป็นตัวอย่างแยก ไม่มีงานเพิ่มที่ต้องส่ง** ดูหน้า 54–72 ของสไลด์ กดลูกศรขวาทีละครั้งที่หน้า 63 และ 71 เพื่อดูการเปลี่ยนแปลง กดลูกศรซ้ายเพื่อย้อน หรือเลือกเล่นขั้นเดิมซ้ำ

### มี repo แล้วใช้ clone ถ้าเริ่มจากโฟลเดอร์ใช้ init

ใน LAB 1 คุณใช้ `git clone` เพื่อรับไฟล์ ประวัติ และชื่อปลายทาง `origin` จาก GitHub การ clone แบบ Public กับ Private ผ่าน HTTPS ใช้คำสั่งรูปเดียวกัน ความต่างอยู่ที่สิทธิ์อ่านและการยืนยันตัวตน

สำหรับการสาธิต ให้เริ่มจากโฟลเดอร์ใหม่ข้างโปรเจกต์จริง หากมี `git-practice` อยู่แล้ว ให้ดูตัวอย่างบนสไลด์แทนเพื่อไม่เขียนทับไฟล์เดิม

```bash
cd /workspace
mkdir git-practice
cd git-practice
git init
ls -a
```

`mkdir` สร้างโฟลเดอร์ ส่วน `git init` สร้าง `.git` ไว้ภายใน โฟลเดอร์ที่เปิดแก้ไฟล์อยู่จึงเป็น **Working Directory** ของ repo นี้ ยังไม่มี commit และยังไม่ได้เชื่อมกับ GitHub

### ลองทายว่ารุ่นแรกจะเป็น 0.50 หรือ 0.70

1. ใน JupyterLab เปิดโฟลเดอร์ `git-practice` สร้าง Text File ชื่อ `rule.txt` พิมพ์ `threshold = 0.50` แล้วกด Save
2. ในหน้าต่าง SSH ใช้ `git status` จะเห็น `Untracked files` จากนั้นพิมพ์ `git add rule.txt` และตรวจ `git status` อีกครั้ง จะเห็น `Changes to be committed` Git เก็บเนื้อหาตอนนี้ไว้ใน **Staging Area** หรือ index
3. กลับไปแก้ไฟล์เป็น `threshold = 0.70` กด Save แล้วกลับมาตรวจด้วยคำสั่งต่อไปนี้

```bash
git status
git diff
git diff --staged
```

ชื่อไฟล์ปรากฏสองครั้งเพราะมีเนื้อหาสองรุ่นที่ต่างกัน `git diff` เปรียบเทียบไฟล์กับสิ่งที่เลือกไว้ จึงเห็น 0.50 เปลี่ยนเป็น 0.70 ส่วน `git diff --staged` เปรียบเทียบสิ่งที่เลือกกับรุ่นล่าสุด ในกรณีนี้ยังไม่มีรุ่นแรก จึงเห็นไฟล์ใหม่ที่มีค่า 0.50

```bash
git commit -m "Set threshold to 0.50"
git status
```

`-m` ตามด้วยข้อความอธิบายสิ่งที่บันทึก รุ่นแรกใน **Local Repository** มีค่า 0.50 ไฟล์ในเครื่องยังเป็น 0.70 และขึ้น `Changes not staged for commit` เลือกเนื้อหาใหม่แล้วสร้างรุ่นที่สอง

```bash
git add rule.txt
git commit -m "Raise threshold to 0.70"
git branch
git log --oneline
```

| หลังขั้นนี้ | ไฟล์ในเครื่อง | Staging Area | commit ล่าสุด |
|---|---|---|---|
| Save ครั้งแรก | 0.50 | ยังไม่มีไฟล์ | ยังไม่มี |
| add | 0.50 | 0.50 | ยังไม่มี |
| Save ครั้งที่สอง | 0.70 | 0.50 | ยังไม่มี |
| commit | 0.70 | 0.50 | C1 เก็บ 0.50 |
| add ซ้ำ | 0.70 | 0.70 | C1 เก็บ 0.50 |
| commit อีกครั้ง | 0.70 | 0.70 | C2 เก็บ 0.70 |

เมื่อ index ตรงกับ commit ล่าสุด จะไม่มีสิ่งที่รอบันทึก ถึงแม้ index ยังมีเนื้อหาที่เลือกอยู่

### อ่านจุดและเส้นในประวัติ

`git branch` แสดง `* main` เครื่องหมายดอกจันบอกสาขาที่กำลังใช้ ส่วน `git log --oneline` เรียงรุ่นใหม่ก่อน ตัวอย่างผลจากการสาธิตใน devtools รหัสที่ได้แต่ละครั้งอาจต่างกัน

```text
424cc30 Raise threshold to 0.70
6db386c Set threshold to 0.50
```

`C1 ← C2` หมายความว่า C2 อ้างถึง C1 เป็น parent แต่ละจุดคือ commit หนึ่งรุ่น ตอนนี้ `HEAD` ชี้ไปที่สาขา `main` ซึ่งชี้ไป C2 ในประวัติสายเดียวเราไล่ย้อนเหมือนรายการที่เชื่อมกันได้ โครงสร้างทั่วไปเป็นกราฟที่แยกและรวมสาขาได้

### สาธิตการส่งและรับงาน

ผู้สอนใช้ปลายทางจำลองแบบ bare repo แทน GitHub ถ้าสาธิตบนเว็บให้สร้าง **Private repo ว่าง** ชื่อ `git-practice` ปิด Add README เลือก No .gitignore และ No license เพื่อให้ประวัติเริ่มจาก C1 ในเครื่อง ใช้ URL ของบัญชีฝึกแทน `student` ห้ามใส่ token ใน URL

```bash
git remote -v
git remote add origin https://github.com/student/git-practice.git
git remote -v
git push -u origin main
```

- ครั้งแรกไม่มีรายการ หลังเพิ่ม `origin` จะเห็นที่อยู่รับ (fetch) และส่ง (push) คำสั่ง `remote add` บันทึกชื่อกับ URL เท่านั้น หากเริ่มด้วย clone มี origin อยู่แล้ว ให้ตรวจด้วย `git remote -v` โดยไม่ต้องเพิ่มอีก
- `push` ส่งประวัติไปยังปลายทาง ส่วน `-u` ตั้งให้ main ติดตาม origin/main เพื่อให้ครั้งต่อไปใช้ `git push` ได้
- สมมติว่าเพื่อน clone ลงอีกโฟลเดอร์ เปลี่ยนค่าเป็น 0.80 แล้ว add, commit และ push เป็น C3 ก่อนติดต่อปลายทาง เครื่องแรกยังเห็น 0.70

กลับมาที่เครื่องแรกและตรวจทีละขั้น

```bash
git fetch
git branch -r
git status
cat rule.txt
git pull
cat rule.txt
git log --oneline
```

| จุดตรวจ | main | origin/main ในเครื่อง | rule.txt |
|---|---|---|---|
| เพื่อน push แล้ว เครื่องเรายังไม่ได้รับข้อมูล | C2 | C2 | 0.70 |
| หลัง fetch | C2 | C3 | 0.70 |
| หลัง pull แบบ fast-forward | C3 | C3 | 0.80 |

`git branch -r` แสดงสาขาที่เครื่องติดตามจากปลายทาง หลัง fetch จะเห็นว่า main ตามหลัง 1 commit แม้ไฟล์จะสะอาด ส่วน pull ดึงข้อมูลแล้วรวมเข้ากับสาขาปัจจุบัน ตัวอย่างนี้ประวัติต่อกันพอดีจึงเลื่อน main ได้เลย หากทั้งสองฝั่งแก้แยกกัน อาจต้องเลือกวิธีรวมและแก้ความขัดแย้ง

**กลับไปยังงานส่งก่อนเข้า LAB 2** ถ้าทำตามตัวอย่าง ให้กลับไปที่โฟลเดอร์เดิมทั้งใน SSH และ JupyterLab

```bash
cd /workspace/complaint-urgency
pwd
git status
git log --oneline
```

ควรเห็น `working tree clean` และ `Initial commit` สำหรับโปรเจกต์ใหม่ โดยไม่มี `rule.txt` หรือประวัติของงานสาธิต


## พร้อมทำ LAB 2 เมื่อ

- [ ] GitHub แสดง `complaint-urgency` เป็น Private และมี README
- [ ] หน้าต่าง SSH อยู่ที่ `/workspace/complaint-urgency` บน `main` สถานะสะอาด มีเพียง `Initial commit` สำหรับงานใหม่
- [ ] รู้วิธีเทียบ commit ในเครื่องกับ GitHub และอธิบายได้ว่าทำไมไฟล์ใหม่ในเครื่องยังไม่ปรากฏบน GitHub จนกว่าจะ add, commit และ push
- [ ] ตรวจวันหมดอายุและ scope `repo` ของ Classic แล้ว
- [ ] เก็บ token ไว้ส่วนตัว ไม่มีรหัสลับในไฟล์งาน ภาพหน้าจอ หรือข้อความที่จะส่ง

[← ทฤษฎี Week 02](../README.md) · [ไป LAB 2 · เทรนโมเดลและบันทึกโค้ด →](../01_LAB2/README.md)
