# Source provenance and cell mapping

เริ่มตรวจ remote `chaproi/cpe342-ml021-karena` ที่ commit `4d1cf6a` (initial commit) พบเพียง README และ .gitignore และมี branch `main` เท่านั้น พบไฟล์ต่อไปนี้ใน Downloads ของเครื่องผู้ใช้ก่อนแก้ไข จึงนำเข้าโดยคง bytes เดิม:

| ต้นฉบับใน `sources/original/` | บทบาท |
| --- | --- |
| `cpe342_anti_full_l4.ipynb` | รวมการฝึก Task1-5 และ final assembly |
| `cpe342_task4_anti_lite_l4.ipynb` | สูตร Task4 Lite แยกจาก FULL |
| `cpe342_last_try_task2_consensus.ipynb` | Post-processing ของ Task2 ด้วย snapshots สองรอบ; ไม่ใช่ training notebook |
| `CPE342_Submission_0.82365.ipynb` | ฝัง baseline CSV และ snapshots สำหรับ replay CSV สุดท้าย |
| `CPE342_Training_Task1_5.ipynb` | source เพิ่มจากเพื่อนพร้อม saved outputs; สมาชิกทีมยืนยันว่าเป็นโค้ดที่ใช้สร้างคะแนนสูงสุด แต่ยังไม่ independently replay ให้ตรง historical CSV ทุกแถว |

`docs/CPE342_Project_Instruction.pdf` เป็นสำเนา PDF 28 หน้าที่พบใน Downloads เช่นกัน SHA-256 ของทุกต้นฉบับอยู่ใน [source_manifest.json](source_manifest.json) การพบไฟล์บนเครื่องยังไม่ใช่หลักฐานยืนยันผู้เขียนหรือการมีส่วนร่วมของสมาชิกทุกคน ข้อความชื่อ “Anti” และคำอธิบายเดิมคงไว้ ไม่เปลี่ยนชื่อผู้เขียนหรือสร้างประวัติผลงานใหม่

ไฟล์ training เพิ่มภายหลังมี SHA-256 `5c38df21663d7dd0e229525788ac9cbe6345bb6f99004e13e3274dd0d6ec6074`, 251,881 bytes เก็บ source และ 15 saved output blocks ตามที่ได้รับ ไม่ใช้สร้าง Notebook ราย Task เดิมใหม่จากสูตรที่เปลี่ยนแล้ว มีคำยืนยันล่าสุดจากสมาชิกทีมว่าเป็นโค้ดชุดเดียวกับที่ใช้สร้างคะแนนสูงสุด 0.82365 แต่ยังไม่พิสูจน์ independently ว่า saved outputs ตรง historical snapshots/CSV เดิมทุกแถว [review](TRAINING_NOTEBOOK_REVIEW.md) ระบุ cells, source differences, 124/133 และ evidence gaps อย่างชัดเจน

## ตรวจไฟล์แนบและฐาน PR ซ้ำ

branch ของ PR #1 (`codex/ml021-submission-structure`, ฐานก่อนตรวจซ้ำ `3568cd3`) ยังมีไฟล์เดิมครบ 32 ไฟล์ จึงใช้เป็นฐานหลักตามคำขอ ไม่ cherry-pick scaffold ของ PR #2 ทับ source ต้นฉบับ Notebook ทั้ง 11 ไฟล์และ PDF คง bytes จากฐานนี้

ตรวจไฟล์ที่ทีมแนบภายหลังใน Downloads แล้วพบว่าเป็นสำเนา byte-identical จึงไม่เพิ่มไฟล์ซ้ำ:

| ไฟล์แนบ | ตรงกับ archive | SHA-256 |
| --- | --- | --- |
| `cpe342_last_try_task2_consensus (1).ipynb` | `sources/original/cpe342_last_try_task2_consensus.ipynb` | `1fecbd6a607efb6b9af9a109852e09532a863581ba38eadbd80226430264b802` |
| `CPE342_Submission_0.82365 (1).ipynb` | `sources/original/CPE342_Submission_0.82365.ipynb` | `0fb24992a73a3703ab2fd3a4b4eeedd63ce14d055cd5e1398f623e48a44de29c` |

ตรวจเพิ่มแล้ว `SNAPSHOTS` และผล CSV จาก consensus กับ replay ตรงกัน แต่ไฟล์สำเนาเหล่านี้ไม่ได้เพิ่ม training source/logs ของ Task2 สองรอบที่ยังขาด การตรวจข้อมูลภายใน ZIP ที่พบเก็บเฉพาะ metadata/hashes ใน [local_archive_audit.json](local_archive_audit.json) และไม่เปลี่ยน source manifest ของต้นฉบับ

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

builder กำหนด LF ชัดเจนสำหรับ derived JSON เพื่อให้ตรงกับ `.gitattributes` และทำซ้ำแบบ byte-identical หลัง checkout บน Windows ได้ แก้เฉพาะการเขียนไฟล์ของเครื่องมือ ไม่เปลี่ยน source cells หรือ bytes ของ original archive ที่ใช้ `-text`

รายการ original source sort ด้วย `name.casefold()` ให้ manifest ทำซ้ำได้ทั้ง Windows/Linux ไฟล์ training ใหม่เพิ่มใน hash inventory พร้อม role `additional_training_with_recorded_outputs` และ `used_to_build_legacy_task_notebooks=false` Validator ยอมรับ original outputs ที่ hash ตรง manifest แต่ยังตรวจ derived Notebook เดิมว่าปราศจาก outputs และ copied cells ตรงต้นฉบับ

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

Loader ค้น `sample_submission.csv` แบบ recursive และต้องเจอเพียงไฟล์เดียว Task4 รองรับภาพใน `data/train`, `data/test` หรือ `images/train`, `images/test` ด้วย Lite อ่าน ZIP โดยตรงและตั้ง `LOCAL_ZIP` ใน cell แรก ตรวจ local competition ZIP แล้ว sample IDs ตรงกับ replay และไม่มี validation CSV แยก แต่ไม่มี Task4 CSV/ภาพใน ZIP นี้ โค้ดเดิมไม่มี `val.csv` reader จึงไม่เพิ่มการรวมข้อมูลเอง; ดูข้อจำกัดใน audit

Tasks 1/2/3/5 บันทึก arrays ตามลำดับแถวของ task test และ assembly เดิมจับด้วยตำแหน่ง ไม่ใช่ join ID ตรวจ local test แล้ว IDs เป็น `player_id` คนละ namespace กับ sample `ANS...` แม้จำนวนแถวตรงกัน จึงยังต้องมีหลักฐาน positional mapping ก่อนรับรอง submission ใหม่ Task4 มี ID binding ในโค้ดเดิมแต่ยังขาด CSV ภาพให้ตรวจ ส่วน replay ตรวจ sample ID order ใน local ZIP แล้ว ไม่ reorder หรือแก้คำตอบเดิม
