# ไฟล์ที่ทีมต้องอัปโหลดในขั้นถัดไป

PR นี้จัดเฉพาะโครงสร้าง ทีมเป็นผู้อัปโหลด Notebook ต้นฉบับและ PDF ก่อนเริ่มตรวจ/แยกโค้ด ไม่มี Notebook จำลองหรือโค้ดโมเดลใน PR นี้

## ตำแหน่งรับไฟล์

| ไฟล์ | ตำแหน่งใน repository | หมายเหตุ |
| --- | --- | --- |
| `cpe342_last_try_task2_consensus (1).ipynb` | `sources/original/cpe342_last_try_task2_consensus (1).ipynb` | ไฟล์ที่ทีมระบุ เก็บชื่อเดิมและรอตรวจเนื้อหา/บทบาท |
| `CPE342_Submission_0.82365 (1).ipynb` | `sources/original/CPE342_Submission_0.82365 (1).ipynb` | ไฟล์ที่ทีมระบุ ชื่อไฟล์ไม่ใช่หลักฐานคะแนนหรือการฝึก |
| Notebook ฝึก/ทดลองของทีมสำหรับ Task1–Task5 ทุกไฟล์ที่มี | `sources/original/<ชื่อไฟล์เดิม>.ipynb` | หากหลาย Task รวมในไฟล์เดียว ให้วางไฟล์รวมเดิมที่นี่ก่อน |
| `CPE342_Project_Instruction.pdf` | `docs/CPE342_Project_Instruction.pdf` | เอกสารเกณฑ์สำหรับตรวจเทียบ |
| หลักฐานผลรัน/คะแนนที่ทีมมีและต้องการแนบ | `docs/evidence/` (สร้างเมื่อมีไฟล์จริง) | ใช้ logs/ภาพ/receipt ที่ไม่มี secrets หรือข้อมูลใหญ่; แยกจาก source |

สอง Notebook ที่ระบุมี local paths อยู่ใน `C:\Users\ACER\Downloads\` ขั้นนี้ระบุตำแหน่งปลายทางเท่านั้น รอทีมอัปโหลดต้นฉบับตามคำขอ

## ตำแหน่งโค้ดหลังตรวจต้นฉบับ

| งาน | ปลายทางที่เตรียมไว้ | สถานะ |
| --- | --- | --- |
| Task1 | `Task1/task1.ipynb` และ `Task1/README.md` | มีเฉพาะ README; รอ source |
| Task2 | `Task2/task2.ipynb` และ `Task2/README.md` | มีเฉพาะ README; รอ source |
| Task3 | `Task3/task3.ipynb` และ `Task3/README.md` | มีเฉพาะ README; รอ source |
| Task4 | `Task4/task4.ipynb` และ `Task4/README.md` | มีเฉพาะ README; รอ source |
| Task5 | `Task5/task5.ipynb` และ `Task5/README.md` | มีเฉพาะ README; รอ source |

ไฟล์ `taskN.ipynb` ในตารางเป็นตำแหน่งที่วางแผนไว้ ยังไม่ได้สร้าง หลังรับไฟล์จะคัดเฉพาะเซลล์ที่เกี่ยวข้องพร้อม shared dependencies โดยรักษาวิธีทดลองและโมเดลเดิม หาก Notebook มีเฉพาะ predictions/submission processing จะระบุบทบาทนั้นและรายงาน training source ที่ขาด ไม่ใช้แทนหลักฐานการฝึก

## ข้อมูลที่เก็บนอก Git

เก็บ datasets/ภาพ/ZIP ไว้ภายนอก repository หรือในโฟลเดอร์ local `data/` ที่ถูก ignore; เก็บ checkpoints ใน `checkpoints/` และ credentials ใน runtime Secrets/environment ห้ามใส่ secret ลง Notebook แม้จะมี `.gitignore` เพราะ `.gitignore` ไม่ตรวจข้อมูลที่ฝังในเซลล์

เมื่อทีมอัปโหลดต้นฉบับแล้ว จึงตรวจ dependencies เพื่อเติม `requirements.txt`, วิธีรันราย Task และข้อจำกัดของหลักฐาน ยังไม่มีการเริ่มงานส่วนนี้ใน PR โครงสร้าง
