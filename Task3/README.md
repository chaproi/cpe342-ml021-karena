# Task3 - Player Monthly Spending Prediction

Regression: `spending_30d` หน่วย THB, metric ตาม PDF หน้า 18-19, 25 คือ **NMAE = 1 / (1 + sum(abs(y-pred)) / sum(y))** (ค่ายิ่งสูงยิ่งดี)

**เริ่มตรวจไฟล์ฝึกหลักตามคำยืนยันของทีม:** [`CPE342_Training_Task1_5.ipynb`](../sources/original/CPE342_Training_Task1_5.ipynb) **cells 21/23** (structural Ridge/IRLS + hurdle เทียบ baseline). [`task3.ipynb`](task3.ipynb) เป็น **สูตร FULL รุ่นเดิม** ที่เก็บไว้เป็นงานทดลองอ้างอิง

## ข้อมูลและ preprocessing

อ่าน `03_regression/train.csv` และ `test.csv` drop `player_id`/target สร้าง spending ratios, historical anchors, log features, engagement/social features และ segment probabilities โดย auxiliary LightGBM classifier fit เฉพาะ Task3 train ที่มี `segment` แล้วทำนายแถว segment หายและ test ไม่ได้นำ test predictions กลับไปฝึกและไม่ใช้ spending target/test labels ใน auxiliary segment classifier

## โมเดลและการประเมิน

สูตรเดิมเป็น zero/positive-spending hurdle ร่วมกับ positive quantiles, anchor-ratio models, direct L1 regressors และ tabular ResNet จาก LightGBM/XGBoost/CatBoost และ random initialized network Quantile levels `[.08,.20,.32,.42,.50,.58]`; quantile blend เดิม 0.50/0.30/0.20 (LGB/Cat/XGB) ใช้ 5 folds, seed 42, stratify zero/positive spending bins ปรับ gate และ candidate blend บน OOF ด้วย NMAE; clip คำตอบ 0-350,000 ตามโค้ดเดิม

Segment features สร้างก่อน outer spending CV และ probability blend เลือกจาก OOF ทั้งชุดก่อน cross-fit gate จึงไม่อ้างว่า “nested” print ใน source เป็นการ hold out ครบทั้ง pipeline ไม่มี saved outputs หรือคะแนน Validation ที่ยืนยันได้

## วิธีรัน

ใช้ Colab **NVIDIA L4** และ dependencies/manual data ตาม [README หลัก](../README.md) เปิด [task3.ipynb](task3.ipynb) แล้วรันตามลำดับเมื่อตั้งข้อมูลแล้ว **Run all เริ่มฝึกโมเดล** Notebook คัด FULL cells **1,2,3,4,7** และเพิ่ม `RUN_TASKS=[3]`; ต้องมี `sample_submission.csv` ผลเป็น `/content/anti_production_l4/tasks1235/test_pred_task3.npy`, `oof_task3.npy`, `metrics_summary.json` ไม่เขียน CSV ครบห้า Task

โมเดลเริ่มจากต้น; ไม่เพิ่มโมเดลหรือแก้ค่าคงที่เพื่ออ้างเป็นผลงานเดิม โค้ดอ่าน train เท่านั้น ไม่มีหลักฐาน Train+Val หรือ logs เชื่อมกับ final baseline ดู [audit](../docs/AUDIT.md)

local ZIP มี train/test และไม่มี validation CSV แยก Task3 test มี 25,889 แถวที่ `player_id` ไม่ซ้ำแต่ไม่ใช่ sample IDs โค้ด assembly ใช้ตำแหน่ง จึงยังต้องยืนยัน mapping ไม่เรียง ID ใหม่หรือแก้ predictions จากการคาดเดา ดู [ผลตรวจ ZIP](../docs/local_archive_audit.json)

## รายละเอียด Notebook ฝึกหลักที่ทีมยืนยัน

[Notebook ใหม่](../sources/original/CPE342_Training_Task1_5.ipynb) cells 21/23 ใช้ Anti เป็นตัวเทียบ แล้วเพิ่ม structural Ridge/IRLS กับ hurdle สำหรับ segment 3; saved output เลือก structural ในการรันที่บันทึกไว้ ผลนี้เป็นผลทดลองใน Notebook ไม่ใช่ Public Score และยังไม่ได้ตรวจตรงกับ historical CSV รายแถว เพิ่ม dependency `threadpoolctl` ตาม import จริง เก็บ `task3.ipynb` เดิมไว้ ดู [review](../docs/TRAINING_NOTEBOOK_REVIEW.md) ยังต้องการ OOF/raw artifacts, Train+Val และ mapping provenance
