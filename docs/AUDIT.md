# Source audit - ML021

ตรวจตามไฟล์ต้นฉบับที่พบและ PDF วันที่ 29 พฤศจิกายน 2026 ไม่มีการฝึกโมเดลใหม่ การจัดโครงสร้างนี้ยังไม่ใช่คำรับรองว่าการทดลองเดิมผ่านกติกาทุกข้อ

## สถานะตรวจซ้ำสำหรับส่ง 30 พฤศจิกายน 2026

ใช้ branch `codex/ml021-submission-structure` / PR #1 เป็นฐานหลักตามคำขอทีม เก็บโค้ดจาก PR #1 ไม่เริ่มจาก scaffold ของ PR #2 การตรวจครั้งนี้แก้เอกสารที่ล้าสมัยตามหลักฐานใหม่และเพิ่ม CSV-only checks โดย **ไม่แก้ Notebook, PDF ต้นฉบับ, โมเดล, snapshots, baseline, ผลทำนาย หรือคะแนนที่ทีมแจ้ง**

| ประเด็น | สถานะ | หลักฐาน / ส่วนที่ยังขาด |
| --- | --- | --- |
| ไฟล์บน branch PR #1 | ผ่าน | GitHub PR file list และ remote tree ก่อนแก้ยังครบ 32 ไฟล์; ต้นฉบับ 4 Notebook, ราย Task, Lite, replay และ PDF ยังอยู่ |
| Notebook / provenance / PDF | ผ่านเฉพาะการตรวจไฟล์ | 11 Notebook ผ่าน schema/syntax/cell mapping และ source hashes; PDF 28 หน้า hash เดิม; ไม่รัน training cells |
| Dependencies | ผ่าน coverage | static scan รวม embedded code/startup declarations พบ packages 16 ชื่อ ครบใน requirements; compatibility/GPU environment เดิมยังไม่ยืนยัน |
| Task2 consensus | ผ่าน replay; รอ training source | snapshots สองไฟล์ตรงกัน และ implementation CSV-only ทั้งสองรันได้ output bytes เดียวกัน; ยังขาดโค้ดฝึกสองรอบ |
| Train+Val | ตรวจได้บางส่วน | local ZIP ไม่มี validation CSV แยก; ยังไม่พิสูจน์ว่า train รวม val มาแล้วหรือมีข้อมูลแยกในอีกชุด |
| Task4 output encoding | ผ่านกับ local sample/datacard | numeric examples ใน sample และ mapping 0-4 ใน datacard รองรับ CSV เดิม; ไม่แปลง predictions เป็นชื่อเกม |
| Task4 input/image schema | รอหลักฐาน | ZIP ไม่มี CSV/ภาพ; datacard เรียก target `class`, FULL reader ต้องการ `label` และ `file_name`; ต้องเห็น CSV ที่รันจริงก่อนแก้ |
| Final submission เดิม | ผ่าน bytes/format/ID order | 25,889×6, เปลี่ยนเฉพาะ Task2 133 แถว, output hash เดิม; ID order ตรง sample ใน local ZIP |
| Submission จากการฝึกครบ pipeline | รอหลักฐาน | positional mapping ของ Task1/2/3/5, Task4 image IDs และ run-to-baseline receipts ยังขาด |
| คะแนน Public 0.82365 | ทีมแจ้ง; ยังไม่ยืนยันอิสระ | ต้องมี Kaggle leaderboard/submission receipt ที่เชื่อมกับไฟล์จริง |

ผลผ่านข้างต้นไม่ใช่การรับรองว่าพร้อม merge หรือผ่านกติกาทั้งหมด รายละเอียดต่อไปแยกสิ่งที่พิสูจน์ได้ออกจากหลักฐานที่ยังขาด

ข้อผิดพลาดที่พิสูจน์และแก้ในเครื่องมือ: builder เดิมใช้ line endings ตาม OS ทำให้ rebuild หลัง checkout บน Windows เปลี่ยน bytes ของไฟล์ที่ Git กำหนด LF แม้ JSON/โค้ดไม่เปลี่ยน แก้การเขียน derived Notebooks/manifest เป็น `newline="\n"` และใช้แบบเดียวกันกับ audit JSON ที่สร้างใหม่ จากนั้น rebuild ซ้ำแล้ว byte-identical และเทียบ Notebook ทั้ง 11, PDF และ source manifest กับ commit ฐาน `3568cd3` ได้ตรงทั้งหมด ไม่แตะ bytes ของ original archive หรือ prediction payloads

## หลักฐานและผลที่ตรวจได้

