# LAB 3 · จากเครื่องเราสู่ GitHub

[Week 02](../README.md) · [สไลด์หน้า 49](../Week02_Git_Slides.html#49)

**เป้าหมาย** สร้างโปรเจกต์ใน devtools บันทึก 3 commit ใช้ `.gitignore` เลือกไฟล์ที่เก็บไว้ในเครื่อง แล้วส่งสาขา `main` ขึ้น Private repository บน GitHub

[3.1 เริ่มโปรเจกต์](#start) · [3.2 สร้างสอง commit](#commits) · [3.3 ทดลอง .gitignore](#ignore-practice) · [3.4 เชื่อม GitHub](#github) · [3.5 ส่งและตรวจงาน](#push)

ทำทั้ง 5 ส่วนต่อกันในหน้าต่าง SSH เดิม เตรียม PAT จาก [LAB 2](../01_LAB2/README.md#pat) สำหรับขั้นส่งงาน

<a id="start"></a>

## LAB 3.1 · เข้า devtools แล้วสร้างโปรเจกต์ · [หน้า 58](../Week02_Git_Slides.html#58)

เปิด devtools ตาม Week 01 จากนั้นเปิด **Windows PowerShell** แล้วพิมพ์

![เข้า devtools ด้วย SSH](images/lab3-01.gif)

```powershell
ssh -p 2222 root@localhost
```

กรอกรหัส SSH จาก Week 01 ขณะพิมพ์จะไม่เห็นรหัสบนจอ เมื่อเห็น `root@devtools` ให้ทำขั้นถัดไปในหน้าต่างเดิม

> พิมพ์เฉพาะคำสั่งในกรอบโค้ด ส่วน `root@devtools:~#` คือข้อความที่เทอร์มินัลแสดงเมื่อพร้อมรับคำสั่ง

### 1. สร้างโฟลเดอร์ใหม่ใน devtools

ถ้ามีโฟลเดอร์ `iris-remote-lab` อยู่แล้ว ให้ใช้ชื่อใหม่ทั้งตอนสร้างและตอนเข้าโฟลเดอร์ เพื่อเก็บงานเดิมไว้

![1. สร้างโฟลเดอร์ใหม่ใน devtools](images/lab3-02.gif)

```bash
cd /workspace
mkdir iris-remote-lab
cd iris-remote-lab
pwd
git init
git branch --show-current
```

ถ้าเห็นบรรทัดสีเหลืองที่ขึ้นต้นด้วย `hint:` หลัง `git init` ให้ข้ามได้ เป็นคำแนะนำจาก Git

ดูผล `pwd` ให้เป็น `/workspace/iris-remote-lab` จากนั้นดูชื่อสาขาปัจจุบัน ในตัวอย่างคือ `master` ถ้าได้ `main` ก็ทำขั้นต่อไปได้

<a id="commits"></a>

## LAB 3.2 · บันทึก README และโค้ด Iris · [หน้า 58](../Week02_Git_Slides.html#58)

หลังเข้าโฟลเดอร์จะเห็น `root@devtools:/workspace/iris-remote-lab#` รหัส commit ของคุณอาจต่างจากภาพ ถ้า Git เปิดประวัติเต็มจอ ให้กด `q` เพื่อกลับมาพิมพ์คำสั่ง

### 2. C1 · บันทึก README แล้วตั้งชื่อสาขา

สองบรรทัดแรกตั้งชื่อและอีเมลผู้ทำ commit สำหรับโปรเจกต์นี้ เปลี่ยนเป็นของคุณได้ ถ้าอยู่บน `main` แล้วให้ข้ามบรรทัด `git branch -m main`

![2. C1 · บันทึก README แล้วตั้งชื่อสาขา](images/lab3-03.gif)

```bash
git config user.name "ML Student"
git config user.email "student@example.com"
echo "# Iris remote lab" > README.md
git add README.md
git commit -m "Start Iris lab"
git log --oneline
git branch -m main
git branch --show-current
```

ควรเห็น commit `Start Iris lab` และชื่อสาขา `main`

### 3. C2 · บันทึกเฉพาะโค้ด Iris

สร้างโปรแกรมนับดอกไม้ที่มีกลีบสั้นกว่า 2 แล้วเก็บไฟล์ `iris.py` ไว้ใน Git

![3. C2 · บันทึกเฉพาะโค้ด Iris](images/lab3-04.gif)

```bash
echo 'print("Short petals:", sum(x < 2 for x in [1.4, 1.6, 4.5]))' > iris.py
git add iris.py
git commit -m "Count short petals"
git status
```

เมื่อเห็น `working tree clean` แสดงว่าไม่มีงานค้างให้บันทึก

<a id="ignore-practice"></a>

## LAB 3.3 · ทดลอง .gitignore แล้วบันทึกกฎ · [หน้า 59](../Week02_Git_Slides.html#59)

### 4. ก่อนเขียน .gitignore

รันโปรแกรมแล้วใช้ `>` เก็บผลลงไฟล์ สร้างข้อมูลจำลองอีก 3 รายการ จากนั้นดูว่า Git เห็นอะไรบ้าง **ยังไม่ต้อง git add**

![ตรวจไฟล์ก่อนเขียนกฎ](images/lab3-05.gif)

```bash
python3 iris.py > report.txt
cat report.txt
mkdir data
echo 1.4 > data/sample.csv
echo demo > debug.log
echo MODE=demo > .env
git status
```

ใต้ `Untracked files` มี 4 รายการ ได้แก่ `.env`, `data/`, `debug.log` และ `report.txt` ทั้งหมดยังอยู่เฉพาะในเครื่อง

<a id="write-rules"></a>

### 5. เขียน .gitignore แล้วดูผลอีกครั้ง

สร้าง `.gitignore` ตามตัวอย่าง แล้วรัน `git status` อีกครั้ง

![5. เขียน .gitignore แล้วดูผลอีกครั้ง](images/lab3-06.gif)

```bash
printf "%s\n" ".env" "data/" "*.log" "report.txt" > .gitignore
cat .gitignore
git status
```

เทียบกับขั้นก่อน ใต้ `Untracked files` ควรเหลือเพียง `.gitignore`

### 6. C3 · บันทึกกฎแล้วเปิดรายงาน

เพิ่มเฉพาะไฟล์กฎและบันทึก commit ที่สาม

![6. C3 · บันทึกกฎแล้วเปิดรายงาน](images/lab3-07.gif)

```bash
git add .gitignore
git commit -m "Ignore local data and generated reports"
git status
cat report.txt
```

ตรวจว่า `git status` แสดง `working tree clean` และ `cat report.txt` ยังแสดง `Short petals: 2`

<a id="github"></a>

## LAB 3.4 · สร้าง Private repository แล้วเชื่อมกับโปรเจกต์ · [หน้า 60–61](../Week02_Git_Slides.html#60)

1. เปิด [New repository](https://github.com/new) เลือกบัญชีของคุณ ตั้งชื่อ `iris-remote-lab` แล้วเลือก **Private**
2. ปิด **Add README** และไม่เพิ่ม .gitignore หรือ License เพราะเรามีประวัติในเครื่องแล้ว
3. กด **Create repository** จากนั้นเลือก **HTTPS** ใน Quick setup แล้วคัดลอก URL เท่านั้น ไม่ต้องรันบล็อกคำสั่งใน Quick setup

### 7. กลับไปที่หน้าต่าง SSH เดิม แล้วตั้งชื่อปลายทางว่า origin

![ตั้งชื่อปลายทางว่า origin](images/lab3-08.gif)

**ก่อนรัน** เปลี่ยน `Tuchsanai` เป็นชื่อเจ้าของ repo ของคุณ หรือใช้ HTTPS URL ที่คัดลอกมาในขั้นก่อนหน้า โค้ดนี้ใช้บัญชีผู้สอนตาม GIF

```bash
git remote add origin https://github.com/Tuchsanai/iris-remote-lab.git
git remote -v
```

ตรวจว่า `origin` ทั้งบรรทัด `(fetch)` และ `(push)` ชี้ไปยัง repo ของคุณก่อนส่งงาน ถ้า URL ไม่ตรง ให้หยุดก่อน push

<a id="push"></a>

## LAB 3.5 · ส่ง main ขึ้น GitHub แล้วตรวจผล · [หน้า 61–62](../Week02_Git_Slides.html#61)

### 8. ส่ง main ครั้งแรก

**ดูผลในคลิป** ตัวอย่างนี้ทดสอบ push ใน devtools ไปยัง `/workspace/tmp.git` จึงไม่มีคำถามเรื่องรหัสผ่าน ตอนทำจริงให้ใช้ URL ของ GitHub จาก LAB 3.4 ต่อได้เลย ไม่ต้องสร้าง `tmp.git`

![ส่ง main ไปยังปลายทางทดสอบ](images/lab3-09.gif)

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

ดูสถานะและประวัติในหน้าต่าง SSH เดิม

![ตรวจผลหลัง push](images/lab3-10.gif)

```bash
git status
git log --oneline
```

- `git status` แสดงว่า `main` ตรงกับ `origin/main` และไม่มีงานค้าง
- `git log --oneline` แสดง 3 commit เรียงจากล่าสุด ให้เทียบรหัสบรรทัดแรกกับ GitHub
- เปิดสาขา `main` บน GitHub ต้องเห็นเพียง `.gitignore`, `README.md` และ `iris.py`

เก็บโฟลเดอร์นี้ไว้สำหรับ [LAB 4 →](../03_LAB4/README.md)
