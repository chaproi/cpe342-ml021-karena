# Additional training notebook review

ตรวจ `sources/original/CPE342_Training_Task1_5.ipynb` ที่เพื่อนร่วมทีมส่งมาโดยอ่าน JSON, Python AST และ saved outputs เท่านั้น **ไม่ได้ execute เซลล์ฝึก** เก็บไฟล์ใหม่แบบ byte-for-byte และคง Notebook เดิมทั้ง 11 ไฟล์ไว้

SHA-256: `5c38df21663d7dd0e229525788ac9cbe6345bb6f99004e13e3274dd0d6ec6074` (251,881 bytes) มี 37 cells, 18 code cells, execution counts 1-18 และ 15 saved output blocks Metadata ระบุ Python 3.11 / Colab L4 สมาชิกทีมยืนยันภายหลังว่า Notebook นี้เป็นโค้ดชุดที่ใช้สร้างผลคะแนนสูงสุด 0.82365; Saved Outputs เป็นหลักฐานที่มากับไฟล์ ไม่ใช่การรับรองอิสระว่าผลในไฟล์ตรงกับ historical submission ทุกแถว ดูผลที่อ่านซ้ำได้ใน [training_notebook_audit.json](training_notebook_audit.json)

ทุก cell index ในเอกสารนี้เริ่มที่ **0** ตาม JSON ไม่ใช่ execution count

เอกสารนี้บันทึกข้อจำกัด source/reproducibility และ reviewer evidence ไม่ใช่รายการ artifact บังคับส่งอาจารย์ ตาม PDF หน้า 5-6 ต้องมี Kaggle, report และ source แยก Task แต่ไม่ระบุให้แนบ CSV ระหว่างทดลองเหล่านี้เป็นไฟล์ส่งแยก รอบนี้ไม่ขอหรือสร้าง CSV เพิ่ม ดู [Final Submission Checklist](FINAL_SUBMISSION_CHECKLIST.md) โดยยังคง Train+Val/mapping/score limitations ไว้

## บทบาทและความต่างจาก legacy source

| ส่วน | เซลล์ใหม่ | ความต่างที่พบ |
| --- | --- | --- |
| Setup/config/data/shared helpers | 2,4,6,8 | output directory ใหม่ต่อรัน, เลือก consensus mode, แยก image ZIP ออกจาก competition ZIP; shared assembly เขียน CSV เมื่อ `write_file=True` |
| Task1 | 10 | เพิ่ม Macro-F2 threshold comparison ขณะที่ legacy ใช้ positive-class F2; saved output เลือก `macro` ไม่ใช่สูตรเดียวกับ historical submission |
| Task2 base | 12 | ฝึก base ใหม่ตาม legacy family แล้วเก็บ `test_pred_task2_anti_lite.npy`; ไม่ใช่ baseline CSV hash เดิม |
| Task2 rounds | 14,16,18 | เพิ่ม round1 LightGBM/CatBoost, round2 class weights/prior correction/offset; มี logs development/lockbox และ consensus 124 |
| Task3 | 21,23 | คง Anti เป็นตัวเทียบแล้วเพิ่ม structural Ridge/IRLS+hurdle สำหรับ segment 3; saved output เลือก structural |
| Task4 | 25,27,29,31,32 | ConvNeXt-Small + EfficientNet-B0 ทั้ง folds 0 และ 1; ต่างจาก legacy FULL 15 folds และ Lite หนึ่ง fold |
| Task5 | 34 | detector/AE/GMM เดิมเป็นหลัก; เปลี่ยนจังหวะ export; ไม่มี label guard เพิ่มแบบ Notebook แยกเดิม |
| Export | 36 | ประกอบผลใหม่ทั้งหมดและแสดง preview/summary; ไม่ฝัง CSV ผลใหม่หรือ SHA-256 ของไฟล์ที่เขียน |

`Task1/task1.ipynb`–`Task5/task5.ipynb` และ `Task4/task4_lite.ipynb` ยังชี้ legacy source ไม่เปลี่ยนให้กลายเป็นโค้ดรอบใหม่โดยเงียบ ๆ ตามคำยืนยันของสมาชิกทีม ไฟล์นี้เป็นโค้ดที่ใช้กับรอบคะแนนสูงสุด; การตรวจยังแยก saved-output audit ออกจาก [historical CSV replay](../submission/README.md)

## Task2: source เพิ่มแล้ว แต่ historical snapshots ยังไม่ยืนยัน

cell 14/16 นิยาม pipelines; cell 18 เรียกทั้งสองด้วย `t=2` โค้ดมีส่วน Task1/3/5 ภายใน pipeline definitions ด้วย แต่ไม่ถือว่าโค้ดส่วนเหล่านั้นถูกใช้เพียงเพราะมีอยู่ในไฟล์ logs round1 แสดง dev 4 folds / lockbox 20%; round2 dev 3 folds / lockbox 20% (83,200/20,800 แถว) เป็นข้อความ saved output ไม่ได้คำนวณคะแนนเหล่านั้นใหม่

