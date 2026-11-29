"""Run the reviewed, standard-library-only CSV replay; never trains or uploads."""

import argparse
import csv
import hashlib
import io
import json
import math
import os
import tempfile
import zipfile
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = "a11628fb239fcc32101f4d27be6fb5eb20c8a7dc8a4440c69258b9d12017c702"
BASELINE = "e5727339c895f596c57d2445dd7579049645f63120588783a23c60b18fe5177c"
COLUMNS = ["id", "task1", "task2", "task3", "task4", "task5"]
# The archived final CSV uses numeric classes; the original exporter also supports names.
CLASSES = {"0", "1", "2", "3", "4"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_local_archive(path, output_rows):
    """Inspect local archive metadata/CSVs in place; never extract or change data."""
    def stream_digest(stream):
        value = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
        return value.hexdigest()

    with path.open("rb") as stream:
        archive_sha = stream_digest(stream)
    with zipfile.ZipFile(path) as archive:
        members = archive.namelist()
        samples = [n for n in members if PurePosixPath(n).name == "sample_submission.csv"]
        require(len(samples) == 1, "Expected exactly one sample CSV in local archive")
        sample_name = samples[0]
        sample_bytes = archive.read(sample_name)
        sample_reader = csv.DictReader(io.StringIO(sample_bytes.decode("utf-8-sig"), newline=""))
        require(sample_reader.fieldnames == COLUMNS, "Local sample header mismatch")
        sample_rows = list(sample_reader)
        sample_ids = [r["id"] for r in sample_rows]
        require(len(sample_ids) == len(set(sample_ids)) == 25889, "Invalid local sample IDs")
        require(sample_ids == [r["id"] for r in output_rows], "Replay ID order differs from local sample")
        task4_nonblank = Counter(r["task4"] for r in sample_rows if r["task4"].strip())
        require(bool(task4_nonblank), "Local sample has no Task4 encoding example")
        try:
            numeric = all(Decimal(value).is_finite() and Decimal(value) in range(5) for value in task4_nonblank)
        except InvalidOperation:
            numeric = False
        require(numeric, "Local sample Task4 examples are not numeric class IDs 0..4")
        base = str(PurePosixPath(sample_name).parent)
        test_checks = {}
        headers = {}
        for name in members:
            if name.endswith(".csv"):
                with archive.open(name) as stream:
                    reader = csv.reader(io.TextIOWrapper(stream, encoding="utf-8-sig", newline=""))
                    headers[name] = next(reader)
        folders = {1: "01_binary_classification", 2: "02_multiclass_classification",
                   3: "03_regression", 5: "05_anomaly_detection"}
        for task, folder in folders.items():
            name = f"{base}/{folder}/test.csv"
            with archive.open(name) as stream:
                test_bytes_sha = stream_digest(stream)
            with archive.open(name) as stream:
                reader = csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8-sig", newline=""))
                ids = [r["player_id"] for r in reader]
            require(len(ids) == len(set(ids)) == len(sample_ids), f"Task{task} row/ID integrity failed")
            test_checks[f"task{task}"] = {
                "member": name, "sha256": test_bytes_sha, "rows": len(ids), "unique_ids": True,
                "newline_joined_player_id_sha256": hashlib.sha256("\n".join(ids).encode("utf-8")).hexdigest(),
                "player_ids_equal_sample_ids_in_order": ids == sample_ids,
                "positional_alignment_verified": False,
            }
        task5_header = headers[f"{base}/{folders[5]}/test.csv"]
        require(not {"is_anomaly", "label", "target", "task5"}.intersection(task5_header),
                "Task5 local CSV contains a known target column")
        small_documents = {}
        for name in members:
            if PurePosixPath(name).name in {"datacard.txt", "README.md"}:
                with archive.open(name) as stream:
                    small_documents[name] = stream_digest(stream)
        validation = [n for n in members if PurePosixPath(n).stem.casefold() in {"val", "valid", "validation"}
                      and n.lower().endswith(".csv")]
        task4_files = [n for n in members if "/04_image_classification/" in n and n.endswith(".csv")]
    return {
        "schema_version": 1, "scope": "Local archive metadata and CSV integrity only; no extraction/training/upload",
        "archive_filename": path.name, "archive_sha256": archive_sha, "archive_bytes": path.stat().st_size,
        "archive_origin_independently_verified": False, "member_count": len(members), "members": members,
        "sample_member": sample_name, "sample_sha256": hashlib.sha256(sample_bytes).hexdigest(),
        "sample_rows": len(sample_rows), "sample_header": COLUMNS, "sample_ids_match_replay_in_order": True,
        "task4_sample_nonblank_values": dict(task4_nonblank),
        "task4_sample_blank_rows": sum(not r["task4"].strip() for r in sample_rows),
        "task4_numeric_encoding_matches_replay": True, "task4_csv_members": task4_files,
        "task4_image_archive_checked": False, "validation_csv_members": validation,
        "train_val_merge_proven": False, "csv_headers": headers, "test_checks": test_checks,
        "task5_known_target_columns_absent": True, "documentation_sha256": small_documents,
        "replay_csv_sha256": EXPECTED, "kaggle_evaluator_or_score_checked": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--competition-zip", type=Path, help="Optional existing local ZIP; read in place, never uploaded")
    parser.add_argument("--reference-csv", type=Path, help="Optional existing final CSV; compare bytes only")
    args = parser.parse_args()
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
    consensus_path = "sources/original/cpe342_last_try_task2_consensus.ipynb"
    consensus_bytes = (ROOT / consensus_path).read_bytes()
    consensus_entry = next(e for e in manifest["notebooks"] if e["path"] == consensus_path)
    require(hashlib.sha256(consensus_bytes).hexdigest() == consensus_entry["sha256"], "Consensus source checksum mismatch")
    consensus = json.loads(consensus_bytes)
    namespace = {"__name__": "__main__"}
    previous = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="ml021-csv-replay-") as directory:
        try:
            os.chdir(directory)
            for index, text in enumerate(code):
                text = text if isinstance(text, str) else "".join(text)
                exec(compile(text, f"replay-code-cell-{index}", "exec"), namespace)
            result = Path(namespace["OUT"]).read_bytes()
            # Run the other archived CSV-only implementation with temporary paths.
            # These overrides change file locations only, never values or source cells.
            baseline_path = Path(directory) / "baseline.csv"
            baseline_path.write_bytes(namespace["base_bytes"])
            consensus_output = Path(directory) / "consensus.csv"
            consensus_namespace = {"__name__": "__main__"}
            for index, cell in enumerate(consensus["cells"]):
                if cell["cell_type"] != "code":
                    continue
                text = cell["source"] if isinstance(cell["source"], str) else "".join(cell["source"])
                exec(compile(text, f"consensus-cell-{index}", "exec"), consensus_namespace)
                if index == 1:
                    consensus_namespace.update(BASE=baseline_path, OUT=consensus_output)
            require(consensus_namespace["SNAPSHOTS"] == namespace["SNAPSHOTS"], "Archived snapshots differ")
            require(consensus_output.read_bytes() == result, "Two archived CSV implementations disagree")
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
        "archived_consensus_snapshots_match_replay": True,
        "archived_consensus_csv_matches_replay_bytes": True,
        "task4_encoding": "numeric class IDs 0..4, as stored in the archived baseline",
        "official_sample_ids_and_encoding_checked": False,
        "changes_vs_baseline": namespace["counts"],
        "task2_changes_by_new_class": dict(namespace["changed"]),
        "team_reported_public_leaderboard": "0.82365",
        "leaderboard_score_independently_verified": False,
        "training_provenance_complete": False,
    }
    if args.reference_csv:
        require(args.reference_csv.read_bytes() == result, "Local reference CSV differs from replay")
        print("PASS: existing reference CSV is byte-identical; original file was not changed.")
    if args.competition_zip:
        archive_report = check_local_archive(args.competition_zip, rows)
        (ROOT / "docs/local_archive_audit.json").write_text(json.dumps(archive_report, indent=2) + "\n", encoding="utf-8", newline="\n")
        print("PASS: local archive sample ID order, Task4 numeric examples, test row counts and Task5 header.")
        if not archive_report["validation_csv_members"]:
            print("Archive lacks separate validation CSVs.")
        print("Training provenance and positional alignment remain unverified.")
    (ROOT / "docs/verification.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("PASS: replay SHA-256, row/ID integrity, all task value domains and exact Task2 changes.")
    print("CSV was created only in a temporary directory and removed. No training or score verification.")


if __name__ == "__main__":
    main()
