# Week 02 — เริ่มใช้ Git กับ GitHub ในงาน ML

**ภาคทฤษฎี · Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 1 จาก 3

เมื่อทีมรายงานผลของโมเดล เราต้องบอกได้ว่าโค้ดอยู่ที่ไหน ผลที่รายงานมาจากโค้ดรุ่นใด และระหว่างสองรุ่นมีอะไรเปลี่ยน บทนี้ใช้กรณีศึกษาการคัดแยกคำร้องเร่งด่วนเพื่ออธิบายว่า Git และ GitHub ช่วยตอบคำถามเหล่านี้อย่างไร

**[เปิดสไลด์ทฤษฎี](Week02_Git_Slides.html)** · เปิดไฟล์ HTML ในเบราว์เซอร์ ใช้ลูกศรเปลี่ยนหน้า กด O เพื่อเปิดสารบัญ และคลิกภาพเพื่อขยาย

> **คู่มือปฏิบัติแยกตามลำดับ**
>
> [LAB 1 · เชื่อม GitHub กับ devtools](00_LAB1/README.md) → [LAB 2 · เทรนโมเดลและบันทึกโค้ด](01_LAB2/README.md) → [LAB 3 · ตรวจความต่างและส่งงาน](03_LAB3/README.md)

## ลำดับของบท

