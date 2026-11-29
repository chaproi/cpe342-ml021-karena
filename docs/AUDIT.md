# Source audit - ML021

ตรวจตามไฟล์ต้นฉบับที่พบและ PDF วันที่ 29 พฤศจิกายน 2026 ไม่มีการฝึกโมเดลใหม่ การจัดโครงสร้างนี้ยังไม่ใช่คำรับรองว่าการทดลองเดิมผ่านกติกาทุกข้อ

## หลักฐานและผลที่ตรวจได้

- Remote เริ่มต้นมีเพียง README/.gitignore ที่ `4d1cf6a` นำเข้า Notebook จริง 4 ไฟล์จาก Downloads และ PDF 28 หน้า โดยคงต้นฉบับ byte-for-byte พร้อม SHA-256
- โค้ด FULL มีโมเดลครบห้า Task แยกด้วย cell mapping ใน [PROVENANCE.md](PROVENANCE.md) ไม่เขียน training pipeline ใหม่แทนต้นฉบับ
- Notebook ทุกไฟล์อ่านผ่าน `nbformat`, ผ่าน schema validation และ compile code cells รวมถึง nested Python source ที่ฝังเป็น string ได้ รายละเอียดคำสั่งด้านล่าง
- ต้นฉบับทั้งหมดมี `execution_count=null` และไม่มี saved outputs ไม่ใช้ข้อความ print, comment หรือชื่อไฟล์เป็นหลักฐานว่าฝึกสำเร็จหรือได้คะแนนนั้นจริง
- CSV replay ใช้ standard library และข้อมูลฝังเดิม ตรวจ 25,889 แถว, header `id,task1,task2,task3,task4,task5`, ID ไม่ซ้ำ, ค่าแต่ละ Task ถูกชนิด/ช่วง และเปลี่ยนเฉพาะ Task2 จำนวน 133 แถว (0→1 จำนวน 77; 0→2 จำนวน 56) โดยไม่ฝึกหรืออัปโหลดอะไร
- CSV ที่ replay ได้มี SHA-256 `a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702` ตรงกับ `submission_last_try_task2_consensus.csv` ที่พบใน Downloads; เก็บเฉพาะผลตรวจและ hash ไม่ commit CSV
- Task4 ใน CSV เดิมใช้ numeric classes 0-4 ขณะที่ภาพตัวอย่าง PDF หน้า 24 ใช้ชื่อเกม exporter ต้นฉบับรองรับทั้งสองรูปแบบ ยังไม่มี official sample CSV ที่โหลดมาตรวจ encoding/IDs จึงไม่แก้คำตอบเดิมและไม่อ้างว่าการตรวจ replay เท่ากับตรวจผ่าน evaluator ของผู้จัด
- ทีมแจ้ง Public Leaderboard สุดท้าย **0.82365** ยังไม่มี leaderboard screenshot/export หรือ submission receipt ให้ตรวจเชื่อมกับ hash นี้ ไม่อ้างคะแนนราย Task หรือคะแนน Validation เพิ่ม ค่า 0.82357 ที่ปรากฏใน markdown ต้นฉบับเป็นข้อความประวัติที่ยังไม่ได้ตรวจยืนยัน

## ตรวจเทียบกติกา

