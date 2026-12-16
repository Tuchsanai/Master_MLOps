# LAB 4 · รับและรวมงานด้วย fetch, merge และ pull

[Week 02](../README.md) · [สไลด์หน้า 63](../Week02_Git_Slides.html#63)

**โจทย์** สลับบทบาทระหว่าง Alice กับ Bob ในหน้าต่าง SSH เดียวกัน ลองส่งงานสองรอบแล้วสังเกตว่า README ของ Bob เปลี่ยนตอนไหน

[4.1 เตรียมทีม](#start) · [4.2 ส่งงานและ fetch](#fetch) · [4.3 รวมด้วย merge](#fast-forward) · [4.4 รับด้วย pull](#pull) · [4.5 แบบฝึกเสริม](#merge)

ทำ 4.1–4.4 ตามลำดับ เตรียมโฟลเดอร์ `/workspace/iris-remote-lab` จาก [LAB 3](../02_LAB3/README.md) ไว้บนสาขา `main` ทุกครั้งที่ push ในแล็บนี้จะส่งไปที่ `hub.git` ใน devtools จึงไม่ต้องใช้ PAT

<a id="start"></a>

## LAB 4.1 · เข้า devtools แล้วเตรียมโฟลเดอร์ของทีม · [หน้า 65](../Week02_Git_Slides.html#65)

เปิด devtools ตาม Week 01 แล้วพิมพ์ใน **Windows PowerShell**

![เข้า devtools ด้วย SSH](images/lab4-00.gif)

```powershell
ssh -p 2222 root@localhost
```

**ตรวจผล** กรอกรหัสผ่านจาก Week 01 เมื่อเห็น `root@devtools:~#` ให้พิมพ์คำสั่งถัดไปในหน้าต่างเดิม คัดลอกเฉพาะคำสั่งในกรอบโค้ด

### 1. สร้าง hub.git แล้วโคลนให้ Alice และ Bob

สร้างโฟลเดอร์ใหม่ใน `/workspace` ถ้ามี `iris-team` อยู่แล้ว ให้ใช้ชื่อใหม่แทน `iris-team` ทุกจุดในแล็บนี้เพื่อเก็บงานเดิมไว้

![สร้าง hub.git แล้วโคลนให้ Alice และ Bob](images/lab4-01.gif)

```bash
cd /workspace
mkdir iris-team
cd iris-team
git clone --bare ../iris-remote-lab hub.git
git clone hub.git alice
git clone hub.git bob
```

**ตรวจผล** เห็น `done.` หลังโคลนแต่ละครั้ง และยังอยู่ใน `/workspace/iris-team`

### 2. ตั้งชื่อผู้เขียนและตรวจปลายทางของ Bob

ตั้งชื่อแยกกันด้วย `git -C alice` และ `git -C bob` โดยอยู่ในโฟลเดอร์ทีมเหมือนเดิม

![ตั้งชื่อผู้เขียนและตรวจปลายทางของ Bob](images/lab4-02.gif)

```bash
git -C alice config user.name Alice
git -C alice config user.email alice@example.com
git -C bob config user.name Bob
git -C bob config user.email bob@example.com
git -C bob remote -v
git -C bob branch -r
```

**ตรวจผล** ทั้ง `(fetch)` และ `(push)` ชี้ไปที่ `/workspace/iris-team/hub.git` และในรายชื่อสาขามี `origin/main`

<a id="fetch"></a>

## LAB 4.2 · Alice ส่งงาน แล้ว Bob ใช้ fetch ดูสิ่งที่เปลี่ยน · [หน้า 65–67](../Week02_Git_Slides.html#65)

### 3. Alice เพิ่มวิธีรันโปรแกรม

เข้าโฟลเดอร์ของ Alice เพิ่มบรรทัด `Run` แล้วส่ง commit แรกของทีม

![Alice เพิ่มวิธีรันโปรแกรม](images/lab4-03.gif)

```bash
cd /workspace/iris-team/alice
echo "Run: python3 iris.py" >> README.md
git add README.md
git commit -m "Document the run command"
git status -sb
git push origin main
```

**ตรวจผล** ก่อนส่งจะเห็น `ahead 1` หลังส่งจะเห็น `main -> main` รหัส commit ของคุณอาจต่างจากภาพ

### 4. Bob ตรวจ README ก่อนและหลัง fetch

เข้าโฟลเดอร์ของ Bob แล้วเทียบผล `cat README.md` ทั้งสองครั้ง ถ้า Git แสดงผลเต็มจอ ให้กด `q` เพื่อกลับมาพิมพ์คำสั่ง

![Bob ตรวจ README ก่อนและหลัง fetch](images/lab4-04.gif)

```bash
cd /workspace/iris-team/bob
git status -sb
cat README.md
git fetch origin
git status -sb
git log --oneline HEAD..origin/main
cat README.md
```

**ตรวจผล** หลัง fetch เห็น `behind 1` และ commit `Document the run command` แต่ไฟล์ของ Bob ยังไม่มีบรรทัด `Run`

### 5. เทียบไฟล์ของ Alice กับไฟล์ของ Bob

อยู่ในโฟลเดอร์ Bob ต่อ ดูบรรทัดที่เพิ่มด้วย `git diff` แล้วเทียบผล `git show` กับ `cat`

![เทียบไฟล์ของ Alice กับไฟล์ของ Bob](images/lab4-05.gif)

```bash
git diff HEAD origin/main -- README.md
git show origin/main:README.md
cat README.md
```

**ตรวจผล** เห็น `+Run: python3 iris.py` ในส่วนต่าง และเห็นบรรทัดนี้เมื่อดูไฟล์จาก `origin/main` แต่ยังไม่เห็นในไฟล์ของ Bob

<a id="fast-forward"></a>

## LAB 4.3 · Bob รวมงานด้วย merge · [หน้า 67](../Week02_Git_Slides.html#67)

### 6. รวมงานที่ fetch มาแล้ว

ใช้ `git merge` ในโฟลเดอร์ Bob จากนั้นเปิด README อีกครั้ง

![รวมงานที่ fetch มาแล้ว](images/lab4-06.gif)

```bash
git merge --ff-only origin/main
cat README.md
git status -sb
git log --oneline --decorate -2
```

**ตรวจผล** เห็น `Fast-forward` และบรรทัด `Run: python3 iris.py` ในไฟล์ของ Bob สถานะไม่มี `behind` แล้ว

<a id="pull"></a>

## LAB 4.4 · รับงานรอบสองด้วย pull · [หน้า 68–69](../Week02_Git_Slides.html#68)

### 7. Alice เพิ่มหน่วยของข้อมูล

กลับไปที่ Alice เพิ่มบรรทัด `Input` แล้วส่งงาน สองคำสั่งสุดท้ายจะกลับมาเปิด README ฝั่ง Bob

![Alice เพิ่มหน่วยของข้อมูล](images/lab4-07.gif)

```bash
cd /workspace/iris-team/alice
echo "Input: petal length in cm" >> README.md
git add README.md
git commit -m "Describe input units"
git push origin main
cd /workspace/iris-team/bob
cat README.md
```

**ตรวจผล** ไฟล์ของ Bob มีบรรทัด `Run` แต่ยังไม่มี `Input`

### 8. Bob รับและรวมงานในครั้งเดียว

รัน `git status --short` ก่อน ถ้าไม่มีรายชื่อไฟล์แสดงขึ้นมา ให้ทำคำสั่งที่เหลือ

![Bob รับและรวมงานในครั้งเดียว](images/lab4-08.gif)

```bash
git status --short
git pull --ff-only origin main
cat README.md
git branch -vv
```

**ตรวจผล** เห็น `[origin/main]` ข้างสาขา `main` และพบทั้งสองบรรทัดนี้ใน README ของ Bob

```text
Run: python3 iris.py
Input: petal length in cm
```

**จบแล็บหลัก** ไปที่ [สรุปหน้า 72](../Week02_Git_Slides.html#72) หรือทำแบบฝึกเสริมต่อในหน้าต่างเดิม

<a id="merge"></a>

## LAB 4.5 · แบบฝึกเสริม · รวมงานเมื่อทั้งสองคนมี commit ใหม่ · [หน้า 70–71](../Week02_Git_Slides.html#70)

### 9. Bob และ Alice เพิ่มคนละไฟล์

ให้ Bob บันทึก `checks.md` ไว้ในเครื่อง จากนั้นให้ Alice บันทึกและส่ง `setup.md` ไปที่ hub.git

![Bob และ Alice เพิ่มคนละไฟล์](images/lab4-09.gif)

```bash
cd /workspace/iris-team/bob
echo "Check the output" > checks.md
git add checks.md
git commit -m "Add output checks"
cd /workspace/iris-team/alice
echo "Use Python 3" > setup.md
git add setup.md
git commit -m "Add setup notes"
git push origin main
cd /workspace/iris-team/bob
```

**ตรวจผล** Alice ส่งงานสำเร็จ และคำสั่งสุดท้ายพากลับมาที่ `/workspace/iris-team/bob`

### 10. Bob ดูกราฟก่อนรวมงาน

ดึงข้อมูลล่าสุดแล้วหาข้อความ `Add output checks` และ `Add setup notes` ในกราฟ

![Bob ดูกราฟก่อนรวมงาน](images/lab4-10.gif)

```bash
git fetch origin
git status -sb
git log --graph --oneline --decorate --all -5
```

**ตรวจผล** เห็น `ahead 1, behind 1` และ commit ใหม่แยกกันสองทาง

### 11. Bob รวมงานแล้วส่งกลับให้ทีม

รวมงานของ Alice เข้ากับงานของ Bob ดูกราฟอีกครั้ง แล้วส่งผลไปที่ hub.git

![Bob รวมงานแล้วส่งกลับให้ทีม](images/lab4-11.gif)

```bash
git merge -m "Merge setup and checks" origin/main
git log --graph --oneline --decorate -5
git push origin main
git status -sb
cat checks.md setup.md
```

**ตรวจผล** กราฟมี `Merge setup and checks` สถานะไม่มี `ahead` หรือ `behind` และอ่านได้ทั้ง `Check the output` กับ `Use Python 3`