| ส่วน | เรื่อง | เมื่ออ่านจบ |
|---|---|---|
| [1](#1-สถานการณ์ของสัปดาห์นี้-งานอยู่ในเครื่องเดียว) | สถานการณ์ของสัปดาห์นี้ | เข้าใจโจทย์และคำถามสามข้อของพี่เลี้ยง |
| [2](#2-พื้นฐาน-git-github-และ-token) | พื้นฐาน Git, GitHub และ token | บอกได้ว่า Git เกิดจากปัญหาใด Git กับ GitHub ต่างกันอย่างไร และทำไมต้องใช้ personal access token |
| [3](#3-ผลของโมเดลขึ้นกับอะไร-และ-git-เก็บงานอย่างไร) | reproducibility, commit, พื้นที่ 3 ส่วน, `origin/main` | อธิบายได้ว่าทำไมต้องตั้ง `random_state` และไฟล์เดินทางจากโฟลเดอร์ขึ้น GitHub อย่างไร |
| [4](#4-คุมสิ่งที่เข้า-git-และไล่หาความต่าง) | อะไรควรอยู่ใน Git, `.gitignore`, Git ช่วยงาน ML ตรงไหน | บอกได้ว่าไฟล์ใดไม่ควรขึ้น repository และใช้คำสั่งใดหาสิ่งที่เปลี่ยน |
| [ภาคผนวก](#ภาคผนวก-อ้างอิงคำสั่ง-git-ของสัปดาห์นี้) | `fetch`, `pull`, `init`, `config`, สรุปคำสั่ง | เลือกคำสั่งให้เหมาะกับสถานการณ์ |

ข้อมูล ณ วันที่ 9 ธันวาคม 2026 · ผลลัพธ์ของคำสั่งในบทนี้ได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` (git 2.56.1, Python 3.12.3, scikit-learn 1.9.1) · ข้อมูลคำร้องเป็นข้อมูลสมมติที่สร้างด้วยสคริปต์

---

## 1. สถานการณ์ของสัปดาห์นี้: "งานอยู่ในเครื่องเดียว"

เราใช้เรื่องเดียวกับ [Week 01](../week01/00_theory/README.md): ร้านค้าออนไลน์ได้รับคำร้องจากลูกค้าวันละหลายพันเรื่อง ทีม ML ต้องการโมเดลที่ทำนายว่า **คำร้องเรื่องใดเร่งด่วน** เพื่อส่งให้เจ้าหน้าที่ดูแลก่อน

คุณเป็นนักศึกษาฝึกงานในทีม ML

![การ์ตูน นักศึกษาฝึกงานนั่งหน้าเครื่องที่มี devtools และ train.py ผลวันศุกร์ 0.905 วันจันทร์ 0.865 พี่เลี้ยงถามสามข้อ](assets/story-01.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1) เพื่อเล่าสถานการณ์ ไม่ใช่ภาพเหตุการณ์จริง*

> วันศุกร์คุณเทรนโมเดลเสร็จใน `devtools` ได้ accuracy 0.905 และรายงานพี่เลี้ยงไปแล้ว
>
> วันจันทร์พี่เลี้ยงขอดูโค้ด คุณรันซ้ำให้ดู ได้ 0.865
>
> พี่เลี้ยงถามสามข้อ
>
> 1. ตัวเลขไหนคือของจริง
> 2. โค้ดอยู่ที่ไหน นอกจากในเครื่องของคุณ
> 3. ถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร

ข้อมูลที่ใช้คือ `complaints.csv` จำนวน 2,000 แถว หนึ่งแถวคือหนึ่งคำร้อง

| คอลัมน์ | ความหมาย |
|---|---|
| `order_value` | มูลค่าคำสั่งซื้อ (บาท) |
| `days_late` | จำนวนวันที่ส่งของช้า |
| `prev_complaints` | จำนวนครั้งที่ลูกค้าคนนี้เคยร้องเรียน |
| `contact_count` | จำนวนครั้งที่ติดต่อเข้ามาเรื่องนี้ |
| `message_length` | ความยาวข้อความ |
| `is_vip` | ลูกค้า VIP หรือไม่ |
| `refund_approved` | อนุมัติคืนเงินแล้วหรือไม่ (ยังไม่ใช้ในสัปดาห์นี้) |
| `urgent` | คำตอบ: 1 = เร่งด่วน มี 23.1% ของทั้งหมด |

---

## 2. พื้นฐาน Git, GitHub และ token

ทำไมต้องมี version control และ Git กับ GitHub ต่างกันอย่างไร เมื่อเชื่อมต่อผ่าน HTTPS เราใช้ token แทนรหัสผ่านเพราะอะไร

### 2.1 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์

![ภาพจำลอง นักศึกษานั่งกุมศีรษะหน้าจอตอนดึก บนจอมีไฟล์ train.py, train_v2.py, train_v2_fix.py, train_final.py และ train_final_ใช้อันนี้.py](assets/git-01-pain.jpg)

*ภาพจำลองสร้างด้วย AI (cyolo1) ไม่ใช่ภาพเหตุการณ์จริง*

สมมติว่าเราเทรนโมเดลมาสองสัปดาห์ ทุกครั้งที่จะแก้ไขโค้ด เรากลัวว่าโค้ดเดิมที่ใช้ได้จะเสียหาย จึงคัดลอกไฟล์เก็บไว้ก่อนแล้วตั้งชื่อใหม่ โฟลเดอร์งานจึงมีไฟล์ลักษณะนี้

```text
train.py
train_v2.py
train_v2_fix.py
train_final.py
train_final_ใช้อันนี้.py
```

วิธีนี้คือ **การเก็บรุ่นด้วยชื่อไฟล์** ซึ่งใช้ได้ในช่วงสองสามวันแรก แต่เมื่อจำนวนไฟล์เพิ่มขึ้น ชื่อไฟล์ไม่สามารถบอกได้ว่าไฟล์ใดใหม่กว่าและไฟล์ใดตรงกับผลที่รายงาน นอกจากนี้ เมื่อทำงานเป็นทีม การส่งไฟล์คัดลอกไปมาทำให้ไม่มีบันทึกตรวจสอบว่าใครแก้อะไรและเมื่อไร

![การ์ตูน 3 ช่อง ช่องแรกถามว่าไฟล์ไหนคือรุ่นในรายงาน ช่องสองถามว่าต่างกันตรงบรรทัดไหน ช่องสามเครื่องเสียและงานอยู่ในเครื่องเดียว](assets/git-02-three-problems.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| ข้อ | ปัญหา | ตัวอย่างในงาน ML |
|---|---|---|
| 1 | ไม่รู้ว่าไฟล์ใดคือรุ่นที่ให้ผลในรายงาน | รายงาน `accuracy = 0.905` ไปแล้ว แต่บอกไม่ได้ว่าได้จาก `train_v2_fix.py` หรือ `train_final.py` |
| 2 | ไม่รู้ว่าสองไฟล์ต่างกันตรงบรรทัดใด | ต้องเปิด `train_v2.py` กับ `train_final.py` แล้วเทียบด้วยตาทีละบรรทัด |
| 3 | งานทั้งหมดอยู่ในเครื่องเดียว | เครื่องเสียหรือ container ถูกลบ งานสองสัปดาห์สูญหายทั้งหมด |

แนวคิดการแก้ปัญหาเปรียบได้กับจุดบันทึกในวิดีโอเกม (save point) ที่ให้เราบันทึกสถานะของงานไว้เป็นจุดที่ชัดเจนและตรวจสอบย้อนหลังได้โดยไม่ต้องคัดลอกไฟล์ซ้ำหลายชื่อ

### 2.2 version control และกำเนิดของ Git

เครื่องมือที่ช่วยเปรียบเทียบสิ่งที่แก้ไขและเก็บรุ่นของไฟล์ไว้เปิดดูย้อนหลังเมื่อเราสั่งบันทึกเรียกว่า **version control system (VCS)** ในกรณีของ Git ระบบจะเก็บรุ่นของงานเมื่อเราสั่ง `commit` ซึ่งตอบความต้องการทั้ง 4 ด้านจากปัญหาในข้อ 2.1

| สิ่งที่ต้องการ | แก้ปัญหาข้อ | กลไกของ Git | อ่านต่อ |
|---|---|---|---|
| มี `train.py` ไฟล์เดียว แต่ตรวจสอบรุ่นเก่าได้ทั้งหมด | 1 | `commit` และสายประวัติ | 3.3 |
| รู้ว่าแต่ละรุ่นแก้อะไร ใครแก้ และเมื่อไร | 1, 2 | ข้อความ commit และ `git diff` | 3.3 |
| เลือกได้ว่ารุ่นนี้จะบันทึกไฟล์ใด | 1 | พื้นที่ 3 ส่วน และ `.gitignore` | 3.4, 4.2 |
| มีสำเนาของงานและประวัติอยู่นอกเครื่อง | 3 | GitHub (`origin`) และ `git push` | 2.3, 3.5 |

ระบบ version control แบ่งตามสถาปัตยกรรมได้เป็น 2 แบบ เมื่อพิจารณาในสถานการณ์ที่ไม่มีเครือข่ายจะเห็นความแตกต่างชัดเจน คือ **Centralized VCS** (เช่น Subversion) เก็บประวัติไว้ที่เซิร์ฟเวอร์กลาง ผู้ใช้แก้ไขไฟล์ในเครื่องได้แต่ต้องเชื่อมต่อเซิร์ฟเวอร์กลางจึงจะ commit ได้ ส่วน **Distributed VCS** (เช่น Git และ Mercurial) ให้แต่ละเครื่องมี local repository พร้อมประวัติของโปรเจกต์อยู่ในเครื่องของตนเอง จึงสามารถ commit งานลงในเครื่องได้แม้ไม่มีอินเทอร์เน็ต แล้วค่อยส่งงานขึ้นไปรวมกับทีมเมื่อมีเครือข่าย

![การ์ตูน เปรียบเทียบ Centralized VCS ที่พึ่งพา Central Server เพียงจุดเดียว กับ Distributed VCS (Git) ที่แต่ละเครื่องมี Local Repo และซิงก์กับ Remote origin](assets/git-05-centralized-vs-distributed.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

**Git** ถูกสร้างขึ้นในเดือนเมษายน ค.ศ. 2005 โดย Linus Torvalds ผู้ริเริ่มพัฒนา **Linux kernel** ตั้งแต่ปี ค.ศ. 1991 เดิมชุมชนพัฒนา Linux kernel ใช้ระบบ distributed เชิงพาณิชย์ชื่อ **BitKeeper** ตั้งแต่ปี ค.ศ. 2002 แต่เมื่อบริษัทผู้พัฒนา BitKeeper ยุติการให้สิทธิ์ใช้งานฟรีในปี ค.ศ. 2005 Linus Torvalds จึงพัฒนา Git ขึ้นมาเป็นซอฟต์แวร์ open source ที่ทำงานรวดเร็ว กระจายศูนย์สมบูรณ์ และตรวจสอบความถูกต้องของประวัติได้ด้วยรหัสแฮช ต่อมาในปี ค.ศ. 2008 มีบริการคลาวด์ **GitHub** สำหรับฝาก Git repository และในปี ค.ศ. 2018 บริษัท Microsoft เข้าซื้อกิจการ GitHub ปัจจุบัน Git เป็นฐานของระบบนิเวศ DevOps และ MLOps เช่น GitHub, GitLab และ Bitbucket

![การ์ตูนไทม์ไลน์เส้นทางกำเนิด Git และ GitHub แสดง 5 เหตุการณ์ตั้งแต่ 1991 Linux kernel, 2002 BitKeeper, เม.ย. 2005 Git, 2008 GitHub และ 2018 Microsoft ซื้อ GitHub พร้อมไอคอนรูปคนแบบไม่มีหน้า](assets/git-06-git-origin-timeline.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

ในงาน Machine Learning ทีมมักเทรนโมเดลในหลายสภาพแวดล้อม ทั้งเครื่องส่วนตัว container `devtools` และเครื่องเซิร์ฟเวอร์ GPU การที่ Git เป็นระบบแบบ distributed ทำให้ผู้พัฒนาบันทึกการทดลองเป็น commit ในเครื่องของตนเองได้ทันทีแม้ไม่มีอินเทอร์เน็ต และเมื่อสั่ง `git push` สำเร็จไปยัง remote repository จึงจะมีสำเนาของประวัติการทดลองเก็บไว้นอกเครื่อง

### 2.3 Git กับ GitHub

**Git** คือโปรแกรม open source ที่ติดตั้งและทำงานในเครื่องของเรา (ในวิชานี้คือใน container `devtools`) ส่วน **GitHub** คือบริการคลาวด์สำหรับเก็บ Git repository บนอินเทอร์เน็ตเพื่อให้ทีมเข้าถึงร่วมกันได้ GitHub ไม่ใช่ open source โดยมีทั้งแผนใช้งานฟรีและแบบชำระเงิน

![การ์ตูน เปรียบเทียบ Git (Local) ใน devtools กับ GitHub (Remote: origin) ที่เก็บ Private repository ชื่อ complaint-urgency เชื่อมต่อกันด้วย git clone และ git push ผ่าน HTTPS และ token](assets/git-07-git-vs-github.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| คำ | ความหมาย |
|---|---|
| local repository | repository ในเครื่องของเรา ในวิชานี้คือใน container `devtools` |
| remote repository | repository อีกแห่งหนึ่งที่เชื่อมต่อด้วย โดยคำว่า remote คือชื่อที่ตั้งให้ repository ปลายทางนั้น ในตัวอย่างนี้ `git clone` ตั้งชื่อ remote ที่ชี้ไปยัง `complaint-urgency` บน GitHub ว่า `origin` |
| `git clone` | คัดลอก repository พร้อมประวัติจาก GitHub ลงมาในเครื่อง ทำครั้งเดียวตอนเริ่มต้น |
| `git push` | ส่ง commit ใหม่จากเครื่องขึ้นไปยัง `origin` บน GitHub |
| private repository | repository ที่มองเห็นได้เฉพาะเจ้าของและผู้ที่ได้รับเชิญ เช่น `complaint-urgency` |

commit ที่สร้างในเครื่องแต่ยังไม่ได้ `git push` จะอยู่ใน `devtools` เท่านั้น หาก container ถูกลบก่อนส่งขึ้น GitHub งานส่วนนั้นจะสูญหาย

### 2.4 Personal Access Token (PAT)

หัวข้อนี้อธิบายเหตุผลที่ใช้ token ขอบเขตสิทธิ์ที่กำหนดได้ และวิธีป้องกัน token รั่วไหล

**ทำไม GitHub ไม่รับรหัสผ่าน**

![การ์ตูน เส้นทางจาก devtools ไป GitHub สองเส้น เส้นบนกุญแจ Password ถูกประตูแดงกั้นไว้ เส้นล่างบัตร github_pat_ ผ่านประตูเขียวทาง HTTPS ไปถึง complaint-urgency](assets/git-13-pat-why.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

GitHub ไม่รับรหัสผ่านบัญชีในการยืนยันตัวตนสำหรับ Git ผ่าน HTTPS แล็บนี้ใช้ **personal access token (PAT)** แทน หากรหัสหลุดให้เพิกถอน token นั้นทันที ภาพด้านบนยกตัวอย่างแบบ Fine-grained ส่วนแบบ Classic ที่ใช้ในแล็บมีหน้าตารหัสต่างกัน

**token แบบ fine-grained จำกัดได้ 3 ด้าน**

![การ์ตูน บัตร Fine-grained PAT ตรงกลาง เชื่อมกับ 3 ป้าย 1 complaint-urgency 2 Contents: Read and write 3 90 days](assets/git-14-pat-fine-grained.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| จำกัด | ตัวอย่างการกำหนดค่า | เหตุผล |
|---|---|---|
| repository ที่เข้าถึงได้ | เฉพาะ `complaint-urgency` | ถ้า token หลุด repository อื่นไม่ถูกกระทบ |
| สิทธิ์ | **Contents: Read and write** | พอสำหรับ `clone` และ `push` ถ้าเป็น Read-only จะ `push` ไม่ผ่าน |
| อายุ | 90 วัน | ครอบคลุมช่วงที่เรียนเรื่อง Git และหมดอายุเอง |

**LAB 1 ใช้ Tokens (classic)** ตัวอย่างในแล็บเลือก scope `repo` และอายุ 30 วัน สิทธิ์นี้ครอบคลุมหลาย repository ที่บัญชีเข้าถึงได้ จึงควรใช้บัญชีฝึก ส่วนตัวอย่าง Fine-grained ด้านบนแสดงวิธีจำกัดความเสี่ยงสำหรับงานที่ต้องแยกสิทธิ์รายโปรเจกต์

**token มีค่าเท่ากับรหัสผ่าน: ห้าม 3 อย่าง**

![การ์ตูน 3 ช่องพร้อมป้ายห้าม ช่องแรกคำสั่ง git clone ที่มี TOKEN ใน URL ช่องสองกุญแจอยู่ในไฟล์ .env ช่องสามถ่ายภาพหน้าจอที่เห็นกุญแจแล้วส่งในแชต](assets/git-15-pat-dont.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

- ห้ามใส่ token ใน URL เช่น `https://<token>@github.com/...` เพราะ Git จะบันทึกลงไฟล์ `.git/config` และคำสั่งจะค้างในประวัติของ shell
- ห้ามเขียน token ลงในไฟล์ของโปรเจกต์ เช่น โค้ดหรือไฟล์ `.env`
- ห้ามส่ง token ให้ผู้อื่นหรือถ่ายภาพหน้าจอที่เห็น token

ถ้า token หลุดหรือหาย ให้ลบ token นั้นในหน้า **Settings → Developer settings → Personal access tokens** แล้วสร้างใหม่

---

## 3. ผลของโมเดลขึ้นกับอะไร และ Git เก็บงานอย่างไร

ทำไมต้องตั้ง `random_state` และ Git บันทึกงานจากโฟลเดอร์ขึ้น GitHub ผ่านพื้นที่ใดบ้าง

### 3.1 โค้ดอย่างเดียวไม่พอจะได้ผลเดิม

ในซอฟต์แวร์ทั่วไป โค้ดรุ่นเดียวกันให้ผลเหมือนกันทุกครั้ง ในงาน ML ผลของการเทรนขึ้นกับ 4 อย่าง

| ปัจจัย | ตัวอย่างในบทนี้ | ใครเก็บรุ่น |
|---|---|---|
| โค้ด | `train.py` | Git |
| ค่าที่ตั้ง | `test_size=0.2`, รายชื่อ feature | Git (อยู่ในโค้ด) |
| ข้อมูล | `complaints.csv` | DVC (หลังจบหัวข้อ Git) |
| การสุ่ม | การแบ่ง train/test | ตั้ง `random_state` ให้คงที่ |

### 3.2 reproducibility

**Reproducibility** คือการที่คนอื่นหรือตัวเราในอนาคตรันซ้ำแล้วได้ผลเท่าเดิม ถ้าทำซ้ำไม่ได้ เราจะตอบไม่ได้ว่าโมเดลรุ่นใหม่ดีขึ้นจริง หรือแค่การสุ่มรอบนี้เข้าข้าง

ผลจากการรัน `train.py` ของบทนี้โดยไม่ตั้ง `random_state` สามครั้งติดกัน

| ครั้งที่ | accuracy |
|---|---|
| 1 | 0.865 |
| 2 | 0.905 |
| 3 | 0.885 |

โค้ดและข้อมูลเหมือนเดิมทุกครั้ง ต่างกันแค่การสุ่มแบ่งข้อมูล ผลจึงแกว่งถึง 0.04

ในกรณีศึกษานี้ เมื่อกำหนด `random_state=42` และใช้ข้อมูลเดิมตามลำดับเดิม `train_test_split` จะแบ่งข้อมูลเป็นชุดฝึก 80% และชุดทดสอบ 20% ชุดเดิมทุกครั้ง โมเดลจึงได้ accuracy 0.880 ซ้ำในสภาพแวดล้อมที่ใช้สอน ค่านี้ใช้เป็นจุดอ้างอิงสำหรับเปรียบเทียบโค้ดรุ่นถัดไป

### 3.3 commit: ภาพถ่ายและสายโซ่ linked list

![การ์ตูน นักศึกษาถือกล้องถ่ายโฟลเดอร์ที่มี train.py ไฟล์เดียว ด้านขวาเป็นภาพถ่าย 3 ใบเรียงจากเก่าไปใหม่ af1c8f3 Initial commit, ed212b4 Add training script, bfc8b3e Ignore data and model](assets/git-03-commit-snapshot.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

ข้อความ commit ในภาพย่อมาจากข้อความเต็มในตัวอย่าง ได้แก่ `Add training script with fixed random_state` และ `Ignore data and model files, track result`

**commit** คือภาพถ่าย (snapshot) ของ**สิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit** ซึ่งเริ่มต้นเท่ากับ commit ล่าสุด แล้วคำสั่ง `git add` จะนำเนื้อหารุ่นใหม่ของไฟล์ที่เลือกเข้าไปแทน ดังนั้นไฟล์ที่ไม่ได้แก้ไข (อย่าง `README.md`) ยังอยู่ใน commit ใหม่ด้วยรุ่นเดิม ไม่ใช่มีเฉพาะไฟล์ที่เพิ่งสั่ง `git add` ในรอบนั้น โฟลเดอร์งานจึงมี `train.py` เพียงไฟล์เดียวเสมอ ส่วนรุ่นก่อนหน้าทั้งหมดเก็บอยู่ในประวัติ

หนึ่ง commit ประกอบด้วยข้อมูลหลัก 4 ส่วน

| ส่วนของ commit | ตัวอย่างในโปรเจกต์ `complaint-urgency` |
|---|---|
| สภาพของไฟล์ทั้งหมดตาม staging area ณ ตอนสั่ง commit (`tree`) | `README.md`, `make_data.py` และ `train.py` รุ่นที่ตั้ง `random_state=42` |
| ข้อความอธิบาย (`message`) | `Add training script with fixed random_state` |
| ผู้สร้างและวันเวลา (`author`, `committer`) | `Somchai Student`, 9 ธ.ค. 2026 |
| รหัส commit ก่อนหน้า (`parent`) | `af1c8f3` (commit แรกสุดจะไม่มี `parent`) |

ประวัติของสัปดาห์นี้เป็นสายเดียวจึงอ่านได้แบบ **linked list** โดย commit ใหม่แต่ละตัวเก็บค่า `parent` ชี้กลับไปยัง commit ก่อนหน้า ยกเว้น commit แรกสุดที่ไม่มี `parent` วิธีอ่านคือเริ่มที่ `bfc8b3e` แล้วอ่านช่อง `parent` จะพบ `ed212b4` เมื่อตามต่ออีกครั้งจะถึง `af1c8f3` ซึ่งเป็นรุ่นแรก ส่วนป้าย `HEAD -> main` บอกว่าขณะนี้เรากำลังทำงานอยู่ที่ commit ล่าสุดบน branch `main` ทั้งนี้ เมื่อมีการรวมสาขาแบบ merge ใน Week 03 commit หนึ่งตัวสามารถมี `parent` ได้ 2 ตัว ประวัติของ Git โดยทั่วไปจึงเป็นกราฟ

![การ์ตูน แสดงประวัติ commit แบบ linked list เรียง af1c8f3, ed212b4 และ bfc8b3e โดยมีลูกศรชี้จาก commit ใหม่กลับไปยัง parent ป้าย HEAD -> main ชี้ที่ bfc8b3e และแถบล่างระบุว่า อ่านย้อนจากใหม่ไปเก่า ตาม parent](assets/git-08-commit-linked-list.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

รหัส commit ที่ใช้ในบทนี้เป็นรหัสแฮชแบบ SHA-1 ยาว 40 ตัวอักษร ซึ่งนิยมแสดงแบบย่อ 7 ตัวอักษร โดยคำนวณจากเนื้อหาทั้งหมดของ commit และ**รวมรหัสของ `parent` ด้วย** ทั้งนี้ commit ที่สร้างขึ้นแล้วไม่สามารถแก้ไขได้ การ "แก้ commit เก่า" แท้จริงคือการสร้าง commit ใหม่ที่มีรหัสใหม่ และ commit ทุกตัวที่ต่อจากนั้นต้องสร้างใหม่ทั้งหมดจึงได้รหัสใหม่ตามไปด้วย โครงสร้างนี้ทำให้ประวัติของ Git ตรวจสอบความถูกต้องได้

ตัวอย่างต่อไปนี้ได้จากการรันจริงกับ repository ทดลอง เริ่มจากการดูความสัมพันธ์ `parent` ด้วยคำสั่งต่อไปนี้

```bash
git log --format="%h  parent=%p  %s"
```

ผลลัพธ์ที่ได้จากคำสั่งข้างต้น และการตรวจดูเนื้อหาภายใน commit ล่าสุดด้วย `git cat-file -p HEAD` มีดังนี้

```text
89c79c8  parent=f296bde  Add comment
f296bde  parent=f51c303  Track result
f51c303  parent=  Add training script

$ git cat-file -p HEAD
tree 03a602d57ec6790cc7cfa216ea385c4164ab9124
parent f296bde5bb8c97d5626153c57edde308417dafe7
author Somchai Student <somchai@example.com> 1796795631 +0700
committer Somchai Student <somchai@example.com> 1796795631 +0700

Add comment
```

ในงาน MLOps เมื่อรายงานค่า accuracy ให้ใส่รหัส commit กำกับไว้ด้วย เพื่อให้เพื่อนร่วมทีมสามารถเปิดดู `train.py` และ `result.txt` ของรุ่นเดียวกันแล้วลองรันซ้ำเพื่อเทียบผลได้ ซึ่งสนับสนุนแนวคิด **reproducibility** ในหัวข้อ 3.2

### 3.4 พื้นที่ 3 ส่วนในเครื่องและวงจรสู่ remote

หาก Git บันทึกทุกไฟล์ในโฟลเดอร์ทุกครั้ง ไฟล์ที่ทดลองค้างอยู่และไฟล์โมเดลขนาดใหญ่จะติดเข้าไปในประวัติด้วย Git จึงแบ่งพื้นที่ทำงานในเครื่องออกเป็น 3 ส่วนเพื่อให้เราเลือกไฟล์ก่อนบันทึก

![การ์ตูน พื้นที่ 3 ส่วนของ Git ซ้ายคือ Working directory เป็นโต๊ะทำงานมี train.py กับ model.pkl กลางคือ Staging area เป็นกล่องที่มี train.py ขวาคือ Repository เป็นชั้นเก็บกล่อง af1c8f3 มีลูกศร git add และ git commit](assets/git-04-three-areas.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

กล่อง `af1c8f3` ที่อยู่บนชั้นในภาพคือ commit แรกซึ่งมีอยู่ก่อนแล้ว commit ที่เก็บ `train.py` จะได้รหัสของตัวเอง (`ed212b4`) และวางต่อจากกล่องนี้ (รหัสนี้เป็นของ commit ไม่ใช่ของไฟล์)

| พื้นที่ | เปรียบกับ | คืออะไรใน Git | คำสั่งที่ใช้ดู |
|---|---|---|---|
| 1 · Working directory | โต๊ะทำงาน | โฟลเดอร์งานที่เราเห็นและแก้ไขไฟล์ | `git status` |
| 2 · Staging area | กล่องที่บรรจุสำเนาของไว้พร้อมปิด | พื้นที่เตรียมสภาพไฟล์สำหรับ commit ถัดไป (เริ่มต้นเท่ากับ commit ล่าสุด และอัปเดตด้วย `git add`) | `git status`, `git diff --staged` |
| 3 · Local repository | ชั้นเก็บกล่องที่ปิดแล้ว | ประวัติ commit ทั้งหมด อยู่ในโฟลเดอร์ซ่อน `.git` | `git log` |

การบันทึกงานในพื้นที่ทั้ง 3 อาศัยคำสั่งที่เราสั่งเองสองขั้นตอน โดย staging area เริ่มต้นจะมีสภาพเท่ากับ commit ล่าสุด ขั้นแรกคือ `git add <ชื่อไฟล์>` เพื่อนำ**เนื้อหารุ่นใหม่ของไฟล์ที่เลือก ณ ตอนที่สั่ง**เข้าไปแทนใน staging area ขณะที่ไฟล์จริงยังคงอยู่ในโฟลเดอร์งานให้แก้ไขต่อได้ ขั้นที่สองคือ `git commit -m "<ข้อความ>"` เพื่อบันทึกภาพถ่ายของ**สิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit** เป็น commit ใหม่ใน local repository ดังนั้นไฟล์เดิมที่ไม่ได้แก้ไขจะยังอยู่ใน commit ใหม่ด้วยรุ่นเดิม และหากแก้ไขไฟล์เพิ่มเติมหลัง `git add` โดยไม่ `git add` ซ้ำ commit จะได้รุ่นที่ add ไว้ ไม่ใช่รุ่นล่าสุดในโฟลเดอร์งาน

ตารางต่อไปนี้เปรียบเทียบสถานะของไฟล์และประวัติเมื่อใช้คำสั่ง Git แต่ละคำสั่ง

| คำสั่ง / ขั้นตอน | Working directory | Staging area | Repository |
|---|---|---|---|
| หลัง `git clone` | `README.md` | ไม่มีอะไรรอ commit | Local มี `af1c8f3` · `origin` มี `af1c8f3` |
| สร้าง `make_data.py`, `train.py` แล้วรัน ได้ `complaints.csv`, `model.pkl`, `result.txt` | `README.md`, `make_data.py`, `train.py`, `complaints.csv`, `model.pkl`, `result.txt` | ไม่มีอะไรรอ commit | Local มี `af1c8f3` · `origin` มี `af1c8f3` |
| `git add train.py make_data.py` | ไฟล์เดิมครบทั้ง 6 ไฟล์ (ไฟล์จริงยังอยู่ในโฟลเดอร์) | `train.py`, `make_data.py` รอ commit | Local มี `af1c8f3` · `origin` มี `af1c8f3` |
| `git commit -m "Add training script with fixed random_state"` | ไฟล์เดิมครบทั้ง 6 ไฟล์ | ไม่มีอะไรรอ commit | Local มี `ed212b4` ต่อจาก `af1c8f3` · `origin` ยังมีเฉพาะ `af1c8f3` |
| `git push` | ไฟล์เดิมครบทั้ง 6 ไฟล์ | ไม่มีอะไรรอ commit | Local และ `origin` มี `ed212b4` ต่อจาก `af1c8f3` ตรงกัน |

จากตารางจะเห็นว่า `complaints.csv`, `model.pkl` และ `result.txt` อยู่ใน working directory ตั้งแต่ถูกสร้างและไม่ได้เข้า staging area ในรอบนี้ จึงไม่อยู่ใน `ed212b4` (`result.txt` จะเข้า commit ถัดไป ส่วนอีกสองไฟล์ถูกกันด้วย `.gitignore`)

การระบุชื่อไฟล์ใน `git add` (ครั้งละหลายไฟล์ได้ เช่น `git add train.py make_data.py`) แทนการใช้ `git add .` ช่วยป้องกันการนำไฟล์ข้อมูลหรือโมเดลเข้า staging area โดยไม่ตั้งใจ ส่วนการกันไฟล์เหล่านี้อย่างถาวรด้วย `.gitignore` อยู่ในหัวข้อ 4.2

เมื่อบันทึก commit ลงใน local repository แล้ว ข้อมูลยังไม่ถูกส่งขึ้น GitHub โดยอัตโนมัติ เราต้องเชื่อมต่อไปยังพื้นที่ที่ 4 คือ **Remote repository** (ในตัวอย่างนี้คือ `origin` บน GitHub) ด้วย `git push` เพื่อส่ง commit ขึ้นไป และใช้ `git pull` เมื่อต้องการรับความเปลี่ยนแปลงจาก GitHub กลับมาในเครื่อง

![การ์ตูน แสดงเส้นทางไฟล์ครบ 4 พื้นที่ ได้แก่ 1. Working Directory ที่มี .gitignore กัน complaints.csv กับ model.pkl, 2. Staging Area, 3. Local Repo (.git) และ 4. Remote (origin) เชื่อมด้วย git add, git commit, git push และ git pull](assets/git-09-workflow-four-areas.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

### 3.5 main กับ remote-tracking branch origin/main

ใน local repository ของเรามีป้ายบอกตำแหน่งสำคัญ 2 ตัว ป้ายแรกคือ `main` ซึ่งบอกว่าเราทำงานถึง commit ใด และจะขยับไปข้างหน้าเมื่อทำ `git commit` ขณะอยู่บน `main` ป้ายที่สองคือ **`origin/main`** ซึ่งเป็น **remote-tracking branch** (รูปแบบ `<remote>/<branch>`) ที่จดจำว่าเครื่องเราเห็น `main` บน GitHub อยู่ที่ตำแหน่งใดล่าสุด

ผู้ใช้ไม่ได้ขยับ `origin/main` ด้วยตนเอง แต่ Git จะอัปเดตให้เมื่อสื่อสารกับ remote (`git clone`, `git push`, `git fetch`, `git pull`) และดูรายชื่อได้ด้วย `git branch -r` ทั้งนี้ `git status` เทียบกับข้อมูลที่มีอยู่ในเครื่องเท่านั้น หากต้องการทราบว่า GitHub เปลี่ยนหรือยังต้องสั่ง `git fetch` มาก่อน

![การ์ตูน แสดงตำแหน่ง HEAD -> main กับ origin/main บนสาย commit ช่องบนหลัง git clone ทั้งสองชี้ที่ af1c8f3 ตรงกับ GitHub ช่องล่างหลัง git commit ในเครื่อง main ขยับไป ed212b4 นำหน้า 1 commit ก่อนสั่ง git push](assets/git-10-remote-tracking-branch.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

หลัง `git clone` ทั้ง `main` และ `origin/main` ชี้อยู่ที่ `af1c8f3` (`up to date with 'origin/main'`) เมื่อเราสร้าง commit `ed212b4` ในเครื่อง `main` จะขยับนำหน้าไป 1 ขั้น แต่ `origin/main` ยังอยู่ที่ `af1c8f3` (`ahead of 'origin/main' by 1 commit`) จนกระทั่งเราสั่ง `git push` ป้าย `origin/main` จึงขยับตามมาอยู่ที่ `ed212b4`

สัปดาห์นี้ทุก commit จะอยู่บน `main` เท่านั้น ยังไม่สร้าง branch ใหม่ (จะเรียนเรื่อง branch และ merge ใน Week 03) สำหรับงาน ML ใน container `devtools` ที่อาจถูกลบหรือสร้างใหม่ได้ `origin` บน GitHub คือแหล่งความจริงกลางของทีม อย่างไรก็ตาม เราไม่ได้ส่งทุกไฟล์ของงาน ML ขึ้น GitHub เพราะข้อมูลและโมเดลมีลักษณะต่างจากโค้ด ซึ่งจะอธิบายต่อในหัวข้อ 4.1

---

## 4. คุมสิ่งที่เข้า Git และไล่หาความต่าง

ไฟล์ใดควรอยู่ใน Git และเราจะตรวจสอบได้อย่างไรว่าโค้ดกับผลวัดเปลี่ยนไปตรงไหน

### 4.1 อะไรควรอยู่ใน Git

![การ์ตูน กล่อง Git รับ train.py result.txt และ .gitignore ส่วน complaints.csv model.pkl และ token ถูกกันไว้ข้างนอก](assets/story-02.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| ไฟล์ | อยู่ใน Git | เหตุผล |
|---|---|---|
| โค้ด เช่น `train.py`, `make_data.py` | ควร | ไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้ |
| ผลวัดขนาดเล็ก เช่น `result.txt` | ควร | ทำให้เห็นว่า commit ใดได้ผลเท่าไร |
| ข้อมูล เช่น `complaints.csv` | ไม่ควร | ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน 100 MB |
| โมเดล เช่น `model.pkl` | ไม่ควร | เป็นไฟล์ที่สร้างใหม่ได้จากโค้ดกับข้อมูล และ Git แสดงความต่างของไฟล์ชนิดนี้ไม่ได้ |
| ความลับ เช่น token, ไฟล์ `.env` | ห้าม | ใครเข้าถึง repository ได้ก็เห็น และลบออกจากประวัติยาก |

### 4.2 `.gitignore`: กันไฟล์ไม่ให้เข้า Git

เราใช้ไฟล์ **`.gitignore`** เพื่อระบุชื่อหรือรูปแบบของไฟล์ที่ Git ไม่ต้องติดตาม โดยเขียนหนึ่งกฎต่อหนึ่งบรรทัด ดังตัวอย่าง

```text
complaints.csv
model.pkl
__pycache__/
*.log
```

เครื่องหมาย `/` ท้ายชื่ออย่าง `__pycache__/` หมายถึงโฟลเดอร์ ส่วน `*.log` เป็นตัวอย่างรูปแบบไฟล์ที่ลงท้ายด้วย `.log` ข้อสำคัญคือ `.gitignore` มีผลเฉพาะกับไฟล์ที่ Git ยังไม่ได้ติดตามเท่านั้น หากไฟล์ใดเคยถูกติดตามอยู่แล้ว `.gitignore` จะไม่มีผลกับไฟล์นั้น

### 4.3 Git ช่วยงาน ML ตรงไหน

เมื่อใช้ชุดทดสอบเดิม รุ่นที่มี `days_late` (จำนวนวันที่ส่งของช้า) ได้ accuracy 0.880 ส่วนรุ่นที่ตัดตัวแปรนี้ออกได้ 0.858 การเก็บ `train.py` และ `result.txt` ไว้ใน commit เดียวกันทำให้เห็นทั้งบรรทัดที่เปลี่ยนและผลที่วัดได้ของแต่ละรุ่น

| คำถามในงาน ML | Git ตอบด้วย |
|---|---|
| โค้ดเทรนอยู่ที่ไหน นอกจากในเครื่องเรา | private repository บน GitHub และ `git push` |
| ผลที่รายงานมาจากโค้ดรุ่นใด | commit ที่มีทั้ง `train.py` และ `result.txt` |
| ผลตกจากเมื่อวาน เราแก้อะไรไป | `git status` และ `git diff` |
| รุ่นก่อนหน้าได้ผลเท่าไร | `git log` และ `git diff HEAD~1 HEAD` |
| กันโมเดลกับข้อมูลไม่ให้ขึ้น repository | `.gitignore` |

สิ่งที่ Git **ไม่ได้** ช่วย: Git ไม่เก็บรุ่นของข้อมูลและโมเดล ถ้า `complaints.csv` เปลี่ยน ประวัติใน Git จะไม่บอกอะไร เรื่องนี้แก้ด้วย DVC หลังจบหัวข้อ Git

---

## สรุปของสัปดาห์

| คำถามของพี่เลี้ยง | คำตอบจากกรณีศึกษา |
|---|---|
| ควรใช้ตัวเลขไหนเป็นค่าอ้างอิง | 0.880 เมื่อกำหนด `random_state=42` และใช้ข้อมูลกับสภาพแวดล้อมเดิม |
| โค้ดอยู่ที่ไหน | private repository `complaint-urgency` บน GitHub |
| ถ้า container ถูกลบ เหลืออะไร | ทุก commit ที่ `push` แล้ว ส่วนข้อมูลสร้างใหม่ได้ด้วย `make_data.py` |
| ทำไม accuracy ลดจาก 0.880 เป็น 0.858 | `git diff` ชี้ว่าโค้ดรุ่นหลังตัด `days_late` ออกจาก `FEATURES` |

สิ่งที่ยังค้าง และจะทำใน Week 03: คำเตือน `ConvergenceWarning` ยังอยู่ และ accuracy 0.880 ยังไม่ได้บอกว่าโมเดลจับคำร้องเร่งด่วนได้กี่เรื่อง เราจะแก้ทั้งสองเรื่องบน branch แยก โดยไม่ทำให้รุ่นที่ใช้ได้บน `main` เสียหาย

---

## ภาคผนวก: อ้างอิงคำสั่ง Git ของสัปดาห์นี้

ภาคผนวกรวบรวมคำสั่งสำหรับรับการเปลี่ยนแปลง เริ่มโปรเจกต์ ตั้งค่า Git และตรวจสอบประวัติ

### ก. git fetch และ git pull

เมื่อมี commit ใหม่บน `origin` (เช่น จากเพื่อนร่วมทีมหรือจากอีกเครื่อง) มี 2 คำสั่งสำหรับรับข้อมูลลงมา

![การ์ตูน เปรียบเทียบ git fetch ที่ดึงข้อมูลจาก Remote (origin) มาอัปเดต remote-tracking branch origin/main ใน Local Repo (.git) โดยไม่แก้ไฟล์ใน Working Directory กับ git pull ที่ดึงข้อมูลแล้วรวมเข้ากับ main และอัปเดตไฟล์ใน Working Directory](assets/git-11-fetch-vs-pull.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| คำสั่ง | การทำงาน | ผลต่อ working directory | ข้อควรระวัง |
|---|---|---|---|
| `git fetch` | ดึงประวัติใหม่จาก remote มาเก็บใน `.git` และอัปเดต remote-tracking branch (ในบทนี้มีตัวเดียวคือ `origin/main`) | ไม่แตะไฟล์ใน working directory และไม่เปลี่ยน branch ปัจจุบัน (`main`) | ปลอดภัยในการรันเพื่อตรวจสอบความเปลี่ยนแปลงจาก remote ได้ทุกเมื่อ |
| `git pull` | ทำงานเหมือน `git fetch` แล้วรวมความเปลี่ยนแปลงเข้ากับ branch ปัจจุบัน (ในบทนี้คือ `main`) | อัปเดตไฟล์ใน working directory ให้ตรงกับรุ่นใหม่เมื่อรวมสำเร็จ แต่ถ้ามีงานแก้ไขค้างที่ชนกัน Git จะหยุดและไม่เขียนทับ | ควร commit งานที่แก้ไขค้างอยู่ในเครื่องให้เรียบร้อยก่อนรัน |

ตัวอย่างผลลัพธ์ต่อไปนี้ได้จากการรันจริงกับ repository ทดลอง

```text
$ git fetch
From /tmp/gitdemo/remote
   89c79c8..5fe5700  main       -> origin/main

$ git status
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean

$ git pull
Updating 89c79c8..5fe5700
Fast-forward
 NOTE.md | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 NOTE.md
```

จากผลทดลองข้างต้นจะเห็นว่า หลังสั่ง `git fetch` เรารู้ว่าเครื่องเราตามหลัง `origin/main` อยู่ 1 commit โดยไฟล์ในโฟลเดอร์ยังไม่เปลี่ยน ส่วนไฟล์ `NOTE.md` จะปรากฏในโฟลเดอร์งานหลังจากสั่ง `git pull` สำเร็จแล้ว

### ข. เริ่มโปรเจกต์จากเครื่องก่อน (git init)

การเริ่มใช้งาน Git กับ GitHub มี 2 เส้นทาง เส้นทางที่ 1 ใช้เมื่อเริ่มสร้าง repository บน GitHub ส่วนเส้นทางที่ 2 ใช้เมื่อมีโฟลเดอร์โค้ดในเครื่องอยู่แล้วและต้องการนำขึ้น repository ว่างบน GitHub

| หัวข้อเปรียบเทียบ | เส้นทางที่ 1: เริ่มที่ GitHub | เส้นทางที่ 2: เริ่มจากเครื่องก่อน (อ้างอิง) |
|---|---|---|
| จุดเริ่มต้น | สร้าง repository พร้อม `README.md` บน GitHub | มีโฟลเดอร์งานอยู่ในเครื่อง เช่น โฟลเดอร์ที่มี `train.py` |
| ลำดับคำสั่ง | `git clone <url>` เพียงคำสั่งเดียว | `git init` → commit แรก → `git remote add origin <url>` → `git branch -M main` (ข้ามได้ถ้าชื่อ `main` อยู่แล้ว) → `git push -u origin main` |
| การตั้ง `origin` และ `main` | Git ผูก `origin` และ `main` ให้อัตโนมัติ | ต้องผูก remote เอง และเปลี่ยนชื่อ branch หากยังไม่ได้ใช้ชื่อ `main` |

| คำสั่ง | หน้าที่ |
|---|---|
| `git init` | สร้าง local repository ใหม่พร้อมโฟลเดอร์ซ่อน `.git` หนึ่งครั้งต่อโปรเจกต์ (ครอบคลุมโฟลเดอร์ย่อยทั้งหมดภายใน) โดยหลังสั่ง `git init` จะยังไม่มี commit ใด ๆ |
| `git branch -M main` | เปลี่ยนชื่อ branch ปัจจุบันเป็น `main` (ตัวเลือก `-M` ใช้เปลี่ยนชื่อ branch ปัจจุบันได้แม้มีชื่อปลายทางอยู่แล้ว) ให้ตรงกับ GitHub ซึ่งตั้งแต่ 1 ตุลาคม 2020 ใช้ `main` เป็นชื่อเริ่มต้นของ repository ที่สร้างใหม่ หากชื่อ `main` อยู่แล้วข้ามคำสั่งนี้ได้ |
| `git remote -v` | แสดงชื่อและ URL ของ remote ที่ตั้งไว้ในเครื่องทั้งฝั่ง fetch และ push (ไม่ได้ทดสอบการเชื่อมต่อ) |
| `git remote add origin <url>` | ผูก local repository เข้ากับ remote repository โดยตั้งชื่ออ้างอิงว่า `origin` |
| `git remote rename <เก่า> <ใหม่>` / `git remote remove <ชื่อ>` | เปลี่ยนชื่อ remote หรือลบการตั้งค่า remote นั้นและ remote-tracking branch ของมันออกจากเครื่อง (ไม่ได้ลบ repository บน GitHub) |
| `git push -u origin main` | ส่ง commit ของ branch `main` ขึ้น `origin` ครั้งแรก โดยตัวเลือก `-u` ทำให้ Git จำว่า `main` ในเครื่องติดตาม `origin/main` เพื่อให้ครั้งถัดไปพิมพ์เพียง `git push` ได้ |

ตัวอย่างผลลัพธ์ต่อไปนี้ได้จากการรันจริงกับ repository ทดลอง (มีขั้นตอน `git add` และ `git commit` แรกคั่นหลัง `git init`) พาธและรหัส commit จึงขึ้นกับ repository ที่ใช้

```text
$ git init
Initialized empty Git repository in /tmp/gitdemo/demo/.git/

$ git remote add origin /tmp/gitdemo/remote.git
$ git remote -v
origin	/tmp/gitdemo/remote.git (fetch)
origin	/tmp/gitdemo/remote.git (push)

$ git branch -M main
$ git push -u origin main
To /tmp/gitdemo/remote.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

### ค. การตั้งค่า Git (git config)

ค่าตั้งของ Git ที่ใช้บ่อยมี 2 ระดับ ได้แก่ ระดับ `--global` (เก็บใน `~/.gitconfig` มีผลกับทุก repository ของผู้ใช้) และระดับ local (เก็บใน `.git/config` มีผลเฉพาะ repository นั้น) โดยค่าเดียวกันที่ตั้งทั้งสองระดับ ระดับ local มีผลสำหรับ repository นั้น ทั้งนี้ `user.name` และ `user.email` คือชื่อและอีเมลที่ Git เขียนลงใน commit เท่านั้น ไม่ใช่บัญชีที่ใช้ยืนยันตัวตนกับ GitHub

| คำสั่ง | หน้าที่ |
|---|---|
| `git config --global user.name "<ชื่อ>"` | กำหนดชื่อที่ Git เขียนลงใน commit (ไม่ใช่ชื่อบัญชีที่ใช้ยืนยันตัวตนกับ GitHub) |
| `git config --global user.email "<อีเมล>"` | กำหนดอีเมลที่ Git เขียนลงใน commit (ควรตรงกับบัญชี GitHub เพื่อผูกประวัติให้ถูกต้อง) |
| `git config --global init.defaultBranch main` | ให้ repository ที่สร้างใหม่ในเครื่องใช้ชื่อ branch หลักว่า `main` |
| `git config --global credential.helper "cache --timeout=14400"` | จำ token ไว้ในหน่วยความจำ 4 ชั่วโมงโดยไม่เขียนลงไฟล์ |
| `git config --global --list` | แสดงรายการค่าตั้งของ Git ในระดับ `--global` |
| `git config -l` | แสดงรายการค่าตั้งของ Git ทุกระดับรวมกัน |
| `git config --list --show-origin` | แสดงค่าตั้งพร้อมพาธของไฟล์ที่เก็บค่านั้น |
| `git config --global --unset <key>` | ลบค่าตั้งเดิมในระดับ `--global` เช่น `user.name`, `user.email` (ไม่เปลี่ยนบัญชีที่ใช้ยืนยันตัวตนกับ GitHub) |
| `git credential-cache exit` | ล้าง token ที่จำไว้ในหน่วยความจำทันที |

### ง. สรุปคำสั่ง Git ของสัปดาห์นี้

| กลุ่ม | คำสั่ง / ไฟล์ | หน้าที่ |
|---|---|---|
| ตั้งค่า | `git config` | ตั้งค่า ตรวจดู หรือลบค่าตั้งของ Git เช่น ชื่อและอีเมลที่ Git เขียนลงใน commit และตัวจำ token |
| ตั้งค่า | `git credential-cache exit` | ล้าง token ที่เก็บไว้ในหน่วยความจำ |
| เริ่ม repo | `git clone <url>` | คัดลอก repository จาก GitHub ลงเครื่องพร้อมผูก `origin` |
| เริ่ม repo | `git init`, `git branch -M main` | สร้าง local repository ใหม่ในเครื่อง (ยังไม่มี commit) และเปลี่ยนชื่อ branch ปัจจุบันเป็น `main` |
| บันทึกงาน | `git status` | ดูสถานะไฟล์ใน working directory, staging area และเทียบกับข้อมูล `origin/main` ที่มีในเครื่อง |
| บันทึกงาน | `git add <ชื่อไฟล์>` | เตรียมเนื้อหาของไฟล์ ณ ตอนที่สั่งเข้า staging area (ระบุชื่อไฟล์เอง ครั้งละหลายไฟล์ได้ เช่น `git add train.py make_data.py` ไม่ใช้ `git add .`) |
| บันทึกงาน | `git commit -m "<ข้อความ>"` | บันทึกภาพถ่ายของสิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit เป็น commit ใหม่ใน local repository |
| บันทึกงาน | ไฟล์ `.gitignore` | กำหนดรายชื่อหรือรูปแบบไฟล์ที่ยังไม่ได้ติดตามเพื่อไม่ให้ Git ติดตาม (ไม่มีผลกับไฟล์ที่ติดตามอยู่แล้ว) |
| ดูประวัติ | `git log --oneline` | ดูประวัติ commit แบบย่อหนึ่งบรรทัดต่อหนึ่ง commit |
| ดูประวัติ | `git log -1` | ดูรายละเอียดเต็มของ commit ล่าสุด 1 รายการ |
| ดูประวัติ | `git log` | แสดงประวัติ commit แบบเต็มที่ตามได้จาก commit ปัจจุบัน |
| ดูประวัติ | `git diff` | ดูความต่างรายบรรทัดระหว่าง working directory กับ staging area (เมื่อไม่ใส่ตัวเลือก) |
| ดูประวัติ | `git diff HEAD~1 HEAD -- result.txt` | ดูความต่างรายบรรทัดของไฟล์ `result.txt` ระหว่าง commit ก่อนหน้ากับ commit ล่าสุด |
| ดูประวัติ | `git diff --staged` | ดูความต่างรายบรรทัดของเนื้อหาที่เตรียมไว้ใน staging area เทียบกับ commit ล่าสุด |
| เชื่อม remote | `git remote -v`, `git remote add`, `git remote rename`, `git remote remove` | แสดง URL ของ remote ที่ตั้งไว้ (ไม่ได้ทดสอบการเชื่อมต่อ) เพิ่ม เปลี่ยนชื่อ หรือลบการตั้งค่า remote และ remote-tracking branch ของมันออกจากเครื่อง (ไม่ได้ลบ repository บน GitHub) |
| เชื่อม remote | `git branch -r` | แสดงรายชื่อ remote-tracking branch เช่น `origin/main` |
| ส่งและรับ | `git push`, `git push -u origin main` | ส่ง commit จากเครื่องขึ้น `origin` (`-u` ใช้ครั้งแรกเพื่อให้ Git จำว่า `main` ติดตาม `origin/main` แล้วครั้งถัดไปพิมพ์เพียง `git push`) |
| ส่งและรับ | `git fetch`, `git pull` | `fetch` ดึงประวัติมาอัปเดต remote-tracking branch (`origin/main`) ส่วน `pull` คือ `fetch` แล้วรวมเข้ากับ branch ปัจจุบัน (หากมีงานแก้ค้างที่ชนกัน Git จะหยุดและไม่เขียนทับ) |

ตัวอย่างในบทนี้ใช้ branch `main` และยังไม่ใช้การแตก branch, `merge`, `restore`, `reset` หรือ `revert`

---

## อ้างอิง

- GitHub Docs, [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- GitHub Docs, [About large files on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
- Git, [git-credential-cache](https://git-scm.com/docs/git-credential-cache) และ [gitignore](https://git-scm.com/docs/gitignore)
- scikit-learn, [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html)
