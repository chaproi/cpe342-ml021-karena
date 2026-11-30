# Final Submission Checklist - ML021

ตรวจวันที่ **29 พฤศจิกายน 2026** สำหรับกำหนดส่ง report/source **30 พฤศจิกายน 2026** เริ่มจาก PR #1 head `f1f2d303c7a3ea3fef01a2d19d71b6722890fe36` ซึ่งตรงกับ remote ก่อนแก้เอกสารรอบนี้ อ้างอิง [PDF อาจารย์](CPE342_Project_Instruction.pdf) หน้า 5-6 และกติกาหน้า 13; หมายเหตุ Task5 หน้า 23 ใช้อธิบายข้อมูลไร้ label

สถานะ **Passed** หมายถึงตรวจพบ/ตรวจผ่านเฉพาะขอบเขตที่ระบุ, **Incomplete** หมายถึงยังไม่ครบหรือยังตรวจยืนยันไม่ได้ (ไม่ได้แปลว่าไม่มีการทำจริง), **Not Required** หมายถึงไม่ระบุให้ส่ง artifact นั้นใน PDF หน้าที่ตรวจ ไม่ได้ยกเว้นกติกาการแข่งขันหรือประกาศ LEB2 เพิ่มเติม

## 1. สิ่งที่อาจารย์กำหนดให้ส่ง

| ข้อกำหนด / หน้า | สถานะ | หลักฐานและขอบเขต |
| --- | --- | --- |
| สร้าง GitHub repository สำหรับ Source Code (หน้า 6, 10% ของคะแนนหน้า 5) | Passed | มี repository `chaproi/cpe342-ml021-karena`; code อยู่บน branch `codex/ml021-submission-structure` ของ PR #1 |
| จัด source แยกโฟลเดอร์ Task1-Task5 (หน้า 6) | Passed | แต่ละโฟลเดอร์มี Notebook ฝึกจริงและ README; ตารางราย Task ด้านล่าง |
| Technical Report (หน้า 5-6, 20%) | Incomplete | ยังไม่ได้ตรวจ report ฉบับส่งและการส่งจริง; tracked repository ไม่มี final technical report ไม่สรุปว่าทีมไม่มีรายงานที่ส่งนอก GitHub |
| Report อธิบาย methodology ราย Task (EDA/preprocessing/model/results), insights/common mistakes, business impact, team roles/takeaways, conclusion/lessons/future improvements; ภาษาไทยหรืออังกฤษ (หน้า 6) | Incomplete | README/source ไม่ใช่หลักฐานว่ารายงานฉบับส่งมีหัวข้อครบ ต้องพิจารณารายงานแยก |
| Kaggle: สมัคร/เข้าร่วม, ข้อมูลทีมใน Google Sheet, ชื่อทีมตรง Team ID, เชิญสมาชิก, ฝึกและส่ง predictions (หน้า 6; leaderboard 70% หน้า 5) | Incomplete | ทีมแสดงภาพ Kaggle Submission Details ชื่อไฟล์ `submission_last_try_task2_consensus.csv` สถานะ Complete / Public Score 0.82365 และยืนยันโค้ดที่ใช้ แต่ภาพยังไม่ได้เก็บใน repository; ยังไม่ได้ตรวจ team sheet/invitations หรือจับคู่ submission bytes |
| ส่ง Report และ Source ตามรายละเอียดประกาศ LEB2 ภายใน 30 พ.ย. (หน้า 5) | Incomplete | PDF แจ้งว่ารายละเอียดส่งจะประกาศบน LEB2; ยังไม่ได้ตรวจประกาศฉบับจริงหรือการกดส่ง ไม่มีเวลา cutoff ในหน้าที่ตรวจ |

### Source ที่มีครบราย Task

| Task | Source / README | สถานะ |
| --- | --- | --- |
| Task1 Anti-Cheat Detection | [task1.ipynb](../Task1/task1.ipynb), [README](../Task1/README.md); source เพิ่ม cell 10 | Passed - source และเอกสาร |
| Task2 Player Segment Classification | [task2.ipynb](../Task2/task2.ipynb), [README](../Task2/README.md); source เพิ่ม cells 12/14/16/18 มีทั้งสอง rounds | Passed - source และเอกสาร; historical snapshot origin ยัง Incomplete |
| Task3 Monthly Spending Prediction | [task3.ipynb](../Task3/task3.ipynb), [README](../Task3/README.md); source เพิ่ม cells 21/23 | Passed - source และเอกสาร |
| Task4 Game Title Detection | [FULL](../Task4/task4.ipynb), [Lite](../Task4/task4_lite.ipynb), [README](../Task4/README.md); source เพิ่ม cells 25/27/29/31/32 | Passed - source และเอกสาร; actual input/mapping ยัง Incomplete |
| Task5 Anomaly Detection | [task5.ipynb](../Task5/task5.ipynb), [README](../Task5/README.md); source เพิ่ม cell 34 | Passed - source และเอกสาร |