ข้อผิดพลาด/ข้อจำกัดที่ยืนยันจาก source: `run_supervised` ในทั้งสองรอบคืน `q[k], result` โดยไม่เลือก `q[reference]` เมื่อ `promote=False` logs ของทั้งสองรอบเป็น false แต่ cell 18 ยังคงนำ challenger predictions ไป consensus (`blend75lgb` และ `offset_0.040`) จึงไม่อ้างว่า gate ป้องกันการใช้ challenger ได้ เก็บ source เดิมไว้และแจ้งประเด็นนี้ ไม่แก้ logic เพราะจะเปลี่ยนการทดลอง/ผลทำนาย

| ประเด็น | รอบใหม่: saved outputs | Historical replay: ตรวจ bytes ได้ |
| --- | --- | --- |
| Baseline | base ที่ฝึกใหม่ใน cell 12 | CSV hash `e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c` |
| Casual→Grinder | 73 | 77 |
| Casual→Social | 51 | 56 |
| รวมจำนวนแถวที่เปลี่ยนเทียบ baseline ของตน | 124 | 133 |
| ผลราย ID ของสอง rounds | ยังไม่มี CSV/arrays ที่ส่งมาด้วย | มี snapshots ฝังในต้นฉบับ |

ส่วนต่างจำนวนรวมคือ -9 (-4 Grinder, -5 Social) **ไม่ใช่หลักฐานว่าผลใหม่ต่างจากเดิมเพียง 9 ID** เพราะ baseline ต่างกันและไม่มี arrays ใหม่ให้เทียบ ต้องมี `task2_consensus_audit.csv`, round predictions, ordered IDs, baseline และ run/data/environment hashes จากรันเดียวกันเพื่อคำนวณ intersections และผลรายแถว

ทีมยืนยันว่าได้รับเฉพาะ Notebook ยังไม่มี artifacts จาก Colab แยกต่างหาก พาธ `/content/cpe342_training_bcp56bf8/submission.csv` และ `/content/anti_lite_l4/twofold_x8m_sihz/task4_only.csv` ใน outputs เป็นพาธของ runtime เดิม ไม่อ้างว่าเข้าถึงได้จาก workspace นี้ และไม่สร้าง predictions/receipts ใหม่แทนไฟล์ที่ขาด

cell 18 มี historical replay guard ที่ตรวจ baseline hash, IDs, จำนวนเปลี่ยน 77/56 และ final CSV hash ก่อนเขียนชื่อ historical verified แต่ config cell 4 ตั้ง `HISTORICAL_BASE_CSV=""` และไม่มี saved output ยืนยันว่าผ่าน guard นี้ การมี guard ไม่ใช่หลักฐานว่าผ่านแล้ว จึงยังกล่าวไม่ได้ว่าโค้ดรอบใหม่เป็นต้นทางของ snapshots เดิมหรือคะแนน 0.82365

## Train+Val, image schema และ alignment

- โค้ดใหม่อ่าน train/test เช่นเดิม ไม่พบ separate `val.csv` reader หรือ merge ของ provided validation set CV/lockbox ที่แบ่งจาก train ไม่ได้พิสูจน์ Train+Val ตาม PDF local competition ZIP ก็ไม่มี validation CSV แยก ต้องมีหลักฐานชุดที่ใช้จริงหรือคำชี้แจงผู้จัด
- Task2 มี SHA-256 guard ของ `"\n".join(player_id)` = `1b89cac49cd5c1e5be49e1729472a2eaec9976940492d3fc18c542103b9118da` ตรงกับลำดับ test ใน local ZIP ที่ตรวจ นี่ช่วยยืนยันลำดับ input ชุดนั้น แต่ไม่ได้พิสูจน์ semantic mapping จาก `player_id` ไป `ANS...`; Task1/3/5 ยังประกอบตามตำแหน่งโดยไม่มี order fingerprint แบบเดียวกัน
- Task4 worker cell 29 อ่าน root `train.csv`/`test.csv`, ใช้ `id,file_name,label` (train) และ `id,file_name` (test), อ่านภาพจาก `train/<file_name>`/`test/<file_name>` ค่า label ต้อง 0-4 มี logs ว่าเสร็จทั้งสองโมเดล/สอง folds และ 25,889 แถว แต่ยังไม่มี input ZIP/header/hash receipts ให้ตรวจ independent; datacard ที่เรียก target `class` ไม่ใช่ actual CSV header
- cell 32 มี code ตรวจ unique sample IDs, set equality แล้วใช้ `.loc[sample_ids]` ก่อน checkpoint เป็น explicit ID binding ที่ดีกว่า positional export อย่างเดียว เซลล์มี execution count 16 และไม่มี error ที่บันทึกไว้ แต่ยังต้องมี CSV/mapping artifacts จึงจะยืนยัน binding ภายนอก Notebook ได้ ไม่ใช้ log แทนข้อมูลราย ID
- cell 36 เรียก `assemble_submission(write_file=True)` ก่อน assertions; ดังนั้นไฟล์อาจถูกเขียนก่อน validation สำเร็จ และข้อความ `FINAL SUBMISSION VERIFIED SUCCESSFULLY` ที่บันทึกไว้ไม่มี file hash ให้เชื่อมกับ submission เดิม ไม่รันเซลล์นี้หรือเขียนทับไฟล์เดิม

