# Final submission replay

[reproduce_submission.ipynb](reproduce_submission.ipynb) คัดทุกเซลล์จาก `sources/original/CPE342_Submission_0.82365.ipynb` แล้วเพิ่ม provenance markdown ไม่มีการฝึกโมเดล ดาวน์โหลดข้อมูล หรือส่ง Kaggle

รันเซลล์ตามลำดับด้วย Python kernel หรือรันจาก root เพื่อทดสอบโดยไม่เหลือ CSV ใน Git:

```bash
python tools/check_submission_replay.py
```

Notebook ใช้ standard library (`base64`, `zlib`, `csv`, `json`, `hashlib` ฯลฯ) แตก baseline CSV และ Task2 prediction snapshots ที่ฝังในต้นฉบับ จับคู่ด้วย ID แล้วเปลี่ยนเฉพาะ Task2 จาก 0 เป็น 1/2 เมื่อ snapshots สองรอบเห็นตรงกัน ผลเป็น **25,889 แถว × 6 คอลัมน์** เปลี่ยน 133 แถว (77 และ 56) ส่วน Task1/3/4/5 คงค่าเดิมทั้งหมด

เมื่อรัน Notebook เอง จะเขียน `submission_last_try_task2_consensus.csv` ใน working directory; CSV ถูก ignore และไม่อัปโหลดใน PR Hash ที่ตรวจได้คือ `a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702` ตรงกับ CSV ที่มีอยู่ใน Downloads ส่วน baseline มี hash `e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c`

**CSV equality ยืนยันเพียงการ replay ไฟล์เดิม ไม่ยืนยันคะแนนหรือการฝึกโมเดลต้นทาง** ทีมแจ้งคะแนน Public Leaderboard สุดท้าย 0.82365 แต่ยังไม่มี receipt/screenshot ให้เชื่อมกับไฟล์นี้ ข้อความคะแนนใน markdown ต้นฉบับยังไม่ใช่หลักฐานจาก Kaggle ไม่มีโค้ดฝึกของ Task2 สองรอบใน snapshots และยังไม่มี chain ของ baseline ไปถึงแต่ละ model run จึงไม่อ้างว่าแค่รัน Notebook ราย Task จะสร้างผลชุดนี้ได้ ดู [audit](../docs/AUDIT.md)

ข้อมูลบีบอัดที่เก็บใน Notebook เป็น predictions เดิมสำหรับ replay ไม่ใช่ training datasets หรือ test labels ไม่มีการนำ predictions กลับไป fit โมเดลในโค้ดที่รับมา แต่ยังตรวจขั้นตอนสร้าง snapshots ที่ขาดไม่ได้

Task4 ใน CSV ที่ฝังไว้ใช้ **numeric class IDs 0-4** (ต้นฉบับ exporter รองรับทั้ง ID และชื่อเกม) ภาพตัวอย่างใน PDF ใช้ชื่อเกม ยังไม่ได้โหลด official sample CSV เพื่อตรวจ encoding และ ID order จึงคงรูปแบบเดิม ไม่แปลง class หรืออ้างว่าผ่าน evaluator จริงจากการตรวจ replay เพียงอย่างเดียว
