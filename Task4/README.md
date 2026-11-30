# Task4 - Game Title Detection

5-class image classification, metric **Macro-F1** ตาม PDF หน้า 20-21 ชื่อคลาส `7-11K`, `fiveN`, `freefried`, `pube`, `roblock` (mapping indices 0-4 ตาม source) เป็น Task เดียวที่อนุญาต **pretrained models**

**ไฟล์ฝึกหลักที่ทีมยืนยันว่าตรงกับรอบคะแนนสูงสุด:** [`CPE342_Training_Task1_5.ipynb`](../sources/original/CPE342_Training_Task1_5.ipynb) **cells 25/27/29/31/32**, ใช้ **ConvNeXt-Small + EfficientNet-B0 บน folds 0–1 (two-fold)**. ส่วน [`task4.ipynb`](task4.ipynb) **FULL 5-fold/สามโมเดล** และ [`task4_lite.ipynb`](task4_lite.ipynb) **Lite one-fold** เป็น **สูตรทางเลือก/การทดลองที่เก็บไว้** ไม่ควรเปิดแทนตัวหลักโดยไม่ดูบริบทในรายงาน

## ข้อมูล

FULL ต้องการ Task4 `train.csv` (`id`, `file_name`, `label`) และ `test.csv` (`id`, `file_name`) พร้อม image directories และ bind IDs เข้ากับ sample ส่วน Lite อ่าน CSV และภาพจาก ZIP ของ TA โดยตรง ยังไม่ได้ยืนยัน schema ของชุดภาพที่ใช้จริง ไม่มีการใช้ test labels ฝึกใน source ที่รับมา

ตรวจ competition ZIP ในเครื่องพบเฉพาะ Task4 datacard และ README ที่ชี้ไป Google Drive ID เดียวกับ downloader ต้นฉบับ ไม่มี CSV/ภาพให้ตรวจ datacard เรียก target ว่า `class` แต่ FULL loader ต้องการ `label` จึงต้องขอ header/ZIP ภาพจริงก่อนตัดสินว่า schema ต่างกัน ไม่เปลี่ยนชื่อคอลัมน์จากการคาดเดา

datacard ระบุรหัส 0-4 และ sample ใน ZIP มี numeric examples `0.0`, `1.0`, `2.0` (แถวอื่นว่าง) ซึ่งสอดคล้องกับรหัส 0-4 ใน CSV replay ลำดับ sample IDs ตรงกับ replay ทั้ง 25,889 แถว จึงคง output เดิม ไม่แปลงเป็นชื่อเกมตามภาพตัวอย่าง PDF การตรวจนี้ไม่ใช่ Kaggle evaluator และยังไม่มี download receipt รับรอง ZIP ดู [ผลตรวจ](../docs/local_archive_audit.json)

## สองสูตร FULL/Lite รุ่นเดิมที่เก็บไว้เพื่อเปรียบเทียบ

| Notebook | โมเดล / ขั้นตอน | การประเมิน |
| --- | --- | --- |
| [task4.ipynb](task4.ipynb) FULL | 3 families: ConvNeXt-Small, EVA02/DINOv2, Swin-Base; 5 folds × 10 epochs; 4-view TTA; OOF blending/multipliers | OOF Macro-F1 และ postprocessor cross-fit; blend fit บน OOF ทั้งชุด |
| [task4_lite.ipynb](task4_lite.ipynb) Lite | ConvNeXt-Small สูงสุด 6 epochs; EfficientNet-B0 สูงสุด 4 epochsถ้าเวลาเหลือ; full-frame 160×320; 1 view; 115-minute budget | split 0 ของ StratifiedKFold(5, seed 42); holdout เดียวใช้เลือก epoch/model/50:50 blend |

