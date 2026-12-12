# LAB 1 · จากหน้าแรก GitHub ถึงโปรเจกต์แรกใน devtools

[เตรียม devtools ใน Week 01](../../week01/01_Docker_VSCode_Setup/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 2 →](../01_LAB2/README.md)

ทีมของคุณกำลังพัฒนาโมเดลคัดแยกคำร้องเร่งด่วน วันนี้เราจะสร้างที่เก็บโค้ดส่วนตัวชื่อ **`complaint-urgency`** บน GitHub แล้วคัดลอกโปรเจกต์ลงใน `devtools` เมื่อจบแล็บ คุณจะตรวจได้ว่าไฟล์ในเครื่องมาจาก GitHub รุ่นไหน และจะได้ลองแก้ไฟล์โดยไม่กระทบงานจริง

![ภาพรวม LAB 1 จากการสร้าง Private repository และ token บน GitHub ไปสู่การ clone และตรวจสถานะใน devtools](images/overview.png)

**เลือกวิธีเรียน** ทำตามภาพด้านล่างทีละข้อ หรือ [ดาวน์โหลดชุด LAB 1–3 (.zip)](../assets/week02-labs.zip) ถ้า GitHub เปิดหน้าไฟล์ให้กด **Download raw file** แล้วแตกไฟล์และเปิด `START.md` ใน VS Code กด `Ctrl+Shift+V` เพื่อดูภาพพร้อมคำอธิบาย

> ZIP เป็นคู่มือพร้อมสื่อและไฟล์ตั้งต้น แยกไว้จากโฟลเดอร์งาน นักศึกษายังต้องใช้ GitHub และ `git clone` ในขั้นที่ 10 เพื่อให้ได้ประวัติและเชื่อมกับโปรเจกต์ของตนเอง