source เพิ่มคือ [CPE342_Training_Task1_5.ipynb](../sources/original/CPE342_Training_Task1_5.ipynb) เก็บ bytes และ outputs ตามที่ได้รับ พร้อม [SHA-256 manifest](source_manifest.json) ทุก index เริ่มที่ 0 ไม่ได้ย้ายสูตรใหม่ทับ legacy Notebooks; ทีมยืนยันว่า Notebook ใหม่นี้เป็นโค้ดที่ใช้สร้างคะแนนสูงสุด แต่ยังไม่ได้ตรวจการสร้าง historical CSV แบบ end-to-end

## 2. กติกาที่ต้องรักษา ไม่ใช่รายการ artifact ที่ต้องส่ง

| กติกาหน้า 13 | สถานะ | ผลตรวจ |
| --- | --- | --- |
| ใช้ provided datasets และรวม Train+Val | Incomplete | source อ่าน train/test; local ZIP ไม่มี validation CSV แยก ยังพิสูจน์การรวมและ dataset provenance ตอนรันจริงไม่ได้ คงข้อจำกัดตามเดิม |
| Tasks 1/2/3/5 ฝึกจากต้น; Task4 ใช้ pretrained ได้ | Passed | ตรวจ source พบสร้างโมเดลใหม่สำหรับ Tasks 1/2/3/5 และใช้ pretrained ใน Task4; ผ่านเฉพาะ static source ไม่รับรอง historical run ทุกขั้น |
| ห้าม test-set training/pseudo-labeling ใน supervised Tasks | Incomplete | ไม่พบการ fit test labels/pseudo-label targets ใน source ที่ตรวจ แต่ยังขาด end-to-end run/snapshot provenance จึงไม่รับรองการทดลองในอดีตทั้งหมด |
| Task5 เป็น unsupervised ไม่มี label training (อ่านร่วมกับหน้า 23: test.csv เท่านั้น) | Passed | source ใช้ unlabeled features/reconstruction/scores; local header ไม่มี known target columns ผ่านขอบเขตที่ตรวจ ต้องคงการเลือก input ไร้ label |
| ห้าม AutoML; tuning tools อนุญาต | Passed | ไม่พบ AutoML ใน source ที่ตรวจ; scipy tuning/OOF postprocessing และ optuna ใน setup ไม่ใช่หลักฐานว่าใช้ AutoML |
| ทำงานเฉพาะทีม ทุกคนมีส่วนร่วม ไม่แชร์ code/predictions ข้ามทีม | Incomplete | ยังไม่ได้ตรวจ ownership/contribution หลักฐานครบทีม/บทบาทใน report ไม่สมมติจาก Git author หรือชื่อไฟล์ |

การไม่ส่ง CSV ระหว่างทดลองไม่ได้เปลี่ยนสถานะ Train+Val หรือข้อกำหนดหน้า 13 ให้เป็น Passed และไม่ทำให้ข้อจำกัด mapping/metric หายไป

## 3. การตรวจแพ็กเกจ Source และ GitHub Actions