- Remote เริ่มต้นมีเพียง README/.gitignore ที่ `4d1cf6a` นำเข้า Notebook จริง 4 ไฟล์จาก Downloads และ PDF 28 หน้า โดยคงต้นฉบับ byte-for-byte พร้อม SHA-256
- โค้ด FULL มีโมเดลครบห้า Task แยกด้วย cell mapping ใน [PROVENANCE.md](PROVENANCE.md) ไม่เขียน training pipeline ใหม่แทนต้นฉบับ
- Notebook ทุกไฟล์อ่านผ่าน `nbformat`, ผ่าน schema validation และ compile code cells รวมถึง nested Python source ที่ฝังเป็น string ได้ รายละเอียดคำสั่งด้านล่าง
- ต้นฉบับทั้งหมดมี `execution_count=null` และไม่มี saved outputs ไม่ใช้ข้อความ print, comment หรือชื่อไฟล์เป็นหลักฐานว่าฝึกสำเร็จหรือได้คะแนนนั้นจริง
- CSV replay ใช้ standard library และข้อมูลฝังเดิม ตรวจ 25,889 แถว, header `id,task1,task2,task3,task4,task5`, ID ไม่ซ้ำ, ค่าแต่ละ Task ถูกชนิด/ช่วง และเปลี่ยนเฉพาะ Task2 จำนวน 133 แถว (0→1 จำนวน 77; 0→2 จำนวน 56) โดยไม่ฝึกหรืออัปโหลดอะไร
- CSV ที่ replay ได้มี SHA-256 `a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702` ตรงกับ `submission_last_try_task2_consensus.csv` ที่พบใน Downloads; เก็บเฉพาะผลตรวจและ hash ไม่ commit CSV
- Task4 ใน CSV เดิมใช้ numeric classes 0-4 ขณะที่ภาพตัวอย่าง PDF หน้า 24 ใช้ชื่อเกม ตรวจ sample ใน local ZIP แล้วพบ numeric examples `0.0` (2 แถว), `1.0` (1), `2.0` (1) และว่าง 25,885 แถว; datacard ระบุรหัส 0-4; sample ID order ตรง replay จึงคงคำตอบเดิม การตรวจนี้ยังไม่ใช่ evaluator ของผู้จัดหรือหลักฐานที่มาของ ZIP
- ทีมแจ้ง Public Leaderboard สุดท้าย **0.82365** ยังไม่มี leaderboard screenshot/export หรือ submission receipt ให้ตรวจเชื่อมกับ hash นี้ ไม่อ้างคะแนนราย Task หรือคะแนน Validation เพิ่ม ค่า 0.82357 ที่ปรากฏใน markdown ต้นฉบับเป็นข้อความประวัติที่ยังไม่ได้ตรวจยืนยัน

## หลักฐานจาก local competition ZIP

พบ `player-intelligence-system-cpe-342-ml.zip` ใน Downloads ขนาด 100,413,033 bytes, SHA-256 `fa27293ce36ccb0e543825a5849458d46b415b8c55e2d493f8f1890dbb5306c4` อ่านเฉพาะ metadata/CSV/datacard จาก archive โดยตรง ไม่ extract หรือ commit dataset เก็บรายการสมาชิก, headers, hashes และผลตรวจใน [local_archive_audit.json](local_archive_audit.json)

- มี 15 entries: train/test ของ Task1-3, test ของ Task5, datacards, README และ sample ไม่มี `val.csv`/`valid.csv`/`validation.csv` แยก การไม่มีไฟล์ val ใน ZIP นี้ไม่พิสูจน์ว่ามีการรวม Train+Val หรือเป็น ZIP ที่ใช้รันจริง ต้องมี source/download/run provenance เพิ่ม
- sample hash `e8d39f0a2295b6b5ea1ef98cbb7bd224c843cf21c5135a07506f5cde163b893d` มี 25,889 unique IDs และลำดับตรง CSV replay; Task4 ใช้ตัวอย่าง numeric classes ตามที่ระบุข้างต้น ไม่ต้องเปลี่ยน predictions เพื่อให้ตรงภาพตัวอย่างใน PDF
- Task1/2/3/5 test แต่ละชุดมี 25,889 unique `player_id` แต่ **ไม่ใช่ sample IDs `ANS...`** และโค้ดประกอบ submission ตามตำแหน่ง การตรวจจึงยืนยันเพียงจำนวนแถว/uniqueness ไม่รับรองความหมายของ positional mapping ต้องมีคำอธิบาย mapping จากผู้จัดหรือ pipeline เดิม ไม่ join/sort/แปลง IDs จากการเดา
- Task4 ใน ZIP มีเฉพาะ datacard และ README ที่ชี้ Drive ID `1C8csylbBo3Oab24ODGKPVom3_SDUJ_Qw` ตรงกับ source downloader ไม่มี CSV/ภาพให้ตรวจ FULL loader ต้องการ `id,file_name,label` ขณะที่ datacard เรียก target `class` ความต่างนี้ยังไม่พอพิสูจน์ว่าโค้ดผิด ต้องเห็น header ของชุดภาพจริง
- Task5 มี test เท่านั้นและ header ไม่มี `is_anomaly`, `label`, `target`, `task5` ไม่รัน detector/AE/GMM หรือใช้ label ในการตรวจนี้
- แหล่งดาวน์โหลดและการใช้ ZIP นี้ในการฝึกจริงยังไม่มี receipt จึงใช้คำว่า local archive check และไม่อ้างว่าเป็นการรับรองข้อมูลโดย Kaggle

