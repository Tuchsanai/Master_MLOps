# LAB 3 · ส่งโปรเจกต์ Iris ขึ้น GitHub แล้วพิสูจน์ผลของ `.gitignore`

<a id="github"></a>

## Pre-setup · การสร้าง Private Repository บน GitHub และการบันทึก HTTPS URL · [หน้า 60](../Week02_Git_Slides.html#60)

ในภาพและคลิปใช้ชื่อสมมติ `ml-student` แทนบัญชี GitHub จริง ให้เลือกบัญชีของคุณเองและใช้ URL ของคุณตลอดแล็บ

**ก.** เปิด [New repository](https://github.com/new) ตรวจ **Owner** ให้เป็นบัญชีของคุณ ตั้ง **Repository name** เป็น `iris-remote-lab` รอคำว่า **is available** ถ้าชื่อซ้ำให้ใช้ชื่อใหม่ที่ว่าง

![ตรวจเจ้าของและชื่อที่ใช้ได้](images/lab3-07-name-4199e6b3.gif)

**ข.** ใน **Choose visibility** เลือก **Private** ตรวจว่า **Add README** เป็น **Off** เลือก **No .gitignore** และ **No license** แล้วกด **Create repository** เราจะสร้าง commit แรกใน devtools เอง

![เลือก Private และสร้าง repo ว่าง](images/lab3-07-private-7ebceec5.gif)

**ค.** ที่ **Quick setup** เลือก **HTTPS** กดปุ่มคัดลอกข้าง URL ที่ลงท้ายด้วย `.git` แล้ว **บันทึก URL ของคุณไว้ใช้ตั้งค่า `origin` ในข้อ 3.4** เปิดหน้า Quick setup ค้างไว้เพื่อคัดลอกซ้ำได้

![คัดลอก HTTPS URL จาก Quick setup](images/lab3-07-https-4d66bc74.gif)

**หยุดที่หน้า Quick setup** ตอนนี้ GitHub ยังไม่มีไฟล์ ข้ามคำสั่งที่อยู่ใต้ URL เตรียม [PAT จาก LAB 2](../01_LAB2/README.md#pat) ที่มีสิทธิ์เขียน repo นี้ ถ้าใช้ Fine-grained PAT ให้ตรวจว่าเลือก repo ที่เพิ่งสร้างและมีสิทธิ์ **Contents → Read and write**

<a id="start"></a>

## 3.1 · เข้า devtools แล้วเริ่มโปรเจกต์ในเครื่อง · [หน้า 58](../Week02_Git_Slides.html#58)

![จาก PowerShell ผ่าน SSH ไปยังโฟลเดอร์งานใน devtools แล้วเริ่ม Git](images/overview1.png)

ขั้นนี้เราจะสร้างพื้นที่ทำงานใน devtools แล้วตรวจว่า Git เริ่มเก็บประวัติในโฟลเดอร์ที่ถูกต้อง ตอนนี้ยังไม่มีไฟล์ส่งไป GitHub

เปิด devtools ตาม Week 01 แล้วพิมพ์ใน **Windows PowerShell** ใช้พอร์ต SSH ของเครื่องคุณ ค่าเริ่มต้นคือ `2222` ส่วนเครื่องที่บันทึกภาพใช้ `12222`

```powershell
ssh -p 2222 root@localhost
```

![เข้า devtools ด้วย SSH](images/lab3-01-25bebf4a.gif)

**วิธีอ่านเทอร์มินัล** ภาพเคลื่อนไหวบันทึกจากการทำแล็บจริงผ่าน SSH คำสั่งอยู่หลัง `#` ของพรอมต์ `root@devtools` ส่วนบรรทัดที่ Git ตอบกลับเป็นผลลัพธ์ คัดลอกเฉพาะคำสั่งจากกรอบโค้ด

ใช้รหัส SSH จาก Week 01 ตอนพิมพ์จะไม่เห็นรหัสบนจอ เมื่อเห็น `root@devtools` ให้ทำทุกขั้นที่เหลือในหน้าต่างเดิม

สร้างโฟลเดอร์ใหม่ ถ้ามี `iris-remote-lab` อยู่แล้ว ให้เลือกชื่อโฟลเดอร์ใหม่และใช้ชื่อนั้นต่อใน LAB 4

```bash
cd /workspace
mkdir iris-remote-lab && cd iris-remote-lab
pwd
```

**ตรวจตำแหน่งก่อน** ต้องเห็น `/workspace/iris-remote-lab` หรือชื่อใหม่ที่คุณเลือก ถ้าขึ้น `File exists` ให้เปลี่ยนชื่อแล้วทำกรอบด้านบนใหม่ก่อนใช้ `git init`

```bash
git init
git branch --show-current
```

![สร้างโฟลเดอร์และเริ่ม Git](images/lab3-02-3e05483c.gif)

**ตรวจผล** มองหาข้อความ `Initialized empty Git repository` และพาธที่ลงท้ายด้วย `iris-remote-lab/.git/` ถ้าเห็น `hint:` ให้อ่านเป็นคำแนะนำของ Git ถ้าชื่อสาขาเริ่มต้นเป็น `master` เราจะเปลี่ยนเป็น `main` ในขั้นต่อไป

<a id="commits"></a>

## 3.2 · เก็บ README และโค้ดเป็น 2 commit · [หน้า 58](../Week02_Git_Slides.html#58)

![กำหนดผู้เขียน แล้วบันทึก README.md และ iris.py แยกกันบนสาขา main](images/overview2.png)

เราจะแยกคำอธิบายโปรเจกต์กับโปรแกรมออกเป็นสอง commit เพื่อย้อนดูได้ว่าไฟล์ไหนเพิ่มเข้ามาเมื่อใด **C1 และ C2** เป็นชื่อเรียกลำดับการบันทึกในแล็บ ส่วน Git จะสร้างรหัสให้เอง

### C1 · บันทึก README แล้วตั้งชื่อสาขา main

ตั้งชื่อและอีเมลตัวอย่างของผู้เขียนเฉพาะโปรเจกต์นี้ แล้วใช้ `--get` อ่านค่ากลับมาตรวจ ข้อมูลนี้จะปรากฏในประวัติ commit การเข้าสู่ระบบ GitHub จะทำตอน push

```bash
git config user.name "ML Student"
git config user.email "student@example.com"
git config --get user.name
git config --get user.email
```

เมื่อเห็น `ML Student` และ `student@example.com` ให้สร้าง README เลือกไฟล์ด้วย `git add` แล้วบันทึกด้วย `git commit` จากนั้นใช้ `git branch -M main` ตั้งชื่อสาขาของโปรเจกต์ใหม่นี้เป็น `main` ถ้าเป็น `main` อยู่แล้ว ให้ข้ามบรรทัดนี้ได้

```bash
echo "# Iris remote lab" > README.md
git add README.md
git commit -m "Start Iris lab"
git log --oneline
git branch -M main
git branch --show-current
```

![บันทึก README แล้วตั้งสาขา main](images/lab3-03-f1a72ce5.gif)

**ตรวจผล** เห็น `Start Iris lab` และสาขา `main` รหัส commit ของแต่ละคนต่างกันได้ ถ้า Git เปิดประวัติเต็มจอให้กด `q`

### C2 · บันทึกโปรแกรมนับกลีบดอก

โปรแกรมนับค่าที่น้อยกว่า 2 จาก 1.4, 1.6 และ 4.5 ลองทายผลก่อนรันในขั้นถัดไป

```bash
echo 'print("Short petals:", sum(x < 2 for x in [1.4, 1.6, 4.5]))' > iris.py
git add iris.py
git commit -m "Count short petals"
git status
git log --oneline
```

![บันทึกเฉพาะ iris.py](images/lab3-04-1eb6372c.gif)

**ตรวจผล** เห็น `Count short petals` และ `working tree clean` ประวัติจะเรียงจากใหม่ไปเก่า บรรทัดแรกเป็น C2 และบรรทัดถัดไปเป็น C1 ทั้งสองยังอยู่ในเครื่อง

<a id="ignore-practice"></a>

## 3.3 · ทดลองว่า .gitignore ทำอะไร · [หน้า 59](../Week02_Git_Slides.html#59)

![C3 เก็บกฎใน .gitignore ส่วนข้อมูลและรายงานทั้งสี่รายการยังอยู่ในเครื่อง](images/overview3.png)

ลองสังเกตไฟล์ชุดเดิมทั้งก่อนและหลังเขียนกฎ เมื่อจบขั้นนี้เราจะตรวจได้ว่า Git ข้ามไฟล์ใดบ้าง และพิสูจน์ว่าเรายังอ่านรายงานได้

### ก่อนเขียนกฎ

ใช้ `>` เก็บผลโปรแกรมลง `report.txt` แล้วสร้างข้อมูลตัวอย่างอีก 3 รายการ ใช้ข้อความจำลองใน `.env` เท่านั้น **ยังไม่ต้อง git add**

ใช้ `git status --short` ดูสถานะแบบย่อ สังเกตว่าไฟล์ใดมี `??` นำหน้า ซึ่งหมายถึง Git ยังไม่ได้ติดตามไฟล์นั้น

```bash
python3 iris.py > report.txt
cat report.txt
mkdir data
echo 1.4 > data/sample.csv
echo demo > debug.log
echo MODE=demo > .env
git status --short
```

![สี่รายการที่ Git ยังไม่ติดตาม](images/lab3-05-5af48d96.gif)

ควรเห็น `Short petals: 2` และ `??` หน้า `.env`, `data/`, `debug.log` และ `report.txt`

<a id="write-rules"></a>

### หลังเขียนกฎ

สร้าง `.gitignore` เพื่อให้ Git ข้ามไฟล์เหล่านี้ กฎ `*.log` ครอบคลุมไฟล์ทุกชื่อที่ลงท้ายด้วย `.log` ใช้ `>` เขียนบรรทัดแรก แล้วใช้ `>>` เพิ่มอีกสามบรรทัดโดยเก็บกฎเดิมไว้

```bash
echo ".env" > .gitignore
echo "data/" >> .gitignore
echo "*.log" >> .gitignore
echo "report.txt" >> .gitignore
cat .gitignore
git status --short
```

![เหลือเพียงไฟล์กฎที่ยังไม่บันทึก](images/lab3-06-0a467735.gif)

**ตรวจผล** เหลือ `?? .gitignore` เพียงรายการเดียว แล้วไฟล์อีก 4 รายการยังอยู่ไหม?

### C3 · บันทึกกฎแล้วตรวจไฟล์ที่ถูกข้าม

บันทึกเฉพาะไฟล์กฎ แล้วเพิ่ม `--ignored` ในคำสั่งดูสถานะแบบย่อ เพื่อให้ Git แสดงรายการที่ข้ามด้วยเครื่องหมาย `!!` จากนั้นเปิดรายงานอีกครั้ง

```bash
git add .gitignore
git commit -m "Ignore local data and generated reports"
git status --ignored --short
cat report.txt
```

![Git แสดงเครื่องหมายสองตัวหน้าไฟล์ที่ถูกข้าม และยังเปิดรายงานได้](images/lab3-07-492e3dd4.gif)

`!!` หมายถึง Git ข้ามรายการนั้นตามกฎ ยังอ่าน `report.txt` ได้ผล `Short petals: 2` เพราะ `.gitignore` ไม่ได้ลบไฟล์ และกฎจะไม่หยุดติดตามไฟล์ที่เคยบันทึกไว้แล้วโดยอัตโนมัติ

<a id="remote"></a>

## 3.4 · ตั้งชื่อปลายทางว่า origin · [หน้า 61](../Week02_Git_Slides.html#61)

ใน LAB 2 คำสั่ง `git clone` ตั้งชื่อปลายทางให้แล้ว แต่ครั้งนี้เราเริ่มด้วย `git init` จึงต้องใช้ `git remote add` ตั้งชื่อ `origin` ให้ URL ของเราเอง ส่วน `git remote -v` ใช้ตรวจชื่อและ URL ที่บันทึกไว้

ใช้ HTTPS URL ที่บันทึกไว้ในขั้น **Pre-setup** หรือกลับไปคัดลอกจากหน้า **Quick setup** อีกครั้ง ใน SSH ให้พิมพ์ `git remote add origin` เว้นวรรคแล้ววาง URL กด Enter จากนั้นตรวจด้วย `git remote -v`

**ตัวอย่าง** `ml-student` เป็นชื่อสมมติ เปลี่ยน URL ทั้งเส้นเป็นของคุณก่อนรัน

```bash
git remote add origin https://github.com/ml-student/iris-remote-lab.git
git remote -v
```

![ตรวจปลายทาง fetch และ push](images/lab3-08-c48fe235.gif)

ตรวจว่าทั้ง `(fetch)` และ `(push)` ชี้ไปยังบัญชีและชื่อ repo ของคุณ ถ้าผิดให้หยุดก่อนส่ง ตอนนี้ GitHub ยังว่างอยู่

<a id="push"></a>

## 3.5 · ส่ง main ขึ้น GitHub ครั้งแรก · [หน้า 61](../Week02_Git_Slides.html#61)

ส่งประวัติของสาขา `main` ไปยัง `origin` โดยใช้ `-u` ในครั้งแรกเพื่อให้ Git จำว่าสาขานี้ติดตาม `origin/main` ต่อไปเราจึงใช้ `git status` ตรวจได้ว่าทั้งสองสาขาตรงกันหรือไม่

```bash
git push -u origin main
```

ถ้า Git ถาม **Username** ให้ใส่ชื่อบัญชี GitHub เมื่อถาม **Password** ให้วาง PAT แล้วกด Enter ตัวอักษรจะไม่ปรากฏบนจอ ถ้าระบบจำบัญชีไว้อาจไม่ถามอีก ห้ามใส่ PAT ในคำสั่ง URL หรือภาพส่งงาน

![ส่ง main ขึ้น GitHub และตรวจข้อความ new branch](images/lab3-09-5c6c1f58.gif)

**ตรวจผลในเทอร์มินัล** เมื่อเห็น `[new branch] main -> main` แสดงว่า Git สร้างสาขา `main` ที่ปลายทางแล้ว

### เปิด GitHub ดูว่าไฟล์ไหนขึ้นไปจริง

**1. ดูไฟล์** กลับไปที่หน้า **Quick setup** ของคุณแล้วรีเฟรช เปิด **Code** และเลือกสาขา `main` ในรอบสาธิตจะเห็นเพียง `.gitignore`, `README.md` และ `iris.py` ลองสังเกตว่าไฟล์กฎขึ้นไปด้วย แต่ `report.txt` ไม่อยู่ในรายการ

![หน้า Code หลัง push จริง มี 3 ไฟล์และปุ่ม 3 Commits](images/github-code-3b8e10e0.png)

**2. ดูประวัติ** กด **3 Commits** เหนือตารางไฟล์ จะเห็น **C3 → C2 → C1** เรียงจากใหม่ไปเก่า จดรหัสข้าง `Ignore local data and generated reports` ไว้เทียบกับผลในเครื่องด้านล่าง

![ประวัติ 3 commit บน GitHub จากรอบสาธิต รหัสล่าสุด e4a647a](images/github-commits-40e4e182.png)

ภาพทั้งสองมาจาก repository สาธิตจริง รหัสล่าสุดในภาพคือ `e4a647a` ให้เทียบรหัสจาก GitHub ของคุณกับรหัสใน devtools ของคุณเอง

<a id="verify"></a>

## พิสูจน์หลัง push · ไฟล์ไหนอยู่ที่ไหน · [หน้า 62](../Week02_Git_Slides.html#62)

```bash
git status
git log --oneline
git status --ignored --short
```

![ตรวจสถานะ ประวัติ 3 commit และ 4 รายการที่ Git ข้ามใน devtools](images/lab3-10-792402a6.gif)

| ตรวจอะไร | ผลที่ควรเห็น |
|---|---|
| `git status` | `up to date with 'origin/main'` และ `working tree clean` |
| `git log --oneline` | มี 3 commit จดรหัสบรรทัดแรกไว้ |
| `git status --ignored --short` | `!! .env`, `!! data/`, `!! debug.log`, `!! report.txt` ยังอยู่ในเครื่อง |

**เทียบสองฝั่ง** ในโฟลเดอร์งานมี 7 รายการ ไม่นับโฟลเดอร์ระบบ `.git` แต่บน GitHub มี 3 ไฟล์ที่บันทึกไว้ในประวัติ ส่วนอีก 4 รายการที่มี `!!` ยังอยู่ในเครื่อง

![สรุปผลจาก devtools และ GitHub เทียบรายการที่ส่งกับรายการที่ Git ข้าม](images/devtools-vs-github-afd7222f.png)

**ผ่านเมื่อ** รหัสที่จดจาก GitHub ตรงกับรหัสบรรทัดแรกของ `git log --oneline` มีครบ 3 commit และหน้า **Code** แสดงเฉพาะ 3 ไฟล์ตามภาพ

### ถ้าผลไม่ตรง ให้ตรวจจุดไหน

- `403` ตรวจ URL ของ `origin` และสิทธิ์เขียนของ PAT สำหรับ repo นี้
- `rejected (fetch first)` ตรวจว่าปลายทางว่าง หากมีประวัติอยู่แล้วให้ใช้ repo ว่างใหม่เพื่อรักษางานเดิม
- ถ้าไฟล์ที่ต้องการข้ามปรากฏบน GitHub ให้ตรวจว่าเคยเพิ่มไฟล์ก่อนเขียนกฎหรือไม่ การเพิ่มกฎภายหลังไม่ลบไฟล์ออกจากประวัติเดิม

เก็บโฟลเดอร์ `/workspace/iris-remote-lab` ไว้บนสาขา `main` สำหรับ [LAB 4 →](../03_LAB4/README.md)
