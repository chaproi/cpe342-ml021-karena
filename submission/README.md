# Final submission replay

## แยกคะแนน Kaggle ออกจากผล Notebook และผล CI

- **Kaggle Public Score 0.82365** เป็นคะแนน Public Score ของการส่งไฟล์ **`submission_last_try_task2_consensus.csv`** บน Kaggle ตามภาพ Submission Details ที่ทีมแสดง (สถานะ Complete); ภาพยังไม่ได้เก็บเป็นไฟล์ใน repository นี้ **ไม่ใช่คะแนน Validation, F1/F2/F3 หรือ NMAE ที่ Notebook คำนวณ**
- **Notebook ฝึกหลัก** [`CPE342_Training_Task1_5.ipynb`](../sources/original/CPE342_Training_Task1_5.ipynb) เป็นโค้ดที่สมาชิกทีมยืนยันว่าใช้กับรอบคะแนนสูงสุด Saved Output ใน Notebook เป็น **ผลการทดลองอีกการรัน** (Task2 consensus **124 = 73+51** บน baseline ที่ระบุในไฟล์); ยังไม่ได้พิสูจน์ว่า rerun จะได้ไฟล์ส่งเดียวกันทุก ID
- **Historical CSV replay** ในไฟล์นี้ใช้ baseline/snapshots ที่ฝังมา สร้าง CSV **25,889 × 6**, Task2 เปลี่ยน **133 = 77+56**; hash เปรียบเทียบ CSV อ้างอิงในเครื่องได้ แต่ **ไม่ได้ฝึกใหม่** และไม่ได้เรียก Kaggle evaluator
- **CI ผ่าน** หมายถึงตรวจ schema/syntax/hash/provenance, saved-output consistency และ CSV-only replay; **ไม่ใช่ training rerun จากข้อมูลดิบ**, ไม่ได้คำนวณ Public Score เอง และไม่ได้พิสูจน์ Train+Val หรือ Task4/sample ID mapping

ไฟล์ replay กับ Notebook ฝึกหลักเป็นคนละขั้นตอนของ workflow การให้ค่า `124` และ `133` ต่างกันไม่ได้หมายถึงผิด 9 ID เพราะ baseline คนละชุด; ไม่สร้าง training receipt, prediction files หรือหลักฐานย้อนหลังเพื่อปิดข้อทักท้วง


[reproduce_submission.ipynb](reproduce_submission.ipynb) คัดทุกเซลล์จาก `sources/original/CPE342_Submission_0.82365.ipynb` แล้วเพิ่ม provenance markdown ไม่มีการฝึกโมเดล ดาวน์โหลดข้อมูล หรือส่ง Kaggle

รันเซลล์ตามลำดับด้วย Python kernel หรือรันจาก root เพื่อทดสอบโดยไม่เหลือ CSV ใน Git:

```bash
python tools/check_submission_replay.py
```

Notebook ใช้ standard library (`base64`, `zlib`, `csv`, `json`, `hashlib` ฯลฯ) แตก baseline CSV และ Task2 prediction snapshots ที่ฝังในต้นฉบับ จับคู่ด้วย ID แล้วเปลี่ยนเฉพาะ Task2 จาก 0 เป็น 1/2 เมื่อ snapshots สองรอบเห็นตรงกัน ผลเป็น **25,889 แถว × 6 คอลัมน์** เปลี่ยน 133 แถว (77 และ 56) ส่วน Task1/3/4/5 คงค่าเดิมทั้งหมด

เมื่อรัน Notebook เอง จะเขียน `submission_last_try_task2_consensus.csv` ใน working directory; CSV ถูก ignore และไม่อัปโหลดใน PR Hash ที่ตรวจได้คือ `a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702` ตรงกับ CSV ที่มีอยู่ใน Downloads ส่วน baseline มี hash `e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c`

