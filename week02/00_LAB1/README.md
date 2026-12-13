# LAB 1 · จากหน้าแรก GitHub ถึงโปรเจกต์แรกใน devtools

[เตรียม devtools ใน Week 01](../../week01/01_Docker_VSCode_Setup/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 2 →](../01_LAB2/README.md)

ทีมของคุณกำลังพัฒนาโมเดลคัดแยกคำร้องเร่งด่วน วันนี้เราจะสร้างที่เก็บโค้ดส่วนตัวชื่อ **`complaint-urgency`** บน GitHub แล้วคัดลอกโปรเจกต์ลงใน `devtools` ผ่าน SSH เมื่อจบแล็บ คุณจะตรวจได้ว่าไฟล์ในเครื่องมาจาก GitHub รุ่นไหน และเข้าใจความต่างระหว่างไฟล์ในเครื่องกับงานบน GitHub

![ภาพรวม LAB 1 จากการสร้าง Private repository และ token บน GitHub ไปสู่การ clone และตรวจสถานะใน devtools](images/overview.png)

*ภาพประกอบสร้างด้วย AI*

**เลือกวิธีเรียน** ทำตามภาพด้านล่างทีละข้อ หรือ [ดาวน์โหลดชุด LAB 1–3 (.zip)](../assets/week02-labs.zip) ถ้า GitHub เปิดหน้าไฟล์ให้กด **Download raw file** แล้วแตกไฟล์และเปิด `START.md` ใน VS Code กด `Ctrl+Shift+V` เพื่อดูภาพพร้อมคำอธิบาย

> ZIP เป็นคู่มือพร้อมสื่อและไฟล์ตั้งต้น แยกไว้จากโฟลเดอร์งาน นักศึกษายังต้องใช้ GitHub และ `git clone` ในขั้นที่ 10 เพื่อให้ได้ประวัติและเชื่อมกับโปรเจกต์ของตนเอง

