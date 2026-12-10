# 06048208 – Machine Learning Development and Operations (MLOps)

**การพัฒนาและการดำเนินงานของการเรียนรู้ของเครื่อง**

Repository ประกอบการเรียนการสอนรายวิชา **06048208 MACHINE LEARNING DEVELOPMENT AND OPERATIONS** ระดับบัณฑิตศึกษา (ปริญญาโท)
คณะเทคโนโลยีสารสนเทศ สถาบันเทคโนโลยีพระจอมเกล้าเจ้าคุณทหารลาดกระบัง (KMITL)

| รายการ | รายละเอียด |
|---|---|
| รหัสวิชา | 06048208 |
| ชื่อวิชา (EN) | Machine Learning Development and Operations |
| ชื่อวิชา (TH) | การพัฒนาและการดำเนินงานของการเรียนรู้ของเครื่อง |
| หน่วยกิต | 3 (3-0-6) |
| ระดับ | บัณฑิตศึกษา (ปริญญาโท) |
| หลักสูตร | สาขาวิชาปัญญาประดิษฐ์เพื่อการวิเคราะห์เชิงธุรกิจ (Artificial Intelligence for Business Analytics) หลักสูตรปรับปรุง พ.ศ. 2569 |
| วิชาบังคับก่อน | – |
| ข้อมูลรายวิชาทางการ | [it.kmitl.ac.th/th/subjects/06048208-69](https://www.it.kmitl.ac.th/th/subjects/06048208-69) |

## คำอธิบายรายวิชา (สรุป)

ศึกษาวงจรชีวิตของงาน Machine Learning ตั้งแต่ต้นจนจบ เพื่อสร้างบริการ ML ที่ทำซ้ำได้ (reproducible) และขยายขนาดได้ (scalable) ได้แก่

- การเตรียมข้อมูลและการสร้างฟีเจอร์ (Data Preparation & Feature Engineering)
- การติดตามการทดลอง (Experiment Tracking) และการจัดการเวอร์ชันของโมเดล (Model Versioning)
- การทดสอบอัตโนมัติ (Automated Testing)
- CI/CD pipeline บนคอนเทนเนอร์ (Containerized CI/CD)
- การ deploy แบบ cloud-native
- การเฝ้าติดตามประสิทธิภาพโมเดล (Monitoring) และการปรับปรุงอย่างต่อเนื่อง (Continuous Improvement)

ฝึกปฏิบัติกับเครื่องมือมาตรฐานด้าน MLOps เช่น **Git, DVC, MLflow** และแพลตฟอร์ม CI/CD สมัยใหม่

## หัวข้อหลัก

| หัวข้อ | เครื่องมือ |
|---|---|
| Version control ของโค้ดและข้อมูล | Git, GitHub, DVC |
| Experiment tracking & Model registry | MLflow |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Model serving & Deployment | FastAPI, Gradio, Cloud |
| Monitoring | – |

> โครงสร้างบทเรียนและ LAB จะเพิ่มเข้ามาในแต่ละสัปดาห์

## หมายเหตุ

- ไฟล์ความลับ (`.env`, API keys) ไม่ถูก commit ขึ้น repository — ดู `.gitignore`
