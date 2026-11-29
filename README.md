# Karena Player Intelligence System - ML021

โครงการวิชา **CPE342 Machine Learning, KMUTT (1/2026)** จัดโค้ดต้นฉบับแยกตาม Task ตาม [เอกสารเกณฑ์งาน](docs/CPE342_Project_Instruction.pdf) หน้า 6

**Public Leaderboard สูงสุด: 0.82365** — ทีมแสดงภาพ Kaggle Submission Details ของ `submission_last_try_task2_consensus.csv` ที่มีสถานะ Complete และ Public Score 0.82365 ในการสนทนา (ยังไม่ได้เก็บ receipt เป็นไฟล์ใน repository) และสมาชิกทีมยืนยันว่า `CPE342_Training_Task1_5.ipynb` คือโค้ดชุดที่ใช้สร้างผลคะแนนสูงสุด การตรวจ repository ยังไม่ได้รันจากข้อมูลดิบไปเทียบ CSV ที่ส่งจริงทุกแถว จึงแยกคำยืนยันของทีมออกจากการตรวจพิสูจน์อิสระ

ใช้ branch `codex/ml021-submission-structure` / PR #1 เป็นฐานส่ง source ภายใน **30 พฤศจิกายน 2026** โค้ดต้นฉบับและผลทำนายเดิมคงไว้ อ่านสถานะผ่าน/รอหลักฐานใน [รายงานตรวจสอบ](docs/AUDIT.md) ก่อน merge; PR scaffold #2 ถูกแทนที่ด้วยงานนี้

ดู [Final Submission Checklist](docs/FINAL_SUBMISSION_CHECKLIST.md) ที่แยก **Passed / Incomplete / Not Required** ตาม PDF หน้า 5-6,13: source มีครบห้า Task แต่ report/LEB2/Kaggle และ compliance บางส่วนยังไม่ยืนยัน CSV ระหว่างทดลองไม่ใช่ไฟล์ที่ PDF ระบุให้ส่งแยก จึงไม่ต้องขอหรือสร้างเพิ่มเพื่อปิด review ในรอบนี้ ข้อจำกัด reproducibility ยังคงบันทึกไว้

