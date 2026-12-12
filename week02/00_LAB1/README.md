# LAB 1 · สร้าง private repository และ token แล้ว clone เข้า devtools

[เตรียม devtools ใน Week 01](../../week01/01_Docker_VSCode_Setup/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 2 →](../01_LAB2/README.md)

ใช้บัญชี GitHub ของตัวเองและ container `devtools` จาก Week 01 เปิด JupyterLab ที่ `localhost:8885/lab` สำหรับขั้นตอนใน Terminal

> ภาพ GitHub ใช้ชื่อบัญชี `student` และแทนค่า token ด้วย `X` อย่าใส่ token ใน URL หรือไฟล์ของโปรเจกต์ และอย่าให้ติดไปในภาพหน้าจอที่ส่งงาน

> ภาพ Terminal ใช้ธีมสีเข้ม หน้าจอจริงอาจเป็นพื้นขาวตามค่าเริ่มต้น

**สถานการณ์** โค้ดเทรนอยู่ใน container เครื่องเดียว ทีมต้องมีที่เก็บกลางที่คนนอกมองไม่เห็น และ `devtools` ต้องส่งงานขึ้นไปได้โดยไม่ใช้รหัสผ่านบัญชี

**ผลที่ต้องได้** โฟลเดอร์ `/workspace/complaint-urgency` ใน `devtools` ที่ `git status` ขึ้น `Your branch is up to date with 'origin/main'`

