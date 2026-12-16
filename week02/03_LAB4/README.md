# LAB 4 · รับและรวมงานด้วย fetch, merge และ pull

[Week 02](../README.md) · [สไลด์หน้า 63](../Week02_Git_Slides.html#63)

**โจทย์** Alice กับ Bob มีงานรุ่นเดียวกัน เมื่อ Alice ส่ง commit ใหม่ ดูว่าไฟล์ของ Bob เปลี่ยนตอนไหน ทำขั้น 1–8 ให้จบในเทอร์มินัลเดียว ส่วนขั้น 9–11 เป็นแบบฝึกเสริม

ต้องมี `/workspace/iris-remote-lab` จาก [LAB 3](../02_LAB3/README.md) แล็บนี้ใช้ `hub.git` เป็น bare repo ในเครื่อง ทุก push ส่งไปที่โฟลเดอร์นี้ จึงฝึกได้โดยไม่ต้องใช้ PAT

| ชื่อ | ความหมาย |
|---|---|
| `main` | สาขาที่กำลังทำงานในโฟลเดอร์ของเรา |
| `origin` | ชื่อปลายทางที่แต่ละ clone ตั้งไว้ |
| `origin/main` | ตำแหน่งสาขา main ของปลายทางที่ clone นี้รับรู้ล่าสุด |
| `HEAD` | ตำแหน่งที่กำลังใช้งาน ปกติชี้ไปยังสาขาปัจจุบัน |

<a id="start"></a>

## เริ่มใน Windows PowerShell

เปิด devtools ตาม Week 01 แล้วพิมพ์คำสั่งนี้

![เข้า devtools ด้วย SSH](images/lab4-00.gif)

```powershell
ssh -p 2222 root@localhost
```

กรอกรหัส SSH เมื่อระบบถาม แล้วใช้ Bash ในหน้าต่างเดิม หากมีโฟลเดอร์ชื่อเดียวกับแล็บอยู่แล้ว ให้ตรวจงานเดิมก่อนเริ่มรอบใหม่ รหัส commit ของคุณอาจต่างจากตัวอย่าง

### 1. สร้างโฟลเดอร์ของ Alice และ Bob

![สร้างสนามทดลอง](images/lab4-01.gif)

ใช้ประวัติจาก LAB 3 สร้าง bare repo เป็นศูนย์กลางในเครื่อง แล้วโคลนสองครั้ง ทุก push ในแล็บนี้ส่งไปที่ hub.git

```bash
cd /workspace
mkdir iris-team && cd iris-team &&
git clone --bare ../iris-remote-lab hub.git &&
git clone hub.git alice && git clone hub.git bob
```

### 2. แยกผู้เขียนสองคน

![แยกผู้เขียนสองคน](images/lab4-02.gif)

ตรวจว่า origin ของ Bob ชี้ไปที่ hub.git และเห็น origin/main ใช้ชื่อจาก LAB 1 ได้เลย หากยังไม่มีชื่อผู้เขียน ให้ตั้งค่าตามตัวอย่างในคลิปก่อน commit

```bash
git -C bob remote -v
git -C bob branch -r
```

<details><summary>ตั้งชื่อแยกสองคนตามคลิป (ทำเมื่อยังไม่ได้ตั้งค่าหรือต้องการแยกผู้เขียน)</summary>

```bash
git -C alice config user.name Alice
git -C alice config user.email alice@example.com
git -C bob config user.name Bob
git -C bob config user.email bob@example.com
```

</details>

### 3. Alice ส่งงานรอบแรก

![Alice ส่งงานรอบแรก](images/lab4-03.gif)

ดูสถานะก่อน push จะเห็นว่า main นำ origin/main หนึ่ง commit หลัง push ปลายทางมีข้อความใหม่แล้ว

```bash
cd /workspace/iris-team/alice
echo "Run: python3 iris.py" >> README.md
git add README.md
git commit -m "Document the run command"
git status -sb
git push origin main
```

<a id="fetch"></a>

## รอบที่ 1 · ตรวจงานก่อนรวม · [สไลด์หน้า 66](../Week02_Git_Slides.html#66)

### 4. Bob · ดึงข้อมูลก่อน

![Bob · ดึงข้อมูลก่อน](images/lab4-04.gif)

ก่อน fetch สถานะยังอ้างข้อมูลเดิม หลัง fetch ดูว่า origin/main ขยับ แต่เนื้อหาของ README.md ยังเหมือนเดิม

```bash
cd /workspace/iris-team/bob
git status -sb
cat README.md
git fetch origin
git status -sb
git log --oneline HEAD..origin/main
cat README.md
```

**จุดตรวจ** หลัง fetch สถานะเป็น behind 1 แต่ README.md ในเครื่องยังไม่มีบรรทัด Run หากอยู่ในหน้าดูผลของ Git กด `q` เพื่อกลับสู่ Bash

### 5. อ่านก่อนรวม

![อ่านก่อนรวม](images/lab4-05.gif)

ดูส่วนต่างของไฟล์และเปิด README.md จาก origin/main โดยตรง คำสั่งนี้ยังไม่เปลี่ยนไฟล์ในเครื่อง

```bash
git diff HEAD origin/main -- README.md
git show origin/main:README.md
cat README.md
```

### 6. รวมแบบ fast-forward

![รวมแบบ fast-forward](images/lab4-06.gif)

เลื่อน main ไปยัง commit ที่ดึงมาแล้ว ตรวจว่าบรรทัด Run ปรากฏและสถานะไม่ขึ้น behind แล้ว

```bash
git merge --ff-only origin/main
cat README.md
git status -sb
git log --oneline --decorate -2
```

<a id="pull"></a>

## รอบที่ 2 · ให้ pull รับและรวมในครั้งเดียว · [สไลด์หน้า 68](../Week02_Git_Slides.html#68)

### 7. Alice ส่งงานรอบสอง

![Alice ส่งงานรอบสอง](images/lab4-07.gif)

สร้างการเปลี่ยนแปลงใหม่เพื่อให้ Bob ฝึก pull แล้วตรวจว่าไฟล์ฝั่ง Bob ยังไม่มีบรรทัด Input

```bash
cd /workspace/iris-team/alice
echo "Input: petal length in cm" >> README.md
git add README.md
git commit -m "Describe input units"
git push origin main
cd /workspace/iris-team/bob
cat README.md
```

### 8. Bob ใช้ pull

![Bob ใช้ pull](images/lab4-08.gif)

เมื่อไม่มีงานค้าง ให้รับและรวมในคำสั่งเดียว ตรวจว่า README.md มีบรรทัด Input และ main ตรงกับ origin/main

```bash
git status --short
git pull --ff-only origin main
cat README.md
git branch -vv
```

**จบแล็บหลัก** เมื่อ Bob เห็นทั้งสองบรรทัดนี้ใน README.md และสถานะตรงกับ origin/main

```text
Run: python3 iris.py
Input: petal length in cm
```

รอบแรกใช้ fetch เพื่อดูก่อน แล้ว merge จึงเปลี่ยนไฟล์ รอบสองใช้ pull รับและรวมครั้งเดียว ตัวเลือก --ff-only ให้หยุดเมื่อประวัติแยกกัน

<a id="merge"></a>

<details>
<summary>แบบฝึกเสริม · เมื่อทั้งคู่มี commit ใหม่</summary>

## รวมประวัติที่แยกกัน · [สไลด์หน้า 70](../Week02_Git_Slides.html#70)

### 9. งานแยกเป็นสองทาง

![งานแยกเป็นสองทาง](images/lab4-09.gif)

Bob บันทึกไฟล์ของตน ส่วน Alice ส่งอีกไฟล์ขึ้นศูนย์กลาง ทั้งคู่เริ่มจาก commit เดียวกัน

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

### 10. อ่านกราฟก่อนตัดสินใจ

![อ่านกราฟก่อนตัดสินใจ](images/lab4-10.gif)

ครั้งนี้ทั้งสองฝั่งมี commit ของตัวเอง จึงเลื่อน main ไปข้างหน้าอย่างเดียวไม่ได้ ลองชี้ว่าบรรทัดใดเป็นของใคร

```bash
git fetch origin
git status -sb
git log --graph --oneline --decorate --all -5
```

### 11. รวมงานแล้วตรวจผล

![รวมงานแล้วตรวจผล](images/lab4-11.gif)

สองคนเพิ่มคนละไฟล์ Git รวมได้อัตโนมัติ commit ใหม่มีสอง parent ส่งผลลัพธ์ไปที่ hub.git แล้วตรวจทั้งสองไฟล์

```bash
git merge -m "Merge setup and checks" origin/main
git log --graph --oneline --decorate -5
git push origin main
git status -sb
git ls-files
```

### ตรวจผลแบบฝึกเสริม

```bash
git log -1 --format=%P
git status -sb
git -C ../hub.git rev-parse main
git rev-parse HEAD
```

บรรทัดแรกต้องแสดง parent สองค่า รหัสจากสองคำสั่งสุดท้ายต้องตรงกัน ตรวจว่าไฟล์ `checks.md` และ `setup.md` อยู่ครบ

หากเกิด conflict ให้เปิด `git status` และตกลงกับทีมว่าจะเก็บเนื้อหาใด แก้ไฟล์และเอาเครื่องหมาย conflict ออก แล้วใช้ `git add <ไฟล์>` และ `git commit` หากต้องการยกเลิกการ merge ที่ยังค้างอยู่ ใช้ `git merge --abort`

</details>

### คำถามท้ายแล็บ · [สรุปหน้า 72](../Week02_Git_Slides.html#72)

1. ทำไมก่อน fetch คำสั่ง git status จึงอาจบอกว่าตรงกันทั้งที่ Alice ส่งงานใหม่แล้ว
2. หลัง fetch จะดู README.md ของปลายทางโดยไม่เปลี่ยนไฟล์ในเครื่องได้อย่างไร
3. (เสริม) เหตุใดรอบที่สามจึงใช้ --ff-only ไม่ได้ แต่ merge สำเร็จโดยไม่เกิด conflict

<details><summary>เฉลย</summary>

git status เปรียบเทียบกับข้อมูลที่เครื่องจำไว้ ใช้ `git show origin/main:README.md` อ่านไฟล์หลัง fetch ได้โดยไม่ต้องเปลี่ยนสาขา รอบสุดท้ายทั้งสองคนมี commit ใหม่จึงเลื่อน main ตรง ๆ ไม่ได้ แต่เพิ่มคนละไฟล์ Git จึงรวมได้อัตโนมัติ

</details>
