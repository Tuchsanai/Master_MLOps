# Week 03 — branch, merge, config และ pull request ในงาน ML

**ภาคทฤษฎี · Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 2 จาก 3

เมื่อทีมต้องปรับปรุงโมเดลที่มีผู้ใช้งานอยู่แล้ว การทดลองหลายแนวทางพร้อมกันบนสายงานหลักจะทำให้รุ่นที่ใช้ได้ปะปนกับโค้ดที่ยังไม่ผ่านการตรวจ บทนี้ใช้กรณีศึกษาการคัดแยกคำร้องเร่งด่วนต่อจาก Week 02 เพื่ออธิบายวิธีตั้งค่าตัวตนผู้เขียนด้วย `git config`, แยกการทดลองด้วย **branch**, รวมงานด้วย **merge**, จัดการ **conflict** เมื่อค่าตั้งไม่ตรงกัน และใช้ **pull request** เป็นด่านตรวจหาปัญหาอย่าง **data leakage** ก่อนรับโมเดลรุ่นใหม่เข้า `main`

**[เปิดสไลด์](Week03_Git_Slides.html)** · เปิดไฟล์ HTML ในเบราว์เซอร์ ใช้ลูกศรเปลี่ยนหน้า กด O เพื่อเปิดสารบัญ และคลิกภาพเพื่อขยาย

> **คู่มือปฏิบัติแยกตามลำดับ**
>
> [LAB 1 · ตั้งค่าและทดลองบน branch แล้ว merge แบบ fast-forward](01_LAB1/README.md) → [LAB 2 · สองคนทำพร้อมกัน: 3-way merge และ conflict](02_LAB2/README.md) → [LAB 3 · pull request ดักจับ data leakage](03_LAB3/README.md)

## ลำดับของบท

