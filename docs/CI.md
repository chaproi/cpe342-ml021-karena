# Verification without model training

[source-integrity.yml](../.github/workflows/source-integrity.yml) รันเมื่อ PR มาที่ `main` หรือ push ที่ branch งาน/`main` และรองรับ manual dispatch เมื่อ workflow พร้อมใช้งานใน GitHub Actions ไม่มี merge step และใช้ token แบบ `contents: read` / `persist-credentials: false`

CI ใช้ Python 3.11 และติดตั้งเฉพาะ `requirements-ci.txt` (`nbformat==5.10.4`) ไม่ติดตั้ง model requirements, ไม่เรียก Kaggle/Drive, ไม่ดาวน์โหลด dataset, ไม่ใช้ GPU และไม่ execute เซลล์ฝึกของ Notebook ใหม่ Actions ของทางการ pin ด้วย commit SHA ที่ตรวจจาก tags ของ [checkout](https://github.com/actions/checkout) และ [setup-python](https://github.com/actions/setup-python)

คำสั่งเดียวกับ CI ที่รันในเครื่องได้:

```bash
python -m pip install -r requirements-ci.txt
python tools/validate_notebooks.py
python tools/check_submission_replay.py
python tools/audit_training_notebook.py
python tools/build_task_notebooks.py
git diff --exit-code -- Task1 Task2 Task3 Task4 Task5 submission docs/source_manifest.json docs/verification.json docs/training_notebook_audit.json
```

คำสั่ง diff ใช้หลัง commit artifacts ที่ตรวจแล้ว เพื่อจับการเปลี่ยนไฟล์เมื่อ regenerate ส่วนที่ execute มีเพียง CSV-only replay implementations เดิมที่ตรวจ source/hash ก่อนรันใน temporary directory ไม่รัน training notebook

Validator ตรวจ 12 Notebook รวม source ใหม่ที่มี outputs โดยยอมรับ outputs ใน original archive ที่ hash ตรง manifest เท่านั้น Notebook ที่แยกเดิมยังต้องไม่มี outputs/extra training code และ copied cells ต้องตรง archive ทุกเซลล์ Auditor ใหม่อ่าน AST/ข้อความ outputs เป็นข้อมูล ไม่ประเมิน Python จาก training cells

CI ไม่เห็น ZIP/raw artifacts ในเครื่องผู้ใช้ ค่า `local_archive_audit.json` จึงเป็น metadata evidence ที่ commit ไว้ ไม่ใช่สิ่งที่ CI ดาวน์โหลดและตรวจ dataset ใหม่ CI ผ่านหมายถึง schema/syntax/hash/provenance/replay/report reproducibility ผ่าน ไม่ใช่การยืนยันคะแนน, training authenticity, Train+Val หรือ end-to-end mapping

ดูผล run จริงที่ [Actions](https://github.com/chaproi/cpe342-ml021-karena/actions) และ PR checks ของ commit ที่กำลัง review การมี workflow file ไม่เท่ากับมี successful run และไม่ใช่การอนุญาต merge
