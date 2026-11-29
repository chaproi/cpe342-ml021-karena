# Final submission replay

[reproduce_submission.ipynb](reproduce_submission.ipynb) คัดทุกเซลล์จาก `sources/original/CPE342_Submission_0.82365.ipynb` แล้วเพิ่ม provenance markdown ไม่มีการฝึกโมเดล ดาวน์โหลดข้อมูล หรือส่ง Kaggle

รันเซลล์ตามลำดับด้วย Python kernel หรือรันจาก root เพื่อทดสอบโดยไม่เหลือ CSV ใน Git:

```bash
python tools/check_submission_replay.py
```

Notebook ใช้ standard library (`base64`, `zlib`, `csv`, `json`, `hashlib` ฯลฯ) แตก baseline CSV และ Task2 prediction snapshots ที่ฝังในต้นฉบับ จับคู่ด้วย ID แล้วเปลี่ยนเฉพาะ Task2 จาก 0 เป็น 1/2 เมื่อ snapshots สองรอบเห็นตรงกัน ผลเป็น **25,889 แถว × 6 คอลัมน์** เปลี่ยน 133 แถว (77 และ 56) ส่วน Task1/3/4/5 คงค่าเดิมทั้งหมด

เมื่อรัน Notebook เอง จะเขียน `submission_last_try_task2_consensus.csv` ใน working directory; CSV ถูก ignore และไม่อัปโหลดใน PR Hash ที่ตรวจได้คือ `a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702` ตรงกับ CSV ที่มีอยู่ใน Downloads ส่วน baseline มี hash `e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c`

**CSV equality ยืนยันเพียงการ replay ไฟล์เดิม ไม่ยืนยันคะแนนหรือการฝึกโมเดลต้นทาง** ทีมแจ้งคะแนน Public Leaderboard สุดท้าย 0.82365 แต่ยังไม่มี receipt/screenshot ให้เชื่อมกับไฟล์นี้ ข้อความคะแนนใน markdown ต้นฉบับยังไม่ใช่หลักฐานจาก Kaggle มี source Task2 สองรอบใน training notebook ใหม่แล้วแต่ยังเชื่อมกับ historical snapshots/baseline ไปถึงแต่ละ model run ไม่ได้ จึงไม่อ้างว่าแค่รัน Notebook ราย Task หรือไฟล์ใหม่จะสร้างผลชุดนี้ ดู [audit](../docs/AUDIT.md)

ข้อมูลบีบอัดที่เก็บใน Notebook เป็น predictions เดิมสำหรับ replay ไม่ใช่ training datasets หรือ test labels ไม่มีการนำ predictions กลับไป fit โมเดลในโค้ดที่รับมา แต่ยังตรวจขั้นตอนสร้าง snapshots ที่ขาดไม่ได้

Task4 ใน CSV ที่ฝังไว้ใช้ **numeric class IDs 0-4** (ต้นฉบับ exporter รองรับทั้ง ID และชื่อเกม) ภาพตัวอย่างใน PDF ใช้ชื่อเกม ตรวจ local competition ZIP แล้ว sample มี numeric examples และ ID order ตรงกับ replay ทั้ง 25,889 แถว ขณะที่ datacard ระบุ mapping 0-4 จึงคงรูปแบบเดิม ไม่แปลง class การตรวจ local file ยังไม่รับรองแหล่งดาวน์โหลดหรือผล evaluator ของ Kaggle

ตรวจเพิ่มกับข้อมูลที่มีอยู่แล้วโดยไม่เขียนทับไฟล์เดิม:

```bash
python tools/check_submission_replay.py --competition-zip "/path/to/player-intelligence-system-cpe-342-ml.zip" --reference-csv "/path/to/submission_last_try_task2_consensus.csv"
```

ตัวตรวจรันต้นฉบับ consensus อีกชุดด้วย baseline ที่ฝังไว้และ temporary paths ตรวจว่า snapshots ตรงกันและ output bytes เท่ากับ replay พร้อมตรวจ CSV สุดท้ายเดิมแบบ read-only ไม่มีการสร้างสูตร prediction ใหม่ ผลอยู่ใน [verification.json](../docs/verification.json) และ [local_archive_audit.json](../docs/local_archive_audit.json)

การสร้าง submission จากผลฝึกใหม่ของแต่ละ Task ยังไม่รับรอง: Task1/2/3/5 ใช้ player IDs คนละ namespace กับ sample และ assembly คัดค่าตามลำดับแถว จำนวนแถวตรงกันไม่ได้พิสูจน์ mapping ส่วน Task4 ต้องใช้ CSV/ID binding จากชุดภาพจริงซึ่งยังไม่มีใน ZIP นี้ ไม่เปลี่ยนลำดับ predictions เดิมเพื่อให้ผ่านตรวจ

[Notebook training ใหม่](../sources/original/CPE342_Training_Task1_5.ipynb) บันทึก consensus 124 แถวเทียบ baseline ที่ฝึกใหม่ และ Task1/3/4 มีสูตรต่างออกไป จึงเก็บแยกจาก historical replay 133 แถว ไม่มีการคัดผลใหม่มาแทน CSV เดิม ยังต้องมี per-ID arrays/audit CSV เพื่อเปรียบเทียบรายแถว ดู [ผล review](../docs/TRAINING_NOTEBOOK_REVIEW.md)