| ส่วน | เรื่อง | เมื่ออ่านจบ |
|---|---|---|
| [1](#1-สถานการณ์ของสัปดาห์นี้-ลดคำร้องเร่งด่วนที่หลุดโดยไม่ให้-main-พัง) | สถานการณ์ของสัปดาห์นี้ | เข้าใจคำถามของพี่เลี้ยง บทบาทของทีม และกติกาของ `main` |
| [2](#2-git-config-ใครเป็นผู้เขียน-commit) | `git config` — ใครเป็นผู้เขียน commit | แยกค่าระดับ `--global` กับ `--local` อธิบาย `init.defaultBranch` กับ `pull.rebase` และแยกตัวตน Git ออกจากบัญชี GitHub |
| [3](#3-branch-และ-head) | branch และ HEAD | อธิบายป้าย branch, `HEAD` และใช้คำสั่งสร้าง สลับ เปลี่ยนชื่อ และลบ branch ได้ถูกต้อง |
| [4](#4-merge-fast-forward-3-way-และ-conflict) | merge และ conflict | แยก fast-forward กับ 3-way merge อ่านเครื่องหมาย conflict ถอยด้วย `--abort` และแก้ไฟล์ผลที่สร้างจากโค้ดได้ |
| [5](#5-remote-branch-pull-request-และข้อควรระวังในงาน-ml) | remote branch, pull request และงาน ML | อธิบายวงจร pull request, ปัญหา accuracy บนข้อมูลไม่สมดุล, data leakage และ trade-off ของการถ่วงน้ำหนัก |
| [6](#6-สรุป-ตารางคำสั่ง-คู่มือปฏิบัติ-และอ้างอิง) | สรุป คำสั่ง คู่มือปฏิบัติ และอ้างอิง | ตอบคำถามพี่เลี้ยงด้วยตัวเลขจริง เลือกคำสั่งให้เหมาะกับงาน และพร้อมลงมือทำ LAB 1–3 |

ข้อมูล ณ วันที่ 13 ธันวาคม 2026 · ผลลัพธ์ได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` (git 2.56.1, Python 3.12.3, scikit-learn 1.9.1) · ข้อมูลคำร้องเป็นข้อมูลสมมติ

---

## 1. สถานการณ์ของสัปดาห์นี้: ลดคำร้องเร่งด่วนที่หลุดโดยไม่ให้ `main` พัง

บทนี้ทำงานต่อจาก repository `complaint-urgency` ของ [Week 02](../week02/README.md) ในสถานการณ์ร้านค้าออนไลน์ที่มีโมเดลคัดแยกคำร้องเร่งด่วนจากไฟล์ `complaints.csv` (2,000 แถว มีคำร้องเร่งด่วน 23.1%)

ตอนจบ Week 02 บน `main` มีประวัติทั้งหมด 5 commit ล่าสุดคือรุ่นที่ได้ `accuracy = 0.880` และยังมีคำเตือน `ConvergenceWarning` จาก scikit-learn ค้างอยู่

```bash
git log --oneline --graph --all
cat result.txt
```

```text
* 22fb8b1 (HEAD -> main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
* e8ca78a Experiment: train without days_late
* 2f7fd4b Ignore data and model files, track result
* c994c14 Add training script with fixed random_state
* e4f237e Initial commit
```

```text
accuracy = 0.880
```

*หมายเหตุ: รหัส commit ของแต่ละเครื่องต่างกัน เพราะเวลาและข้อมูลผู้สร้างต่างกัน ให้ยึดข้อความ commit และโครงสร้างกราฟเป็นหลัก*

![พี่เลี้ยงตั้งคำถามถึงโมเดลรุ่น accuracy 0.880 ว่าปล่อยคำร้องเร่งด่วนหลุดไปกี่เรื่องและจะปรับปรุงอย่างไร](assets/w03-O-04.png)

> หัวหน้าทีมบริการลูกค้าแจ้งว่า โมเดลรุ่น `accuracy = 0.880` ยังปล่อยคำร้องเร่งด่วนหลุดไปจำนวนมาก
>
> พี่เลี้ยงจึงถามคุณสามข้อ
>
> 1. รุ่น 0.880 พลาดคำร้องด่วนกี่เรื่อง
> 2. จะลดจำนวนที่พลาดอย่างไรโดย `main` ไม่พัง และทีมต้องดูคำร้องเพิ่มเท่าไร
> 3. ใครจะเป็นคนตรวจงานก่อนรับเข้า `main`

![แผนผังบทบาทของคุณกับ Nida และกติกาว่าปลาย main เก็บเฉพาะ commit ที่ทีมยอมรับแล้ว](assets/w03-O-05.png)

สัปดาห์นี้คุณ (นักศึกษาฝึกงาน) ทำงานร่วมกับเพื่อนร่วมทีมชื่อ **Nida** (`Nida Teammate`) ภายใต้กติกาเดียวของทีม คือ **ปลาย `main` เก็บเฉพาะ commit ที่ทีมยอมรับแล้วเท่านั้น** การแก้คำเตือน การเพิ่มตัววัด การเขียนเอกสาร และการทดลองปรับโมเดลทั้งหมดต้องแยกไปทำบน branch ของตนเอง เมื่อทดลองได้ผลและผ่านการตรวจแล้วจึงค่อยรวมกลับเข้า `main` (ทั้งนี้ประวัติของ repository ยังคงเก็บร่องรอยของข้อเสนอและการแก้ไขระหว่างทางไว้ตรวจสอบย้อนหลังได้)

---

## 2. `git config`: ใครเป็นผู้เขียน commit

เมื่อหลายคนทำงานใน repository เดียวกัน ประวัติ commit ต้องบอกได้ว่าใครเป็นผู้สร้างการทดลองแต่ละรายการ Git ใช้ค่าตั้งจาก `git config` เพื่อระบุชื่อและอีเมลของผู้เขียน รวมถึงกำหนดพฤติกรรมพื้นฐานบางอย่างของ repository

### 2.1 ค่าตั้งระดับ `--global` และ `--local`

ค่าตั้งของ Git ที่ใช้งานบ่อยมี 2 ระดับ

- **ระดับ `--global`** เก็บในไฟล์ `~/.gitconfig` มีผลกับทุก repository ของผู้ใช้คนนั้นบนเครื่อง
- **ระดับ `--local`** เก็บในไฟล์ `.git/config` ของ repository ปัจจุบัน มีผลเฉพาะ repository นี้เท่านั้น และหากมีชื่อคีย์เดียวกันทั้งสองระดับ **ค่า `--local` จะทับค่า `--global`**

![แผนภาพค่าตั้งระดับ global ใน ~/.gitconfig ที่มีผลกับทุก repository รวมถึง init.defaultBranch](assets/w03-A-01.png)

เราสามารถตรวจดูค่าตั้งทั้งหมดที่มีผลใน repository ปัจจุบัน หรืออ่านทีละคีย์ รวมถึงอ่านเฉพาะระดับ `--global` (เช่น `git config --global user.name`) ได้ดังนี้

```bash
git config --list
```

```text
user.name=Somchai Student
user.email=student@example.com
init.defaultbranch=main
advice.detachedhead=false
core.repositoryformatversion=0
core.filemode=true
core.bare=false
core.logallrefupdates=true
remote.origin.url=https://github.com/student/complaint-urgency.git
remote.origin.fetch=+refs/heads/*:refs/remotes/origin/*
branch.main.remote=origin
branch.main.merge=refs/heads/main
```

*ผลของบทนี้รันกับ remote จำลองในเครื่อง บรรทัด `remote.origin.url`, `To ...` และ `From ...` แสดง URL ตามแบบ GitHub*

```bash
git config user.name
git config user.email
git config init.defaultBranch
git config --global user.name
```

```text
Somchai Student
```

```text
student@example.com
```

```text
main
```

```text
Somchai Student
```

ใน LAB 2 ผู้เรียนหนึ่งคนจะจำลองบทบาทของ Nida เพื่อเขียนเอกสารอธิบายคอลัมน์ข้อมูล โดยตั้งค่าระดับ `--local` ชั่วคราวก่อน commit แล้วคืนค่ากลับเป็นชื่อเดิมของตนเอง

![แผนภาพค่าตั้งระดับ local ใน .git/config ทับค่า global เฉพาะใน repository นี้เมื่อจำลองบทบาท Nida Teammate](assets/w03-A-02.png)

```bash
git config --local user.name "Nida Teammate"
git config --local user.email nida@example.com
git config user.name
git config --global user.name
```

```text
Nida Teammate
Somchai Student
```

จะเห็นว่า `git config user.name` คืนค่า `Nida Teammate` ตามระดับ `--local` ขณะที่ค่า `--global` ยังเป็น `Somchai Student` เหมือนเดิม เมื่อสั่ง `git commit -m` ขณะใช้ค่านี้ ช่อง `Author` ของ commit จะบันทึกเป็น Nida ทันที

```bash
git log -1
```

```text
commit 7c4bf400f0cf81df00893a6356d9aa888ddf4a6f (HEAD -> docs/data-columns)
Author: Nida Teammate <nida@example.com>
Date:   Wed Dec 9 10:08:00 2026 +0700

    Describe data columns in README
```

เมื่อจบงานของ Nida แล้ว เราคืนค่า `--local` กลับเป็นชื่อและอีเมลเดิมของตนเอง

```bash
git config --local user.name "Somchai Student"
git config --local user.email student@example.com
git config user.name
```

```text
Somchai Student
```

ข้อควรสังเกตคือ การคืนค่าด้วย `--local` ทำให้ชื่อและอีเมลของเรายังคงบันทึกอยู่ใน `.git/config` ของ repository นี้ แม้ค่าจะตรงกับ `--global` แล้วก็ตาม

### 2.2 `init.defaultBranch` และ `pull.rebase false`

ค่าตั้งอีกสองตัวที่ควรรู้จักเมื่อเริ่มทำงานร่วมกับทีมคือ

1. **`init.defaultBranch`**: กำหนดชื่อ branch เริ่มต้นเมื่อสร้าง repository ใหม่ในเครื่อง เดิมสื่อและโปรเจกต์รุ่นเก่าใช้ชื่อ `master` แต่ปัจจุบัน GitHub และวิชานี้ใช้ชื่อ `main` การตั้งค่า `git config --global init.defaultBranch main` ทำให้ทุก repository ที่สร้างใหม่ในเครื่องใช้ชื่อ `main` ตรงกับ GitHub
2. **`pull.rebase false`**: กำหนดวิธีรวมงานเมื่อสั่ง `git pull` ในกรณีที่ประวัติในเครื่องกับประวัติบน GitHub แตกแยกออกเป็นสองทาง

![แผนภาพประวัติในเครื่องกับ GitHub แตกออกเป็นสองทาง และผลของการตั้งค่า pull.rebase false ให้รวมด้วยการ merge](assets/w03-A-03.png)

```bash
git config --global pull.rebase false
git config pull.rebase
```

```text
false
```

การตั้งค่าเป็น `false` บอก Git ว่าหากวันใดเครื่องของเราและ GitHub มี commit ใหม่พร้อมกัน ให้รวมงานด้วยการสร้าง merge commit ตามวิธีที่เรียนในบทนี้ แทนการหยุดแจ้งข้อผิดพลาดเมื่อยังไม่ได้เลือกวิธีรวม หรือการเรียงประวัติใหม่ ค่านี้เป็นค่าที่ตั้งกันไว้ล่วงหน้าสำหรับกรณีประวัติแตกทาง ไม่ใช่เงื่อนไขที่ทำให้ `git pull` แบบเลื่อนตรง (fast-forward) ใน LAB 3 ทำงานได้

### 2.3 ตัวตนใน Git ไม่ใช่บัญชี GitHub

![แผนภาพเปรียบเทียบ user.name และ user.email ที่เขียนลงช่อง Author ของ commit กับบัญชี GitHub และ PAT ที่ใช้ยืนยันตัวตนตอน push](assets/w03-A-04.png)

ค่า `user.name` และ `user.email` ใน `git config` ใช้ระบุชื่อผู้เขียนและผู้บันทึกในประวัติ commit (เช่นช่อง `Author`) **ไม่ได้ใช้ยืนยันตัวตนหรือเปลี่ยนสิทธิ์การเข้าถึงบน GitHub** การ `git push` หรือ `git pull` ผ่าน HTTPS ยังคงยืนยันตัวตนด้วยบัญชี GitHub และ Personal Access Token (PAT) เดิมเสมอ ดังนั้นแม้เราจะเปลี่ยน `--local user.name` เป็น `Nida Teammate` ในเครื่อง สิทธิ์การส่งงานขึ้น GitHub ก็ยังคงเป็นของบัญชีเราเอง

---

## 3. branch และ HEAD

หัวข้อนี้ปูพื้นทีละขั้นตามลำดับการทำงานจริงของ Git เริ่มจากสายประวัติ commit ไปสู่ป้าย branch, ตัวชี้ `HEAD`, คำสั่งสร้างและสลับ branch ตลอดจนการเปลี่ยนชื่อและลบ branch

### 3.1 จากสาย commit สู่ป้าย branch

ใน Week 02 ทุก commit เชื่อมต่อกันย้อนหลังเป็นสายเดียว เมื่อเริ่มต้น Week 03 เรามี 5 commit ตั้งแต่ `e4f237e` จนถึง `22fb8b1`

![แผนภาพสายประวัติ 5 commit จาก Week 02 โดยป้าย main ชี้อยู่ที่ commit ล่าสุด 22fb8b1](assets/w03-B-01.png)

**branch** ใน Git ไม่ใช่การคัดลอกโฟลเดอร์โปรเจกต์ทั้งชุด แต่เป็นเพียง **ป้ายชื่อ (reference/pointer)** ที่ชี้ไปยัง commit หนึ่งตัว ในภาพด้านบน `main` คือชื่อของ branch ที่ชี้อยู่ที่ `22fb8b1`

เหตุผลที่งาน ML ต้องใช้ branch คือ **การทดลองหนึ่งแนว = หนึ่ง branch** ในงานโมเดลเราต้องลองแก้ข้อมูล ปรับสเกล เปลี่ยนตัววัด และปรับพารามิเตอร์หลายแบบ ซึ่งหลายการทดลองอาจได้ผลแย่กว่าเดิม การสร้าง branch ใหม่ทำได้ทันทีเพราะ Git สร้างเพียงป้ายชื่ออีกใบหนึ่งที่ชี้ commit เดียวกัน โดยไม่แตะต้อง `main`

![แผนภาพสองป้าย branch ชี้ไปยัง commit เดียวกันที่ 22fb8b1 โดยไม่ได้คัดลอกไฟล์ในโฟลเดอร์](assets/w03-B-02.png)

เพื่อให้อ่านวัตถุประสงค์ของแต่ละการทดลองออกได้ทันที วิชานี้ตั้งชื่อ branch ด้วยคำนำหน้าตามประเภทงาน ได้แก่

- `fix/` สำหรับการแก้ปัญหา เช่น `fix/scaling`
- `metric/` สำหรับการเพิ่มหรือปรับตัววัด เช่น `metric/recall`
- `docs/` สำหรับเอกสาร เช่น `docs/data-columns`
- `exp/` สำหรับการทดลองโมเดลหรือค่าตั้ง เช่น `exp/test-size-30`, `exp/oversample`

### 3.2 `HEAD` บอกว่าเรากำลังทำงานอยู่บน branch ใด

เมื่อมีมากกว่าหนึ่งป้าย branch Git ต้องรู้ว่าตอนนี้เรากำลังเปิดดูงานของป้ายใด (ในกรณีโฟลเดอร์งานสะอาด ไฟล์ที่ Git ติดตามจะตรงกับ commit ที่ `HEAD` ชี้อยู่) และถ้ามีงานใน staging area แล้วสร้าง commit ใหม่สำเร็จด้วย `git commit -m` ป้ายใดจะต้องขยับตามไปข้างหน้า ตัวชี้ที่ทำหน้าที่นี้คือ **`HEAD`**

ในสภาวะปกติ `HEAD` จะชี้ไปที่ชื่อ branch หนึ่ง (เขียนว่า `HEAD -> main`) เราตรวจสอบตำแหน่งของ `HEAD` ได้ด้วยคำสั่ง `git branch` โดย branch ที่มีเครื่องหมาย `*` นำหน้าคือ branch ที่ `HEAD` ชี้อยู่

```bash
git branch
```

```text
* main
```

### 3.3 สร้างและสลับ branch: `git branch`, `git switch` และ `git checkout`

เริ่มจากการสร้าง branch ใหม่ด้วยคำสั่ง `git branch <ชื่อ>` คำสั่งนี้ **สร้างป้ายอย่างเดียวแต่ยังไม่ย้าย `HEAD`**

![แผนภาพผลหลังสั่ง git branch fix/model เกิดป้าย fix/model ที่ 22fb8b1 แต่ HEAD และเครื่องหมาย * ยังอยู่ที่ main](assets/w03-C-01.png)

```bash
git branch fix/model
git branch
```

```text
  fix/model
* main
```

สังเกตว่าเครื่องหมาย `*` ยังคงอยู่ที่ `main` ถ้ามีงานใน staging area และสร้าง commit ใหม่สำเร็จด้วย `git commit -m` ขณะดอกจัน `*` อยู่ที่ `main` ป้าย `main` จะเลื่อนไปข้างหน้า ไม่ใช่ `fix/model`

เมื่อต้องการย้ายไปทำงานบนกิ่งใหม่ ให้ใช้คำสั่ง `git switch <ชื่อ>`

![แผนภาพ HEAD ชี้ที่ * fix/model บน 22fb8b1 พร้อมกรอบอธิบายทางลัด git switch -c สำหรับใช้ใน LAB 2–3 และคำสั่งรุ่นเก่า git checkout](assets/w03-C-02.png)

```bash
git switch fix/model
git branch
```

```text
* fix/model
  main
```

ตอนนี้เครื่องหมาย `*` ย้ายมาที่ `fix/model` แล้ว

> **ตัวอย่างทางลัดสำหรับ LAB 2–3 (`git switch -c <ชื่อ>` — ไม่ต้องรันแทรกในลำดับของ LAB 1):**
> หากต้องการสร้าง branch ใหม่และย้าย `HEAD` เข้าไปทันทีในคำสั่งเดียว ใช้ทางลัด `git switch -c <ชื่อ>` ซึ่งให้ผลเหมือนสั่ง `git branch <ชื่อ>` ตามด้วย `git switch <ชื่อ>` ตัวอย่างการใช้งานจริงใน LAB 2 (หลังจากรวม `fix/scaling` เข้า `main` แล้ว):
>
> ```text
> Switched to a new branch 'metric/recall'
> ```
>
> *(จากคำสั่ง `git switch -c metric/recall` ใน LAB 2 ขั้นที่ 1)*

*หมายเหตุเกี่ยวกับคำสั่งรุ่นเก่า:* ในเอกสารหรือบทเรียนรุ่นก่อนอาจพบคำสั่ง `git checkout <ชื่อ>` เพื่อสลับ branch ซึ่งทำหน้าที่ได้เช่นเดียวกัน แต่ `git checkout` มีหน้าที่ปะปนกับงานคืนไฟล์ Git รุ่นใหม่จึงแยกคำสั่ง `git switch` ออกมาเพื่อใช้สลับและสร้าง branch โดยเฉพาะ

### 3.4 เปลี่ยนชื่อ ลบ branch และสิ่งที่เปลี่ยนในโฟลเดอร์เมื่อสลับ branch

**เปลี่ยนชื่อ branch ด้วย `git branch -m <ชื่อใหม่>`**

คำสั่ง `git branch -m <ชื่อใหม่>` จะเปลี่ยนชื่อของ **branch ที่ `HEAD` ชี้อยู่ในขณะนั้น** ดังนั้นก่อนสั่งเปลี่ยนชื่อต้องตรวจเครื่องหมาย `*` ด้วย `git branch` เสมอ เพื่อป้องกันการเผลอเปลี่ยนชื่อ `main` จากลำดับ LAB 1 ที่ตรวจสอบแล้วว่า `*` อยู่ที่ `fix/model` เราจึงเปลี่ยนชื่อเป็น `fix/scaling` ให้ตรงกับงานปรับสเกลข้อมูล

```bash
git branch -m fix/scaling
git branch
```

```text
* fix/scaling
  main
```

จากนั้นเมื่อแก้ `train.py` ให้ใช้ `make_pipeline(StandardScaler(), LogisticRegression())` แล้วรัน `python train.py` คำเตือน `ConvergenceWarning` จะหายไปและได้ `accuracy = 0.877` เมื่อสั่ง `git add` และ `git commit -m` ป้าย `fix/scaling` จะขยับไปที่ commit ใหม่ `0e566e0` ขณะที่ป้าย `main` ยังนิ่งอยู่ที่ `22fb8b1`

![แผนภาพเปลี่ยนชื่อป้ายเป็น fix/scaling และสร้าง commit 0e566e0 บน fix/scaling ขณะที่ป้าย main ยังอยู่ที่ 22fb8b1](assets/w03-D-01.png)

```bash
python train.py
git add train.py result.txt
git commit -m "Scale features to fix ConvergenceWarning"
git log --oneline --graph --all
```

```text
accuracy = 0.877
```

```text
[fix/scaling 0e566e0] Scale features to fix ConvergenceWarning
 2 files changed, 4 insertions(+), 2 deletions(-)
```

```text
* 0e566e0 (HEAD -> fix/scaling) Scale features to fix ConvergenceWarning
* 22fb8b1 (origin/main, origin/HEAD, main) Put days_late back: accuracy returns to 0.880
* e8ca78a Experiment: train without days_late
* 2f7fd4b Ignore data and model files, track result
* c994c14 Add training script with fixed random_state
* e4f237e Initial commit
```

ตัวเลือก `--graph` ใน `git log --oneline --graph --all` ช่วยวาดเส้นเชื่อมความสัมพันธ์ของ commit ส่วน `--all` แสดงประวัติของทุก branch ไม่ใช่เฉพาะ branch ที่ `HEAD` ชี้อยู่

**เมื่อสลับกลับ `main`: แยกไฟล์ที่ติดตามออกจากไฟล์ที่ ignore**

เมื่อสั่ง `git switch main` ไฟล์ทั้งหมดที่ Git ติดตาม (เช่น `train.py` และ `result.txt`) จะถูกเปลี่ยนกลับเป็นรุ่นของ `main` ทันที

![แผนภาพเมื่อสลับกลับ main ไฟล์ที่ติดตามอย่าง train.py และ result.txt กลับเป็นรุ่น 0.880 แต่ไฟล์ที่ ignore อย่าง model.pkl ยังคงค้างในเครื่อง](assets/w03-D-02.png)

```bash
git switch main
cat result.txt
grep -c StandardScaler train.py
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
accuracy = 0.880
```

```text
0
```

คำสั่ง `grep -c StandardScaler train.py` นับจำนวนบรรทัดที่มีคำว่า `StandardScaler` ได้ `0` ยืนยันว่าโค้ดบน `main` ยังไม่ถูกแตะต้อง ส่วนงานบน `fix/scaling` ไม่ได้หายไปไหน แต่เก็บอยู่ใน commit `0e566e0`

ข้อควรระวังในงาน ML คือ ไฟล์ที่อยู่ใน `.gitignore` เช่น `model.pkl` **ไม่ได้เปลี่ยนตาม branch** โมเดลบนดิสก์จึงยังคงเป็นไฟล์ที่เทรนล่าสุดจากกิ่งก่อนหน้า หากต้องการใช้งาน `model.pkl` ที่ตรงกับโค้ดของกิ่งปัจจุบันต้องรัน `python train.py` ใหม่

**ลบ branch ด้วย `git branch -d`**

เมื่อต้องการลบป้าย branch ต้องย้าย `HEAD` ออกจาก branch นั้นก่อน (Git ไม่อนุญาตให้ลบ branch ที่กำลังเปิดใช้งานอยู่) แล้วใช้ `git branch -d <ชื่อ>`

หากลองสั่งลบ `fix/scaling` ขณะที่ยังไม่ได้รวมเข้า `main` Git จะปฏิเสธเพื่อป้องกันไม่ให้งานที่ยังไม่ได้รวมหลุดออกจากสายอ้างอิง

![แผนภาพ git branch -d ปฏิเสธการลบกิ่ง fix/scaling ที่ยังไม่รวมเข้า main และกรอบอธิบายผลของคำสั่ง git branch -D](assets/w03-D-03.png)

```bash
git branch -d fix/scaling
```

```text
error: the branch 'fix/scaling' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D fix/scaling'
```

- **`git branch -d <ชื่อ>`** (ตัวพิมพ์เล็ก) เป็นวิธีลบที่ปลอดภัยกว่า Git จะตรวจว่ากิ่งนั้นถูกรวมเข้า branch ปัจจุบัน (หรือ upstream ที่ผูกไว้) แล้วหรือยัง การลบด้วย `-d` ลบเฉพาะป้ายชื่อเท่านั้น commit ยังคงอยู่ในประวัติครบถ้วน (อย่างไรก็ตาม หากกิ่งเคยผูก upstream ไว้ด้วย `-u` อย่างใน LAB 3 Git อาจยอมลบพร้อมคำเตือนแม้ยังไม่ได้รวมเข้า `main` จึงต้องตรวจผลและกราฟบน `main` ให้ครบก่อนลบเสมอ)
- ส่วนบรรทัด hint ที่ Git กล่าวถึง **`-D`** (ตัวพิมพ์ใหญ่) เป็นคำเตือนเรื่องการบังคับลบ (อธิบายรายละเอียดในสไลด์ประกอบ) **ไม่ใช้คำสั่งบังคับลบ `-D` ในแบบฝึกปฏิบัติของบทนี้**

---

## 4. merge: fast-forward, 3-way และ conflict

**merge** คือการนำงานจากอีก branch เข้ามารวมกับ branch ที่เรากำลังยืนอยู่ กฎสำคัญก่อนสั่ง `git merge` ทุกครั้งคือ **ต้องสลับไปอยู่บน branch ปลายทาง (กิ่งรับ เช่น `main`) ก่อนเสมอ**

### 4.1 Fast-forward merge: กิ่งรับไม่มี commit ใหม่

กรณีแรกคือหลังจากแยก `fix/scaling` ออกจาก `main` ที่ `22fb8b1` แล้ว `main` ไม่มี commit ใหม่เพิ่มเข้ามาเลย ขณะที่ `fix/scaling` เดินหน้าไป 1 commit ที่ `0e566e0`

![แผนภาพก่อน merge แบบ fast-forward โดย HEAD ชี้ที่ main ตรง 22fb8b1 และ fix/scaling นำหน้าไปที่ 0e566e0](assets/w03-E-01.png)

เมื่อเราอยู่บน `main` แล้วสั่ง `git merge fix/scaling` Git ไม่จำเป็นต้องสร้าง commit ใหม่ แต่เพียงเลื่อนป้าย `main` ไปข้างหน้าให้ชี้ที่ `0e566e0` เช่นเดียวกับ `fix/scaling` เรียกว่า **fast-forward merge** ประวัติจึงยังคงเป็นเส้นตรง

![แผนภาพหลัง Fast-forward และลบป้าย fix/scaling ด้วย git branch -d โดย main และ HEAD อยู่ที่ 0e566e0 ครบทั้ง 6 commit](assets/w03-E-02.png)

```bash
git merge fix/scaling
```

```text
Updating 22fb8b1..0e566e0
Fast-forward
 result.txt | 2 +-
 train.py   | 4 +++-
 2 files changed, 4 insertions(+), 2 deletions(-)
```

เมื่อรวมงานสำเร็จแล้ว เราสามารถลบป้าย `fix/scaling` ด้วย `git branch -d` และส่งงานขึ้น GitHub ได้ทันที

```bash
git branch -d fix/scaling
git push
```

```text
Deleted branch fix/scaling (was 0e566e0).
```

```text
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 474 bytes | 474.00 KiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
   22fb8b1..0e566e0  main -> main
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`To ...` และ `22fb8b1..0e566e0  main -> main`) เพื่อยืนยันว่าส่งขึ้น `main` สำเร็จ

### 4.2 3-way merge: สองสายแตกจากฐานเดียวกันแต่ไม่ชนกัน

ในงานทีมจริง สองคนมักเริ่มงานจาก `main` จุดเดียวกันพร้อมกัน ใน LAB 2 หลังจาก `main` อยู่ที่ `0e566e0` (รุ่นปรับสเกล) เกิดสองกิ่งพร้อมกันคือ

- กิ่ง **`metric/recall`** (ของคุณ): แก้ `train.py` และ `result.txt` ให้รายงาน `recall` คู่กับ `accuracy` ได้ commit `bf3ee40` (`accuracy = 0.877`, `recall = 0.625`)
- กิ่ง **`docs/data-columns`** (ของ Nida): เพิ่มตารางอธิบายคอลัมน์ข้อมูลใน `README.md` ได้ commit `7c4bf40`

เมื่อดูกราฟประวัติจะเห็นเส้นแยกออกเป็นสองทางจากฐานร่วม `0e566e0`

```bash
git log --oneline --graph --all
```

```text
* 7c4bf40 (HEAD -> docs/data-columns) Describe data columns in README
| * bf3ee40 (metric/recall) Report recall next to accuracy
|/
* 0e566e0 (origin/main, origin/HEAD, main) Scale features to fix ConvergenceWarning
* 22fb8b1 Put days_late back: accuracy returns to 0.880
* e8ca78a Experiment: train without days_late
* 2f7fd4b Ignore data and model files, track result
* c994c14 Add training script with fixed random_state
* e4f237e Initial commit
```

เมื่อสลับกลับ `main` แล้วรวมกิ่งแรก `metric/recall` จะยังเป็น **fast-forward** เพราะ `main` ยังอยู่ที่ฐาน `0e566e0` (ต้องสลับไป `main` และรอเห็นผล `Fast-forward` ก่อนจึงรวมกิ่งที่สอง)

```bash
git switch main
git merge metric/recall
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
Updating 0e566e0..bf3ee40
Fast-forward
 result.txt | 1 +
 train.py   | 8 ++++++--
 2 files changed, 7 insertions(+), 2 deletions(-)
```

แต่เมื่อจะรวมกิ่งที่สอง `docs/data-columns` เข้า `main` จะไม่สามารถเลื่อนป้ายตรงได้แล้ว เพราะปลาย `main` (`bf3ee40`) กับปลาย `docs/data-columns` (`7c4bf40`) ต่างมี commit ใหม่ต่อจากฐานร่วม `0e566e0`

![แผนภาพ 3-way merge ชี้จุดเปรียบเทียบ 3 จุด คือฐานร่วม 0e566e0 ปลาย main ที่ bf3ee40 และปลาย docs/data-columns ที่ 7c4bf40](assets/w03-F-01.png)

Git จึงใช้ **3-way merge** โดยเปรียบเทียบ 3 จุด ได้แก่ ฐานร่วม (`0e566e0`), ปลายกิ่งรับ (`bf3ee40`) และปลายกิ่งที่นำเข้า (`7c4bf40`) เนื่องจากสองฝั่งแก้ไขคนละไฟล์ (`train.py`/`result.txt` กับ `README.md`) Git จึงรวมความเปลี่ยนแปลงให้โดยอัตโนมัติและสร้าง **merge commit** ตัวใหม่ที่มี parent สองตัว

การใส่ `-m "<ข้อความ>"` ต่อท้าย `git merge` ใช้รูปแบบเดียวกับ `git commit -m` เพื่อกำหนดข้อความของ merge commit โดยตรงและป้องกันไม่ให้โปรแกรมแก้ข้อความเปิดค้างขึ้นมาบนหน้าจอ

![แผนภาพผลลัพธ์ของ 3-way merge ที่เกิด merge commit e687f43 ซึ่งมี parent สองตัวคือ bf3ee40 และ 7c4bf40](assets/w03-F-02.png)

```bash
git merge docs/data-columns -m "Merge branch docs/data-columns"
```

```text
Merge made by the 'ort' strategy.
 README.md | 8 ++++++++
 1 file changed, 8 insertions(+)
```

```bash
git log --oneline --graph --all
```

```text
*   e687f43 (HEAD -> main) Merge branch docs/data-columns
|\
| * 7c4bf40 (docs/data-columns) Describe data columns in README
* | bf3ee40 (metric/recall) Report recall next to accuracy
|/
* 0e566e0 (origin/main, origin/HEAD) Scale features to fix ConvergenceWarning
* 22fb8b1 Put days_late back: accuracy returns to 0.880
* e8ca78a Experiment: train without days_late
* 2f7fd4b Ignore data and model files, track result
* c994c14 Add training script with fixed random_state
* e4f237e Initial commit
```

หลังรวมงานครบแล้วจึงลบป้ายทั้งสองกิ่งด้วย `git branch -d metric/recall` และ `git branch -d docs/data-columns` จากนั้น `git push` ขึ้น GitHub

### 4.3 Merge conflict: สองฝั่งแก้บรรทัดเดียวกัน

หากสอง branch แก้ไข **บรรทัดเดียวกันของไฟล์เดียวกันเป็นคนละค่า** Git ไม่สามารถตัดสินแทนทีมได้ว่าควรเก็บค่าใด จึงหยุดกระบวนการ merge ไว้กลางทางและแจ้ง **conflict**

เหตุการณ์ใน LAB 2 เกิดขึ้นหลัง `e687f43` เมื่อกิ่ง `exp/test-size-30` (`21b9e5f`) ทดลองเปลี่ยนสัดส่วนชุดทดสอบเป็น `test_size=0.3` (ได้ `accuracy = 0.882`, `recall = 0.636`) ขณะที่บน `main` (`f623d3b`) ทีมตกลงปรับมาตรฐานเป็น `test_size=0.25` (ได้ `accuracy = 0.882`, `recall = 0.627`)

เมื่ออยู่บน `main` แล้วสั่ง `git merge exp/test-size-30` จะเกิด conflict พร้อมกัน 2 ไฟล์คือ `result.txt` และ `train.py`

![แผนภาพการถอยจาก conflict ระหว่าง main ที่ test_size=0.25 กับ exp/test-size-30 ที่ test_size=0.3 ด้วย git merge --abort จนกลับมา working tree clean](assets/w03-G-01.png)

```bash
git merge exp/test-size-30
```

```text
Auto-merging result.txt
CONFLICT (content): Merge conflict in result.txt
Auto-merging train.py
CONFLICT (content): Merge conflict in train.py
Automatic merge failed; fix conflicts and then commit the result.
```

```bash
git status
```

```text
Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   result.txt
	both modified:   train.py
```

*(แสดงเฉพาะส่วนรายการไฟล์ที่ชนจากผล `git status` — บนหน้าจอจริงจะมีคำแนะนำของ Git ให้ใช้ `git merge --abort` หรือปิดการรวมแบบไม่ระบุ `-m` ด้วย แต่ในวิชานี้ให้ปิดการรวมด้วย `git commit -m "<ข้อความ>"` เสมอ)*

**อ่านเครื่องหมาย conflict marker**

Git จะใส่เครื่องหมาย 3 บรรทัดลงในไฟล์ที่ชนกันเพื่อให้เราเทียบทั้งสองฝั่ง

![แผนภาพโครงสร้าง conflict marker ใน train.py บรรทัด 16–20 แยกฝั่งบน HEAD (test_size=0.25) กับฝั่งล่าง exp/test-size-30 (test_size=0.3)](assets/w03-G-02.png)

เนื้อหาช่วงที่ชนกันใน `train.py` เมื่อเปิดดูในตัวแก้ไฟล์ (บรรทัด 16–20) มีลักษณะดังนี้

```python
<<<<<<< HEAD
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
=======
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
>>>>>>> exp/test-size-30
```

และเมื่อเปิดดู `result.txt` ด้วย `cat result.txt`

```bash
cat result.txt
```

```text
accuracy = 0.882
<<<<<<< HEAD
recall = 0.627
=======
recall = 0.636
>>>>>>> exp/test-size-30
```

- ระหว่าง `<<<<<<< HEAD` ถึง `=======` คือเนื้อหาของ branch ที่เรายืนอยู่ (`main`)
- ระหว่าง `=======` ถึง `>>>>>>> exp/test-size-30` คือเนื้อหาของ branch ที่กำลังรวมเข้ามา (`exp/test-size-30`)
- ใน `result.txt` บรรทัด `accuracy = 0.882` ไม่ชนกันเพราะทั้งสองฝั่งได้ค่าเท่ากันพอดี จึงมี conflict เฉพาะบรรทัด `recall`

**ถอยก่อนตัดสินใจด้วย `git merge --abort`**

หากเกิด conflict แล้วยังไม่พร้อมตัดสินใจ หรือต้องการกลับไปตรวจสอบสถานะก่อนรวม ให้สั่ง `git merge --abort` Git จะล้างเครื่องหมาย conflict ทั้งหมดและคืนไฟล์กลับสู่สภาพก่อนเริ่ม merge (เมื่อเริ่มจากสถานะสะอาดจึงกลับมา `working tree clean` ตามเดิม)

```bash
git merge --abort
git status
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

**แก้ conflict และสร้างไฟล์ผลใหม่จากโค้ด**

เมื่อพร้อมแก้ ให้สั่ง `git merge exp/test-size-30` อีกครั้งแล้วทำตาม 4 ขั้นตอน

![แผนภาพขั้นตอนปิด conflict ตั้งแต่แก้ train.py รัน python train.py สร้าง result.txt ใหม่ ไปจนถึง git add และ git commit -m ได้ merge commit 1df5913](assets/w03-G-03.png)

1. **แก้ไฟล์โค้ด (`train.py`)**: ลบเครื่องหมาย `<<<<<<< HEAD`, `=======`, `>>>>>>> exp/test-size-30` และบรรทัดของฝั่ง `test_size=0.3` ออก ให้เหลือเฉพาะบรรทัด `test_size=0.25, random_state=42` ตามที่ทีมตกลง (หากลบเครื่องหมายไม่ครบ Python จะแจ้ง `SyntaxError`)
2. **ห้ามแก้ไฟล์ผล (`result.txt`) ด้วยมือ**: เพราะ `result.txt` เป็นไฟล์ผลลัพธ์ที่สร้างจากโค้ด ให้รัน `python train.py` ใหม่ เพื่อให้สคริปต์เขียนไฟล์ผลที่ตรงกับโค้ดจริงเสมอ
3. **แจ้ง Git ว่าแก้แล้วด้วย `git add`**: เมื่อสั่ง `git add train.py result.txt` แล้วตรวจด้วย `git status` จะเห็นว่าไฟล์พร้อมปิดการรวมแล้ว
4. **ปิดการ merge ด้วย `git commit -m`**: สร้าง merge commit และตรวจสอบด้วย `git log -1`

```bash
python train.py
git add train.py result.txt
git status
```

```text
accuracy = 0.882
recall = 0.627
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

All conflicts fixed but you are still merging.
```

*(บรรทัดถัดไปบนหน้าจอจริงเป็นคำแนะนำของ Git ให้ปิดการรวมแบบไม่ระบุ `-m` แต่ในวิชานี้ให้ปิดการรวมด้วย `git commit -m "<ข้อความ>"` เสมอ)*

```bash
git commit -m "Merge exp/test-size-30: keep test_size 0.25"
git log -1
```

```text
[main 1df5913] Merge exp/test-size-30: keep test_size 0.25
```

```text
commit 1df59132d9b195fc088583a91ae4e2ec97a530ce (HEAD -> main)
Merge: f623d3b 21b9e5f
Author: Somchai Student <student@example.com>
Date:   Wed Dec 9 10:12:00 2026 +0700

    Merge exp/test-size-30: keep test_size 0.25
```

บรรทัด `Merge: f623d3b 21b9e5f` ยืนยันว่า `1df5913` เป็น merge commit ที่มี parent สองตัว แม้เนื้อหาสุดท้ายจะเลือกใช้ `0.25` แต่ประวัติยังเก็บบันทึกไว้ว่าทีมเคยทดลอง `0.3` จากนั้นจึงลบป้าย `exp/test-size-30` ด้วย `git branch -d` และ `git push` ขึ้น GitHub

---

## 5. remote branch, pull request และข้อควรระวังในงาน ML

ในทีมจริง เราไม่รวมการทดลองปรับโมเดลเข้า `main` ด้วยตนเองทันที แต่ส่ง branch ขึ้น GitHub เพื่อเปิด **pull request** ให้เพื่อนร่วมทีมตรวจโค้ดและตัววัดก่อน

### 5.1 remote branch และวงจร pull request

branch ที่สร้างในเครื่อง (เช่น `exp/oversample`) ยังมีอยู่เฉพาะใน local repository เท่านั้น จนกว่าจะส่งขึ้น GitHub ด้วยคำสั่ง `git push -u origin <ชื่อ>`

![แผนภาพเปิด Pull Request บน GitHub เปรียบเทียบกิ่งผู้รับ base: main กับกิ่งเสนอ compare: exp/oversample ที่มี commit a60c6b1](assets/w03-H-01.png)

```bash
git push -u origin exp/oversample
```

```text
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 537 bytes | 537.00 KiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
 * [new branch]      exp/oversample -> exp/oversample
branch 'exp/oversample' set up to track 'origin/exp/oversample'.
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`* [new branch]      exp/oversample -> exp/oversample` และ `branch 'exp/oversample' set up to track 'origin/exp/oversample'.`) เพื่อยืนยันว่าสร้าง branch บน remote และผูกการติดตามแล้ว

ตัวเลือก `-u` ผูกกิ่ง `exp/oversample` ในเครื่องให้ติดตาม `origin/exp/oversample` บน GitHub เพื่อให้ครั้งถัดไปที่แก้โค้ดบนกิ่งนี้สามารถพิมพ์สั้น ๆ ว่า `git push` ได้ทันที

**Pull request (PR)** บน GitHub คือคำขอรวม branch ทดลองเข้ากับ branch ฐาน (ระบุเป็น `base: main ← compare: exp/oversample`) โดยมีขั้นตอนหลัก 4 จังหวะ

1. **เปิด PR**: กด **Compare & pull request** ระบุผลวัดก่อน–หลังและวิธีที่ใช้ เพื่อให้ผู้ตรวจเข้าใจบริบททันที
2. **ตรวจโค้ดรายบรรทัด**: ผู้ตรวจเปิดแท็บ **Files changed** อ่าน diff ของ `train.py` และ `result.txt` แล้วเขียน **Comment** ที่บรรทัดที่มีปัญหา
3. **แก้ใน branch เดิมแล้ว `git push`**: ผู้สร้าง PR แก้ไขโค้ดในเครื่อง รัน `python train.py` ทำ `git add`, `git commit -m` และ `git push` โดยไม่ต้องเปิด PR ใหม่ commit ที่แก้ (`1bafb1e`) จะต่อเข้าใน PR เดิมโดยอัตโนมัติ

![แผนภาพหลังแก้โค้ดแล้ว git push commit 1bafb1e (class_weight="balanced") บน exp/oversample เข้า PR เดิมอัตโนมัติ พร้อมตรวจ diff ซ้ำว่าไม่มี pd.concat](assets/w03-H-02.png)

```bash
git commit -m "Remove leakage: use class_weight balanced instead of oversampling"
git push
```

```text
[exp/oversample 1bafb1e] Remove leakage: use class_weight balanced instead of oversampling
 2 files changed, 6 insertions(+), 6 deletions(-)
```

```text
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 544 bytes | 544.00 KiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/student/complaint-urgency.git
   a60c6b1..1bafb1e  exp/oversample -> exp/oversample
```

สำหรับผลของ `git push` บรรทัดที่ต้องดูคือสองบรรทัดสุดท้าย (`To ...` และ `a60c6b1..1bafb1e  exp/oversample -> exp/oversample`) เพื่อยืนยันว่าส่ง commit แก้ไขขึ้น `exp/oversample` แล้ว

4. **รวมบน GitHub แล้ว `git pull` ลงเครื่อง**: เมื่อตรวจ `Files changed` ซ้ำจนมั่นใจแล้ว จึงกด **Create a merge commit → Confirm merge** เมื่อสถานะเป็น **Merged** แล้วกด **Delete branch** บนเว็บ (ปุ่มนี้ลบเฉพาะป้าย branch บน GitHub แต่ประวัติสอง commit `a60c6b1` และ `1bafb1e` ยังอยู่ครบ)

ข้อสำคัญคือการรวม PR เกิดขึ้นบน GitHub เท่านั้น ปลาย `main` ในเครื่องยังเป็นรุ่นก่อนรวม (`1df5913`, recall 0.627) ต้องสลับกลับ `main` แล้วสั่ง `git pull` และตรวจสอบผลลัพธ์กับกราฟให้เรียบร้อยก่อนลบป้าย branch ในเครื่องด้วย `git branch -d`

![แผนภาพหลัง Merge PR บน GitHub ได้ merge commit 94261fb ที่มีสอง parent คือ 1df5913 กับ 1bafb1e (คงสาย a60c6b1 → 1bafb1e) แล้วกลับมาสั่ง git switch main และ git pull ก่อนลบป้าย exp/oversample](assets/w03-H-03.png)

```bash
git switch main
git pull
cat result.txt
```

```text
remote: Enumerating objects: 1, done.
remote: Counting objects: 100% (1/1), done.
remote: Total 1 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Unpacking objects: 100% (1/1), 261 bytes | 261.00 KiB/s, done.
From https://github.com/student/complaint-urgency
   1df5913..94261fb  main       -> origin/main
Updating 1df5913..94261fb
Fast-forward
 result.txt | 4 ++--
 train.py   | 2 +-
 2 files changed, 3 insertions(+), 3 deletions(-)
```

สำหรับผลของ `git pull` บรรทัดที่ต้องดูคือตั้งแต่ `From ...` ลงมา (`1df5913..94261fb  main -> origin/main` และ `Fast-forward`) เพื่อยืนยันว่าดึงอัปเดตลง `main` สำเร็จ แต่ `Fast-forward` เพียงอย่างเดียวยังไม่ยืนยันว่าได้ merge commit ของ PR ต้องตรวจทั้งค่าใน `result.txt` และกราฟ `git log --oneline --graph --all` ด้านล่างควบคู่กัน

```text
accuracy = 0.854
recall = 0.843
```

```bash
git log --oneline --graph --all
```

```text
*   94261fb (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1 from student/exp/oversample
|\
| * 1bafb1e (origin/exp/oversample, exp/oversample) Remove leakage: use class_weight balanced instead of oversampling
| * a60c6b1 Oversample urgent rows and use RandomForest
|/
*   1df5913 Merge exp/test-size-30: keep test_size 0.25
|\
| * 21b9e5f Try test_size 0.3
* | f623d3b Use test_size 0.25 as agreed by the team
|/
*   e687f43 Merge branch docs/data-columns
|\
| * 7c4bf40 Describe data columns in README
* | bf3ee40 Report recall next to accuracy
|/
* 0e566e0 Scale features to fix ConvergenceWarning
* 22fb8b1 Put days_late back: accuracy returns to 0.880
* e8ca78a Experiment: train without days_late
* 2f7fd4b Ignore data and model files, track result
* c994c14 Add training script with fixed random_state
* e4f237e Initial commit
```

ก่อนลบป้ายในเครื่อง ให้ตรวจให้ครบทุกจุด: (1) อยู่บน `main` และ `result.txt` แสดง `0.854 / 0.843` (2) กราฟมีจุดรวม PR (`94261fb` ที่มีสอง parent คือ `1df5913` และ `1bafb1e`) พร้อมประวัติสอง commit ของกิ่งทดลอง (`a60c6b1` และ `1bafb1e`) ครบถ้วน หากขาดจุดรวม PR หรือเผลอเลือก Squash บนเว็บ ให้เก็บกิ่งไว้และปรึกษาผู้สอนทันที (อย่ารีบสั่ง `git branch -d` เพราะกิ่งที่เคยผูก upstream ไว้ด้วย `-u` อาจยอมลบได้แม้ยังไม่รวมเป็น merge commit บน `main`) เมื่อตรวจครบแล้วจึงลบป้ายในเครื่อง

```bash
git branch -d exp/oversample
```

```text
Deleted branch exp/oversample (was 1bafb1e).
```

### 5.2 ทำไม accuracy อย่างเดียวหลอกเราได้เมื่อข้อมูลไม่สมดุล

ใน `complaints.csv` จำนวน 2,000 แถว มีคำร้องเร่งด่วนจริง 461 แถว (23.1%) ซึ่งจัดเป็น **ข้อมูลไม่สมดุล (imbalanced data)**

![แผนภาพชุดทดสอบ 400 เรื่องที่มีคำร้องเร่งด่วน 80 เรื่อง เทียบรุ่น Week 02 กับโมเดลที่ตอบไม่เร่งด่วนทุกเรื่อง](assets/w03-I-01.png)

เมื่อแบ่งชุดทดสอบ 20% (400 เรื่อง มีคำร้องเร่งด่วนจริง 80 เรื่อง)

- โมเดลที่ตอบว่า "ไม่เร่งด่วน" ทุกเรื่องโดยไม่เรียนรู้อะไรเลย จะได้ **accuracy = 0.800** แต่ **recall = 0.000** เพราะพลาดคำร้องเร่งด่วนทั้ง 80 เรื่อง
- โมเดลตอนจบ Week 02 ได้ **accuracy = 0.880** ดูสูง แต่เมื่อวัด **recall** (สัดส่วนคำร้องเร่งด่วนจริงที่โมเดลจับได้) จะได้เพียง **0.637** นั่นคือจับได้ 51 เรื่อง และ**พลาดคำร้องเร่งด่วนไปถึง 29 จาก 80 เรื่อง**
- เมื่อปรับสเกลด้วย `StandardScaler` ใน `make_pipeline` เพื่อแก้ `ConvergenceWarning` โมเดลได้ **accuracy = 0.877**, **recall = 0.625** (จับได้ 50 พลาด 30 จาก 80 เรื่อง) ข้อดีของ `make_pipeline` คือ `StandardScaler` จะเรียนรู้ค่าเฉลี่ยและส่วนเบี่ยงเบนมาตรฐานจากชุด `train` เท่านั้น ไม่ดึงสถิติจากชุด `test` มาปน

นอกจากนี้ **การเทียบผลโมเดลต้องเทียบกับชุดทดสอบเดียวกันเสมอ** เมื่อทีมเปลี่ยนข้อตกลงเป็น `test_size=0.25` ชุดทดสอบจะมี 500 เรื่อง (คำร้องเร่งด่วนจริง 102 เรื่อง) รุ่นปรับสเกลได้ `accuracy = 0.882`, `recall = 0.627` (จับได้ 64, พลาด 38, แจ้งเตือนเกิน 21) จึงไม่ควรนำตัวเลขจากชุด 20% (400 เรื่อง) หรือชุด 30% (600 เรื่อง, `0.882 / 0.636`) มาเปรียบเทียบตรง ๆ กับชุด 25%

### 5.3 Data leakage และ trade-off ของ `class_weight="balanced"`

**Data leakage** คือการที่ข้อมูลจากชุดทดสอบหลุดเข้าไปอยู่ในขั้นตอนการฝึก ทำให้ค่าที่วัดได้สูงเกินความเป็นจริง

ใน LAB 3 กิ่ง `exp/oversample` มีการพยายามเพิ่ม recall โดยคัดลอกแถวคำร้องเร่งด่วนเพิ่มอีก 3 ชุดด้วย `pd.concat([df, urgent_rows, urgent_rows, urgent_rows])` (บรรทัด 11–12 ของ `train.py`) **ก่อน** สั่ง `train_test_split` (บรรทัด 16) แล้วใช้ `RandomForestClassifier` ผลคือ

- ชุดทดสอบ 25% ขยายขนาดจาก 500 แถวเป็น **846 แถว** (มีแถวเร่งด่วน 447 แถว)
- พบคำร้องต้นทางซ้ำข้ามชุดระหว่างฝั่งฝึกและฝั่งทดสอบ และชุดทดสอบเปลี่ยนจาก 500 เป็น 846 แถว พร้อมเปลี่ยนโมเดลเป็น `RandomForestClassifier` จึงใช้ **accuracy = 0.937** และ **recall = 0.991** ตัดสินว่าโมเดลดีขึ้นไม่ได้ ต้องวัดใหม่บนชุดทดสอบดิบ 25% (500 แถว) เดิม

![แผนภาพวิธีแก้ data leakage โดยไม่คัดลอกแถวก่อนแบ่ง แบ่งข้อมูลดิบ 25% คงชุดทดสอบ 500 แถว แล้วถ่วงน้ำหนักด้วย class_weight="balanced" เฉพาะตอนฝึก ได้ 0.854 และ 0.843](assets/w03-I-02.png)

วิธีแก้ที่ถูกต้องคือ **แบ่งข้อมูลดิบเป็น train/test ก่อนเสมอ** เพื่อไม่ให้ชุดทดสอบถูกแตะต้อง และใช้ `LogisticRegression(class_weight="balanced")` ใน `make_pipeline` เดิม เพื่อให้น้ำหนักความสำคัญกับคำร้องเร่งด่วนเพิ่มขึ้นเฉพาะตอนฝึกโมเดล

ตารางต่อไปนี้สรุปผลวัดจริงของทุกรุ่นในบทนี้

| รุ่นการทดลอง | ชุดทดสอบ (เร่งด่วนจริง) | accuracy | recall | จับได้ (TP) | พลาด (FN) | แจ้งเตือนเกิน (FP) | หมายเหตุ |
|---|---|---:|---:|---:|---:|---:|---|
| ตอบ "ไม่เร่งด่วน" ทุกเรื่อง | 20% · 400 แถว (80) | 0.800 | 0.000 | 0 | 80 | 0 | เกณฑ์อ้างอิงพื้นฐาน |
| รุ่นจบ Week 02 (ยังไม่ปรับสเกล) | 20% · 400 แถว (80) | 0.880 | 0.637 | 51 | 29 | 19 | มี `ConvergenceWarning` |
| ปรับสเกล (`fix/scaling` + `metric/recall`) | 20% · 400 แถว (80) | 0.877 | 0.625 | 50 | 30 | 19 | ไม่มีคำเตือน |
| ทดลอง `test_size=0.3` (`exp/test-size-30`) | 30% · 600 แถว (129) | 0.882 | 0.636 | 82 | 47 | 24 | คนละขนาดชุดทดสอบ |
| ฐานของทีม `test_size=0.25` (บน `main`) | 25% · 500 แถว (102) | 0.882 | 0.627 | 64 | 38 | 21 | ฐานเปรียบเทียบของ LAB 3 |
| คัดลอกแถวก่อนแบ่ง + RandomForest (รั่ว) | 25% · 846 แถว (447) | 0.937 | 0.991 | 443 | 4 | 49 | **data leakage ใช้ตัดสินไม่ได้** |
| ปรับสเกล + `class_weight="balanced"` | 25% · 500 แถว (102) | 0.854 | 0.843 | 86 | 16 | 57 | เทียบชุด 25% เดียวกับฐาน |

**Trade-off ที่ทีมต้องพิจารณา:** เมื่อเทียบกับฐาน `test_size=0.25` บนชุดทดสอบ 500 เรื่องเดียวกัน รุ่น `class_weight="balanced"` ทำให้คำร้องเร่งด่วนที่พลาดลดลงจาก **38 เหลือ 16 เรื่อง** (จับเพิ่มได้ 22 เรื่อง) แต่แลกกับคำร้องไม่ด่วนที่ถูกแจ้งเตือนเกินเพิ่มจาก **21 เป็น 57 เรื่อง** (เพิ่มขึ้น 36 เรื่อง) ทำให้จำนวนคำร้องที่เข้าคิวเร่งด่วนทั้งหมดเพิ่มจาก 85 เป็น 143 เรื่อง (เพิ่มขึ้น 58 เรื่องต่อ 500 คำร้อง) และ accuracy ลดจาก 0.882 เป็น 0.854

![แผนภาพถาดแจ้งเตือนเปรียบเทียบบนชุดทดสอบ 25% ระหว่างรุ่นฐานกับรุ่น balanced ที่ลดเรื่องพลาดจาก 38 เป็น 16 แต่เพิ่มแจ้งเตือนเกินจาก 21 เป็น 57](assets/w03-I-03.png)

### 5.4 Git ช่วยงาน ML ตรงไหน — และไม่ได้ช่วยตรงไหน

Git ช่วยให้ทีมทดลองได้หลายแนวโดยไม่กระทบ `main` ผ่าน **branch**, บันทึกผู้ทำการทดลองผ่าน **`git config`**, รวมงานที่ทำพร้อมกันผ่าน **3-way merge**, บังคับให้ทีมตกลงเมื่อค่าตั้งชนกันผ่าน **conflict** และเปิดพื้นที่ให้ตรวจโค้ดรายบรรทัดก่อนรับเข้าสายหลักผ่าน **pull request**

แต่สิ่งที่ Git **ไม่ได้ช่วย** คือการตรวจสอบความถูกต้องทางสถิติและหลัก ML Git แสดงให้เห็นเพียงว่าบรรทัดใดเพิ่มหรือลบ แต่ไม่สามารถเตือนได้ว่า `pd.concat` ก่อน `train_test_split` ทำให้เกิด data leakage หรือการเพิ่มคิวแจ้งเตือนอีก 58 เรื่องคุ้มกับกำลังคนของทีมบริการลูกค้าหรือไม่ การตัดสินใจเหล่านี้ยังคงต้องอาศัยผู้ตรวจโค้ดและเจ้าของโจทย์

---

## 6. สรุป ตารางคำสั่ง คู่มือปฏิบัติ และอ้างอิง

### 6.1 คำตอบสำหรับคำถามของพี่เลี้ยง

1. **รุ่น 0.880 พลาดคำร้องด่วนกี่เรื่อง:** บนชุดทดสอบ 20% (400 เรื่อง มีคำร้องเร่งด่วนจริง 80 เรื่อง) รุ่นตอนจบ Week 02 ได้ `accuracy = 0.880` และ `recall = 0.637` จับได้ 51 เรื่อง และ**พลาดคำร้องเร่งด่วน 29 จาก 80 เรื่อง**
2. **จะลดจำนวนที่พลาดอย่างไรโดย `main` ไม่พัง และทีมต้องดูคำร้องเพิ่มเท่าไร:** แยกงานแต่ละขั้นไปทำบน branch เพื่อไม่ให้ปลาย `main` เสียหาย บนชุดทดสอบ 25% เดียวกัน (500 เรื่อง มีคำร้องเร่งด่วนจริง 102 เรื่อง) การใช้ `class_weight="balanced"` ลดคำร้องเร่งด่วนที่พลาดจาก **38 เหลือ 16 เรื่อง** (`recall` เพิ่มจาก 0.627 เป็น 0.843) แต่แลกกับแจ้งเตือนเกินเพิ่มจาก **21 เป็น 57 เรื่อง** (`accuracy = 0.854`) ทำให้ทีมบริการลูกค้าต้องตรวจคิวเร่งด่วนเพิ่ม 58 เรื่องต่อคำร้อง 500 เรื่อง จึงควรประเมินกำลังคนก่อนนำขึ้นใช้งานจริง
3. **ใครตรวจก่อนรับ:** ใช้ **pull request** บน GitHub ให้เพื่อนร่วมทีมตรวจ `Files changed` และแสดงความเห็นรายบรรทัดก่อนรวมเข้า `main` ซึ่งช่วยดักจับปัญหา data leakage (`recall = 0.991`) ได้ก่อนเข้าสู่รุ่นหลัก

### 6.2 ตารางสรุปคำสั่ง Git ของสัปดาห์นี้

| กลุ่ม | คำสั่ง | หน้าที่ |
|---|---|---|
| ตั้งค่า | `git config --list` | แสดงรายการค่าตั้งทั้งหมดที่มีผลใน repository ปัจจุบัน |
| ตั้งค่า | `git config <key>` / `git config --global <key>` | อ่านค่าตั้งที่มีผลจริง หรืออ่านเฉพาะระดับ `--global` เช่น `user.name`, `init.defaultBranch`, `pull.rebase` |
| ตั้งค่า | `git config --local user.name "<ชื่อ>"` / `user.email "<อีเมล>"` | กำหนดชื่อและอีเมลผู้เขียน commit เฉพาะ repository ปัจจุบัน (ทับ `--global`) |
| ตั้งค่า | `git config --global init.defaultBranch main` | กำหนดให้ repository ที่สร้างใหม่ในเครื่องใช้ชื่อ branch หลักว่า `main` |
| ตั้งค่า | `git config --global pull.rebase false` | กำหนดให้ `git pull` รวมงานด้วย merge เมื่อประวัติในเครื่องกับ remote แตกทาง |
| จัดการ branch | `git branch` | แสดงรายชื่อ branch ในเครื่อง (`*` คือ branch ที่ `HEAD` ชี้อยู่) |
| จัดการ branch | `git branch <ชื่อ>` | สร้างป้าย branch ใหม่ที่ commit ปัจจุบันโดยยังไม่ย้าย `HEAD` |
| จัดการ branch | `git switch <ชื่อ>` / `git switch -c <ชื่อ>` | สลับ `HEAD` ไปยัง branch ที่มีอยู่ / สร้าง branch ใหม่แล้วสลับทันที (คำสั่งรุ่นเก่าคือ `git checkout`) |
| จัดการ branch | `git branch -m <ชื่อใหม่>` | เปลี่ยนชื่อของ branch ที่ `HEAD` ชี้อยู่ (ตรวจ `*` ก่อนสั่งเสมอ) |
| จัดการ branch | `git branch -d <ชื่อ>` | ลบป้าย branch ที่รวมงานแล้ว (ปลอดภัย · ไม่ใช้การบังคับลบใน LAB) |
| รวมงาน | `git merge <branch>` | รวมงานจาก `<branch>` เข้าสู่ branch ที่เรายืนอยู่ |
| รวมงาน | `git merge <branch> -m "<ข้อความ>"` | รวมงานแบบ 3-way พร้อมระบุข้อความ merge commit โดยไม่เปิดโปรแกรมแก้ข้อความ |
| รวมงาน | `git merge --abort` | ยกเลิกการ merge ที่ติด conflict และคืนไฟล์กลับสภาพก่อนเริ่ม merge |
| ดูประวัติ | `git log --oneline --graph --all` | แสดงกราฟ commit แบบย่อของทุก branch |
| ดูประวัติ | `git log -1` | แสดงรายละเอียดเต็มของ commit ล่าสุด รวม `Author` (และแสดงบรรทัด `Merge:` สอง parent เมื่อ commit ล่าสุดเป็น merge commit) |
| ทำงานกับ remote | `git push -u origin <branch>` | ส่ง branch ขึ้น GitHub ครั้งแรกและผูกการติดตามไว้กับ `origin/<branch>` |
| ทำงานกับ remote | `git pull` | ดึงและรวม commit ใหม่จาก GitHub ลงมาใน branch ปัจจุบัน |

### 6.3 คู่มือปฏิบัติ (LAB 1–3) และสิ่งที่ต้องส่ง

แบบฝึกปฏิบัติของสัปดาห์นี้แยกเป็น 3 โฟลเดอร์ โดยใช้สองหน้าต่างคู่กันบนไฟล์ชุดเดียวกัน: พิมพ์คำสั่งทั้งหมดผ่าน **PowerShell (Windows) หรือ Terminal (macOS)** ที่ `ssh root@localhost -p 2222` และแก้ไขไฟล์โค้ดผ่าน **ตัวแก้ไฟล์ของ JupyterLab** (`localhost:8885/lab`) โดย**ปิดแท็บไฟล์ใน JupyterLab ก่อนสั่ง `git switch`, `git merge` หรือ `git pull` ทุกครั้ง** และใช้ **GitHub บนเว็บ** สำหรับขั้นตอน pull request ใน LAB 3

1. **[LAB 1 · ตั้งค่าและทดลองบน branch แล้ว merge แบบ fast-forward](01_LAB1/README.md)** — ตรวจจุดเริ่มต้น ตั้งค่า `pull.rebase false` สร้าง สลับ และเปลี่ยนชื่อ branch ปรับสเกลแก้คำเตือน และรวมแบบ fast-forward
2. **[LAB 2 · สองคนทำพร้อมกัน: 3-way merge และ conflict](02_LAB2/README.md)** — จำลองบทบาท Nida ด้วย `--local` รวมสองกิ่งแบบ 3-way merge แล้วฝึกถอยและแก้ conflict ของ `test_size`
3. **[LAB 3 · pull request ดักจับ data leakage](03_LAB3/README.md)** — ส่งกิ่ง `exp/oversample` ขึ้น GitHub เปิด pull request ตรวจหาจุดรั่วใน `Files changed` แก้เป็น `class_weight="balanced"` บนกิ่งเดิม แล้วรวมและ `git pull` ลงเครื่อง

**สิ่งที่ต้องส่ง**

1. ลิงก์ pull request ที่สถานะ **Merged** (ใน repository แบบ private ที่เชิญผู้สอนแล้วตาม Week 02) หรือภาพหน้าจอแท็บ **Conversation** และ **Files changed** (ทั้งก่อนแก้และหลังแก้) ที่ปิดข้อมูลส่วนตัวแล้ว
2. ภาพกราฟประวัติสุดท้ายบน `main` (`git log --oneline --graph --all`) และผลลัพธ์จาก `cat result.txt`
3. คำตอบสั้น 3 ข้อ ได้แก่ (ก) ค่า `--local` ต่างจาก `--global` อย่างไร และมีผลต่อช่อง `Author` ของ commit กับบัญชี/สิทธิ์บน GitHub อย่างไร (ข) เหตุใด `recall = 0.991` จึงใช้ตัดสินไม่ได้ และควรจัดการอย่างไรเมื่อ `result.txt` เกิด conflict (ค) คำแนะนำสั้น ๆ ให้พี่เลี้ยงโดยอ้างตัวเลขเรื่องด่วนที่พลาดและแจ้งเตือนเกินบนชุดทดสอบ 25%

*ใน Week 04 เราจะต่อยอดสู่เรื่อง **ย้อนการเปลี่ยนแปลง และตั้งชื่อรุ่นของโมเดล** เพื่อรับมือเมื่อต้องย้อนงานบนประวัติร่วมกันและกำกับรุ่นโมเดลที่พร้อมใช้งานได้อย่างชัดเจน*

---

## อ้างอิง

- Git, [git-branch](https://git-scm.com/docs/git-branch), [git-switch](https://git-scm.com/docs/git-switch), [git-merge](https://git-scm.com/docs/git-merge) และ [git-config](https://git-scm.com/docs/git-config)
- GitHub Docs, [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- scikit-learn, [LogisticRegression (`class_weight`)](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html) และ [recall_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html)
- scikit-learn, [Common pitfalls and recommended practices: Data leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)
