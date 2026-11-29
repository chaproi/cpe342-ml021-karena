# Dependency evidence

`requirements.txt` มาจาก import, dynamic import และ CLI ที่เรียกในต้นฉบับ รวมถึง Python source ที่ฝังเป็น string ในเซลล์ ไม่ใช่ `pip freeze` ของเครื่องผู้ตรวจ

ฐาน legacy 4 ไฟล์มี third-party packages 16 ชื่อ ตรวจ source ใหม่รวมเป็น 17 โดยเพิ่ม `threadpoolctl` ที่ import ใน structural Task3 cell 23; `Ridge` มาจาก scikit-learn ที่มีอยู่แล้ว ครอบคลุม imports, embedded library/runner/worker และ startup declarations การตรวจ coverage ไม่ใช่การทดสอบติดตั้งหรือ runtime compatibility และยังไม่เพิ่มเลขเวอร์ชันที่ไม่มีหลักฐาน

| Package | หลักฐาน (cell index เริ่มที่ 0) |
| --- | --- |
| numpy, pandas | FULL cell 1; Lite worker cell 5 |
| scipy | FULL cell 1 (`optimize`, `special`); Task4 embedded library |
| scikit-learn | FULL cell 1 และทุก Task; Lite worker cell 5 |
| lightgbm, xgboost, catboost | FULL cell 1 และ Task1/2/3 cells 5/6/7 |
| torch | FULL cell 1; shared cell 4; Task4/5; Lite worker |
| torchvision | FULL cell 1 (`torchvision.transforms`) |
| timm | FULL cell 1 และ embedded Task4 worker; Lite cell 3 ระบุ `timm==1.0.22` |
| pillow | FULL cell 1 และ image workers (`PIL.Image`) |
| gdown | FULL cell 3 embedded helper; Lite cell 3 ระบุ `gdown>=5.2,<7` และเรียก CLI |
| kaggle | FULL cell 1 package check; cell 3 เรียก `kaggle` CLI |
| optuna | FULL cell 1 ประกาศใน `REQUIRED_PACKAGES`; ไม่พบการเรียก tuner ในโค้ดที่รับมา |
| tqdm | FULL embedded Task4 worker (`tqdm.auto`) |
| ipython | FULL embedded Task4 worker (`IPython.display`) |
| threadpoolctl | training notebook ใหม่ cell 23 (`threadpool_limits`) |

`nbformat` และ `jupyterlab` ใน `requirements-notebooks.txt` เป็นเครื่องมือสำหรับตรวจ schema และเปิด Notebook ที่เพิ่มในการจัด repository ไม่อ้างว่าเป็น model dependency เดิม ส่วน replay ใช้ Python standard library เท่านั้น

CI ติดตั้งเฉพาะ `requirements-ci.txt` ที่ pin `nbformat==5.10.4` ตามเวอร์ชันเครื่องมือตรวจที่ใช้จริง ไม่ติดตั้ง model requirements และไม่อ้างว่าเป็น historical training lockfile ส่วน `audit_training_notebook.py` ใช้ standard library อ่าน AST/outputs เท่านั้น

`google.colab.userdata` เป็น API ของ Colab สำหรับอ่าน Secrets ไม่ใช่ package ที่ให้ติดตั้งบน Windows เมื่อใช้ข้อมูล local ให้ตั้ง `DOWNLOAD_DATA=False` ก่อนรันเซลล์ downloader; โมดูลมาตรฐาน เช่น `json`, `csv`, `zlib`, `fcntl` (Linux) และ `msvcrt` (Windows) ไม่ใส่ใน requirements

ไม่มี environment export เดิม จึงไม่สร้างเลขเวอร์ชันสมมติให้ dependencies ที่ต้นฉบับไม่ได้ pin และยังไม่รับรอง compatibility ของรายการติดตั้งทั้งชุด โดยเฉพาะคู่ PyTorch/torchvision/CUDA และ API XGBoost/LightGBM ต้องอ้างอิง environment จริงของทีมเมื่อตามหาได้ การ pin timm/gdown มีหลักฐานเฉพาะ Lite ไม่ได้พิสูจน์ว่า FULL รันด้วยเวอร์ชันเดียวกัน
