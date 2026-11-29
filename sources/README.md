# Original source archive

ไฟล์ใน `original/` เป็นสำเนาต้นฉบับจาก Downloads ไม่แก้โค้ด ลบเซลล์ เปลี่ยน outputs หรือเติมผลการรัน ไฟล์ legacy 4 ไฟล์ไม่มี execution outputs ส่วน `CPE342_Training_Task1_5.ipynb` ที่เพื่อนส่งเพิ่มมี 15 output blocks เก็บไว้ตามต้นฉบับ ตรวจ SHA-256 ทั้ง 5 ไฟล์ได้จาก [manifest](../docs/source_manifest.json)

ข้อความชื่อผู้เขียน การอ้างคะแนนและคำแนะนำ “Run all” ภายในเป็นข้อความเดิม ไม่ใช่ผลรับรองของการตรวจครั้งนี้ โค้ด FULL และ Lite เริ่มฝึก/ดาวน์โหลดเมื่อรันตามลำดับ ส่วนสองไฟล์ consensus/submission ทำเฉพาะ CSV post-processing/replay อ่าน [audit](../docs/AUDIT.md) และ [provenance](../docs/PROVENANCE.md) ก่อนใช้

ไฟล์ training ที่สมาชิกทีมยืนยันว่าใช้กับ Submission คะแนนสูงสุดเริ่มฝึกเมื่อ Run all และมีสูตรต่างจาก legacy หลาย Task การตรวจครั้งนี้อ่าน source/saved outputs เท่านั้น ไม่รัน training cells หรือใช้ผลใหม่แทน CSV เดิมโดยไม่มีหลักฐานรายแถว ดู [review 124/133 และ Reviewer 5 ข้อ](../docs/TRAINING_NOTEBOOK_REVIEW.md)
