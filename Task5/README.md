# Task5 - Account Security Monitoring

**Unsupervised anomaly detection**, target สำหรับผู้จัดประเมิน `is_anomaly` (0 normal, 1 anomaly), metric **F3 = 10PR / (9P + R)** ตาม PDF หน้า 22-23 ไม่มี labeled training set และห้ามใช้ label ในการ fit

**เริ่มตรวจไฟล์ฝึก/fit หลักตามคำยืนยันของทีม:** [`CPE342_Training_Task1_5.ipynb`](../sources/original/CPE342_Training_Task1_5.ipynb) **cell 34** (unsupervised detector/AE/GMM). [`task5.ipynb`](task5.ipynb) เป็น **สูตร FULL รุ่นเดิมที่แยก Task** และมี header guard เพิ่มในไฟล์ที่แยก แต่ guard นี้ยังไม่ถูกเพิ่มไปยัง Notebook รวม

## ข้อมูลและขอบเขตกติกา

PDF หน้า 23 ระบุว่าให้เฉพาะ `test.csv` จึงคง source ที่ fit จาก features ไร้ label ใน `05_anomaly_detection/test.csv` ไม่เปลี่ยนชื่อไฟล์เพื่อซ่อนการใช้งาน ต้องอ่านข้อกำหนดเฉพาะนี้ร่วมกับกฎห้าม test training ทั่วไปในหน้า 13; หากผู้สอนตีความต่างต้องให้ผู้สอนชี้แจง ไม่อ้างว่าตรวจผ่านโดยปราศจากข้อจำกัด

ต้นฉบับ drop เพียง `player_id` จึงเพิ่ม **header guard** ก่อนเซลล์ Task5 ใน Notebook ที่แยก เพื่อหยุดเมื่อพบ `is_anomaly`, `label`, `target` หรือ `task5` แทนการปล่อย target เข้า feature matrix ต้องใช้ official unlabeled features และตรวจว่าไม่มี label aliases อื่น Guard ไม่เปลี่ยน model/features/hyperparameters ในต้นฉบับ ส่วน archive คง bytes เดิม

## โมเดลจากต้นฉบับ

สร้าง temporal differences/spikes ของ 4 ช่วงเวลา, haversine distances, low-tail transforms และ security flags; median imputation/trimmed standardization; หา clean core ด้วย tail scores และ LedoitWolf Mahalanobis; รวม Box/Z excess, Mahalanobis, 6 subspace Isolation Forests และ multi-seed Huber denoising autoencoder ที่เริ่ม weights ใหม่ (มี PCA fallback ใน function เมื่อไม่มี torch แต่ setup L4 เดิมยังบังคับ GPU)

ใช้ GaussianMixture 2 components กับ consensus scores แล้วเลือก top-K ด้วย expected-F3 heuristic และ clamp สัดส่วน **7.5%-10.8%** ไม่ใช้ labeled target หรือ pseudo-label training AE fit reconstruct features ของ clean core; GMM fit scores ไม่ใช่ supervised labels ทั้งน้ำหนักและ clamp เป็นค่าคงที่เดิมที่ยังไม่มีหลักฐานการได้มา

## วิธีประเมินและรัน

ไม่มี ground-truth labels จึง **ไม่มี local measured F3/Validation score** ค่า expected-F3 ไม่ใช่คะแนนวัดจริง การเรียก artifact `oof_task5.npy` เป็นชื่อเดิม ภายในเป็น GMM anomaly probabilities บนข้อมูลชุดเดียวกัน ไม่ใช่ OOF validation

ใช้ Colab **NVIDIA L4** ทำตาม [README หลัก](../README.md) เปิด [task5.ipynb](task5.ipynb) ตั้งข้อมูลไร้ label/manual paths ก่อนรันตามลำดับ **Run all เริ่ม fit detectors/AE/GMM** ต้องมี sample สำหรับ helper คัด FULL cells **1,2,3,4,9** พร้อม `RUN_TASKS=[5]` และ guard ผลเป็น `/content/anti_production_l4/tasks1235/test_pred_task5.npy`, `oof_task5.npy`, `metrics_summary.json` ไม่มี measured F3 ในไฟล์ metrics เดิม

ยังขาด logs และ provenance ที่เชื่อมกับ Task5 ใน baseline ที่ใช้ replay ดู [audit](../docs/AUDIT.md)

ตรวจ local ZIP แล้ว Task5 มี `test.csv` เท่านั้นและ header ไม่มี target columns ที่ guard รู้จัก พบ 25,889 `player_id` ไม่ซ้ำแต่ไม่ใช่ sample IDs จึงยังต้องยืนยันการจับคู่ตามตำแหน่งของ assembly เดิม ดู [ผลตรวจ ZIP](../docs/local_archive_audit.json) ไม่มีการใช้ label หรือรัน detector/AE เพิ่มในการตรวจนี้

## รายละเอียด Notebook หลักที่ทีมยืนยัน

[Notebook ใหม่](../sources/original/CPE342_Training_Task1_5.ipynb) cell 34 เก็บ detector/AE/GMM เดิมเป็นหลักและมี saved output flagged count แต่ไม่มี measured F3 หรือ historical run receipt ยัง drop เพียง `player_id` โดยไม่มี guard เพิ่มแบบ `task5.ipynb` ที่แยกเดิม จึงต้องใช้ข้อมูลไร้ labels เท่านั้น ไม่รัน detector ซ้ำและไม่ย้ายผลใหม่ทับผลเดิม ดู [review](../docs/TRAINING_NOTEBOOK_REVIEW.md)
