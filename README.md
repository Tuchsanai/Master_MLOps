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

## Repository และกลุ่มไลน์ของรายวิชา

สแกน QR code ด้านซ้ายเพื่อเปิด repository นี้ และด้านขวาเพื่อเข้ากลุ่ม LINE ของรายวิชา (ประกาศข่าวสาร และถาม-ตอบ)

<table align="center">
  <tr>
    <th align="center">Repository ของรายวิชา</th>
    <th align="center">กลุ่ม LINE ของรายวิชา</th>
  </tr>
  <tr>
    <td align="center">
      <a href="https://github.com/Tuchsanai/Master_MLOps">
        <img src="images/qr_github_repo.png" alt="QR code: https://github.com/Tuchsanai/Master_MLOps" width="220">
      </a>
    </td>
    <td align="center">
      <img src="images/qr_line_group.png" alt="QR code: กลุ่ม LINE ของรายวิชา" width="220">
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/Tuchsanai/Master_MLOps">github.com/Tuchsanai/Master_MLOps</a></td>
    <td align="center">สแกนเพื่อเข้ากลุ่ม</td>
  </tr>
</table>

## คำอธิบายรายวิชา

### ภาษาไทย

วงจรชีวิตของการพัฒนาระบบการเรียนรู้ของเครื่องแบบครบวงจร ตั้งแต่การเตรียมข้อมูลและวิศวกรรมฟีเจอร์ การติดตามผลการทดลอง การจัดการเวอร์ชันของโมเดล การทดสอบแบบอัตโนมัติ ไปป์ไลน์การบูรณาการและส่งมอบอย่างต่อเนื่อง (CI/CD) บนคอนเทนเนอร์ การนำโมเดลขึ้นใช้งานแบบคลาวด์เนทีฟ การเฝ้าติดตามประสิทธิภาพของโมเดล และการปรับปรุงอย่างต่อเนื่อง ฝึกปฏิบัติด้วยเครื่องมือมาตรฐานด้าน MLOps ได้แก่ Git, DVC, MLflow และแพลตฟอร์ม CI/CD สมัยใหม่ เพื่อสร้างบริการการเรียนรู้ของเครื่องที่ทำซ้ำได้และขยายขนาดได้

### English

The end-to-end machine learning lifecycle: data preparation and feature engineering, experiment tracking, model versioning, automated testing, containerized CI/CD pipelines, cloud-native deployment, model performance monitoring, and continuous improvement. Hands-on practice with standard MLOps tools, including Git, DVC, MLflow, and modern CI/CD platforms, to build reproducible and scalable machine learning services.

> คำอธิบายข้างต้นเรียบเรียงจากข้อมูลรายวิชาของคณะ ฉบับทางการดูได้ที่ [หน้ารายวิชา 06048208 (TH)](https://www.it.kmitl.ac.th/th/subjects/06048208-69) · [(EN)](https://www.it.kmitl.ac.th/en/subjects/06048208-69)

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
