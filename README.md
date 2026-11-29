# Karena Player Intelligence System - ML021

โครงสร้าง repository สำหรับส่งโปรเจกต์วิชา **CPE342 Machine Learning, KMUTT** ของทีม **ML021**

**สถานะ: เตรียมโครงสร้างเท่านั้น รอทีมอัปโหลด Notebook ต้นฉบับและ `CPE342_Project_Instruction.pdf` ก่อนตรวจและแยกโค้ด** รายละเอียดข้อมูล โมเดล dependencies วิธีรัน และผลประเมินจะเติมจากหลักฐานจริงในขั้นถัดไป

## โครงสร้างไฟล์

```text
Task1/README.md             # Anti-Cheat Pre-Filter
Task2/README.md             # Player Segment Classification
Task3/README.md             # Monthly Spending Prediction
Task4/README.md             # Game Title Detection
Task5/README.md             # Unsupervised Anomaly Detection
sources/original/README.md # จุดรับ Notebook ต้นฉบับก่อนแยกเซลล์
docs/README.md              # จุดรับ PDF เกณฑ์งาน
docs/UPLOAD_GUIDE.md        # รายการไฟล์และโฟลเดอร์ปลายทาง
requirements.txt           # รอระบุ dependencies ที่ใช้จริง
.gitignore                 # กันข้อมูลใหญ่ weights secrets และไฟล์ชั่วคราว
.gitattributes             # รูปแบบ line endings และรักษา bytes ของต้นฉบับ
```

## การเตรียม environment

สร้าง Python environment ได้ก่อน ส่วนเวอร์ชัน Python และ packages สำหรับทดลองต้องรอตรวจต้นฉบับ:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux/macOS ใช้ `source .venv/bin/activate` หลังสร้าง environment ขณะนี้ `requirements.txt` มีเพียงคำอธิบายและยังไม่มี package ที่ยืนยันจากต้นฉบับในขั้นตอนนี้

## วิธีรัน

ขณะนี้ยังไม่มีคำสั่งรัน Task เนื่องจากเป็นโครงสร้างรอรับ source ขั้นถัดไปจะตรวจ Notebook จริง, ลำดับเซลล์, dependencies, วิธีเตรียมข้อมูล และเติมวิธีรันใน README ของแต่ละ Task โดยคงการทดลองเดิม

## การนำเข้าไฟล์

ทีมอัปโหลด Notebook ที่ยังไม่แยกไปที่ `sources/original/` และ PDF ไปที่ `docs/CPE342_Project_Instruction.pdf` ตาม [คู่มือวางไฟล์](docs/UPLOAD_GUIDE.md) จากนั้นจึงตรวจต้นฉบับและแยกเฉพาะเซลล์ที่เกี่ยวข้องไป Task1–Task5 พร้อม shared dependencies

## กติกาที่ต้องรักษาตามคำขอทีม

- Tasks 1, 2, 3, 5 ฝึกจากต้น; Task4 อนุญาต pretrained models
- Task5 เป็น unsupervised anomaly detection และห้ามใช้ label ในการฝึก
- ห้ามใช้ test labels หรือ pseudo-labeling ที่ขัดกติกา
- เก็บวิธีทดลองเดิม และรายงานส่วนที่ขาดตามจริง ไม่แทนด้วย training code หรือคะแนนสมมติ

รายละเอียดกติกาเพิ่มเติมจะตรวจเทียบ PDF เมื่อทีมอัปโหลด PR โครงสร้างนี้ยังไม่รับรองผลการทดลองหรือการทำตามเกณฑ์ครบทุกข้อ