| เกณฑ์ / หน้า PDF | สิ่งที่พบในโค้ด | ผลตรวจและข้อจำกัด |
| --- | --- | --- |
| แยก folders ตาม Task, หน้า 6 | Task1-Task5 พร้อม README และ dependencies | ทำแล้ว |
| Tasks 1/2/3/5 ฝึกจากต้น, หน้า 13 | สร้าง estimator/tabular ResNet/AE ใหม่; ไม่พบ pretrained loading ในส่วนนี้ | ตรวจ static ได้; ยังไม่มี run logs ยืนยันการรันจริง |
| Task4 อนุญาต pretrained, หน้า 13, 21 | `timm.create_model(..., pretrained=True)` ใน FULL/Lite | สอดคล้องใน source; ไม่ยืนยันว่า backbone fallback ตัวใดรันสำเร็จ |
| ใช้ provided datasets; รวม Train+Val, หน้า 13 | Tasks 1-4 อ่าน `train.csv` เท่านั้น; ไม่พบ `val.csv` reader | ยังยืนยันไม่ได้ว่า `train.csv` รวม Train+Val มาแล้ว ต้องได้ dataset manifest/หลักฐานเตรียมข้อมูลเดิม; คง source ไม่เพิ่ม training data เอง |
| ห้าม test training/pseudo-labeling, หน้า 13 | Task1-4 ใช้ test เพื่อ predict; Task2 encoding/vocab ใช้ train folds; Task3 auxiliary segment fit ใช้ Task3 train เท่านั้น | ไม่พบ test labels หรือ test-prediction-to-training ใน source ที่รับมา แต่ provenance ของ baseline/snapshots ยังไม่ครบ |
| Task5 ไม่มี labeled train, `test.csv` เท่านั้น, หน้า 23 | Fit detectors/AE/GMM จาก features ไร้ label ใน Task5 test; ไม่สร้าง supervised target | เป็นวิธีในข้อกำหนดเฉพาะ Task5 ซึ่งต้องอ่านร่วมกับกฎทั่วไปหน้า 13; ถ้าผู้สอนตีความห้าม fit ข้อมูลนี้ด้วย ต้องให้ผู้สอนชี้แจง ไม่ย้ายชื่อ test เพื่อซ่อนพฤติกรรม |
| Task5 ห้าม label training, หน้า 23 | ไม่อ่าน `is_anomaly` โดยชื่อ; feature builder เดิม drop เพียง `player_id` | เพิ่ม header guard ใน Notebook ที่แยกแล้วให้หยุดหากมี target column ที่รู้จัก; archive คงเดิม ต้องใช้ official unlabeled file เท่านั้น |
| ห้าม AutoML; tuning tools อนุญาต, หน้า 13 | พบ scipy optimize และ OOF postprocessing; optuna อยู่ใน startup dependency list แต่ไม่พบ tuning call | ไม่พบ AutoML ใน source ที่ตรวจ |
| ทำงานเฉพาะทีมและทุกคนมีส่วนร่วม, หน้า 13 | ไฟล์อยู่บนเครื่อง; ไม่มีข้อมูลผู้เขียน/บทบาทครบ | ยังตรวจยืนยัน ownership/contribution และที่มาของ predictions ไม่ได้ ต้องให้ทีมเติมหลักฐานจริง |

## ข้อจำกัดของวิธีประเมินเดิม

FULL ตั้ง `SEED=42`, `N_FOLDS=5`, `FAST_SMOKE_MODE=False` Task1/2 ใช้ StratifiedKFold และปรับ ensemble/postprocessing จาก OOF; Task3 ทำ spending stratification และ quantile-hurdle blending; Task4 FULL มี 3 model families × 5 folds × 10 epochs และ 4-view TTA ส่วน Lite ใช้ split 0 จาก 5 folds, สูงสุด 6/4 epochs, 1 view และเลือกจาก holdout เดียวกัน ไม่อ้างว่า Lite เป็นผล FULL

OOF หรือข้อความ “nested” ใน source ไม่เท่ากับการประเมิน holdout อิสระครบทั้ง pipeline: Task1/2 เลือก blend weights บน OOF ทั้งชุดก่อนตรวจ threshold/multiplier แบบ cross-fit; Task3 สร้าง segment auxiliary features ก่อน outer spending CV และ fit probability blend บน OOF ทั้งชุดก่อน gate cross-fit; Task4 blend weights ใช้ OOF ทั้งชุดก่อน multiplier cross-fit ส่วน Lite ใช้ holdout เดียวเลือก epoch/model/blend คะแนนเหล่านี้จึงอาจมี selection optimism ไม่เรียกว่า unbiased nested CV และไม่มีตัวเลขใน repo ให้ยืนยันการรัน