| ช่วง | เปิดที่ไหน | ผ่านเมื่อ |
|---|---|---|
| [ก · สร้างที่เก็บโค้ด](#repo) | GitHub ในเบราว์เซอร์ | เห็นป้าย Private และไฟล์ `README.md` |
| [ข · สร้าง token](#pat) | Settings ของบัญชี GitHub | เลือก Tokens (classic) กำหนดอายุและ scope `repo` แล้วเก็บรหัสไว้ส่วนตัว |
| [ค · เข้า SSH, ตั้งค่า Git และ clone](#clone) | PowerShell / Terminal (SSH เข้า `devtools`) | เห็น `main` และ `Initial commit` |
| [ง · ทดลอง 4 ชุด](#experiments) | PowerShell / Terminal (SSH) และหน้าโปรเจกต์ | อธิบายได้ว่าโฟลเดอร์ `.git` ประวัติ ปลายทาง และไฟล์ในเครื่องเกี่ยวข้องกันอย่างไร |
| [แก้ปัญหา](#help) | ดูตามข้อความที่พบ | กลับไปทำขั้นที่ติดอยู่ได้ |

> [!CAUTION]
> **หยุดแชร์หน้าจอก่อนสร้าง token** ปิดการบันทึกวิดีโอและอย่าถ่ายภาพหน้าที่แสดงรหัส ห้ามส่ง token ให้เพื่อน ผู้สอน หรือแชต ห้ามใส่ใน URL คำสั่ง หรือไฟล์งาน หากเผลอเผยแพร่ ให้เพิกถอน token นั้นใน GitHub ทันที แล้วสร้างใหม่

## ก่อนเริ่ม

- เตรียมบัญชี GitHub ส่วนตัว ถ้ายังไม่มี ให้เปิด [github.com](https://github.com/) เลือก **Sign up** แล้วทำตามคำแนะนำเพื่อยืนยันบัญชี ผู้ที่มีบัญชีแล้วเลือก **Sign in** และยืนยันตัวตนด้วยตนเอง
- เตรียม container `devtools` จาก Week 01 ให้ทำงานอยู่ (ตรวจใน Docker Desktop ว่า `devtools` มีจุดสีเขียว เปิดพอร์ต `2222:22` สำหรับ SSH และพอร์ต `8885:8888` สำหรับ JupyterLab ที่ `http://localhost:8885/lab`)
- แบ่งการใช้งานเป็น **สองหน้าต่างคู่กัน**: ใช้ **PowerShell** (Windows) หรือ **Terminal** (macOS/Linux) เชื่อมต่อ SSH เข้า `devtools` สำหรับพิมพ์คำสั่งทั้งหมด และใช้ **JupyterLab** ในเบราว์เซอร์สำหรับสร้าง/แก้ไฟล์โค้ดใน LAB 2–3 (ทั้งสองหน้าต่างมองเห็นไฟล์ชุดเดียวกันใน container)
- **แยกให้ชัด**: รหัสผ่านเข้า SSH (`passwd`) เป็นคนละชุดกับ **GitHub Personal Access Token (PAT)** ที่จะสร้างในช่วง ข และใช้ตอน `git clone`/`git push`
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

## ค · ตั้งค่า Git และ clone ลงใน devtools

### เข้า `devtools` ด้วย SSH

ตลอด LAB 1–3 เราจะพิมพ์คำสั่งทั้งหมดผ่าน **PowerShell** (Windows) หรือ **Terminal** (macOS/Linux) โดยเชื่อมต่อ SSH เข้าไปทำงานใน container `devtools` จริง เหมือนใน [Week 01 ข้อ 4.3](../../week01/01_Docker_VSCode_Setup/README.md#43-ssh-จากเครื่องของเรา) (ส่วนการสร้างและแก้ไฟล์โค้ดใน LAB 2–3 จะทำในตัวแก้ไฟล์ของ JupyterLab คู่กัน)

![ภาพจริงจากหน้าต่าง PowerShell พิมพ์ ssh root@localhost -p 2222 ใส่รหัสผ่าน แล้ว prompt เปลี่ยนเป็น root@devtools:~#](../assets/lab1-ssh-login.gif)

*ภาพจริงจากหน้าต่าง PowerShell ที่ SSH เข้า devtools · จบที่ prompt `root@devtools:~#` หลังใส่รหัสผ่าน (จากนั้นพิมพ์ `cd /workspace` และ `pwd` เอง ไม่อยู่ใน GIF นี้) · รหัสผ่าน SSH (`passwd`) เป็นคนละชุดกับ GitHub PAT*

1. เปิด **PowerShell** จาก Start menu (macOS และ Linux ใช้ **Terminal**)
2. พิมพ์คำสั่งด้านล่างแล้วกด Enter

```powershell
ssh root@localhost -p 2222
```

3. ครั้งแรก `ssh` จะถามยืนยันตัวตนของเครื่องปลายทาง ให้พิมพ์ `yes` แล้วกด Enter
4. ใส่รหัสผ่าน `passwd` แล้วกด Enter ขณะพิมพ์รหัสผ่านจะไม่มีตัวอักษรหรือดอกจันขึ้นบนจอ (**รหัสผ่านนี้คือรหัสผ่าน SSH ของ `devtools` คนละชุดกับ GitHub PAT**)
5. เมื่อเห็น prompt `root@devtools:~#` แปลว่าเข้ามาอยู่ใน container `devtools` แล้ว จากนั้นพิมพ์คำสั่งด้านล่างเพื่อย้ายเข้า `/workspace` และตรวจตำแหน่งเอง (ไม่ได้แสดงใน GIF ด้านบน · พิมพ์ `exit` เมื่อต้องการออกจาก SSH)

```bash
cd /workspace
pwd
```

ผลที่ควรเห็นคือ `/workspace` และ prompt เปลี่ยนเป็น `root@devtools:/workspace#`

> ถ้าเชื่อมต่อ SSH ไม่ได้ หรือเห็น `REMOTE HOST IDENTIFICATION HAS CHANGED` ให้ดูวิธีแก้ในตาราง [หากผลไม่ตรงตัวอย่าง](#help) ท้ายหน้านี้

### ขั้นที่ 8 ตรวจ Git และตั้งชื่อผู้ทำงาน

ในหน้าต่าง PowerShell / Terminal ที่ขึ้น prompt `root@devtools:/workspace#` แล้ว พิมพ์คำสั่งทีละบรรทัด กด Enter หลังแต่ละคำสั่ง ไม่ต้องพิมพ์เครื่องหมายหน้าพรอมต์ เช่น `$` หรือ `#`

```bash
git --version
```

ควรแสดง `git version` ตามด้วยเลขรุ่น (เช่น `git version 2.56.1`) ถ้า SSH เข้าไม่ได้ ให้ตรวจว่า container `devtools` ทำงานอยู่ตาม [คู่มือ Week 01](../../week01/01_Docker_VSCode_Setup/README.md)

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

ลองสร้างไฟล์ข้อความเล็ก ๆ ชื่อ `notes.txt` ในเครื่อง ตรวจด้วย `git status` แล้วรีเฟรชหน้า GitHub ดูว่ามีไฟล์นี้ขึ้นไปหรือไม่ จากนั้นลบไฟล์ฝึกออก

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

เมื่อดูบนหน้า GitHub แล้ว ให้ลบไฟล์ฝึกทิ้งและตรวจสถานะอีกครั้ง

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

## พร้อมทำ LAB 2 เมื่อ

- [ ] GitHub แสดง `complaint-urgency` เป็น Private และมี README
- [ ] หน้าต่าง SSH อยู่ที่ `/workspace/complaint-urgency` บน `main` สถานะสะอาด มีเพียง `Initial commit` สำหรับงานใหม่
- [ ] รู้วิธีเทียบ commit ในเครื่องกับ GitHub และอธิบายได้ว่าทำไมไฟล์ใหม่ในเครื่องยังไม่ปรากฏบน GitHub จนกว่าจะ add, commit และ push
- [ ] ตรวจวันหมดอายุและ scope `repo` ของ Classic แล้ว
- [ ] เก็บ token ไว้ส่วนตัว ไม่มีรหัสลับในไฟล์งาน ภาพหน้าจอ หรือข้อความที่จะส่ง

[← ทฤษฎี Week 02](../README.md) · [ไป LAB 2 · เทรนโมเดลและบันทึกโค้ด →](../01_LAB2/README.md)