FULL มี fallback backbone candidates ในเซลล์เดิม เช่น ConvNeXt-Tiny/ResNet50d, ViT DINOv2/ConvNeXt-Base และ Swin-Small/EfficientNet-B3 ยังไม่ทราบว่ารันจริงสำเร็จด้วยตัวใด ไม่มี logs/metrics หรือ actual checkpoint receipts ทั้งสองสูตรใช้ `timm` pretrained ตามที่กติกาอนุญาต ไม่อ้างผล Lite ว่าเป็น FULL และยังเชื่อม Task4 ใน baseline สุดท้ายกับสูตรใดสูตรหนึ่งอย่างยืนยันไม่ได้

## วิธีรัน

ใช้ runtime Linux/Colab GPU แยกสำหรับแต่ละสูตร:

1. FULL ต้อง **NVIDIA L4** ตาม guard เดิม ทำตาม [README หลัก](../README.md) ตั้ง `MANUAL_TASK4_ROOT` และ competition root ที่มี sample ตั้ง `DOWNLOAD_DATA=False` ก่อนรันถ้าข้อมูลอยู่ local คัด FULL cells **1,2,3,4,8** พร้อม `RUN_TASKS=[4]` และคง embedded library/runner/worker ครบ
2. Lite ตั้ง `LOCAL_ZIP` ในเซลล์แรกเป็น official TA ZIP ที่มีอยู่แล้ว; ถ้าว่างจะใช้ downloader เดิม ไม่มี competition Kaggle token ในสูตร Lite อ่าน provenance markdown ก่อนรัน เนื้อหาทดลองคัดทุกเซลล์จาก Lite ต้นฉบับ
3. รันเซลล์ตามลำดับ **ทั้งสอง Notebook เริ่มฝึกเมื่อ Run all** ไม่ได้รันในการจัด repo นี้

FULL บันทึกภายใต้ `/content/anti_production_l4/task4/quality_runs/` รวม fold predictions/receipts, `ensemble_report.json`, `task4_only.csv` และ shared checkpoint `tasks1235/test_pred_task4.npy` Lite บันทึกใน `/content/anti_lite_l4/run_*/task4_only.csv` (เฉพาะ `id,task4`, ไม่ใช่ submission ครบห้า Task) ไม่มี artifacts เหล่านี้ถูกสร้างใหม่หรืออัปโหลดใน PR

ทั้งสองสูตรอ่าน train เท่านั้น ยังยืนยัน Train+Val ไม่ได้ และ holdout ที่ใช้เลือกสูตรไม่ใช่คะแนน Kaggle ดู [audit](../docs/AUDIT.md)

## ไฟล์ฝึกหลักตามทีมยืนยัน: two-fold ConvNeXt-Small + EfficientNet-B0

[Notebook ใหม่](../sources/original/CPE342_Training_Task1_5.ipynb) cells 25/27/29/31/32 เป็นสูตรหลักที่ทีมชี้สำหรับรายงาน ใช้ทั้ง ConvNeXt-Small และ EfficientNet-B0 บน folds 0,1 (ต่างจาก FULL/Lite รุ่นเดิม) พร้อม saved logs ไม่ใช่ legacy FULL หรือ one-fold Lite ด้านบน worker ต้องการ root CSV `id,file_name,label` สำหรับ train และ `id,file_name` สำหรับ test พร้อม `train/<file_name>`, `test/<file_name>`

cell 32 ตรวจ ID sets/uniqueness แล้ว `.loc[sample_ids]` ก่อน checkpoint แต่ยังขาด actual image ZIP/header/hash receipts และ prediction CSV ให้ตรวจ binding อิสระ จึงรายงานว่า **มี source assertion และ supplied logs** ไม่ใช่ input/mapping verified ผล two-fold ใน Notebook เป็นผลทดลองที่บันทึกไว้ ไม่ใช่ Public Score 0.82365 และยังไม่มีหลักฐานตรวจอิสระว่า predictions ตรงกับ historical submission ทุก ID ดู [review](../docs/TRAINING_NOTEBOOK_REVIEW.md)