| รายการสนับสนุนการส่ง | สถานะ | ผลตรวจ |
| --- | --- | --- |
| README หลัก/ราย Task อธิบายข้อมูล วิธีการ โมเดล การประเมิน และวิธีรัน | Passed | มีคำสั่ง setup/manual paths และแยกส่วนที่เริ่มฝึกจริงออกจากการตรวจแบบไม่ฝึก; ระบุ L4/runtime และ limitations ตาม source |
| Source archive / dependencies / provenance | Passed | 5 originals คง bytes; legacy 11 Notebook และ PDF ไม่เปลี่ยน; requirements ครอบคลุม 17 model packages ไม่อ้างเป็น historical lockfile |
| Notebook schema/syntax/hash/cell mapping | Passed | 12 Notebook, 78 code cells, 16 embedded programs, 41 copied cells ตรวจโดยไม่ execute training cells |
| Historical CSV Replay | Passed | 25,889×6, consensus เดิม 77+56=133, hash `a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702` ไม่เปลี่ยน; temporary replay ไม่ใช่ผลทดลองใหม่ |
| Additional training audit | Passed | อ่าน source/saved outputs พบ 73+51=124; parse consistency ได้ แต่ไม่พิสูจน์ผลราย ID, historical origin หรือคะแนน |
| GitHub Actions | Passed | run ที่ head เริ่มต้น f1f2d30 ผ่าน PR/push จริง; ทุก commit ใหม่ต้องดู [PR checks](https://github.com/chaproi/cpe342-ml021-karena/pull/1/checks) ของ head นั้นอีกครั้ง ดูขอบเขต [CI.md](CI.md) |
| Dataset/checkpoint/credentials ใน Git | Passed | ไม่พบ prohibited artifact paths/credential patterns ใน inventory และ reachable-history scan ที่ตรวจ; blob ใหญ่สุดเป็น PDF เกณฑ์ 4,071,559 bytes ไม่ใช่ dataset การสแกนนี้ไม่รับรอง secrets ทุกชนิดโดยสมบูรณ์ |
| การรันฝึกครบ pipeline ใหม่ / dependency installation บน GPU | Incomplete | ไม่ได้ทำตามข้อห้ามการฝึก; syntax/CI ผ่านไม่เท่ากับ model execution ผ่าน |

## 4. หลักฐาน Reviewer และ reproducibility ที่ไม่ใช่ไฟล์บังคับส่งแยก

| หลักฐาน / การกระทำ | สถานะการส่งตาม PDF หน้า 5-6,13 | ข้อจำกัดที่คงไว้ |
| --- | --- | --- |
| `task2_consensus_audit.csv`, round arrays, CSV ผลใหม่ | Not Required | ยังเทียบ 124/133 ราย ID ไม่ได้; สอง baseline ต่างกัน ไม่อ้างว่ามีเพียง 9 ID ที่ต่าง |
| `task4_only.csv` ใหม่ หรือสำเนา `submission.csv` ใหม่ใน GitHub | Not Required | หน้า 6 กำหนด submit predictions ใน Kaggle แต่ไม่ได้กำหนดส่ง CSV ระหว่างทดลองแยกใน source repo; ไม่สร้าง CSV ใหม่เพื่อปิด review |
| ภาพ/datasets ใหญ่/checkpoints ใน repository | Not Required | เก็บ source paths/การโหลดข้อมูลแทน; ไม่อัปโหลดข้อมูลใหญ่หรือ secrets |
| Training receipts, OOF arrays, model weights, environment export/lockfile เป็นไฟล์ส่งแยก | Not Required | historical run-to-score chain, actual input schema/mapping และ exact environment ยัง Incomplete; ไม่มี artifacts ทดแทนสมมติ |
| ทำการฝึกใหม่เพื่อสร้างหลักฐานย้อนหลัง | Not Required | ห้ามฝึกในงานนี้; เก็บ supplied outputs เดิม ไม่สร้างผลหรือคะแนนใหม่ |
| Merge เข้า main ก่อนส่ง source | Not Required | PDF หน้าที่ตรวจไม่ระบุ branch/merge requirement; `main` เป็น intended merge base หลัง review/อนุญาต ยังมี Changes Requested และไม่ merge/auto-merge |

Reviewer gate ยังคงแยกจาก delivery checklist: ข้อ 1 ชี้แจง base แล้ว, ข้อ 2/3 ยังแก้ได้บางส่วน, ข้อ 4 มี CI, ข้อ 5 คง qualification ของคะแนน [review เดิมยังเป็น Changes Requested](https://github.com/chaproi/cpe342-ml021-karena/pull/1#pullrequestreview-6103073670) ไม่อ้างว่า reviewer อนุมัติแล้ว และไม่ร้องขอ CSV เพิ่มในรอบนี้

## 5. ความพร้อมสำหรับวันที่ 30 พฤศจิกายน 2026

**Source package พร้อมด้านโครงสร้างและไฟล์โค้ดครบห้า Task พร้อมเอกสารและ automated checks** โดยแนบ audit ตามจริง แต่ยังไม่รับรอง compliance/reproducibility ทุกข้อ, Kaggle score, report completeness หรือการส่ง LEB2 ทั้งหมด

ก่อนส่งให้ใช้ลิงก์ [branch ที่มี source](https://github.com/chaproi/cpe342-ml021-karena/tree/codex/ml021-submission-structure) หรือ commit ที่ตรวจแล้ว เนื่องจาก `main` ยังเป็น initial commit ไม่ควรส่งเพียง repository root แล้วให้ผู้ตรวจเข้าใจว่า source อยู่บน main แล้ว ตรวจประกาศ LEB2/การส่ง report แยกจากการเตรียม repo นี้ โดยไม่ถือว่าอนุญาต merge

อ่าน [AUDIT.md](AUDIT.md), [TRAINING_NOTEBOOK_REVIEW.md](TRAINING_NOTEBOOK_REVIEW.md), [PROVENANCE.md](PROVENANCE.md), [CI.md](CI.md) และ qualification ของคะแนน 0.82365 ประกอบ ไม่ลบข้อจำกัดที่ reviewer เคยระบุ