source อยู่บน [branch ของ PR #1](https://github.com/chaproi/cpe342-ml021-karena/tree/codex/ml021-submission-structure) ขณะที่ main ยังไม่ได้รับการ merge ควรส่งลิงก์ branch/commit ที่มี code และตรวจรูปแบบส่งตามประกาศ LEB2 แยกต่างหาก

## งานและโมเดลในต้นฉบับ

| โฟลเดอร์ | งาน / target | วิธีในโค้ดเดิม | การประเมิน |
| --- | --- | --- | --- |
| [Task1](Task1/README.md) | Anti-Cheat / `is_cheater` | LightGBM สองแบบ, XGBoost, CatBoost, tabular ResNet | F2, OOF threshold tuning |
| [Task2](Task2/README.md) | Player Segment / `segment` | LightGBM, XGBoost, CatBoost, tabular ResNet, nested target encoding | Macro-F1, OOF class multipliers |
| [Task3](Task3/README.md) | Monthly Spending / `spending_30d` | Quantile-hurdle, anchor ratio, direct regressors, tabular ResNet | `1 / (1 + sum(abs(y-pred))/sum(y))` |
| [Task4](Task4/README.md) | Game Title / `game_title` | FULL: ConvNeXt, EVA02/DINOv2, Swin; Lite: ConvNeXt-Small และ EfficientNet-B0 | Macro-F1 |
| [Task5](Task5/README.md) | Account Security / `is_anomaly` | Tail scores, Mahalanobis, Isolation Forest, denoising autoencoder, GMM | F3 ใช้ประเมินโดยผู้จัด; ไม่มี local labeled score |

Tasks 1, 2, 3, 5 เริ่มโมเดลจากต้น ส่วน Task4 ใช้ pretrained ได้ ห้ามนำ test labels หรือผลทำนาย test ไปสร้าง training labels; ห้ามใช้ AutoML และห้ามแชร์โค้ด/ผลทำนายข้ามทีม (PDF หน้า 13) Task5 มีข้อกำหนดเฉพาะเป็นข้อมูลไร้ label ใน `test.csv` เท่านั้น (หน้า 23) อ่านข้อจำกัดใน [รายงานตรวจสอบ](docs/AUDIT.md) ก่อนอ้างว่าทำตามกติกาครบ

## โครงสร้าง

```text
Task1/ ... Task5/          # README และ notebook ที่คัดเซลล์จริง พร้อม dependencies
Task4/task4_lite.ipynb     # สูตร Lite คนละการทดลองกับ FULL
sources/original/         # Notebook 5 ไฟล์ สำเนาต้นฉบับแบบ byte-for-byte
submission/               # สร้าง CSV ซ้ำจาก predictions ที่ฝังไว้; ไม่ฝึกโมเดล
docs/
  CPE342_Project_Instruction.pdf
  AUDIT.md                # สิ่งที่ตรวจได้ ข้อจำกัด และหลักฐานที่ยังขาด
  FINAL_SUBMISSION_CHECKLIST.md # ข้อบังคับส่งงาน / reviewer evidence / ข้อจำกัด
  PROVENANCE.md           # cell mapping และ dependencies
  DEPENDENCIES.md         # ที่มาของแต่ละ dependency
  source_manifest.json    # SHA-256 ของต้นฉบับ
  verification.json       # ผลตรวจ CSV replay; ไม่ใช่หลักฐานคะแนน
  local_archive_audit.json # hashes/schema/ID checks จาก ZIP ในเครื่อง; ไม่มีข้อมูลดิบ
  TRAINING_NOTEBOOK_REVIEW.md # เปรียบเทียบ training ใหม่กับ historical source
  training_notebook_audit.json # อ่าน source/outputs ใหม่; ไม่รันการฝึก
  CI.md                   # ขอบเขต GitHub Actions ที่ไม่ฝึกโมเดล
tools/                    # เครื่องมือจัดไฟล์และตรวจ; ไม่มีโค้ดฝึกโมเดลใหม่
requirements.txt          # dependencies ของต้นฉบับ; ไม่ใช่ historical lockfile
requirements-notebooks.txt # เครื่องมือเปิดและตรวจ Notebook
```

## ติดตั้งและตรวจโดยไม่ฝึกโมเดล

สำหรับเครื่องมือตรวจ ใช้ Python ที่มี `nbformat`; ตัวอย่างสร้าง environment บน Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-notebooks.txt
python tools/validate_notebooks.py
python tools/check_submission_replay.py
python tools/audit_training_notebook.py
```

บน Linux/Colab ใช้ `source .venv/bin/activate` แทนคำสั่ง activate ของ Windows เครื่องมือตรวจโครงสร้างอ่าน Notebook และ compile syntax เท่านั้น ส่วน replay รันเฉพาะโค้ดจัด CSV ด้วย standard library ใน temporary directory ไม่มีการโหลดข้อมูลหรือโมเดล

เปิด Notebook ด้วย `jupyter lab` จาก root ของ repository การผ่าน schema/syntax checks หมายถึงไฟล์อ่านได้ด้วย `nbformat` ไม่ได้ยืนยันการรันฝึกครบทุกเซลล์หรือการแสดงผลใน Jupyter UI

หากมี ZIP การแข่งขันและ CSV สุดท้ายอยู่ในเครื่องแล้ว ตรวจเพิ่มโดยอ่านไฟล์เดิมโดยตรงได้ (ใช้กับ path ของตนเอง):

```powershell
python tools/check_submission_replay.py --competition-zip "C:\path\player-intelligence-system-cpe-342-ml.zip" --reference-csv "C:\path\submission_last_try_task2_consensus.csv"
```

ตัวตรวจจะรันทั้งสอง implementation ของ CSV consensus/replay จาก archive โดยเปลี่ยนเฉพาะ input/output paths เป็น temporary files แล้วเทียบ bytes, ตรวจ sample ID order, Task4 numeric examples และ schema/จำนวนแถวของ test ใน ZIP โดยไม่แตกภาพหรือฝึกโมเดล ผลตรวจในเครื่องครั้งนี้อยู่ใน [local_archive_audit.json](docs/local_archive_audit.json) ซึ่งไม่ใช่หลักฐานแหล่งดาวน์โหลดหรือการยอมรับโดย Kaggle

## รันการทดลองเดิมเมื่อต้องการในภายหลัง

**ขั้นตอนต่อไปนี้เริ่มฝึกโมเดล** ไม่ได้รันระหว่างจัด repository นี้:

1. ใช้ Google Colab/Linux และเลือก NVIDIA L4 สำหรับ Notebook ที่แยกจาก FULL โค้ด setup เดิมบังคับ L4 แม้มี CPU fallback บางส่วน จึงไม่อ้างว่ารันฝึกบน Windows/CPU ได้ ใช้ Python 3.11 ตาม metadata ของ FULL เป็นจุดเริ่มต้น; environment เดิมที่รันจริงยังไม่มี lockfile
2. ติดตั้ง `python -m pip install -r requirements.txt` ใน runtime นั้น แล้วเปิด `TaskN/taskN.ipynb` (หรือ Lite แยก runtime ตาม README Task4)
3. เตรียมข้อมูลของผู้จัดไว้นอก Git ตาม [โครงสร้างข้อมูล](docs/PROVENANCE.md#data-layout) ก่อนรันเซลล์เตรียมข้อมูล ให้เปลี่ยน `DOWNLOAD_DATA=False` ในเซลล์ที่มี `COLAB_RUNTIME_SOURCE` และตั้ง `MANUAL_COMPETITION_ROOT`, `MANUAL_TASK4_ROOT` ในเซลล์ config ให้ตรงกับข้อมูลที่แตกไว้แล้ว `sample_submission.csv` จำเป็นแม้รันเพียง Task เดียว
4. ถ้าต้องการใช้ downloader เดิม ให้คง `DOWNLOAD_DATA=True` และใส่ `KAGGLE_API_TOKEN` ผ่าน Colab Secrets หรือ environment ของบัญชีที่ยอมรับกติกา ห้ามใส่ token ใน Notebook ทั้ง competition download และ TA image download เป็นพฤติกรรมเดิมที่ยังไม่ได้ทดสอบในครั้งนี้
5. รันเซลล์ตามลำดับ `RUN_TASKS=[N]` ถูกเพิ่มหลัง config เดิมเพื่อเลือกเฉพาะ Task นั้น ไม่แก้ seed, folds, features หรือ hyperparameters อ่านข้อจำกัด Train+Val ใน audit ก่อนรัน/ส่งงาน

แต่ละ Task บันทึก prediction/checkpoint ตาม path เดิมใน `/content/anti_production_l4/` (Lite ใช้ `/content/anti_lite_l4/`) เซลล์ final assembly ที่ต้องรันครบห้า Task ใน runtime เดียวถูกเก็บในต้นฉบับเท่านั้น ไม่ได้ใส่ใน Notebook ราย Task การบันทึก checkpoint ราย Task ไม่ได้สร้าง submission ใหม่ครบห้าคอลัมน์โดยอัตโนมัติ

สำหรับ CSV รอบสุดท้ายที่มีอยู่แล้ว เปิด [submission/reproduce_submission.ipynb](submission/reproduce_submission.ipynb) แล้วรันตามลำดับได้โดยไม่ฝึกโมเดล อ่าน [ข้อจำกัดของ replay](submission/README.md) ก่อนใช้เป็นหลักฐาน

## สถานะหลักฐาน

พบโค้ดครบห้า Task และเก็บต้นฉบับไว้ แต่ **ยังยืนยันการสร้างผลทำนายตั้งแต่ข้อมูลดิบจนถึงคะแนน 0.82365 ไม่ได้** ต้นฉบับเดิม 4 ไฟล์ไม่มี saved outputs ส่วน [training notebook ที่เพื่อนส่งเพิ่ม](sources/original/CPE342_Training_Task1_5.ipynb) มี source Task1-5, Task2 สองรอบ และ 15 output blocks ที่บันทึกไว้ สมาชิกทีมยืนยันว่าเป็นโค้ดที่ใช้สร้างผลคะแนนสูงสุด; อย่างไรก็ดี source/saved outputs เพียงอย่างเดียวยังไม่พิสูจน์ว่า generate historical CSV ตรงกันทุกแถว

รอบใหม่บันทึก consensus **124 = 73+51** บน baseline ที่ฝึกใหม่ ต่างจาก historical replay **133 = 77+56** ยังไม่มี arrays/audit CSV ใหม่ให้เทียบราย ID ดู [ผลตรวจอย่างละเอียดและสถานะ Reviewer 5 ข้อ](docs/TRAINING_NOTEBOOK_REVIEW.md) คะแนนที่อยู่ใน saved outputs เป็นข้อมูลที่ได้รับมา ไม่ใช่คะแนนที่ผู้ตรวจคำนวณขึ้นใหม่

เพิ่ม [GitHub Actions](.github/workflows/source-integrity.yml) ตรวจ schema/syntax/hash/CSV replay และ source/outputs audit โดยไม่ฝึกโมเดล อ่านขอบเขตและดู run จริงตาม [CI.md](docs/CI.md) `main` เป็น **Base Branch ที่ต้องการ merge หลัง review ผ่าน** การตั้ง base ไม่อนุญาตให้ merge ทันที และไม่มี auto-merge

โค้ดเดิม Task1-4 อ่าน `train.csv` ไม่ได้อ่าน `val.csv`; PDF ระบุให้รวม Train+Val ยังไม่มีหลักฐานว่า `train.csv` เดิมรวมมาแล้ว จึงคงโค้ดเดิมและรายงานข้อจำกัด ไม่เพิ่มการทดลองใหม่แทนผลงานเดิม ดูรายการทั้งหมดใน [docs/AUDIT.md](docs/AUDIT.md)

ตรวจ ZIP ที่พบในเครื่องแล้วไม่พบ validation CSV แยก และไม่มีภาพ/CSV Task4 (มีลิงก์ไปชุดภาพแยก) sample ใช้ตัวเลขใน Task4 และ ID order ตรงกับ replay แล้ว แต่ Task1/2/3/5 ใช้ `player_id` คนละ namespace กับ `ANS...` ใน sample จึงยังต้องมีหลักฐานการจับคู่ตามตำแหน่งและชุดข้อมูลที่ใช้ฝึกจริง ไม่เปลี่ยน predictions เพื่อให้ผ่านการตรวจ
