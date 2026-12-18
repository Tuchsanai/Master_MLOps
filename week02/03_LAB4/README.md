# LAB 4 · รับงานจาก GitHub แล้วตรวจผล Iris

[ดูแผนภาพหน้า 61](../Week02_Git_Slides.html#61) · [ดูเรื่องของมินกับพลอยหน้า 62](../Week02_Git_Slides.html#62) · [เปิดแล็บหน้า 63](../Week02_Git_Slides.html#63) · [กลับหน้ารวมแล็บ](../README.md)

มินกับพลอยใช้ **Iris-demo** ร่วมกันบน GitHub มีสาขาเดียวคือ `main` มินลอง KNN ด้วยกลีบเลี้ยง 2 ค่า ทายถูก 7 จาก 9 ตัวอย่าง พลอยจึงแก้ iris.py ให้ใช้กลีบดอกเพิ่มอีก 2 ค่า แล้วส่งโค้ดกับผลให้มินลองซ้ำ

| หน้าต่าง | โฟลเดอร์หลัง clone | งาน |
| --- | --- | --- |
| SSH 1 · มิน | `/workspace/min/Iris-demo` | ฝึกโมเดล จดชื่อโมเดลและพารามิเตอร์ แล้วรับงานของพลอย |
| SSH 2 · พลอย | `/workspace/ploy/Iris-demo` | ลองเพิ่มตัวแปร ส่งโค้ดและผล แล้วจดวิธีแบ่งข้อมูล |

**ทำคนเดียว** ใช้ GitHub บัญชีเดียว เปิด PowerShell สองหน้าต่างเพื่อจำลองสองเครื่อง ทำทีละบทตามลำดับ ทั้งสองหน้าต่างใช้ devtools เดียวกัน จึงต้องแยกโฟลเดอร์

**ทำเป็นคู่** มินสร้าง Private repo แล้วเชิญพลอยเป็น collaborator ที่ Settings → Collaborators → Add people พลอยรับคำเชิญก่อน clone ใช้บัญชีของตัวเองและ URL ของมิน ห้ามส่งรหัสผ่านหรือ token ให้กัน

v1–v4 คือรุ่นของโปรเจกต์ ในเรื่อง ทั้งคู่ทำงานบน main ผลัดกัน push เพื่อให้ประวัติต่อกัน

## เรื่องของมินกับพลอยใน 9 ฉาก

หน้า 62 กด **ดูแผนภาพ** แล้วเลือกแถวเพื่อเปิดฉากนั้น เปรียบเทียบผลรันของมินในฉาก 6 กับฉาก 7

| ภาพ | ใครทำอะไร |
| --- | --- |
| ![มิน สามไฟล์](images/iris-scene-1.png) | **[1 · มิน · สามไฟล์](../Week02_Git_Slides.html#63)**　GitHub · Private<br>“มินมี Iris-demo อยู่บน GitHub แล้ว”<br>มีสาขาเดียวคือ main ที่ v1 เลือกดูเนื้อหาแต่ละไฟล์<br> |
| ![มิน มิน clone](images/min-dir.png) | **[2 · มิน · มิน clone](../Week02_Git_Slides.html#67)**　PowerShell → SSH · devtools<br>“เริ่มจากกลีบเลี้ยงสองค่าก่อน”<br>แทน OWNER ด้วยชื่อบัญชีของมิน แล้วลองรัน KNN<br>Accuracy: 77.8%　·　ทายถูก 7 จาก 9 ตัวอย่าง |
| ![มิน push](images/iris-scene-3.png) | **[3 · มิน · push](../Week02_Git_Slides.html#68)**　devtools · /workspace/min/Iris-demo<br>“รอบนี้ใช้ KNN กับเพื่อนบ้าน 3 ตัว”<br>มินจดชื่อโมเดลกับค่า n_neighbors ที่ใช้จริง แล้วส่ง README.md ให้พลอย<br>มินให้พลอยเข้าถึง repo นี้ได้ พลอยจึงโคลน v2 ไปลองรันได้ |
| ![พลอย พลอย clone](images/ploy-dir.png) | **[4 · พลอย · พลอย clone](../Week02_Git_Slides.html#69)**　PowerShell → SSH · devtools<br>“ขอลองรันโค้ดของมินก่อน”<br>พลอยเปิด SSH หน้าต่างที่สอง ใช้ URL เดียวกับมิน<br>ได้ 77.8% เท่ามิน ลองเพิ่มความยาวและความกว้างกลีบดอกดีไหม? |
| ![พลอย แก้โค้ด](images/ploy-result.png) | **[5 · พลอย · แก้โค้ด](../Week02_Git_Slides.html#69)**　devtools · /workspace/ploy/Iris-demo<br>“เพิ่มกลีบดอกแล้ว ทายถูกอีกสองตัว!”<br>พลอยแก้ iris.py จากที่เลือกสองคอลัมน์เป็น X = df ใช้ทั้ง 4 ค่า คง k = 3 และชุดทดสอบเดิม<br>พลอยได้ 9/9 แล้วส่งทั้งโค้ดและผลเป็น v3 |
| ![มิน fetch](images/iris-scene-5.png) | **[6 · มิน · fetch](../Week02_Git_Slides.html#70)**　devtools · /workspace/min/Iris-demo<br>“พลอยได้ 100% ทำไมฉันยังได้ 77.8%?”<br>มินรับประวัติแล้วลองรันในโฟลเดอร์ของตัวเอง<br>origin/main เป็น v3 แต่ main กับ iris.py ยังอยู่ v2 จึงใช้เพียง 2 ค่า |
| ![มิน merge](images/iris-scene-6.png) | **[7 · มิน · merge](../Week02_Git_Slides.html#71)**　devtools · /workspace/min/Iris-demo<br>“ตอนนี้ฉันได้ผลเท่าพลอยแล้ว!”<br>มินรวม origin/main เข้า main แบบ Fast-forward แล้วรันโค้ดใหม่<br>iris.py ใช้ 4 ค่าแล้ว ทายถูก 9/9 ในชุดทดสอบเดิม |
| ![พลอย ชุดทดสอบ](images/ploy-rule.png) | **[8 · พลอย · ชุดทดสอบ](../Week02_Git_Slides.html#72)**　devtools · /workspace/ploy/Iris-demo<br>“เราทดสอบกับข้อมูลกี่แถวนะ?”<br>พลอยกลับหน้าต่างเดิม จดชื่อโมเดลและขนาดชุดฝึกกับชุดทดสอบ<br>พลอยส่ง v4 ขึ้น GitHub ส่วนไฟล์ของมินยังเป็น v3 |
| ![มิน pull](images/iris-scene-8.png) | **[9 · มิน · pull](../Week02_Git_Slides.html#73)**　devtools · /workspace/min/Iris-demo<br>“รอบนี้ pull แล้วคะแนนจะเปลี่ยนไหม?”<br>มินใช้ pull แบบ --no-rebase เพื่อ fetch แล้ว merge ก่อนทดสอบซ้ำ<br>ยังได้ 100.0% เพราะ v4 แก้แค่ README.md ลองดูว่าบรรทัดไหนเพิ่มมา |

<a id="ssh"></a>
## เข้า devtools ผ่าน SSH [หน้า 63](../Week02_Git_Slides.html#63)

มินเปิด PowerShell หน้าต่างที่ 1 บน Windows แล้วเข้าสู่ devtools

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
| `README.md` | มีชื่อโครงการอยู่แล้ว เราจะจดค่าโมเดล ผล และขนาดชุดทดสอบ |
| `iris.py` | ฝึก KNN ด้วย pandas และ scikit-learn ใน devtools เพื่อทำนายสายพันธุ์ |
| `petals.csv` | ข้อมูล Iris 30 แถว 6 คอลัมน์ อ่านจากโฟลเดอร์ที่รันโปรแกรม |

<a id="new"></a>
## สร้าง Private repository [หน้า 65](../Week02_Git_Slides.html#65)

ภาพหน้าจอจริงใช้ชื่อเดิม `iris-fetch-pull-demo` ให้ตั้งชื่อ **Iris-demo** และใช้ URL ของคุณทั้งสองหน้าต่าง

ดูภาพรวมตั้งแต่สร้างโปรเจกต์จนถึงคัดลอกลิงก์ HTTPS กรอบสีส้มชี้ตำแหน่งที่ต้องใช้ คลิกภาพแต่ละขั้นด้านล่างเพื่อดูขนาดจริง

![สร้าง Private repository อัปโหลดสามไฟล์ ตรวจ commit แรก และคัดลอก HTTPS](images/upload-v1.gif)

1. เปิด [New repository](https://github.com/new) ใช้บัญชีของคุณเป็น Owner ตั้งชื่อ `Iris-demo` ถ้าชื่อซ้ำ ให้เลือกชื่อใหม่แล้วเปลี่ยนชื่อใน URL และคำสั่ง cd ให้ตรงกัน

![กรอกชื่อโปรเจกต์](images/name.png)

2. ที่ Choose visibility เลือก **Private**

![เลือก Private](images/private.png)

3. ปิด Add README เพราะชุดตั้งต้นมีไฟล์นี้อยู่แล้ว คง No .gitignore และ No license ตรวจอีกครั้งแล้วกด **Create repository** ในบัญชีคุณ

![ตรวจตัวเลือกก่อนสร้าง](images/create.png)

<a id="upload"></a>
## อัปโหลดสามไฟล์แล้วคัดลอก URL [หน้า 66](../Week02_Git_Slides.html#66)

เริ่มจาก **Iris-demo** ที่เพิ่งสร้างในบัญชีของคุณ ภาพด้านล่างมาจากการอัปโหลดจริงบน Windows และ GitHub

### เลือกไฟล์ให้ถูก

1. ที่ **Quick setup** กด **uploading an existing file**

![ตำแหน่งลิงก์ใน Quick setup](images/quick.png)

2. กด **choose your files** แล้วเข้าโฟลเดอร์ `iris-starter` ที่แตก ZIP แล้ว

![เลือกไฟล์จากเครื่อง](images/upload.png)

![ตรวจชื่อทั้งสามก่อนเลือก](images/pick.png)

3. เมื่อมีเพียงสามไฟล์นี้ ให้คลิกในรายการแล้วกด **Ctrl + A** ตรวจชื่อ `iris.py`, `petals.csv` และ `README.md` ในช่อง File name จากนั้นกด **Open**

![เลือกสามไฟล์ใน Windows](images/select.png)

ถ้าเปิด File Explorer ไว้แล้ว ให้เลือกสามไฟล์ในโฟลเดอร์ iris-starter กดเมาส์ค้างบนไฟล์ที่เลือก ลากไปยังกรอบ **Drag files here** บน GitHub แล้วปล่อย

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
## 4.1 · มินสร้างโฟลเดอร์และโคลน v1 [หน้า 67](../Week02_Git_Slides.html#67)

เริ่มในหน้าต่างที่ 1 ที่ `/workspace` ทั้งคู่แทน `OWNER` ด้วยชื่อบัญชี GitHub ของมิน หรือใช้ URL จากหน้า 66 ยืนยันตัวตนตาม LAB 2 ถ้าโฟลเดอร์มีอยู่แล้วให้ตรวจงานเดิมก่อน อย่าโคลนทับ


```bash
mkdir min
cd min
git clone https://github.com/OWNER/Iris-demo.git
cd Iris-demo
pwd
cat README.md
python3 iris.py
```

ตรวจว่า `pwd` ได้ `/workspace/min/Iris-demo` และ README.md มีเพียง `# Iris-demo` ผลที่คาดคือ `Accuracy: 77.8%`

### โมเดลทายอะไร

เราเลือกข้อมูลจาก `sklearn.datasets.load_iris()` ทุก 5 แถว เริ่มที่แถวแรกของแต่ละสายพันธุ์ ได้ setosa, versicolor และ virginica อย่างละ 10 ตัวอย่าง

| คอลัมน์ | ใช้ทำอะไร |
| --- | --- |
| `sample_id` | ลำดับแถวในชุดเดิม เริ่มที่ 1 ใช้ระบุตัวอย่าง |
| `species` | สายพันธุ์ที่ต้องทำนาย |
| `sepal_length_cm`, `sepal_width_cm` | ความยาวและความกว้างของกลีบเลี้ยง |
| `petal_length_cm`, `petal_width_cm` | ความยาวและความกว้างของกลีบดอก |

[เปิด iris.py](iris-starter/iris.py) · [ดูข้อมูล 30 แถว](iris-starter/petals.csv)

มินใช้เพียงสองค่าของกลีบเลี้ยง แบ่งข้อมูลเป็นชุดฝึก 21 แถวกับชุดทดสอบ 9 แถวด้วย `random_state=42` ทั้งสองคนจึงได้ชุดเดียวกัน KNN ดูตัวอย่างฝึกที่ใกล้ที่สุด 3 ตัวเพื่อทายสายพันธุ์ มินทายถูก 7 จาก 9 ตัวอย่าง

<a id="part2"></a>
## 4.2 · มินบันทึกชื่อโมเดลและพารามิเตอร์เป็น v2 [หน้า 68](../Week02_Git_Slides.html#68)

มินใช้ `KNeighborsClassifier(n_neighbors=3)` ใน iris.py จึงจด `KNN (n_neighbors=3)` ให้พลอยตรวจซ้ำ ค่า 3 กำหนดก่อนฝึกและยังไม่ได้เปรียบเทียบกับค่าอื่น

ใช้หน้าต่างมิน ตั้งชื่อและอีเมลสำหรับสำเนานี้ แล้วบันทึกค่าที่ใช้จริงครั้งเดียว

```bash
git config user.name "Min"
git config user.email "min@example.com"
echo 'KNN (n_neighbors=3)' >> README.md
git add README.md
git commit -m "Record KNN parameters"
git push origin main
```

ตรวจใน GitHub ว่า README.md มีบรรทัดที่สอง `KNN (n_neighbors=3)` แล้วเปิดหน้าต่างมินค้างไว้

<a id="part3"></a>
## 4.3 · พลอยโคลน v2 แก้โค้ดแล้วส่ง v3 [หน้า 69](../Week02_Git_Slides.html#69)

เปิด PowerShell **หน้าต่างที่ 2** แล้วเข้า devtools
```powershell
ssh -p 2222 root@localhost
```

พลอยสร้างโฟลเดอร์ข้าง ๆ min และใช้ URL เดียวกับมิน

```bash
cd /workspace
mkdir ploy
cd ploy
git clone https://github.com/OWNER/Iris-demo.git
cd Iris-demo
pwd
cat README.md
python3 iris.py
```

ตรวจว่าอยู่ที่ `/workspace/ploy/Iris-demo` เห็น `KNN (n_neighbors=3)` ตรงกับ iris.py และได้ผลตรงกันก่อนบันทึก ถ้าได้ค่าต่างกันให้ตรวจไฟล์และเวอร์ชันที่โคลนมา

```bash
git config user.name "Ploy"
git config user.email "ploy@example.com"
```

### พลอยลองเพิ่มตัวแปรใน iris.py

เริ่มจากผล 77.8% เหมือนมิน พลอยเปลี่ยนแค่บรรทัดที่เลือกตัวแปรใน `iris.py` จาก `X = df[["sepal_length_cm", "sepal_width_cm"]]` เป็น `X = df` ตอนนี้โปรแกรมแยก ID กับคำตอบ species ออกแล้ว จึงเหลือเฉพาะค่าที่วัดได้สี่ช่อง

ใช้คำสั่งด้านล่างแทนการแก้ด้วยมือได้ใน devtools บรรทัดแรกแก้เฉพาะบรรทัดที่ขึ้นต้นด้วย `X = ` ของไฟล์ตัวอย่าง

```bash
sed -i 's/^X = .*/X = df/' iris.py
python3 iris.py
```

ผลที่ได้คือ `Accuracy: 100.0%` หรือถูก 9 จาก 9 บนชุดเดิม โดยยังใช้ k = 3 และ random_state = 42 ผลจากตัวอย่างเพียง 9 แถวนี้ยังสรุปไม่ได้ว่าโมเดลจะทายถูกทุกครั้งกับข้อมูลใหม่

บันทึกผลจริงแล้วส่ง **ทั้งสองไฟล์** ใน commit เดียว

```bash
echo 'Accuracy: 100.0%' >> README.md
git add iris.py README.md
git commit -m "Add petal features"
git push origin main
```

<a id="part4"></a>
## 4.4 · มิน fetch [หน้า 70](../Week02_Git_Slides.html#70)

กลับหน้าต่างที่ 1 ตรวจว่ามี `min` ใน path

```bash
pwd
git fetch origin
git status
cat README.md
python3 iris.py
```

`origin/main` เป็น v3 แต่ `main` และไฟล์ยังอยู่ v2 สังเกตคำว่า `behind` และ README ที่มีเพียงสองบรรทัด ลองดูผลที่มินรัน ยังได้ 77.8% เพราะ iris.py ในโฟลเดอร์ยังเป็นโค้ดเดิม เก็บภาพก่อนทำขั้นถัดไป

<a id="part5"></a>
## 4.5 · มิน merge [หน้า 71](../Week02_Git_Slides.html#71)

```bash
git merge origin/main
cat README.md
git status
python3 iris.py
```

เมื่อเห็น `Fast-forward` และผล Accuracy ในบรรทัดที่สาม แสดงว่า main มาถึง v3 แล้ว มินรันโค้ดที่ใช้ 4 ค่าได้ 100.0% เท่ากับพลอย

<a id="part6"></a>
## 4.6 · พลอยบันทึกวิธีแบ่งข้อมูล [หน้า 72](../Week02_Git_Slides.html#72)

กลับหน้าต่างที่ 2 ตรวจว่ามี `ploy` ใน path ใช้สำเนาเดิม

```bash
pwd
echo 'Train: 21, test: 9' >> README.md
git add README.md
git commit -m "Document KNN split"
git push origin main
```

<a id="pull"></a>
### มินใช้ pull เพื่อรับ v4 [หน้า 73](../Week02_Git_Slides.html#73)

กลับหน้าต่างที่ 1 ตรวจว่าไม่มีงานค้างก่อน pull หากพบงานค้างให้หยุดตรวจสอบกับผู้สอน

```bash
pwd
git status
git pull --no-rebase origin main
cat README.md
```

`git pull --no-rebase` ทำ fetch แล้ว merge ในคำสั่งเดียว เห็นบรรทัดที่สี่ `Train: 21, test: 9`

<a id="part7"></a>
## 4.7 · ตรวจผลและส่งงาน [หน้า 74](../Week02_Git_Slides.html#74)

```bash
head -n 4 petals.csv
python3 iris.py
cat README.md
git status
```

ส่งภาพจากหน้าต่างมินหลัง fetch หลัง merge และหลัง pull พร้อมผลรัน README.md ครบสี่บรรทัดและ `working tree clean` ปิดข้อมูลส่วนตัวก่อนส่ง อธิบายว่าทำไมไฟล์ยังอยู่ v2 หลัง fetch ทำไมคะแนนจึงเปลี่ยนหลัง merge และทำไม pull รอบสุดท้ายคะแนนคงเดิม

## เทียบกับผลรันจริง

[ดาวน์โหลดบันทึก SSH](ssh-results.txt) ตัวอย่างนี้ใช้ไฟล์ iris-starter ในโฟลเดอร์ทดสอบใต้ /workspace ใน devtools โดยมี Git remote แยกและโฟลเดอร์ของมินกับพลอยคนละชุด รหัส commit และที่อยู่ remote ของคุณจึงต่างจากตัวอย่างได้

| หลังคำสั่งของมิน | main | origin/main | สิ่งที่เห็นใน README.md |
|---|---|---|---|
| `git fetch origin` | v2 | v3 | 2 บรรทัด · รันได้ 77.8% |
| `git merge origin/main` | v3 | v3 | 3 บรรทัด · รันได้ 100.0% |
| `git pull --no-rebase origin main` | v4 | v4 | 4 บรรทัด · ยังได้ 100.0% |

หลัง fetch มินยังได้ 77.8% เมื่อ merge จึงได้ 100.0% เพราะรับโค้ดใหม่ด้วย ส่วน pull รอบสุดท้ายได้ 100.0% เท่าเดิม เพราะ v4 แก้เพียง README.md

แนวทางฝึกสองบทดัดแปลงจาก [DevTools · Two Machines, One Project](https://github.com/Tuchsanai/DevTools/tree/main/01_Version_Control_Git/02_Git_Workflow_and_Remote_Sync/02_LAB_fetch_pull)
