"""Run the reviewed, standard-library-only CSV replay; never trains or uploads."""

import csv
import hashlib
import io
import json
import math
import os
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = "a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702"
BASELINE = "e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c"
COLUMNS = ["id", "task1", "task2", "task3", "task4", "task5"]
# The archived final CSV uses numeric classes; the original exporter also supports names.
CLASSES = {"0", "1", "2", "3", "4"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    relative = "submission/reproduce_submission.ipynb"
    notebook = json.loads((ROOT / relative).read_text(encoding="utf-8"))
    original_path = "sources/original/CPE342_Submission_0.82365.ipynb"
    manifest = json.loads((ROOT / "docs/source_manifest.json").read_text(encoding="utf-8"))
    entry = next(e for e in manifest["notebooks"] if e["path"] == original_path)
    original_bytes = (ROOT / original_path).read_bytes()
    require(hashlib.sha256(original_bytes).hexdigest() == entry["sha256"], "Replay source checksum mismatch")
    original = json.loads(original_bytes)
    original_code = [c["source"] for c in original["cells"] if c["cell_type"] == "code"]
    code = [c["source"] for c in notebook["cells"] if c["cell_type"] == "code"]
    require(code == original_code, "Replay code differs from archived source")
    namespace = {"__name__": "__main__"}
    previous = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="ml021-csv-replay-") as directory:
        try:
            os.chdir(directory)
            for index, text in enumerate(code):
                text = text if isinstance(text, str) else "".join(text)
                exec(compile(text, f"replay-code-cell-{index}", "exec"), namespace)
            result = Path(namespace["OUT"]).read_bytes()
        finally:
            os.chdir(previous)
    require(hashlib.sha256(result).hexdigest() == EXPECTED, "Unexpected replay hash")
    reader = csv.DictReader(io.StringIO(result.decode("utf-8"), newline=""))
    require(reader.fieldnames == COLUMNS, "Wrong output header")
    rows = list(reader)
    require(len(rows) == len({r["id"] for r in rows}) == 25889, "Wrong/duplicate IDs")
    for row in rows:
        require(row["id"].strip() == row["id"] and row["id"], "Blank/invalid ID")
        require(row["task1"] in {"0", "1"}, "Invalid Task1 value")
        require(row["task2"] in {"0", "1", "2", "3"}, "Invalid Task2 value")
        amount = float(row["task3"])
        require(math.isfinite(amount) and amount >= 0, "Invalid Task3 value")
        require(row["task4"] in CLASSES, "Invalid Task4 class")
        require(row["task5"] in {"0", "1"}, "Invalid Task5 value")
    require(hashlib.sha256(namespace["base_bytes"]).hexdigest() == BASELINE, "Wrong baseline")
    require(namespace["counts"] == dict(zip(COLUMNS, (0, 0, 133, 0, 0, 0))), "Wrong per-task changes")
    require(namespace["changed"] == Counter({"1": 77, "2": 56}), "Wrong class-change counts")
    report = {
        "schema_version": 1,
        "scope": "CSV replay and value integrity only; no model training, dataset download or Kaggle request",
        "notebook": relative,
        "csv_sha256": EXPECTED,
        "baseline_sha256": BASELINE,
        "rows": len(rows),
        "columns": COLUMNS,
        "unique_ids": True,
        "task_value_domains_valid": True,
        "task4_encoding": "numeric class IDs 0..4, as stored in the archived baseline",
        "official_sample_ids_and_encoding_checked": False,
        "changes_vs_baseline": namespace["counts"],
        "task2_changes_by_new_class": dict(namespace["changed"]),
        "team_reported_public_leaderboard": "0.82365",
        "leaderboard_score_independently_verified": False,
        "training_provenance_complete": False,
    }
    (ROOT / "docs/verification.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("PASS: replay SHA-256, row/ID integrity, all task value domains and exact Task2 changes.")
    print("CSV was created only in a temporary directory and removed. No training or score verification.")


if __name__ == "__main__":
    main()
