# Task2 - Player Segment Classification

4-class classification: `segment` (0 Casual, 1 Grinder, 2 Social, 3 Whale), metric **Macro-F1** ในโค้ดเดิม (PDF หน้า 16-17, 25 ระบุ F1)

**เริ่มตรวจไฟล์ฝึกหลักตามคำยืนยันของทีม:** [`CPE342_Training_Task1_5.ipynb`](../sources/original/CPE342_Training_Task1_5.ipynb) **cells 12/14/16/18** ซึ่งรวม baseline, challenger สองรอบและ consensus. [`task2.ipynb`](task2.ipynb) เป็น **สูตร FULL baseline รุ่นเดิมเพื่อเปรียบเทียบ**; [historical consensus replay](../submission/README.md) ไม่ใช่โค้ดฝึก

## ข้อมูลและ preprocessing

อ่าน `02_multiclass_classification/train.csv` และ `test.csv` drop `player_id`, target และ `random_metric_1/2/3`; เติม categorical missing เป็น `MISSING`; สร้าง interaction ของ engagement/loyalty/skill และ spending/social/competitive ratios ใช้ nested target encoding (inner 4 folds) ภายใน outer train fold; categorical vocab มาจาก outer train fold เท่านั้น ไม่ fit encoding ด้วย test labels

## โมเดลและการประเมิน

LightGBM, XGBoost (categorical), CatBoost และ tabular ResNet เริ่มจากต้น ใช้ StratifiedKFold 5 folds, seed 42, OOF log-loss blend และ class multipliers ที่ปรับ Macro-F1 การตรวจ multipliers แบบ cross-fit ยังใช้ blend ที่ fit บน OOF ทั้งชุด ไม่อ้างว่าเป็น unbiased nested CV ไม่มี saved outputs/คะแนน Validation

## วิธีรัน

ทำตาม [README หลัก](../README.md) บน Colab **NVIDIA L4** เปิด [task2.ipynb](task2.ipynb) ตั้งข้อมูล/manual paths ก่อนรันเซลล์ตามลำดับ **Run all จะเริ่มฝึก** ต้องมี `sample_submission.csv` แม้ทำ Task2 เดียว Notebook คัด FULL cells **1,2,3,4,6** และเพิ่ม `RUN_TASKS=[2]` ผลเป็น `/content/anti_production_l4/tasks1235/test_pred_task2.npy`, `oof_task2.npy` และ `metrics_summary.json`

## ความต่างจาก Task2 ใน CSV สุดท้าย

[ต้นฉบับ consensus](../sources/original/cpe342_last_try_task2_consensus.ipynb) และ [submission replay](../submission/README.md) ใช้ผลทำนายสองรอบที่ฝังเป็น snapshots เพื่อเปลี่ยน Casual→Grinder 77 แถว และ Casual→Social 56 แถวตาม consensus นี่เป็น post-processing ของ predictions ไม่ใช่การฝึกใหม่หรือการนำ test predictions กลับไป fit โมเดล

สมาชิกทีมยืนยันว่า Notebook ใหม่เป็นโค้ดที่ใช้กับ Submission คะแนนสูงสุด และมี source ของ Task2 สองรอบแล้ว แต่ **ยังขาดหลักฐานเชิงไฟล์/รันที่เชื่อม saved outputs กับ historical snapshots เดิม** จึงไม่อ้างว่า FULL Task2 หรือ source ใหม่สร้าง final consensus เดิมได้เอง ยังต้องมี predictions/run receipts ที่เชื่อม source กับผลราย ID โดยไม่สร้าง training code ทดแทน

โค้ดเดิมไม่อ่าน `val.csv`; การรวม Train+Val และหลักฐานอื่นยังต้องตรวจตาม [audit](../docs/AUDIT.md)

ตรวจซ้ำแล้ว `SNAPSHOTS` ของต้นฉบับ consensus กับ replay ตรงกัน และรันโค้ด CSV-only ทั้งสองชุดด้วย baseline เดียวกันได้ output bytes/hash เดียวกัน ผลนี้ยืนยัน post-processing แต่ไม่เติมหลักฐานการฝึกสองรอบที่ขาด ไฟล์แนบชื่อ `(1)` มี bytes ตรงกับไฟล์ archive เดิมตาม [provenance](../docs/PROVENANCE.md)

local ZIP มี train/test และไม่มี validation CSV แยก; Task2 test มี 25,889 แถว แต่ `player_id` คนละ namespace กับ sample และ assembly ใช้ตำแหน่ง จึงยังต้องยืนยัน mapping จากหลักฐานจริง ดู [ผลตรวจ ZIP](../docs/local_archive_audit.json)

## ผลใน Notebook ฝึกหลักและ consensus 124

[Notebook ใหม่](../sources/original/CPE342_Training_Task1_5.ipynb) cells 12/14/16/18 มี base training, LightGBM+CatBoost round1, weighted/prior/offset round2 และ saved output consensus 73+51=124 เทียบ baseline ใหม่ ไม่ใช่ baseline CSV เดิมที่เปลี่ยน 77+56=133 จำนวนที่ต่าง 9 ไม่บอกว่าแตกต่างเพียง 9 ID เพราะไม่มี `task2_consensus_audit.csv`/round arrays ใหม่ให้เทียบ

ทั้งสอง `run_supervised` คืน `q[k]` แม้ logs เป็น `promote:false` จึงไม่อ้างว่า challenger ผ่าน promotion gate แล้ว Source เก็บไว้ตามเดิม ไม่แก้ logic ที่จะเปลี่ยน predictions มี order SHA guard ตรง local Task2 test แต่ยังไม่พิสูจน์ mapping ไป sample IDs หรือที่มาของ historical snapshots ดู [review](../docs/TRAINING_NOTEBOOK_REVIEW.md)