Task5 ใช้ GMM probabilities และเกณฑ์ expected-F3 เพื่อเลือก top-K โดย clamp สัดส่วน 7.5%-10.8% นี่เป็น heuristic ของโค้ดเดิม **ไม่ใช่ measured F3** หรือสัดส่วน anomaly จริง `oof_task5.npy` เป็นชื่อ artifact เดิม แต่ค่าภายในเป็น GMM probabilities บนชุดไร้ label เดียวกัน ไม่ใช่ OOF validation labels/predictions ยังไม่มีหลักฐานที่มาของน้ำหนักและ clamp ช่วงนี้ จึงไม่แต่งคำอธิบายว่าได้จาก validation

## สิ่งที่ยังขาด

1. Notebook/script ฝึก Task2 สองรอบที่สร้าง `SNAPSHOTS` (ข้อความต้นฉบับบอก LightGBM+CatBoost และอีกรอบ LightGBM class weights/prior offsets แต่มีเฉพาะ predictions) FULL Task2 มีอยู่แต่ยังเชื่อมว่าเป็นสองรอบนั้นไม่ได้
2. Logs, OOF arrays, metrics JSON, checkpoint receipts และข้อมูลเชื่อม baseline SHA-256 `e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c` กับการฝึก Task1/3/4/5 ที่ใช้จริง ไม่มีหลักฐานพอจะระบุว่า FULL หรือ Lite เป็นผู้สร้าง Task4 baseline แน่นอน
3. Environment export/lockfile และ runtime versions จริง รวม CUDA/PyTorch/torchvision และ backbone ที่สำเร็จ ไม่แทนด้วยเวอร์ชันจากเครื่องผู้ตรวจ
4. Official data manifest/datacards, ลำดับ test IDs เทียบ sample และหลักฐาน Train+Val ที่ใช้จริง ไม่ต้อง commit datasets ขนาดใหญ่เพื่อปิดประเด็นนี้
5. Kaggle leaderboard/submission receipt ที่ยืนยัน Team ML021, คะแนน 0.82365 และไฟล์ที่ส่ง
6. รายชื่อสมาชิก บทบาท และหลักฐาน source/prediction ownership ของทีม ไม่สมมติจาก filename หรือ Git author

พบไฟล์รายงาน/สไลด์ใน Downloads ด้วย แต่ยังไม่ได้นำมาเป็นหลักฐาน execution, source ownership หรือ receipt คะแนน และไม่ได้แก้หรือรับรองเนื้อหารายงานใน PR นี้

## วิธีตรวจซ้ำและขอบเขต

```bash
python -m pip install -r requirements-notebooks.txt
python tools/validate_notebooks.py
python tools/check_submission_replay.py
```

ผลตรวจครั้งจัด repo: **11 Notebook, 60 code cells, 14 embedded programs, 41 copied cells** ผ่าน schema/syntax/provenance ตรวจ replay เพิ่มด้วย standard library ผลเครื่องอ่านได้อยู่ใน [verification.json](verification.json) รันตรวจบน Python 3.13; ไม่ใช่ environment ฝึกต้นฉบับ ไม่ได้ทดสอบ installation ของ model dependencies, GPU runtime, data/image downloads, Jupyter UI rendering, training/inference ครบ pipeline หรือ Kaggle API/score

ตรวจ `.gitignore` ด้วย `git check-ignore` ครอบคลุมตัวอย่าง dataset/checkpoint/secret/temp และตรวจ tracked file inventory ก่อน commit อย่างไรก็ตาม .gitignore ไม่ใช่ secret scanner และป้องกันไฟล์ที่ถูก force-add หรือข้อมูลที่ฝังใน Notebook ไม่ได้ ข้อมูลฝังที่อนุญาตให้เก็บครั้งนี้เป็น baseline/snapshots เดิมขนาดเล็กสำหรับตรวจ replay ไม่ใช่ test labels