LAB 1 มี 3 ช่วง (ช่วงที่ 1–2 ทำในเบราว์เซอร์ที่ [github.com](https://github.com) ต้องมีบัญชีและเข้าสู่ระบบแล้ว)

| ช่วง | ขั้นที่ | ทำที่ไหน | ผลที่ได้ |
|---|---|---|---|
| 1 สร้าง private repository | 1–2 | github.com | repository `complaint-urgency` |
| 2 สร้าง token | 3–7 | github.com | token ที่ขึ้นต้นด้วย `github_pat_` เก็บไว้ในที่ปลอดภัย |
| 3 ตั้งค่า Git และ clone | 8–11 | Terminal ของ JupyterLab | โฟลเดอร์ `/workspace/complaint-urgency` |

**token ใน LAB 1 ใช้ 4 จังหวะ**

| จังหวะ | ทำที่ไหน | ทำอะไร |
|---|---|---|
| 1 สร้าง | github.com | **Settings → Developer settings → Fine-grained tokens** (ขั้นที่ 3–7) |
| 2 คัดลอกทันที | github.com | GitHub แสดง token ให้เห็นครั้งเดียว (ขั้นที่ 7) |
| 3 ให้ Git จำชั่วคราว | Terminal | `credential.helper cache` จำไว้ 4 ชั่วโมง ไม่เขียนลงไฟล์ (ขั้นที่ 9) |
| 4 วางแทนรหัสผ่าน | Terminal | วางที่ช่อง `Password` ตอน `git clone` (ขั้นที่ 10) |

## ขั้นที่ 1 สร้าง private repository

![ภาพเคลื่อนไหว สร้าง repository: พิมพ์ชื่อ complaint-urgency เลือก Private เปิด Add README แล้วกด Create repository](../assets/lab1-a-create-repo.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 4 ภาพ กรอบแดง เลขกำกับ และแถบคำอธิบายเพิ่มเข้าไปภายหลัง (14 วินาที วนซ้ำ)*

1. เปิด `github.com/new` (หรือกดปุ่ม **+** มุมขวาบน แล้วเลือก **New repository**)
2. ช่อง **Repository name** พิมพ์ `complaint-urgency` รอจนขึ้นข้อความสีเขียว `complaint-urgency is available.`

![ช่อง Repository name พิมพ์ complaint-urgency และมีข้อความสีเขียวว่าใช้ชื่อนี้ได้](../assets/lab1-01-repo-name.png)

3. ที่ **Choose visibility** คลิกปุ่ม **Public** แล้วเลือก **Private**

![เมนู Choose visibility เปิดอยู่ มีตัวเลือก Public และ Private](../assets/lab1-02-repo-private.png)

4. เปิดสวิตช์ **Add README** ให้เป็น **On** แล้วกด **Create repository**

![หน้าสร้าง repository ตั้งเป็น Private เปิด Add README และปุ่ม Create repository](../assets/lab1-03-repo-readme-create.png)

| ค่าที่ตั้ง | เหตุผล |
|---|---|
| Private | โค้ดและผลของทีมไม่ควรเปิดให้ทุกคนเห็น |
| Add README | ทำให้ repository มี commit แรก จึง `clone` ลงมาแล้วมี branch `main` พร้อมใช้ |

## ขั้นที่ 2 ตรวจ repository ที่ได้

![หน้า repository complaint-urgency มีป้าย Private และไฟล์ README.md](../assets/lab1-04-repo-created.png)

ต้องเห็น 2 อย่าง: ป้าย **Private** ข้างชื่อ repository และไฟล์ `README.md` ในรายการไฟล์

> **ช่วงสร้าง token (ขั้นที่ 3–7)** ทำในเบราว์เซอร์ทั้งหมด ภาพเคลื่อนไหวแต่ละภาพเป็นหน้า GitHub ทั้งหน้าจอ เปลี่ยนภาพทุก 2–2.5 วินาที เลขในกรอบแดงตรงกับเลขข้อใต้ภาพ ระหว่างทาง GitHub อาจขอให้ยืนยันรหัสผ่านหรือ 2FA อีกครั้ง (sudo mode) ให้ยืนยันตามปกติ แล้วทำขั้นต่อไป

## ขั้นที่ 3 ไปที่หน้าสร้าง token

![ภาพเคลื่อนไหว หน้า GitHub ทั้งหน้าจอ คลิกรูปโปรไฟล์ เลือก Settings เลื่อนเมนูซ้ายไปที่ Developer settings เลือก Personal access tokens และ Fine-grained tokens แล้วกด Generate new token](../assets/lab1-p1-token-menu.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub ทั้งหน้าจอ แถบที่อยู่ด้านบน กรอบแดง เลขกำกับ และแถบคำอธิบายเพิ่มเข้าไปภายหลัง*

1. คลิก **รูปโปรไฟล์** มุมขวาบน แล้วเลือก **Settings**
2. เลื่อนเมนูด้านซ้ายลงล่างสุด คลิก **Developer settings**
3. คลิก **Personal access tokens** แล้วเลือก **Fine-grained tokens**
4. กด **Generate new token**

ทางลัด: พิมพ์ `github.com/settings/personal-access-tokens/new` ในแถบที่อยู่ จะไปถึงฟอร์มเดียวกัน

## ขั้นที่ 4 ตั้งชื่อ อายุ และจำกัดให้ token เข้าถึง repository เดียว

![ภาพเคลื่อนไหว ฟอร์ม New fine-grained personal access token พิมพ์ชื่อ devtools-mlops เลือกอายุ 90 days เลือก Only select repositories แล้วเลือก complaint-urgency](../assets/lab1-p2-token-form.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub ครอบคลุมขั้นที่ 4 และ 5*

1. ช่อง **Token name** พิมพ์ `devtools-mlops`
2. ที่ **Expiration** เลือก **90 days** (ช่อง **Resource owner** ปล่อยเป็นชื่อบัญชีของเรา)

## ขั้นที่ 5 เลือก repository ที่ token เข้าถึงได้

3. ที่ **Repository access** เลือก **Only select repositories**
4. คลิก **Select repositories** พิมพ์ `complaint-urgency` แล้วติ๊กเลือก ปิดหน้าต่างเลือก แล้วตรวจว่าขึ้น **Selected 1 repository.**

## ขั้นที่ 6 ให้สิทธิ์ Contents แบบ Read and write

![ภาพเคลื่อนไหว ส่วน Permissions กด Add permissions ค้นหาและติ๊ก Contents เปลี่ยน Access เป็น Read and write แล้วตรวจว่ามี Metadata Read-only](../assets/lab1-p3-token-permission.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub*

1. ที่หัวข้อ **Permissions** กด **Add permissions** พิมพ์ `Contents` แล้วติ๊กเลือก
2. ที่แถว **Contents** คลิกปุ่ม **Access: Read-only** แล้วเลือก **Read and write**
3. ตรวจว่าแถว Contents เป็น **Read and write** ส่วน **Metadata: Read-only** GitHub เพิ่มให้เอง ไม่ต้องแก้

ถ้าปล่อย Contents เป็น Read-only ขั้นที่ 10 จะ `clone` ได้ แต่ `git push` ใน LAB 2 จะไม่ผ่าน

## ขั้นที่ 7 สร้าง token และคัดลอกเก็บไว้

![ภาพเคลื่อนไหว กด Generate token กด Generate token ในหน้าต่างยืนยัน แล้วกดปุ่มคัดลอก token ที่ขึ้นต้นด้วย github_pat_](../assets/lab1-p4-token-generate.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub ค่า token ในภาพถูกแทนด้วยตัวอักษร X และ token นี้ถูกลบทิ้งแล้ว*

1. เลื่อนลงล่างสุด กด **Generate token**
2. GitHub แสดงสรุป: 2 permissions for 1 repository กด **Generate token** อีกครั้ง
3. กดปุ่มคัดลอกท้ายช่อง token แล้ววางเก็บไว้ในที่ปลอดภัยบนเครื่องของเรา เช่น โปรแกรมจัดการรหัสผ่าน ห้ามเก็บไว้ในโฟลเดอร์ของโปรเจกต์ และต้องใช้ token นี้อีกใน Week 03 และ 04

**GitHub แสดง token ให้เห็นครั้งเดียว** ถ้าปิดหน้านี้ก่อนคัดลอก ต้องลบ token แล้วสร้างใหม่ตั้งแต่ขั้นที่ 3

## ขั้นที่ 8 ตั้งชื่อและอีเมลของผู้ commit

![ภาพเคลื่อนไหว ใน Terminal ของ JupyterLab พิมพ์ git config 4 คำสั่ง แล้วตรวจด้วย git config --global --list](../assets/lab1-e-git-config.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ที่พิมพ์คำสั่งจริงใน `devtools` แถบคำแนะนำด้านล่างเพิ่มเข้าไปภายหลัง ครอบคลุมขั้นที่ 8 และ 9 (12 วินาที วนซ้ำ)*

เปิด JupyterLab ที่ `localhost:8885/lab` คลิก **Terminal** แล้วพิมพ์ทีละคำสั่ง ใช้ชื่อและอีเมลของตัวเอง

```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
git config --global init.defaultBranch main
```

| คำสั่ง | ทำอะไร |
|---|---|
| `user.name`, `user.email` | ชื่อและอีเมลที่จะถูกบันทึกในทุก commit ควรใช้อีเมลเดียวกับบัญชี GitHub |
| `init.defaultBranch main` | ให้ repository ที่สร้างใหม่ในเครื่องใช้ชื่อ branch หลักว่า `main` เหมือน GitHub ตั้งครั้งเดียวแล้วใช้ได้ตลอดวิชา |

## ขั้นที่ 9 ให้ Git จำ token ไว้ในหน่วยความจำ

```bash
git config --global credential.helper "cache --timeout=14400"
git config --global --list
```

ผลที่ต้องได้

```text
user.name=Somchai Student
user.email=student@example.com
init.defaultbranch=main
credential.helper=cache --timeout=14400
```

`credential.helper cache` ทำให้ Git จำ token ไว้ในหน่วยความจำ 14,400 วินาที (4 ชั่วโมง) เราจึงวาง token ครั้งเดียวต่อคาบ และ Git ไม่เขียน token ลงไฟล์

## ขั้นที่ 10 clone repository

เปลี่ยน `<ชื่อผู้ใช้>` เป็นชื่อบัญชี GitHub ของตัวเอง

```bash
cd /workspace
git clone https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git
```

Git จะถาม 2 อย่าง

```text
Cloning into 'complaint-urgency'...
Username for 'https://github.com': <ชื่อผู้ใช้>
Password for 'https://<ชื่อผู้ใช้>@github.com':
```

1. ที่ `Username` พิมพ์ชื่อบัญชี GitHub แล้วกด Enter
2. ที่ `Password` **วาง token** (ไม่ใช่รหัสผ่านบัญชี) ด้วย `Ctrl+Shift+V` หรือคลิกขวาแล้วเลือก **Paste** (บางเบราว์เซอร์ `Ctrl+V` ใน Terminal ของ JupyterLab ไม่ทำงาน) จากนั้นกด Enter ขณะวางจะไม่มีตัวอักษรหรือ `*` ขึ้นบนจอ ให้วางครั้งเดียว

## ขั้นที่ 11 ตรวจว่าเชื่อมต่อแล้ว

![ภาพเคลื่อนไหว เข้าโฟลเดอร์ complaint-urgency แล้วพิมพ์ git status และ git log --oneline](../assets/lab1-f-check-clone.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (10 วินาที วนซ้ำ)*

```bash
cd /workspace/complaint-urgency
git status
git log --oneline
```

ผลที่ต้องได้ (รหัส commit ของแต่ละคนไม่เหมือนกัน)

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
af1c8f3 (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

`Initial commit` คือ commit ที่ GitHub สร้างให้ตอนเราเปิด **Add README** ในขั้นที่ 1 ข้อความในวงเล็บคือป้ายบอกตำแหน่ง: `HEAD -> main` คือจุดที่เราอยู่ และ `origin/main` คือจุดที่ GitHub อยู่ ตอนนี้ทั้งสองอยู่ที่ commit เดียวกัน

## ถ้าไม่ได้ผลตามนี้

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `remote: Invalid username or token` หรือ `Authentication failed` | วางรหัสผ่านบัญชีแทน token, วาง token ซ้ำสองครั้ง หรือ token หมดอายุ ให้สั่ง `git clone` ใหม่แล้ววาง token ครั้งเดียว |
| `remote: Repository not found` | ชื่อผู้ใช้ใน URL ผิด หรือ token ไม่ได้เลือก repository นี้ในขั้นที่ 5 |
| `fatal: destination path 'complaint-urgency' already exists` | เคย clone แล้ว ใช้ `cd /workspace/complaint-urgency` ได้เลย |
| ไม่ถาม `Username` แต่แจ้ง error ทันที | Git จำ token ที่ผิดไว้ ให้สั่ง `git credential-cache exit` แล้ว clone ใหม่ |
| `git push` ใน LAB 2 ขึ้น `403` หรือ `Permission ... denied` | token ได้สิทธิ์ Contents เป็น Read-only ให้แก้สิทธิ์ของ token เป็น **Read and write** ในหน้า Fine-grained tokens แล้ว push ใหม่ |

---

[เตรียม devtools ใน Week 01](../../week01/01_Docker_VSCode_Setup/README.md) · [ทฤษฎี Week 02](../README.md) · [LAB 2 →](../01_LAB2/README.md)