## ตรวจเทียบกติกา

| เกณฑ์ / หน้า PDF | สิ่งที่พบในโค้ด | ผลตรวจและข้อจำกัด |
| --- | --- | --- |
| แยก folders ตาม Task, หน้า 6 | Task1-Task5 พร้อม README และ dependencies | ทำแล้ว |
| Tasks 1/2/3/5 ฝึกจากต้น, หน้า 13 | สร้าง estimator/tabular ResNet/AE ใหม่; ไม่พบ pretrained loading ในส่วนนี้ | ตรวจ static ได้; ยังไม่มี run logs ยืนยันการรันจริง |
| Task4 อนุญาต pretrained, หน้า 13, 21 | `timm.create_model(..., pretrained=True)` ใน FULL/Lite | สอดคล้องใน source; ไม่ยืนยันว่า backbone fallback ตัวใดรันสำเร็จ |
| ใช้ provided datasets; รวม Train+Val, หน้า 13 | Tasks 1-4 อ่าน `train.csv` เท่านั้น; local ZIP ไม่มี validation CSV แยก และ Task4 อยู่ชุดภาพแยก | ยังยืนยันการรวมไม่ได้ ต้องได้หลักฐานเตรียมข้อมูล/ชุดที่ใช้จริง; ไม่สร้าง val หรือเพิ่ม training data เอง |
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
4. Download/source receipt ของ ZIP ที่ใช้จริง, Task4 image ZIP/CSV headers/ID mapping, positional mapping ของ Task1/2/3/5 และหลักฐาน Train+Val ตอนรันจริง ขณะนี้มี local archive inventory/datacards และตรวจ sample IDs แล้ว แต่ยังไม่ปิดประเด็นข้างต้น ไม่ต้อง commit datasets ขนาดใหญ่
5. Kaggle leaderboard/submission receipt ที่ยืนยัน Team ML021, คะแนน 0.82365 และไฟล์ที่ส่ง
6. รายชื่อสมาชิก บทบาท และหลักฐาน source/prediction ownership ของทีม ไม่สมมติจาก filename หรือ Git author

พบไฟล์รายงาน/สไลด์ใน Downloads ด้วย แต่ยังไม่ได้นำมาเป็นหลักฐาน execution, source ownership หรือ receipt คะแนน และไม่ได้แก้หรือรับรองเนื้อหารายงานใน PR นี้

## วิธีตรวจซ้ำและขอบเขต

```bash
python -m pip install -r requirements-notebooks.txt
python tools/validate_notebooks.py
python tools/check_submission_replay.py
```

หากมี archive/CSV ในเครื่องแล้ว ตรวจเพิ่มเติมโดยแทน path ของตนเอง:

```bash
python tools/check_submission_replay.py --competition-zip "/path/to/player-intelligence-system-cpe-342-ml.zip" --reference-csv "/path/to/submission_last_try_task2_consensus.csv"
```

ตัวตรวจเพิ่มการรันต้นฉบับ consensus ด้วย baseline เดียวกับ replay ใน temporary directory (override เฉพาะ BASE/OUT paths) และตรวจ snapshots/output bytes ตรงกัน ผลใน [verification.json](verification.json) ไม่ใช่การฝึก Task2 สองรอบที่ขาด ตัวเลือก archive/reference อ่านข้อมูลเดิม ไม่เขียนทับไฟล์เหล่านั้น

ผลตรวจซ้ำ: **11 Notebook, 60 code cells, 14 embedded programs, 41 copied cells** ผ่าน schema/syntax/provenance ตรวจ replay/consensus ด้วย standard library และ local ZIP check แล้ว รันตรวจบน Python 3.13; ไม่ใช่ environment ฝึกต้นฉบับ ไม่ได้ทดสอบ installation ของ model dependencies, GPU runtime, data/image downloads, Jupyter UI rendering, training/inference ครบ pipeline หรือ Kaggle evaluator/score

ตรวจ `.gitignore` ด้วย `git check-ignore` ครอบคลุมตัวอย่าง dataset/checkpoint/secret/temp และตรวจ tracked file inventory ก่อน commit อย่างไรก็ตาม .gitignore ไม่ใช่ secret scanner และป้องกันไฟล์ที่ถูก force-add หรือข้อมูลที่ฝังใน Notebook ไม่ได้ ข้อมูลฝังที่อนุญาตให้เก็บครั้งนี้เป็น baseline/snapshots เดิมขนาดเล็กสำหรับตรวจ replay ไม่ใช่ test labels
