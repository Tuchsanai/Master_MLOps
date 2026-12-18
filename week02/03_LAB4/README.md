# LAB 4 · รับงานจาก GitHub แล้วตรวจผล Iris

[ดูแผนภาพหน้า 61](../Week02_Git_Slides.html#61) · [ดูเรื่องของมินกับพลอยหน้า 62](../Week02_Git_Slides.html#62) · [เปิดแล็บหน้า 63](../Week02_Git_Slides.html#63) · [กลับหน้ารวมแล็บ](../README.md)

มินรันโค้ดนับกลีบดอก Iris ที่สั้นกว่า 2 ซม. พลอยช่วยเขียนผลกับเกณฑ์ไว้ใน README.md บน GitHub เมื่อมินกลับมาอ่านไฟล์ในเครื่อง จะเห็นบรรทัดใหม่ทันทีหรือเปล่า?

![เริ่มจากสามไฟล์ ส่งวิธีรัน รับผล แล้วตรวจเกณฑ์](images/story.png)

ใช้บัญชี GitHub บัญชีเดียว ทำหน้าที่ **มิน** ในหน้าต่าง SSH และ **พลอย** ในเบราว์เซอร์ สลับตามลำดับด้านล่าง v1–v4 คือรุ่นของ README.md ในเรื่อง

<a id="ssh"></a>
## เข้า devtools ผ่าน SSH [หน้า 63](../Week02_Git_Slides.html#63)

เปิด PowerShell บน Windows แล้วเข้าสู่ devtools

```powershell
ssh -p 2222 root@localhost
```

ใช้รหัสผ่านจาก Week 01 ขณะพิมพ์รหัสผ่านจะไม่มีตัวอักษรขึ้นบนจอ เมื่อเข้าได้แล้วรันในหน้าต่างเดิม

```bash
hostname
cd /workspace
pwd
```

ตรวจว่าได้ `devtools` และ `/workspace` เปิด SSH ค้างไว้ แล้วไปเตรียมไฟล์บน Windows

## เตรียมชุดเริ่มต้น [หน้า 64](../Week02_Git_Slides.html#64)

[ดาวน์โหลด iris-starter.zip จาก GitHub](https://github.com/Tuchsanai/Master_MLOps/raw/refs/heads/main/week02/03_LAB4/iris-starter.zip) แล้วแตกไฟล์บน Windows เปิดโฟลเดอร์ `iris-starter` และตรวจว่ามีครบทั้ง 3 ไฟล์

| ไฟล์ | หน้าที่ |
|---|---|
| `README.md` | มีชื่อโครงการอยู่แล้ว เราจะเพิ่มวิธีรัน ผล และเกณฑ์ |
| `iris.py` | อ่านข้อมูลแล้วนับกลีบที่สั้นกว่า 2 ซม. ด้วย Python 3 |
| `petals.csv` | เก็บค่าความยาวกลีบดอก 1.4, 1.6 และ 4.5 ซม. |

<a id="new"></a>
## สร้าง Private repository [หน้า 65](../Week02_Git_Slides.html#65)

1. เปิด [New repository](https://github.com/new) ใช้บัญชีของคุณเป็น Owner ตั้งชื่อ `iris-fetch-pull-demo` ถ้าซ้ำให้เลือกชื่อใหม่และใช้ชื่อนั้นตลอดแล็บ

![กรอกชื่อโปรเจกต์](images/name.png)

2. ที่ Choose visibility เลือก **Private**

![เลือก Private](images/private.png)

3. ปิด Add README เพราะชุดตั้งต้นมีไฟล์นี้อยู่แล้ว คง No .gitignore และ No license ตรวจอีกครั้งแล้วกด **Create repository** ในบัญชีคุณ

![ตรวจตัวเลือกก่อนสร้าง](images/create.png)

<a id="upload"></a>
## อัปโหลดสามไฟล์แล้วคัดลอก URL [หน้า 66](../Week02_Git_Slides.html#66)

เริ่มจาก **iris-fetch-pull-demo** ที่เพิ่งสร้างในบัญชีของคุณ ภาพด้านล่างมาจากการอัปโหลดจริงบน Windows และ GitHub

![ตั้งแต่เลือกไฟล์จนถึง commit แรก](images/upload-v1.gif)

### เลือกไฟล์ให้ถูก

1. ที่ **Quick setup** กด **uploading an existing file**

![ตำแหน่งลิงก์ใน Quick setup](images/quick.png)

2. กด **choose your files** แล้วเข้าโฟลเดอร์ `iris-starter` ที่แตก ZIP แล้ว

![เลือกไฟล์จากเครื่อง](images/upload.png)

![ตรวจชื่อทั้งสามก่อนเลือก](images/pick.png)

3. เมื่อมีเพียงสามไฟล์นี้ ให้คลิกในรายการแล้วกด **Ctrl + A** ตรวจชื่อ `iris.py`, `petals.csv` และ `README.md` ในช่อง File name จากนั้นกด **Open**

![เลือกสามไฟล์ใน Windows](images/select.png)

![ตรวจ File name แล้วกด Open](images/open.png)

ถ้าเปิด File Explorer ไว้แล้ว ให้เลือกสามไฟล์ในโฟลเดอร์เหมือนภาพนี้ กดเมาส์ค้างบนไฟล์ที่เลือก ลากไปยังกรอบ **Drag files here** บน GitHub แล้วปล่อย

![สามไฟล์ที่เลือกจริงใน File Explorer](images/explorer.png)

### ตรวจแล้วบันทึก v1

ตรวจว่ามีสามชื่อดังภาพ หากมี `.zip` หรือมี `iris-starter/` นำหน้า ให้กด × ข้างรายการที่ผิดแล้วเลือกไฟล์ใหม่

![รายชื่อที่ GitHub รับแล้ว](images/review.png)

พิมพ์ `Start Iris lab` ในช่องแรก แล้วกด **Commit changes** ครั้งเดียว

![ข้อความและปุ่มบันทึกจริง](images/commit.png)

ตรวจป้าย **Private** สาขา **main** และ **1 Commit** ทั้งสามไฟล์ต้องอยู่หน้าแรกของโปรเจกต์ นี่คือ **v1** ของมิน

![ผลจริงบน GitHub หลังบันทึกรุ่นแรก](images/files.png)

กด **Code → HTTPS** แล้วคัดลอก URL ของบัญชีคุณเอง เพื่อนำไปใช้ในหน้าต่าง SSH

![ปุ่มคัดลอกลิงก์](images/https.png)

<a id="part1"></a>
## 4.1 · มินลองรันโค้ด [หน้า 67](../Week02_Git_Slides.html#67)

กลับมาที่ SSH ใน devtools ใช้ชื่อบัญชีของคุณแทน YOUR_USERNAME หรือแทน URL ตัวอย่างหลัง `git clone` ด้วยลิงก์ที่คัดลอกมา ถ้าถูกถามให้ยืนยันตัวตนเหมือน LAB 2 ใช้บัญชีที่มีสิทธิ์อ่านและเขียน repo นี้ เก็บ token ไว้ในช่องรหัสผ่านเท่านั้น

```bash
cd /workspace
git clone https://github.com/YOUR_USERNAME/iris-fetch-pull-demo.git
cd iris-fetch-pull-demo
cat README.md
python3 iris.py
```

ควรเห็นชื่อ `# Iris remote lab` แล้วได้ `Short petals: 2` จากโปรแกรม หากโฟลเดอร์ชื่อนี้มีอยู่แล้ว ให้ตรวจว่าเป็นงานไหนก่อนดำเนินการ

<a id="part2"></a>
## 4.2 · มินส่งวิธีรัน [หน้า 68](../Week02_Git_Slides.html#68)

หากยังไม่ได้ตั้งชื่อและอีเมลสำหรับ commit ใน repo ใหม่ ให้ใช้ตัวอย่างจาก LAB 3 หรือใช้ชื่อและอีเมลสำหรับเรียนของคุณ

```bash
git config user.name "ML Student"
git config user.email "student@example.com"
```

เพิ่มบรรทัดวิธีรันครั้งเดียว ไฟล์ตั้งต้นมีการขึ้นบรรทัดใหม่ท้ายไฟล์ไว้แล้ว

```bash
echo 'python3 iris.py' >> README.md
git add README.md
git commit -m "Update README"
git push origin main
```

เปิด README.md บน GitHub ตรวจว่ามีบรรทัด `python3 iris.py` แล้ว นี่คือ **v2** จากนี้ไม่แก้ไฟล์ในเครื่องและไม่กด Sync ใน VS Code เพื่อให้เห็นผลแต่ละคำสั่งชัดเจน

<a id="part3"></a>
## 4.3 · พลอยเพิ่มตัวอย่างผล [หน้า 69](../Week02_Git_Slides.html#69)

เปิดหน้าแรกบน GitHub ตรวจว่าเป็น main กดรูปดินสอข้าง README ตรวจบรรทัดสุดท้ายว่าเป็น `python3 iris.py`

![ตำแหน่งรูปดินสอ](images/pencil.png)

ในแท็บ Edit เพิ่มบรรทัดที่สาม `Short petals: 2` ภาพนี้แสดงตำแหน่งแก้ไขในต้นฉบับ ส่วนไฟล์ของคุณต้องมีครบสามบรรทัดตามตัวอย่างด้านล่าง

![ตัวแก้ไขต้นฉบับ](images/edit.png)

```text
# Iris remote lab
python3 iris.py
Short petals: 2
```

กด **Commit changes…** ปุ่มจะเปิดให้กดเมื่อแก้ไขข้อความแล้ว ใส่ข้อความ `Document Iris result` เลือก commit ลง main โดยตรงแล้วยืนยัน ตอนนี้บนเว็บเป็น **v3**

![ตำแหน่งปุ่มก่อนพิมพ์ข้อความใหม่](images/confirm.png)

<a id="part4"></a>
## 4.4 · มินรับมาดูก่อน [หน้า 70](../Week02_Git_Slides.html#70)

กลับไปที่ Terminal เดิม ทำทีละบรรทัดแล้วเทียบกับบนเว็บ

```bash
git fetch origin
git status
cat README.md
```

มองหาคำว่า `behind` ในสถานะ หมายถึง main ยังตามหลัง origin/main หนึ่ง commit แม้จะรับประวัติแล้ว ไฟล์ยังมีเพียงสองบรรทัด

![ไฟล์มินยังเป็น v2 แต่ origin/main และ GitHub เป็น v3](images/after-fetch.png)

**หยุดตรงนี้ก่อน** เก็บภาพผลที่เห็นหลัง fetch แล้วทายว่าจะเกิดอะไรขึ้นเมื่อรวมงาน

<a id="part5"></a>
## 4.5 · มินรวมงาน [หน้า 71](../Week02_Git_Slides.html#71)

```bash
git merge origin/main
cat README.md
git status
```

มองหา `Fast-forward` มินไม่มีงานแยกจากพลอย จึงเลื่อน main ไปที่ v3 ได้ ตอนนี้เห็น `Short petals: 2` ในไฟล์แล้ว และสถานะไม่มี behind

<a id="part6"></a>
## 4.6 · รอบสองใช้ pull [หน้า 72](../Week02_Git_Slides.html#72)

**พลอยบนเว็บ** แก้ไฟล์เดิมเหมือนข้อ 4.3 เพิ่มบรรทัดที่สี่ `Short = petal length < 2 cm` ตั้งข้อความ `Explain short petal rule` แล้ว commit ลง main เป็น **v4**

<a id="pull"></a>
### มินกลับไปยัง SSH [หน้า 73](../Week02_Git_Slides.html#73)

เริ่มจากตรวจสถานะ ถ้ามีไฟล์ค้างหรือมี commit ฝั่งมินที่ยังไม่ส่ง ให้หยุดตรวจงานกับผู้สอนก่อน คำว่า up to date อาจยังปรากฏเพราะ origin/main ยังไม่รู้ข้อมูลรอบใหม่

```bash
git status
git pull --no-rebase origin main
cat README.md
```

คำสั่ง pull รอบนี้ทำสองอย่างตามลำดับ รับงานด้วย fetch แล้วรวมด้วย merge เมื่อเสร็จจะเห็นเกณฑ์ในไฟล์ด้วย

![หลัง pull ทั้งไฟล์และสองสาขาในเครื่องตรงกับ GitHub](images/after-pull.png)

<a id="part7"></a>
## 4.7 · ตรวจผลและส่งงาน [หน้า 74](../Week02_Git_Slides.html#74)

```bash
cat petals.csv
python3 iris.py
cat README.md
git status
```

1. จากข้อมูลตัวอย่าง 1.4 กับ 1.6 สั้นกว่า 2 ซม. ส่วน 4.5 ไม่ผ่านเกณฑ์ โปรแกรมจึงต้องให้ผล `Short petals: 2` ตรงกับเอกสาร
2. ส่งภาพหลัง fetch ในข้อ 4.4 และผลสุดท้ายที่เห็นเอกสารครบสี่บรรทัดพร้อม `working tree clean` ตัดข้อมูลส่วนตัวและข้อมูลเข้าสู่ระบบออก
3. ตอบสั้น ๆ ว่าเหตุใดไฟล์ยังเป็น v2 หลัง fetch และในแต่ละรอบคำสั่งใดทำให้ไฟล์ในเครื่องเปลี่ยน

ถ้าผลไม่ตรง ให้ตรวจว่าอยู่โฟลเดอร์ที่เพิ่งโคลน เปิดสาขา main ของ repo เดียวกันในเบราว์เซอร์ และพลอยกด commit แล้ว ถ้าเจอ conflict หรือมีงานค้างให้เก็บไฟล์ไว้และขอผู้สอนช่วยตรวจ

## เทียบกับผลรันจริง

[ดาวน์โหลดบันทึก SSH](ssh-results.txt) ตัวอย่างนี้ใช้สำเนาจากต้นฉบับใน devtools โดยมี Git remote แยกและโฟลเดอร์ของมินกับพลอยคนละชุด รหัส commit และที่อยู่ remote ของคุณจึงต่างจากตัวอย่างได้

| หลังคำสั่งของมิน | main | origin/main | สิ่งที่เห็นใน README.md |
|---|---|---|---|
| `git fetch origin` | v2 | v3 | 2 บรรทัด ยังไม่มีผล |
| `git merge origin/main` | v3 | v3 | 3 บรรทัด เห็นผลแล้ว |
| `git pull --no-rebase origin main` | v4 | v4 | 4 บรรทัด เห็นเกณฑ์ด้วย |

ก่อนและหลังรับงาน โปรแกรมให้ผล `Short petals: 2` เท่ากัน เพราะแก้เฉพาะเอกสาร ส่วนโค้ดและข้อมูลเหมือนเดิม

แนวทางฝึกสองบทดัดแปลงจาก [DevTools · Two Machines, One Project](https://github.com/Tuchsanai/DevTools/tree/main/01_Version_Control_Git/02_Git_Workflow_and_Remote_Sync/02_LAB_fetch_pull)