## การอ่าน metric ให้ถูกขอบเขต

Task1 คำว่า “documented Macro F2” ใน comment ไม่ใช่หลักฐาน metric ของผู้จัด PDF ระบุ F2 และ legacy ใช้ positive-class F2 อีกทั้ง `oof_f2`/`nested_oof_f2` ใน metrics ใหม่มาจาก binary-threshold procedure ส่วน `threshold` อาจเป็น macro candidate ที่เลือกภายหลัง จึงต้องแยก field เหล่านี้ ไม่อ้างเป็น score ของ final selected threshold โดยอัตโนมัติ

Task3 structural selection และ Task4 pooled holdout model/blend selection ยังมี selection optimism; Task5 expected-F3 เป็น unlabeled heuristic ไม่ใช่ measured F3 saved outputs เก็บไว้ให้ review แต่ไม่มีการเปลี่ยนเป็นผลที่ผู้ตรวจสร้างหรือคะแนน Kaggle

## ข้อทักท้วง Reviewer 5 ข้อ

อ้างอิง [review ที่ c81afac](https://github.com/chaproi/cpe342-ml021-karena/pull/1#pullrequestreview-6103073670):

| ข้อ | สถานะหลังปรับ | ยังขาดอะไร |
| --- | --- | --- |
| 1 Base/scope ของ `main` | แก้คำอธิบายแล้ว | `main` คือ intended merge base หลัง review; ยังไม่มีคำสั่ง merge/auto-merge |
| 2 Train+Val และ Task2 source | แก้บางส่วน | มี source/logs สองรอบแล้ว แต่ยังขาด historical snapshot/run link และ Train+Val provenance |
| 3 Task4 schema/ID และ positional alignment | แก้บางส่วน | มี executable source assertions และ saved logs; ต้องมี raw header/mapping/hash receipts; Task1/3/5 ยังไม่มี mapping proof |
| 4 Reproducible checks / CI | เพิ่ม workflow และเครื่องมือตรวจแล้ว | ตรวจผล run ที่ commit ล่าสุดบน Actions; CI ไม่รับรองการฝึกหรือแทน independent reviewer approval |
| 5 คะแนน 0.82365 | คง qualification ตามที่ reviewer ขอ | ยังต้องการ Kaggle receipt เพื่อยืนยันคะแนน/ไฟล์; ไม่อ้างว่า Notebook ใหม่ได้คะแนนนี้ |

ดูภาพรวมสถานะใน [AUDIT.md](AUDIT.md) และวิธีตรวจแบบไม่ฝึกใน [CI.md](CI.md)

## หลักฐานเสริมของ Reviewer (ไม่ใช่ไฟล์บังคับส่ง)

รายการต่อไปนี้เคยระบุเพื่อปิดข้อจำกัด reviewer/reproducibility เท่านั้น **Not Required เป็น artifact ส่งแยกตาม PDF หน้าที่ตรวจ** ไม่ขอไฟล์เหล่านี้เพิ่มในรอบนี้ ไม่ฝึกซ้ำ ไม่สร้าง predictions หรือ receipt ย้อนหลัง และไม่ใช้การไม่มีไฟล์เสริมเป็นข้อสรุปว่า source ทั้งห้า Task ขาด:

| ไฟล์เดิม | เหตุผล |
| --- | --- |
| `task2_consensus_audit.csv` ใน OUTPUT_DIR ของรอบใหม่ | มี `id,anti_lite,round1,round2,consensus` จึงเป็นไฟล์หลักสำหรับเทียบ snapshots/เปลี่ยน 124 vs 133 ราย ID; หากครบไม่ต้องขอ round arrays ซ้ำ |
| `/content/cpe342_training_bcp56bf8/submission.csv` | ตรวจ bytes/hash และผลทุก Task ของรอบใหม่ โดยเก็บแยกจาก historical CSV |
| `/content/anti_lite_l4/twofold_x8m_sihz/task4_only.csv` พร้อม `train.csv`/`test.csv` ของ ZIP ภาพที่ใช้รัน | ตรวจ actual header/schema, image filename-to-ID และลำดับ/ชุด ID เทียบ sample โดยไม่ต้องส่งไฟล์ภาพทั้งหมด |
| `download_receipt.json` ของ competition ZIP ที่ใช้ และ Notebook/script เตรียมข้อมูลเดิม (ใช้ชื่อจริงของทีม) | เชื่อม data hash กับรัน และตรวจว่ามี Train+Val merge หรือ mapping rule อยู่จริงหรือไม่; receipt อย่างเดียวไม่พิสูจน์ merge |

`metrics_summary.json`/environment export เดิมช่วยตรวจบริบทการรันได้ถ้ามี แต่ไม่แทน audit CSV, mapping หรือ Kaggle submission receipt หาก artifacts สูญหาย ให้คงข้อจำกัดตามจริง ไม่สร้างหลักฐานแทน