**CSV equality ยืนยันเพียงการ replay ไฟล์อ้างอิงเดิม ไม่ยืนยันคะแนนหรือการฝึกโมเดลต้นทาง** ทีมแสดงภาพ Kaggle Submission Details ของชื่อไฟล์เดียวกันที่มี Public Score **0.82365** แล้ว (ภาพไม่อยู่ใน GitHub); การเทียบ hash กับ CSV ที่มีในเครื่องไม่ได้ตรวจ bytes ของไฟล์บน Kaggle โดยตรง ข้อความคะแนนใน markdown ต้นฉบับเป็นคำบรรยาย ไม่ใช่ตัวประเมิน Kaggle มี source Task2 สองรอบใน Notebook ฝึกหลักแล้ว แต่ยังไม่เชื่อม saved outputs กับ historical snapshots/baseline ราย ID หรือแต่ละ model run อย่างอิสระ จึงไม่อ้างว่า CI หรือ rerun ทุก Notebook จะสร้างผลเดียวกัน ดู [audit](../docs/AUDIT.md)

ข้อมูลบีบอัดที่เก็บใน Notebook เป็น predictions เดิมสำหรับ replay ไม่ใช่ training datasets หรือ test labels ไม่มีการนำ predictions กลับไป fit โมเดลในโค้ดที่รับมา แต่ยังตรวจขั้นตอนสร้าง snapshots ที่ขาดไม่ได้

Task4 ใน CSV ที่ฝังไว้ใช้ **numeric class IDs 0-4** (ต้นฉบับ exporter รองรับทั้ง ID และชื่อเกม) ภาพตัวอย่างใน PDF ใช้ชื่อเกม ตรวจ local competition ZIP แล้ว sample มี numeric examples และ ID order ตรงกับ replay ทั้ง 25,889 แถว ขณะที่ datacard ระบุ mapping 0-4 จึงคงรูปแบบเดิม ไม่แปลง class การตรวจ local file ยังไม่รับรองแหล่งดาวน์โหลดหรือผล evaluator ของ Kaggle

ตรวจเพิ่มกับข้อมูลที่มีอยู่แล้วโดยไม่เขียนทับไฟล์เดิม:

```bash
python tools/check_submission_replay.py --competition-zip "/path/to/player-intelligence-system-cpe-342-ml.zip" --reference-csv "/path/to/submission_last_try_task2_consensus.csv"
```

ตัวตรวจรันต้นฉบับ consensus อีกชุดด้วย baseline ที่ฝังไว้และ temporary paths ตรวจว่า snapshots ตรงกันและ output bytes เท่ากับ replay พร้อมตรวจ CSV สุดท้ายเดิมแบบ read-only ไม่มีการสร้างสูตร prediction ใหม่ ผลอยู่ใน [verification.json](../docs/verification.json) และ [local_archive_audit.json](../docs/local_archive_audit.json)

การสร้าง submission จากผลฝึกใหม่ของแต่ละ Task ยังไม่รับรอง: Task1/2/3/5 ใช้ player IDs คนละ namespace กับ sample และ assembly คัดค่าตามลำดับแถว จำนวนแถวตรงกันไม่ได้พิสูจน์ mapping ส่วน Task4 ต้องใช้ CSV/ID binding จากชุดภาพจริงซึ่งยังไม่มีใน ZIP นี้ ไม่เปลี่ยนลำดับ predictions เดิมเพื่อให้ผ่านตรวจ

[Notebook ฝึกหลักตามคำยืนยันของทีม](../sources/original/CPE342_Training_Task1_5.ipynb) บันทึก consensus 124 แถวเทียบ baseline ของการรันนั้น และ Task1/3/4 มีสูตรต่างจาก FULL รุ่นเดิม จึงแยกการอ่าน **ผลทดลองภายใน Notebook** ออกจาก **ผล CSV-only replay 133 แถว** และ **Public Score 0.82365 ของ Kaggle** โดยไม่มีการคัดผลใหม่มาแทน CSV เดิม ยังไม่มี per-ID arrays/audit CSV ให้เปรียบเทียบรายแถว ดู [ผล review](../docs/TRAINING_NOTEBOOK_REVIEW.md)