| ช่วง | เปิดที่ไหน | ผ่านเมื่อ |
|---|---|---|
| [ก · สร้างที่เก็บโค้ด](#repo) | GitHub ในเบราว์เซอร์ | เห็นป้าย Private และไฟล์ `README.md` |
| [ข · สร้าง token](#pat) | Settings ของบัญชี GitHub | ตรวจ All repositories และสิทธิ์ Contents แล้วเก็บ token ไว้ส่วนตัว |
| [ค · ตั้งค่า Git และ clone](#clone) | Terminal ของ JupyterLab | เห็น `main` และ `Initial commit` |
| [ง · ทดลอง 4 ชุด](#experiments) | Terminal และหน้าโปรเจกต์ | อธิบายได้ว่าไฟล์ ประวัติ และสำเนาเกี่ยวข้องกันอย่างไร |
| [แก้ปัญหา](#help) | ดูตามข้อความที่พบ | กลับไปทำขั้นที่ติดอยู่ได้ |

> [!CAUTION]
> **หยุดแชร์หน้าจอก่อนสร้าง token** ปิดการบันทึกวิดีโอและอย่าถ่ายภาพหน้าที่แสดงรหัส ห้ามส่ง token ให้เพื่อน ผู้สอน หรือแชต ห้ามใส่ใน URL คำสั่ง หรือไฟล์งาน หากเผลอเผยแพร่ ให้เพิกถอน token นั้นใน GitHub ทันที แล้วสร้างใหม่

## ก่อนเริ่ม

- เตรียมบัญชี GitHub ส่วนตัว ถ้ายังไม่มี ให้เปิด [github.com](https://github.com/) เลือก **Sign up** แล้วทำตามคำแนะนำเพื่อยืนยันบัญชี ผู้ที่มีบัญชีแล้วเลือก **Sign in** และยืนยันตัวตนด้วยตนเอง
- เตรียม container `devtools` จาก Week 01 ให้ทำงานอยู่ เปิด [JupyterLab](http://localhost:8885/lab) ไว้อีกแท็บ ยังไม่ต้องพิมพ์คำสั่ง
- เริ่มดูจาก **วงเลขสีแดง** ที่ตรงกับข้อในคู่มือ แล้วตามเส้นไปยังปุ่มในกรอบแดง ภาพแสดงหน้า GitHub ตั้งแต่แถบด้านบนถึงท้ายหน้า ถ้าหน้าจอคุณสั้นกว่า ให้เลื่อนลงตามตำแหน่งในภาพ คลิกภาพเพื่อขยายได้
- แถบทึบปิดชื่อบัญชี รูปโปรไฟล์ และข้อมูลส่วนตัว ภาพหน้าที่ยาวประกอบจากภาพหน้าจอหลายช่วง จึงเห็นเมนูด้านซ้ายและส่วนล่างพร้อมกัน

<a id="repo"></a>

## ก · สร้างที่เก็บโค้ดบน GitHub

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

> **ลองคิดก่อนทำต่อ** ถ้าสลับกลับไปดู JupyterLab ตอนนี้ จะเห็นโปรเจกต์ใหม่แล้วหรือยัง
>
> ตอนนี้ GitHub มีโปรเจกต์แล้ว ส่วนใน `devtools` จะมีสำเนาเมื่อเราใช้ `git clone`

[วิธีสร้าง repository ในคู่มือ GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

<a id="pat"></a>

## ข · สร้าง Fine-grained personal access token

GitHub ที่เปิดใน Chrome กับ Git ที่ทำงานใน `devtools` ยืนยันตัวตนแยกกัน แล็บนี้ใช้ personal access token หรือ PAT สำหรับ Git ผ่าน HTTPS เมื่อ Git ถาม Password ใน Terminal ให้ใช้ PAT เพื่อยืนยันตัวตน เราจะอ่านโค้ดตอน clone ใน LAB 1 และส่งโค้ดกลับด้วย push ใน LAB 2–3

จำสองคำถามนี้ไว้ตอนกรอกฟอร์ม **Repository access** ถามว่า token ใช้กับโปรเจกต์ไหนบ้าง ส่วน **Permissions** ถามว่าทำอะไรกับโปรเจกต์เหล่านั้นได้

### ขั้นที่ 3 เดินจากหน้าแรกไปยังแบบฟอร์ม token

**3.1 เปิดเมนูบัญชี** คลิกรูปโปรไฟล์ที่มุมขวาบนของ GitHub ตรงตำแหน่งแถบทึบในภาพ

![ข้อ 3.1 · ตำแหน่งรูปโปรไฟล์ด้านขวาของไอคอนกล่องข้อความ](images/08-avatar.png)

**3.2 เลือก Settings** ในเมนูที่เปิดออกมา หากยังไม่เห็น ให้เลื่อนลงจนพบรูปเฟืองและคำว่า **Settings** ใช้เมนูของบัญชีตรงนี้ เพราะแท็บ Settings ในหน้า repository ใช้ตั้งค่าเฉพาะโปรเจกต์

![ข้อ 3.2 · เมนูบัญชีแสดง Settings เหนือ Copilot settings](images/09-settings.png)

**3.3 เปิด Developer settings** มองที่เมนูฝั่งซ้าย เลื่อนลงจนถึงท้ายรายการใต้ **Archives** แล้วคลิก **Developer settings**

![ข้อ 3.3 · ตำแหน่ง Developer settings ใต้รายการ Security log และ Sponsorship log](images/10-developer.png)

**3.4 กางเมนู** คลิก **Personal access tokens** ในแถบด้านซ้ายใต้ OAuth Apps

**3.5 เลือกชนิด token** คลิก **Fine-grained tokens** ที่ปรากฏด้านล่าง ตัวเลือกนี้ให้เลือกเจ้าของ ขอบเขต repository และประเภทสิทธิ์ได้ ส่วน **Tokens (classic)** เป็นรูปแบบเดิมที่ใช้กลุ่มสิทธิ์กว้างกว่า ขั้นต่อไปใช้แบบ Fine-grained

![ข้อ 3.4 และ 3.5 · เมนู Fine-grained tokens อยู่เหนือ Tokens classic](images/11-token-menu.png)

**3.6 เปิดฟอร์ม** หากยังไม่เคยสร้าง token จะเห็นข้อความ **No fine-grained tokens created** กด **Generate new token** เพื่อเปิดแบบฟอร์ม ถ้ามีรายการเดิมอยู่แล้ว ให้มองหาปุ่มชื่อเดียวกันโดยไม่แก้ไขรายการเดิม

![ข้อ 3.6 · หน้ารายการว่างและปุ่ม Generate new token เพื่อเปิดแบบฟอร์ม](images/12-generate-new.png)

หาก GitHub ขอให้ยืนยันตัวตนอีกครั้ง ให้จัดการด้วยตนเองในหน้าของ GitHub ขณะหยุดแชร์หน้าจอ หากหาเมนูไม่พบ ใช้ [ลิงก์ไปยังแบบฟอร์ม](https://github.com/settings/personal-access-tokens/new)

### ขั้นที่ 4 ตั้งชื่อ เจ้าของ และอายุ

**4.1 ตั้งชื่อ token** พิมพ์ `devtools-mlops` ในช่อง **Token name** ชื่อนี้ช่วยให้จำได้ว่าคุณสร้าง token ไว้ใช้กับอะไร รหัสลับที่จะใช้ตอน clone จะปรากฏหลังยืนยันในขั้นที่ 7 เท่านั้น

![ข้อ 4.1 · ตัวอย่างชื่อ devtools-mlops ในช่อง Token name](images/13-token-name.png)

**4.2 ตรวจเจ้าของและอายุ** เว้น **Description** ว่างได้ ตรวจ **Resource owner** ให้ตรงกับ Owner ในข้อ 1.3 แล้วเปิด **Expiration** เลือก **90 days** ให้ดูจำนวนวันในกรอบแดง วันที่จริงขึ้นกับวันที่คุณสร้าง

| ช่อง | ใช้ทำอะไร | ตัวอย่างในแล็บ |
|---|---|---|
| **Token name** | ชื่อที่ใช้ค้นหารายการเมื่อต้องการเพิกถอน | `devtools-mlops` |
| **Description** | บันทึกว่าใช้กับงานไหน ห้ามใส่รหัสลับ | เว้นว่างหรือใส่ `Week 02 labs` |
| **Resource owner** | ระบุเจ้าของ repository ที่จะให้ token เข้าถึง | บัญชีส่วนตัวที่สร้าง `complaint-urgency` |
| **Expiration** | เมื่อครบกำหนด GitHub จะปฏิเสธ token นี้ ไฟล์และประวัติยังอยู่ | ภาพใช้ 90 วัน เลือกระยะสั้นกว่านี้ได้ถ้าจบแล็บเร็ว |

![ข้อ 4.2 · ตัวเลือก 90 days ในรายการ Expiration ก่อนเลือก](images/14-expiration.png)

### ขั้นที่ 5 เลือก Repository access

**5.1 คลิก All repositories** ตัวเลือกที่สองใต้หัวข้อ **Repository access** ในแล็บนี้เราใช้บัญชีฝึกเพื่อให้ token เดียวใช้ได้กับทุกโปรเจกต์ของบัญชีนั้น รวมถึงโปรเจกต์ที่จะสร้างในอนาคต

| ตัวเลือก | ขอบเขตของ token | ผลกับงานในแล็บ |
|---|---|---|
| **Public repositories** | อ่าน repository สาธารณะได้เท่านั้น | เปิดดูตัวอย่างสาธารณะได้ แต่ clone `complaint-urgency` ที่เป็น Private ด้วย token นี้ไม่ได้ |
| **All repositories** | ครอบคลุมทุก repository ของ **Resource owner** ที่เลือก ทั้ง Public และ Private ทั้งที่มีอยู่และที่จะสร้างใหม่ | ใช้กับ `complaint-urgency` และโปรเจกต์ถัดไปของเจ้าของเดียวกันได้โดยไม่ต้องเลือกชื่อเพิ่ม |
| **Only select repositories** | กด **Select repositories** แล้วเลือกชื่อเป็นรายโปรเจกต์ ยังอ่านงานสาธารณะได้ | ถ้าเลือกเพียง `complaint-urgency` ก็ทำแล็บนี้ได้ โปรเจกต์ Private ที่สร้างใหม่ต้องเพิ่มเอง |

> [!WARNING]
> **All repositories + Contents → Read and write** ทำให้ผู้ที่ได้ token ไปอาจแก้โค้ดในทุกโปรเจกต์ของเจ้าของที่เลือกได้ตามสิทธิ์ของบัญชีและกฎของแต่ละโปรเจกต์ ควรใช้บัญชีฝึกที่ไม่มีงานสำคัญ ถ้าใช้บัญชีที่มีงานจริง ให้เลือก **Only select repositories → complaint-urgency** เพื่อจำกัดความเสียหาย

![ข้อ 5.1 · จุดสีน้ำเงินอยู่ที่ All repositories แถวกลาง ใต้ Public repositories](images/15-access.png)

**5.2 ตรวจผลก่อนเพิ่มสิทธิ์** เมื่อเลือก **All repositories** จะไม่มีปุ่ม **Select repositories** ให้เลื่อนลงไปที่ **Permissions** แล้วดูแท็บ **Repositories** ตัวเลข `0` ข้างแท็บหมายถึงยังไม่ได้เพิ่มประเภทสิทธิ์ ไม่ต้องค้นหาชื่อโปรเจกต์

![ข้อ 5.2 · เมื่อเลือก All repositories แล้ว ให้มองหาแท็บ Repositories ใต้ Permissions](images/16-all.png)

<details>
<summary>ลองตอบก่อนเปิดเฉลย · ถ้าพรุ่งนี้สร้าง Private repo ชื่อ lab-next ใครจะเห็นงานบ้าง</summary>

ถ้าใช้เจ้าของเดิมและ token ยังไม่หมดอายุ **All repositories** จะครอบคลุม `lab-next` ด้วย ส่วน **Only select repositories** ที่เลือกเฉพาะ `complaint-urgency` จะยังไม่ครอบคลุม ทั้งสองแบบยังคงสถานะ Private ของโปรเจกต์ไว้ เพื่อนที่ได้ลิงก์อย่างเดียวยังเปิดดูไม่ได้

</details>

### ขั้นที่ 6 กำหนดสิทธิ์สำหรับอ่านและส่งโค้ด

**6.1 เลือกประเภทสิทธิ์** ในแท็บ **Repositories** คลิก **Add permissions** เพื่อเพิ่มสิทธิ์เกี่ยวกับไฟล์ในโปรเจกต์ ส่วน **Account** ใช้สำหรับข้อมูลและการทำงานระดับบัญชี ให้คงไว้ที่ 0

![ข้อ 6.1 · กรอบแดงชี้ Add permissions ในแท็บ Repositories](images/17-permissions.png)

**6.2 ค้นหาสิทธิ์สำหรับไฟล์และประวัติการแก้ไข** พิมพ์ `Contents` ในช่องค้นหา ติ๊กช่องด้านหน้าผลลัพธ์ **Contents** แล้วคลิกพื้นที่ว่างเพื่อปิดรายการ

![ข้อ 6.2 · ผลการค้นหา Contents และช่องที่ต้องเลือก](images/18-search.png)

**6.3 แยกสองแถวให้ถูก** GitHub เพิ่ม **Metadata** ให้โดยอัตโนมัติเพื่ออ่านข้อมูลพื้นฐาน เช่น ชื่อ repository และรายชื่อ branch ให้คลิก **Access: Read-only** เฉพาะแถว **Contents**

![ข้อ 6.3 · สิทธิ์เริ่มต้นสองแถว กรอบแดงชี้ Access ของ Contents แถวบน](images/19-access.png)

**6.4 เลือก Read and write** ในแถว **Contents** แล้วคง **Metadata** ไว้ที่ **Read-only**

| ระดับของ Contents | อ่านไฟล์ด้วย `git clone` หรือ `git pull` | ส่ง commit ด้วย `git push` |
|---|---|---|
| **Read-only** | ได้ | ไม่ได้ จึงอาจผ่าน LAB 1 แล้วติดใน LAB 2 |
| **Read and write** | ได้ | ได้ เมื่อบัญชีและกฎของ branch อนุญาต |

การเลือก **All repositories** ในขั้นที่ 5 จึงยังไม่พอสำหรับ push และไม่ต้องเปิดสิทธิ์อื่น เช่น **Administration** เพื่อส่งไฟล์โค้ด

![ข้อ 6.4 · เมนูของ Contents เลือก Read and write](images/19-contents.png)

### ขั้นที่ 7 ตรวจครั้งสุดท้ายแล้วเก็บ token ส่วนตัว

| ตรวจอะไร | ค่าที่ควรเห็น |
|---|---|
| Resource owner | บัญชีที่เป็นเจ้าของ `complaint-urgency` |
| Repository access | **All repositories** สำหรับบัญชีฝึก ถ้าเลือกแบบจำกัด ให้ตรวจชื่อ `complaint-urgency` |
| วันหมดอายุ | ตรงกับวันที่เลือกในข้อ 4.2 (ตัวอย่าง 90 วัน) |
| Contents | Read and write |
| Metadata | Read-only |
| สิทธิ์เพิ่มเติมใน Account | ไม่มี |

> [!WARNING]
> **ปิดแชร์หน้าจอและหยุดบันทึกภาพตอนนี้** ตั้งแต่กดปุ่มด้านล่าง ให้ทำส่วนนี้เองโดยไม่มีใครมองเห็นหน้าจอ

![ข้อ 7 · ตำแหน่งปุ่ม Generate token ที่ท้ายฟอร์ม ก่อนแสดงรหัสลับ](images/20-generate.png)

1. คลิก **Generate token** ที่วงเลข **7** ด้านล่างซ้ายของแบบฟอร์ม หากมีหน้าสรุปให้เทียบชื่อเจ้าของ ขอบเขต และสิทธิ์กับตารางอีกครั้ง แล้วจึงยืนยัน
2. เมื่อเห็นรหัส ให้คัดลอกทันทีและเก็บในโปรแกรมจัดการรหัสผ่านส่วนตัว เพื่อใช้ในขั้นที่ 10 และสัปดาห์ถัดไป GitHub จะแสดงรหัสนี้ครั้งเดียว
3. ปิดหน้าที่แสดงรหัสก่อนกลับไปแชร์หน้าจอ หากปิดก่อนเก็บรหัส ให้เพิกถอนรายการที่เพิ่งสร้างและสร้างใหม่ ห้ามใช้ภาพหน้าจอเก็บรหัส

ศึกษาวิธีตรวจสิทธิ์และเพิกถอนจาก [คู่มือ personal access token ของ GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)

<a id="clone"></a>

## ค · ตั้งค่า Git และ clone ลงใน devtools

### ขั้นที่ 8 เปิด Terminal และตั้งชื่อผู้ทำงาน

กลับไปที่ [JupyterLab](http://localhost:8885/lab) กด **+** เปิด Launcher แล้วเลือก **Terminal** ในกลุ่ม **Other** พิมพ์คำสั่งทีละบรรทัด กด Enter หลังแต่ละคำสั่ง ไม่ต้องพิมพ์เครื่องหมายหน้าพรอมต์ เช่น `$` หรือ `#`

```bash
git --version
cd /workspace
pwd
```

บรรทัดแรกควรแสดง `git version` ตามด้วยเลขรุ่น ส่วน `pwd` ต้องพิมพ์ `/workspace` ถ้าเปิด JupyterLab ไม่ได้ ให้ตรวจว่า container `devtools` ทำงานอยู่ตาม [คู่มือ Week 01](../../week01/01_Docker_VSCode_Setup/README.md)

แทนชื่อและอีเมลตัวอย่างด้วยข้อมูลที่คุณต้องการให้ปรากฏใน commit หากต้องการเก็บอีเมลส่วนตัวไว้ ให้ใช้ที่อยู่ **noreply** ของบัญชีตนเองจาก [GitHub → Settings → Emails](https://github.com/settings/emails)

```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
git config --global init.defaultBranch main
```

- `user.name` และ `user.email` ระบุผู้สร้าง commit ส่วนการยืนยันตัวตนกับ GitHub จะเกิดตอน clone
- `init.defaultBranch` กำหนดชื่อ branch เริ่มต้นเมื่อสร้าง repository ใหม่ในเครื่อง ส่วนการ clone จะอิง branch เริ่มต้นของปลายทาง
- `--global` มีผลกับทุก repository ของผู้ใช้คนนี้ใน container ใช้กับ `devtools` ส่วนตัวของคุณ

### ขั้นที่ 9 ให้ Git จำ token ชั่วคราวในหน่วยความจำ

```bash
git config --global credential.helper "cache --timeout=14400"
git config --global --get credential.helper
```

ตรวจว่าผลบรรทัดสุดท้ายเป็น `cache --timeout=14400` คำสั่งนี้ตั้งเวลาไว้ **4 ชั่วโมง** เมื่อ Git รับรหัสสำเร็จจึงเริ่มจำรหัสในหน่วยความจำ ยังไม่ต้องพิมพ์ token ในขั้นนี้ ถ้า cache หมดเวลาก่อน token หมดอายุ ให้ใช้ token เดิมที่ช่อง Password ได้อีก การล้าง cache ไม่ได้เพิกถอน token บน GitHub

<details>
<summary>ดูภาพสาธิตการตั้งค่า Git ด้วยบัญชีตัวอย่างและวิธีตรวจค่าทีละรายการ</summary>

![ภาพสาธิตเดิมใน Terminal ตั้งชื่อ อีเมล branch และเวลาเก็บ token ด้วยข้อมูลสมมติ](../assets/lab1-e-git-config.gif)

ภาพเดิมแสดงรายการค่าทั้งหมดด้วยข้อมูลสมมติ ในเครื่องจริงให้ตรวจเฉพาะค่าที่ต้องการ และอย่าแชร์ภาพที่มีอีเมลส่วนตัว

```bash
git config --global --get user.name
git config --global --get user.email
git config --global --get init.defaultBranch
```

สองบรรทัดแรกควรตรงกับที่ตั้งไว้ บรรทัดสุดท้ายควรเป็น `main`

</details>

เมื่อใช้เสร็จแล้ว หากต้องการให้ Git ลืมข้อมูลทั้งหมดที่เก็บใน cache ของผู้ใช้คนนี้ก่อนครบเวลา ใช้ `git credential-cache exit` แล้วครั้งต่อไปค่อยยืนยันตัวตนใหม่ การล้าง cache ไม่ได้เพิกถอน token บน GitHub ดู [คู่มือ git-credential-cache](https://git-scm.com/docs/git-credential-cache)

### ขั้นที่ 10 คัดลอก repository ลงในเครื่อง

กลับไปที่แท็บ GitHub จากขั้นที่ 2 กด **Code → HTTPS** แล้วคัดลอก URL กลับมาที่ Terminal ของ JupyterLab พิมพ์ `git clone` เว้นวรรคหนึ่งครั้ง แล้ววาง URL ของคุณ ตัวอย่างด้านล่างใช้ชื่อสมมติ `student`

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
2. รอให้เห็น **Password** ก่อน จึงคัดลอก token จากที่เก็บส่วนตัว วางด้วย **Ctrl+Shift+V** หรือคลิกขวา **Paste** แล้วกด Enter ครั้งเดียว ช่องนี้ไม่แสดงตัวอักษรหรือดอกจัน
3. ถ้าเห็นพรอมต์ปกติ เช่น `root@devtools:/workspace#` อย่าวาง token ที่ตรงนั้น หาก clone สำเร็จโดยไม่ถามรหัส อาจมีข้อมูลยืนยันตัวตนอยู่แล้ว ให้ตรวจขั้นที่ 11 ต่อได้เลย

> เคย clone สำเร็จแล้วให้เข้าโฟลเดอร์เดิมในขั้นที่ 11 ไม่ต้อง clone ซ้ำทุกครั้งที่เปิด Terminal

### ขั้นที่ 11 ตรวจว่าได้โปรเจกต์ถูกตัว

```bash
cd /workspace/complaint-urgency
pwd
git status
git log --oneline
```

ตัวอย่างผลสำหรับโปรเจกต์ที่เพิ่งสร้าง

```text
/workspace/complaint-urgency
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
af1c8f3 (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

![ตัวอย่างเดิมใน JupyterLab เมื่อ git status และ git log แสดง Initial commit](../assets/lab1-f-check-clone.gif)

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

ใช้ Terminal เดิมใน `/workspace/complaint-urgency` ลองทายผลก่อนพิมพ์ แล้วเปิดเฉลยเทียบกับหน้าจอของตนเอง ทั้งสี่ชุดไม่ต้องสร้าง commit หรือ push

### ทดลอง 1 · Git เก็บประวัติไว้ที่ไหน

หน้า GitHub มีไฟล์เดียว ลองดูว่าในเครื่องมีสิ่งอื่นเพิ่มมาหรือไม่

```bash
pwd
ls
ls -a
git ls-files
```

<details>
<summary>ตรวจผล · ทำไมรายการทั้งสามแบบต่างกัน</summary>

- `ls` แสดง `README.md` ส่วน `ls -a` แสดงชื่อที่ขึ้นต้นด้วยจุดด้วย เช่น `.git` อาจมีรายการอื่นจาก JupyterLab
- `.git` เป็นโฟลเดอร์ที่ Git ใช้จัดเก็บประวัติและการตั้งค่าเฉพาะโปรเจกต์ อย่าแก้หรือลบไฟล์ภายใน
- `git ls-files` แสดงไฟล์ที่ Git ติดตาม สำหรับโปรเจกต์ใหม่ควรมีเพียง `README.md`

</details>

### ทดลอง 2 · ไฟล์ที่เปิดอยู่เป็นรุ่นเดียวกับบน GitHub ไหม

เปิดหน้า **Code** ใน GitHub ดูรหัสสั้นข้าง **Initial commit** แล้วเทียบกับผลจาก Terminal

```bash
git rev-parse --short HEAD
git rev-list --count HEAD
git show HEAD:README.md
```

<details>
<summary>ตรวจผล · อะไรควรตรงกัน</summary>

รหัสย่อบรรทัดแรกควรตรงกับส่วนต้นของรหัส commit บน GitHub บรรทัดที่สองควรเป็น `1` และคำสั่งสุดท้ายอ่านเนื้อหา README ของ commit นั้น เช่น `# complaint-urgency` เครื่องหมาย `#` ใน Markdown ทำให้ GitHub แสดงชื่อเป็นหัวเรื่อง

</details>

### ทดลอง 3 · เครื่องจำอะไรไว้ และ GitHub ตอบอะไรตอนนี้

ลองทายว่าคำสั่งไหนต้องใช้อินเทอร์เน็ต แล้วเปรียบเทียบรหัสยาวที่ได้จากสองบรรทัดท้าย

```bash
git remote
git rev-parse origin/main
git ls-remote origin refs/heads/main
```

<details>
<summary>ตรวจผล · บรรทัดไหนติดต่อ GitHub จริง</summary>

`git remote` แสดงชื่อปลายทาง `origin` ส่วน `git rev-parse origin/main` อ่านรหัสที่เครื่องจำไว้ ทั้งสองคำสั่งทำงานในเครื่อง

`git ls-remote` ติดต่อปลายทางจริง ถ้าถูกถามรหัส ให้ทำเหมือนขั้นที่ 10 เมื่อไม่มีคนแก้งาน รหัสก่อนคำว่า `refs/heads/main` ควรตรงกับบรรทัดก่อนหน้า หากต่างกัน ลองใช้ `git fetch origin` แล้วเทียบใหม่ คำสั่งนี้ปรับข้อมูลที่ Git จดจำโดยไม่เปลี่ยนไฟล์งาน

การอ่านข้อมูลสำเร็จยังไม่ยืนยันว่ามีสิทธิ์เขียน เราจะลองส่ง commit ใน LAB 2

</details>

### ทดลอง 4 · แก้ไฟล์หนึ่งบรรทัดแล้ว GitHub จะเปลี่ยนตามไหม

สร้างสำเนาในโฟลเดอร์ชั่วคราว ใช้ Terminal เดิมตลอดการทดลอง คำสั่ง `git -C` ทำให้ Git ไปทำงานในโฟลเดอร์ที่ระบุ โดยตัวคุณยังอยู่ที่เดิม

```bash
demo=$(mktemp -d)
echo "$demo"
git clone --no-hardlinks . "$demo/try"
git -C "$demo/try" status --short
```

ต้องเห็นพาธชั่วคราว เช่น `/tmp/tmp.ABC123` และ clone สำเร็จ คำสั่งสุดท้ายจะไม่พิมพ์อะไรเมื่อสำเนายังสะอาด หากมีข้อผิดพลาดให้หยุดตรงนี้ก่อน

เพิ่มข้อความเฉพาะใน README ของสำเนา แล้วดูความต่าง

```bash
printf '\nLab 1 practice\n' >> "$demo/try/README.md"
git -C "$demo/try" status --short
git -C "$demo/try" diff -- README.md
```

กลับมาตรวจต้นฉบับด้วยคำสั่งที่ไม่มี `-C` แล้วรีเฟรชหน้า GitHub

```bash
pwd
git status --short
git rev-list --count HEAD
```

<details>
<summary>ตรวจผล · สำเนา ต้นฉบับ และ GitHub ต่างกันตรงไหน</summary>

| จุดที่ตรวจ | ผลที่ควรเห็น |
|---|---|
| สำเนาชั่วคราว | ` M README.md` หมายถึงมีการแก้ไข และ `git diff` แสดง `+Lab 1 practice` |
| ต้นฉบับใน `/workspace/complaint-urgency` | `git status --short` ไม่แสดงไฟล์ที่เปลี่ยน และยังมี 1 commit |
| หน้า GitHub | README ไม่มีข้อความใหม่ เพราะเราแก้เพียงสำเนาชั่วคราว |

สำเนาอยู่ในพื้นที่ชั่วคราวของ container แยกจากงานจริง ไม่ต้องนำเข้า Git หรือส่งงาน การทดลองครั้งถัดไปให้เริ่มตั้งแต่บรรทัด `demo=$(mktemp -d)`

</details>

<a id="help"></a>

## หากผลไม่ตรงตัวอย่าง

| อาการ | ตรวจจุดนี้ก่อน |
|---|---|
| เปิด `localhost:8885/lab` ไม่ได้ | ดูว่า `devtools` กำลังทำงานและใช้พอร์ตตาม Week 01 |
| ไม่เห็นช่องเลือกชื่อโปรเจกต์ | เมื่อเลือก **All repositories** จะไม่มีช่องนี้ ตรวจ Resource owner ให้ตรงกับเจ้าของงานแล้วไปขั้นที่ 6 ได้เลย |
| `Authentication failed` หรือ `Invalid username or token` | ตรวจชื่อผู้ใช้ อายุ token และช่อง Password หาก cache จำค่าเก่า ใช้ `git credential-cache exit` แล้วลองใหม่ |
| `Repository not found` | คัดลอก URL จาก Code → HTTPS อีกครั้ง และตรวจว่า token ครอบคลุมโปรเจกต์นี้ |
| `destination path ... already exists` | อย่าลบโฟลเดอร์ เข้าไปตรวจ `pwd`, `git status` และประวัติในขั้นที่ 11 ก่อน |
| `not a git repository` | ตรวจ `pwd` แล้วใช้ `cd /workspace/complaint-urgency` |
| `You appear to have cloned an empty repository` | อาจลืมเปิด Add README ให้สร้าง README บนหน้า GitHub แล้วกลับมาใช้ `git pull` ในโฟลเดอร์ที่ clone แล้วถ้ายังไม่มีงานในเครื่อง |
| `git push` ใน LAB 2 ขึ้น `403` | ตรวจบัญชี โปรเจกต์ และสิทธิ์ Contents ว่าเป็น Read and write ตามขั้นที่ 6 |

## พร้อมทำ LAB 2 เมื่อ

- [ ] GitHub แสดง `complaint-urgency` เป็น Private และมี README
- [ ] Terminal อยู่ที่ `/workspace/complaint-urgency` บน `main` สถานะสะอาด มีเพียง `Initial commit` สำหรับงานใหม่
- [ ] รู้วิธีเทียบ commit ในเครื่องกับ GitHub และอธิบายได้ว่าทำไมข้อความในสำเนาไม่ปรากฏบน GitHub
- [ ] เก็บ token ไว้ส่วนตัว ไม่มีรหัสลับในไฟล์งาน ภาพหน้าจอ หรือข้อความที่จะส่ง

[← ทฤษฎี Week 02](../README.md) · [ไป LAB 2 · เทรนโมเดลและบันทึกโค้ด →](../01_LAB2/README.md)
