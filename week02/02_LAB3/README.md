# LAB 3 · จากเครื่องเราสู่ GitHub

[Week 02](../README.md) · [สไลด์หน้า 49](../Week02_Git_Slides.html#49)

**เป้าหมาย** สร้างโปรเจกต์ใน devtools บันทึก 3 commit ใช้ `.gitignore` เลือกไฟล์ที่เก็บไว้ในเครื่อง แล้วส่งสาขา `main` ขึ้น Private repository บน GitHub

<a id="commands"></a>

## ทบทวนคำสั่งก่อนลงมือ

อ่านตัวอย่างก่อน แล้วเริ่มลงมือที่ [ขั้น SSH หน้า 58](#start)

### [หน้า 50](../Week02_Git_Slides.html#50) · git branch แบบที่ 1 ดูสาขา

โปรเจกต์ตัวอย่างมี 3 สาขาและ 3 commit อยู่แล้ว ลองดูรายชื่อสาขาในเครื่อง

```bash
git branch
```

```text
  dev
* master
  test
```

ดาว `*` หน้า `master` บอกว่าเรากำลังอยู่บนสาขานี้ ถ้าต้องการดูเฉพาะชื่อ ให้ใช้

```bash
git branch --show-current
```

```text
master
```

ในภาพ ทั้งสามสาขาชี้ไปที่ commit ล่าสุด (C3) ส่วนคำสั่ง `git branch` แสดงรายชื่อสาขาและบอกว่าเรากำลังใช้สาขาไหน

### [หน้า 51](../Week02_Git_Slides.html#51) · git branch แบบที่ 2 เปลี่ยนชื่อสาขา

| คำสั่งตามลำดับ | ผลเมื่อดูด้วย `git branch` |
|---|---|
| `git branch -m dev develop` | ระบุชื่อเดิมและชื่อใหม่ เปลี่ยนเฉพาะ `dev` เป็น `develop` ดาวยังอยู่ที่ `master` |
| `git branch -m main` | ระบุชื่อใหม่อย่างเดียว เปลี่ยนสาขาปัจจุบันจาก `master` เป็น `main` จึงเห็น `* main` |

การเปลี่ยนชื่อเก็บประวัติเดิมไว้ ในแล็บให้ข้ามการเปลี่ยนชื่อถ้าอยู่บน `main` แล้ว

### [หน้า 52](../Week02_Git_Slides.html#52) · git branch แบบที่ 3 สร้างสาขาใหม่

ต่อจากตัวอย่างเดิม เราอยู่ที่ `main` ลองสร้างสาขา `feature` ที่ commit ปัจจุบัน

```bash
git branch feature
git branch
```

```text
  develop
  feature
* main
  test
```

มีชื่อเพิ่มขึ้นหนึ่งชื่อ ดาวยังอยู่ที่ `main` และยังมี 3 commit เท่าเดิม

### [หน้า 53](../Week02_Git_Slides.html#53) · ดูชื่อหรือเพิ่มปลายทาง

- `git remote` แสดงชื่อปลายทางที่บันทึกไว้ในโปรเจกต์นี้ ถ้ายังไม่มี จะไม่แสดงข้อความ
- `git remote add origin <URL>` บันทึกที่อยู่โดยตั้งชื่อว่า `origin` ซึ่งเป็นชื่อที่นิยมใช้ในเครื่อง ส่วน URL คือที่อยู่จริงของ repo แทน `<URL>` ด้วย HTTPS URL ที่คัดลอกจาก GitHub
- ลอง `git remote` อีกครั้ง จะเห็น `origin` ตอนนี้ Git เพียงบันทึกที่อยู่ ยังไม่ได้ตรวจการเชื่อมต่อหรือส่ง commit

### [หน้า 54](../Week02_Git_Slides.html#54) · ตรวจ URL รับและส่ง

`git remote -v` แสดงรายละเอียดของปลายทาง ตัวอย่างนี้มีปลายทางเดียวชื่อ `origin` โดย `fetch` ระบุที่อยู่สำหรับรับข้อมูล และ `push` ระบุที่อยู่สำหรับส่งข้อมูล

```text
origin  https://github.com/OWNER/iris-remote-lab.git (fetch)
origin  https://github.com/OWNER/iris-remote-lab.git (push)
```

ถ้าอยากดูเฉพาะ URL สำหรับรับข้อมูลของ `origin` ให้ใช้ `git remote get-url origin`

<a id="remote-demo"></a>

### [หน้า 55](../Week02_Git_Slides.html#55) · เปลี่ยนชื่อเป็น backup แล้วใช้แทน origin ได้เลยไหม

**ได้** หลังรัน `git remote rename origin backup` ชื่อ `backup` จะมาแทน `origin` ในโปรเจกต์นี้ Git ยังใช้ URL เดิมและไม่ได้สร้างสำเนาเพิ่มบน GitHub

| สิ่งที่เปรียบเทียบ | ก่อนเปลี่ยนชื่อ | หลังเปลี่ยนชื่อ |
|---|---|---|
| ชื่อที่เห็นจาก `git remote` | `origin` | `backup` |
| ดูที่อยู่ | `git remote get-url origin` | `git remote get-url backup` |
| ตัวอย่างส่ง main | `git push origin main` | `git push backup main` |

ก่อนและหลังเปลี่ยนชื่อ คำสั่งดูที่อยู่ให้ผลเหมือนกันคือ `https://github.com/OWNER/iris-remote-lab.git`

**ถ้าต้องการยกเลิกการเชื่อมต่อ** ให้ตรวจชื่อด้วย `git remote -v` แล้วเลือกเพียงคำสั่งเดียวตามชื่อปัจจุบัน

- ยังชื่อ `origin` ใช้ `git remote remove origin`
- เปลี่ยนเป็น `backup` แล้ว ใช้ `git remote remove backup`

คำสั่งนี้ลบการตั้งค่าและสาขาที่ใช้ติดตาม remote นั้นในเครื่อง ตัว repo บน GitHub และสาขาในเครื่อง เช่น `main` ยังอยู่ ถ้าลบปลายทางเดียวที่มีอยู่แล้ว `git remote` จะไม่แสดงชื่อใด ๆ

<details><summary>ตัวอย่างเสริมในโฟลเดอร์ฝึกแยก ให้เก็บ origin ในแล็บหลักไว้ใช้ตอน push</summary>

เข้า devtools แล้วสร้างโฟลเดอร์ใหม่ แทน `OWNER` ด้วยชื่อเจ้าของ repo

```bash
cd /workspace && mkdir remote-demo && cd remote-demo
```

ทำต่อเมื่ออยู่ใน `/workspace/remote-demo` เท่านั้น

```bash
git init
git remote add origin https://github.com/OWNER/iris-remote-lab.git
git remote get-url origin
git remote rename origin backup
git remote
git remote get-url backup
git remote remove backup
git remote
```

</details>

<details><summary>ถ้าอยากเก็บชื่อ origin แต่เปลี่ยนหรือลบเฉพาะ URL</summary>

เมื่อมี URL เดียว ให้ใช้ `set-url` เพื่อแทนที่ด้วย URL ใหม่ ตัวอย่างนี้สมมติว่ายังมีชื่อ `origin` อยู่

```bash
git remote set-url origin https://github.com/OWNER/iris-new.git
git remote get-url origin
```

ถ้าเก็บหลาย URL ใน `origin` ให้ตรวจด้วย `git remote get-url --all origin` แล้วใช้ `git remote set-url --delete` เพื่อลบเฉพาะที่อยู่ที่ตรงกับรูปแบบที่ระบุ ตัวอย่างนี้เลือกเฉพาะ `https://github.com/OWNER/extra.git` โดยต้องเหลือ URL สำหรับรับข้อมูลอย่างน้อยหนึ่งรายการ

```bash
git remote get-url --all origin
git remote set-url --delete origin '^https://github[.]com/OWNER/extra[.]git$'
git remote get-url --all origin
```

ดูรายละเอียดใน [คู่มือ git remote](https://git-scm.com/docs/git-remote)

</details>

<a id="first-push"></a>

### [หน้า 56](../Week02_Git_Slides.html#56) · ส่งครั้งแรกและครั้งถัดไป

สมมติว่าอยู่บน `main` ใช้ค่าเริ่มต้นของ Git และมีปลายทางชื่อ `origin` เพียงแห่งเดียว

| เมื่อไร | คำสั่ง | ผล |
|---|---|---|
| ส่งครั้งแรกในแล็บ | `git push -u origin main` | ส่งสาขา `main` ไปยัง `origin` เมื่อสำเร็จ Git จะจำว่า `main` ติดตาม `origin/main` |
| ส่งครั้งถัดไป | `git push` | ส่งไปที่เดิม ถ้าไม่มี commit ใหม่จะเห็น `Everything up-to-date` |
| ต้องการระบุปลายทางเอง | `git push origin main` | ส่งครั้งนี้โดยไม่ตั้ง upstream เพิ่ม |

`-u` ย่อมาจาก `--set-upstream` ถ้าพิมพ์ `git push` แล้วเห็น `The current branch main has no upstream branch` ให้ใช้คำสั่งแถวแรกหนึ่งครั้ง

<details><summary>ดูภาพประกอบทั้งสามคำสั่ง</summary>

| เปลี่ยนชื่อสาขา | ตั้งชื่อปลายทาง | ส่ง 3 commit |
|---|---|---|
| ![เปลี่ยนชื่อ master เป็น main](images/branch.png) | ![ตั้งชื่อ origin ให้ URL](images/remote.png) | ![ส่ง commit ของ main ไปยัง GitHub](images/push.png) |

</details>

<a id="ignore"></a>

### [หน้า 57](../Week02_Git_Slides.html#57) · เขียนไฟล์ .gitignore

สร้างไฟล์ข้อความชื่อ `.gitignore` ที่โฟลเดอร์หลักของโปรเจกต์ เขียนกฎบรรทัดละข้อแล้วบันทึกไฟล์ ตัวอย่างด้านล่างตรงกับไฟล์ที่สร้างใน [ขั้นที่ 5](#write-rules)

```gitignore
.env
data/
*.log
report.txt
```

| วิธีเขียน | ความหมาย |
|---|---|
| `# Local files` | ตัวอย่างคำอธิบายที่เขียนเพิ่มได้ ในแล็บนี้ใช้เฉพาะ 4 กฎด้านบน |
| `.env` หรือ `report.txt` | ระบุชื่อตรงตัว |
| `data/` | ลงท้ายด้วย `/` เพื่อระบุโฟลเดอร์ รวมไฟล์ข้างใน เช่น `data/sample.csv` |
| `*.log` | ใช้ `*` แทนข้อความในชื่อ จึงตรงกับทั้ง `debug.log` และ `train.log` |

**เสริม** ถ้าต้องการเก็บ `keep.log` ไว้ ให้เขียนข้อยกเว้นต่อจากกฎที่ข้ามไฟล์ log

```gitignore
*.log
!keep.log
```

เมื่อไฟล์ที่ยังไม่ถูกติดตามตรงกับกฎ Git จะซ่อนจาก `git status` ตามปกติและข้ามเมื่อสั่ง `git add .` ไฟล์ยังอยู่ในเครื่อง ควร commit ไฟล์ `.gitignore` เพื่อให้คนที่ clone ได้กฎเดียวกัน

<a id="start"></a>

## เริ่มใน Windows PowerShell · [หน้า 58](../Week02_Git_Slides.html#58)

เปิด devtools ตาม Week 01 แล้วพิมพ์คำสั่งนี้

![เข้า devtools ด้วย SSH](images/lab3-01.gif)

```powershell
ssh -p 2222 root@localhost
```

กรอกรหัส SSH จาก Week 01 ขณะพิมพ์จะไม่เห็นรหัสบนจอ เมื่อเห็น `root@devtools` ให้ทำขั้นถัดไปในหน้าต่างเดิม

> ใน GIF บางช่วงใช้พรอมต์แบบย่อ `lab3:iris-remote-lab$` ให้พิมพ์เฉพาะคำสั่งในกรอบโค้ด รหัส commit ของแต่ละคนอาจต่างกัน ถ้า Git แสดงผลเต็มจอ ให้กด `q` เพื่อกลับสู่ Bash

### 1. เริ่มโปรเจกต์ใหม่

![เริ่มโปรเจกต์ใหม่](images/lab3-02.gif)

สร้างโฟลเดอร์ใหม่ ถ้ามีอยู่แล้ว ให้หยุดตรวจงานเดิมก่อนใช้ `git init`

```bash
cd /workspace && mkdir iris-remote-lab && cd iris-remote-lab
pwd
```

เมื่อ `pwd` แสดง `/workspace/iris-remote-lab` ให้เริ่มเก็บประวัติในโฟลเดอร์นี้

```bash
git init
git branch --show-current
```

ใน GIF สาขาเริ่มต้นชื่อ `master` บางเครื่องจะเป็น `main`

### 2. C1 · บันทึก README แล้วตรวจชื่อสาขา

![บันทึกครั้งแรกและเปลี่ยนชื่อ master เป็น main](images/lab3-03.gif)

ตั้งชื่อและอีเมลสำหรับ commit ในโปรเจกต์นี้ แทนค่าตัวอย่างด้วยข้อมูลของคุณ

```bash
git config user.name "ML Student"
git config user.email "student@example.com"
```

สร้าง README เลือกไฟล์ด้วย `git add` แล้วบันทึกด้วย `git commit`

```bash
echo "# Iris remote lab" > README.md
git add README.md
git commit -m "Start Iris lab"
git log --oneline
```

ใน GIF จะเห็น `(HEAD -> master) Start Iris lab` ถ้าชื่อสาขาเป็น `main` แล้ว ให้ข้ามไปขั้น 3 ถ้าชื่อเป็น `master` หรือชื่ออื่น ให้เปลี่ยนชื่อแล้วตรวจอีกครั้ง

```bash
git branch -m main
git branch --show-current
```

ผลที่ควรเห็นคือ `main`

### 3. C2 · เก็บโค้ดและผลลัพธ์

![C2 · เก็บโค้ดและผลลัพธ์](images/lab3-04.gif)

ตัวอย่างใช้ความยาวกลีบดอก 3 ค่า ลองเก็บ report.txt เข้า Git ก่อน เพื่อดูผลของ .gitignore ในขั้นถัดไป

```bash
echo 'print("Short petals:", sum(x < 2 for x in [1.4, 1.6, 4.5]))' > iris.py
python3 iris.py > report.txt
cat report.txt
git add iris.py report.txt
git commit -m "Count short petals and save report"
git ls-files
```

ตรวจว่าได้ `Short petals: 2` และ `git ls-files` แสดง `README.md`, `iris.py` และ `report.txt`

<a id="ignore-practice"></a>

### 4. ก่อนใช้ .gitignore · [หน้า 59](../Week02_Git_Slides.html#59)

![ก่อนใช้ .gitignore](images/lab3-05.gif)

ใช้ข้อความสมมติใน `.env` เท่านั้น แล้วแก้รายงานที่เก็บไว้ใน C2

```bash
mkdir data
echo 1.4 > data/sample.csv
echo demo > debug.log
echo MODE=demo > .env
echo "Run 2" >> report.txt
git status --short
```

ดู `M` หน้า `report.txt` และ `??` หน้า `.env`, `data/` และ `debug.log`

<a id="write-rules"></a>

### 5. เขียน .gitignore แล้วทดสอบกฎ

![ทดสอบกฎ](images/lab3-06.gif)

ใช้ `printf` เขียนกฎ 4 บรรทัด แล้วตรวจว่าไฟล์แต่ละตัวตรงกับกฎข้อไหน

```bash
printf "%s\n" ".env" "data/" "*.log" "report.txt" > .gitignore
cat .gitignore
git status --short --ignored
git check-ignore -v .env data/sample.csv debug.log
```

ตอนนี้ `.env`, `data/` และ `debug.log` ขึ้น `!!` ส่วน `report.txt` ยังขึ้น `M` เพราะ Git ติดตามอยู่แล้ว ไฟล์ `.gitignore` เพิ่งสร้างจึงขึ้น `??`

ผลจาก `git check-ignore -v` แสดงเลขบรรทัดของกฎ

```text
.gitignore:1:.env    .env
.gitignore:2:data/   data/sample.csv
.gitignore:3:*.log   debug.log
```

### 6. C3 · หยุดติดตามรายงาน

![C3 · หยุดติดตามรายงาน](images/lab3-07.gif)

ใช้ `--cached` เพื่อเก็บไฟล์ไว้ในเครื่อง แล้วตรวจรายการที่จะบันทึกใน C3

```bash
git rm --cached report.txt
cat report.txt
git add .gitignore
git diff --cached --name-status
git commit -m "Ignore local data and generated reports"
git ls-files
git status --short --ignored
```

ก่อน commit จะเห็น `A .gitignore` และ `D report.txt` แต่ `cat report.txt` ยังแสดง `Short petals: 2` และ `Run 2` หลัง commit รายงานขึ้น `!!` และยังมีสำเนาเดิมใน C2

<a id="github"></a>

## สร้าง Private repository ว่าง · [สไลด์หน้า 60](../Week02_Git_Slides.html#60)

1. เปิด [New repository](https://github.com/new) เลือกบัญชีของคุณ ตั้งชื่อ `iris-remote-lab` แล้วเลือก **Private**
2. ปิด **Add README** และไม่เพิ่ม .gitignore หรือ License เพราะเรามีประวัติในเครื่องแล้ว
3. กด **Create repository** จากนั้นเลือก **HTTPS** ใน Quick setup แล้วคัดลอก URL เท่านั้น ไม่ต้องรันบล็อกคำสั่งใน Quick setup

<a id="push"></a>

## เชื่อมปลายทางและ push · [สไลด์หน้า 61](../Week02_Git_Slides.html#61)

### 7. ตั้งชื่อปลายทางว่า origin

![ตั้งชื่อปลายทางว่า origin](images/lab3-08.gif)

**ก่อนรัน** เปลี่ยน `Tuchsanai` เป็นชื่อเจ้าของ repo ของคุณ หรือใช้ HTTPS URL ที่คัดลอกมาในขั้นก่อนหน้า โค้ดนี้ใช้บัญชีผู้สอนตาม GIF

```bash
git remote add origin https://github.com/Tuchsanai/iris-remote-lab.git
git remote -v
```

ตรวจว่า `origin` ทั้งบรรทัด `(fetch)` และ `(push)` ชี้ไปยัง repo ของคุณก่อนส่งงาน หาก URL ผิด ให้แก้ตาม [ตัวอย่างหน้า 55](#remote-demo)

### 8. ส่ง main ครั้งแรก

![ส่ง main ครั้งแรก](images/lab3-09.gif)

ในหน้าต่าง SSH เดิม ให้ส่งงานจาก devtools ไปยัง GitHub ผ่าน HTTPS เมื่อ Git ถาม Username ให้พิมพ์ชื่อบัญชี GitHub ของคุณ ส่วน Password ให้วาง PAT ที่เขียน repo นี้ได้ หากใช้ Fine-grained ให้เลือก repo นี้และตั้ง **Contents → Read and write**

```bash
git push -u origin main
```

เมื่อส่งครั้งแรกสำเร็จ จะเห็น `[new branch] main -> main` และข้อความว่า `main` ติดตาม `origin/main` แล้ว ให้รีเฟรชหน้า repo บน GitHub

<details><summary>ถ้า push ไม่ผ่าน</summary>

- `403` ตรวจสิทธิ์เขียน ชื่อบัญชี และโทเคนที่ Git จำไว้
- `rejected (fetch first)` ตรวจว่า URL ถูกต้องและปลายทางว่าง หากมีงานอยู่แล้วให้เลือก repo ว่างใหม่แทนการเขียนทับ

</details>

### 9. ตรวจผลในเครื่องและบน GitHub · [หน้า 62](../Week02_Git_Slides.html#62)

![ตรวจสาขา ประวัติและไฟล์หลัง push](images/lab3-10.gif)

ตรวจสาขา ประวัติ และไฟล์ตามลำดับเดียวกับ GIF

```bash
git branch -vv
git branch -r
git log --oneline -3
git status --short --ignored
git ls-files
```

- `git branch -vv` แสดง `* main` และ `[origin/main]` ส่วน `git branch -r` แสดง `origin/main`
- เทียบรหัส commit ล่าสุดกับ GitHub ประวัติเรียงจาก C3 ไป C1
- ไฟล์ที่ขึ้น `!!` มี 4 รายการ ได้แก่ `.env`, `data/`, `debug.log` และ `report.txt`

**จบแล็บหลัก** เมื่อ GitHub แสดง 3 commit และปลายสาขา `main` มีเพียง `.gitignore`, `README.md` และ `iris.py`

เก็บโฟลเดอร์นี้ไว้สำหรับ [LAB 4 →](../03_LAB4/README.md)
