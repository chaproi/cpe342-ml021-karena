# Source provenance and cell mapping

เริ่มตรวจ remote `chaproi/cpe342-ml021-karena` ที่ commit `4d1cf6a` (initial commit) พบเพียง README และ .gitignore และมี branch `main` เท่านั้น พบไฟล์ต่อไปนี้ใน Downloads ของเครื่องผู้ใช้ก่อนแก้ไข จึงนำเข้าโดยคง bytes เดิม:

| ต้นฉบับใน `sources/original/` | บทบาท |
| --- | --- |
| `cpe342_anti_full_l4.ipynb` | รวมการฝึก Task1-5 และ final assembly |
| `cpe342_task4_anti_lite_l4.ipynb` | สูตร Task4 Lite แยกจาก FULL |
| `cpe342_last_try_task2_consensus.ipynb` | Post-processing ของ Task2 ด้วย snapshots สองรอบ; ไม่ใช่ training notebook |
| `CPE342_Submission_0.82365.ipynb` | ฝัง baseline CSV และ snapshots สำหรับ replay CSV สุดท้าย |

`docs/CPE342_Project_Instruction.pdf` เป็นสำเนา PDF 28 หน้าที่พบใน Downloads เช่นกัน SHA-256 ของทุกต้นฉบับอยู่ใน [source_manifest.json](source_manifest.json) การพบไฟล์บนเครื่องยังไม่ใช่หลักฐานยืนยันผู้เขียนหรือการมีส่วนร่วมของสมาชิกทุกคน ข้อความชื่อ “Anti” และคำอธิบายเดิมคงไว้ ไม่เปลี่ยนชื่อผู้เขียนหรือสร้างประวัติผลงานใหม่

## การแยกเซลล์

ทุก index ด้านล่างเริ่มที่ **0** ตาม `cells[]` ของ JSON ไม่ใช่ execution count:

| Notebook ใหม่ | ลำดับเซลล์ที่คัดจาก FULL |
| --- | --- |
| `Task1/task1.ipynb` | 1, 2, 3, 4, 5 |
| `Task2/task2.ipynb` | 1, 2, 3, 4, 6 |
| `Task3/task3.ipynb` | 1, 2, 3, 4, 7 |
| `Task4/task4.ipynb` | 1, 2, 3, 4, 8 |
| `Task5/task5.ipynb` | 1, 2, 3, 4, 9 |

Cell 1 เป็น imports/setup/hardware; cell 2 เป็น config; cell 3 เป็น dataset/runtime helpers; cell 4 เป็น shared metrics, seeding, tabular ResNet, checkpoint และ assembly helpers จึงคัดมาครบและคงลำดับในทุก Task แม้บาง helper/import ไม่ถูกเรียกใน Task นั้น โค้ดฝังของ Task4 รวมอยู่ใน cell 8 เดิมทั้งหมด

สิ่งที่เพิ่มมีเฉพาะ markdown อธิบายที่มา, cell metadata/IDs, config `RUN_TASKS=[N]` หลัง cell 2 และก่อน cell 3 และ Task5 header guard ก่อน cell 9 ที่ปฏิเสธ `is_anomaly`, `label`, `target`, `task5` ไม่แก้เนื้อหาเซลล์ทดลองเดิม, outputs, execution counts, model architecture, features, seeds, folds หรือ hyperparameters Guard นี้ไม่ใช่ตัวตรวจ label aliases ทุกชนิด ผู้ใช้ยังต้องเลือกชุดข้อมูลไร้ label ที่ผู้จัดให้

FULL cell 0 เป็นคำอธิบายรวมที่ไม่ใช้เป็น header ของ Task ย่อย; cell 10 ต้องมีผลครบห้า Task ใน runtime เดียว จึงคงไว้ใน archive เท่านั้น `Task4/task4_lite.ipynb` และ `submission/reproduce_submission.ipynb` คัดทุกเซลล์จากต้นฉบับของตน แล้วเพิ่ม provenance markdown ด้านหน้า

`tools/build_task_notebooks.py` ทำซ้ำการแยกจาก archive ได้โดยไม่ฝึกโมเดล `tools/validate_notebooks.py` เทียบเนื้อหา copied cells กับ archive และตรวจลำดับ dependencies พร้อม compile โค้ดฝังโดยไม่ execute

## Data layout

ไม่มี dataset หรือ checkpoint ใน Git ชื่อโฟลเดอร์ต่อไปนี้มาจาก `discover_paths` ใน FULL cell 3 (ชื่อจริงอาจต่างจากภาพตัวอย่างใน PDF):

```text
<MANUAL_COMPETITION_ROOT>/
  sample_submission.csv
  01_binary_classification/{train.csv,test.csv}
  02_multiclass_classification/{train.csv,test.csv}
  03_regression/{train.csv,test.csv}
  05_anomaly_detection/test.csv
<MANUAL_TASK4_ROOT>/
  train.csv
  test.csv
  train/<image files>
  test/<image files>
```

Loader ค้น `sample_submission.csv` แบบ recursive และต้องเจอเพียงไฟล์เดียว Task4 รองรับภาพใน `data/train`, `data/test` หรือ `images/train`, `images/test` ด้วย Lite อ่าน ZIP โดยตรงและตั้ง `LOCAL_ZIP` ใน cell แรก ข้อมูลและ sample IDs จริงยังไม่ได้โหลดตรวจ โค้ดเดิมไม่มี `val.csv` reader จึงไม่เพิ่มการรวมข้อมูลเอง; ดูข้อจำกัดใน audit

Tasks 1/2/3/5 บันทึก arrays ตามลำดับแถวของ task test และ assembly เดิมจับด้วยตำแหน่ง ไม่ใช่ join ID จึงยังต้องตรวจลำดับ test เทียบ sample จริงก่อนสร้าง submission ใหม่ Task4 มี ID binding ในโค้ดเดิม ส่วน replay ตรวจ ID ของข้อมูลฝังไว้แล้ว
