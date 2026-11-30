# Task1 - Anti-Cheat Pre-Filter

Binary classification: `is_cheater` (0 legitimate, 1 cheater), metric **F2 = 5PR / (4P + R)** ตาม PDF หน้า 14-15

**เริ่มตรวจไฟล์ฝึกหลักตามคำยืนยันของทีม:** [`CPE342_Training_Task1_5.ipynb`](../sources/original/CPE342_Training_Task1_5.ipynb) **cell 10** (Macro-F2 threshold experiment). [`task1.ipynb`](task1.ipynb) ด้านล่างเป็น **สูตร FULL รุ่นเดิมสำหรับเปรียบเทียบ** ไม่ใช่การแยกเซลล์จาก Notebook รวม ดู [ตารางเลือกไฟล์หลัก](../README.md#เลือกไฟล์ฝึกหลักให้ตรงกับ-technical-report)

## ข้อมูลและ preprocessing

ต้นฉบับอ่าน `01_binary_classification/train.csv` และ `test.csv` ลบแถว train ที่ target หายก่อน CV; drop `player_id`/target จาก features เพิ่ม ratios/interactions ของ aim, reaction, game sense, reports, account age และ missing count โค้ด comment ระบุจำนวน target ที่หาย แต่ยังไม่ได้ตรวจจำนวนกับ dataset จริง ไม่อ่าน test labels และไม่ใช้ test predictions สร้าง training labels

## โมเดลและการประเมิน

LightGBM แบบปกติและ extra-trees, XGBoost, CatBoost และ tabular ResNet ที่เริ่ม weights ใหม่ ฝึก StratifiedKFold 5 folds (seed 42) blend probabilities ด้วย OOF log-loss แล้วเลือก threshold สำหรับ F2 มีการ cross-fit threshold บน OOF แต่ blend weights เลือกจาก OOF ทั้งชุด จึงไม่ใช่ nested CV อิสระทั้ง pipeline ไม่มี saved outputs หรือคะแนน Validation ให้ยืนยัน

## วิธีรัน

ติดตั้งและเตรียม Colab **NVIDIA L4** ตาม [README หลัก](../README.md) เปิด [task1.ipynb](task1.ipynb) ตั้ง manual paths และ `DOWNLOAD_DATA=False` ถ้าใช้ข้อมูลที่แตกไว้แล้ว จากนั้นรันตามลำดับ การ Run all เริ่มฝึกจริง; งานจัด repo นี้ไม่ได้ฝึก

Notebook คัด FULL cells **1,2,3,4,5** แบบไม่แก้ experimental code และเพิ่ม `RUN_TASKS=[1]` หลัง config ต้องมี `sample_submission.csv` เพื่อ shared assembly helper ผลอยู่ที่ `/content/anti_production_l4/tasks1235/test_pred_task1.npy`, `oof_task1.npy`, `metrics_summary.json` ไม่สร้าง submission ครบห้า Task ในไฟล์นี้

ข้อจำกัด: โค้ดเดิมอ่าน train เท่านั้น ยังไม่ทราบว่ารวม Train+Val แล้วหรือไม่ ขาด data/run/OOF receipts ที่เชื่อมกับ final baseline ดู [audit](../docs/AUDIT.md) และ [cell provenance](../docs/PROVENANCE.md)

ตรวจ local competition ZIP พบ train/test แต่ไม่มี validation CSV แยก Task1 test มี 25,889 `player_id` ไม่ซ้ำ แต่ ID ไม่ใช่ `ANS...` แบบ sample โค้ด assembly เดิมใช้ลำดับแถว จึงยังต้องยืนยัน positional mapping จากผู้จัด/ทีม จำนวนแถวตรงกันเพียงอย่างเดียวยังไม่พิสูจน์ mapping ดู [ผลตรวจ ZIP](../docs/local_archive_audit.json)

## รายละเอียด Notebook ฝึกหลักที่ทีมยืนยัน

[CPE342_Training_Task1_5.ipynb](../sources/original/CPE342_Training_Task1_5.ipynb) cell 10 เพิ่มการทดลอง Macro-F2 threshold และมี saved output เลือก `macro` ต่างจาก legacy positive-class F2 ของ `task1.ipynb` ซึ่งเป็นคนละสูตรกับ FULL รุ่นเดิม จึงเก็บทั้งสองสูตรและแยกผลประเมินของแต่ละรอบ ไม่แทน predictions เดิมโดยไม่มีการเทียบราย ID ต้องแยก metric fields และตรวจข้อกำหนด averaging ก่อนอ้างคะแนน ดู [review](../docs/TRAINING_NOTEBOOK_REVIEW.md) ยังไม่ยืนยัน Train+Val, positional mapping หรือการสร้างคะแนน 0.82365
