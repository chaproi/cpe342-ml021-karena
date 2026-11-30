"""Split archived notebooks without rewriting any experimental code. Never trains."""

import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINALS = ROOT / "sources" / "original"
FULL = "cpe342_anti_full_l4.ipynb"
LITE = "cpe342_task4_anti_lite_l4.ipynb"
REPLAY = "CPE342_Submission_0.82365.ipynb"
ADDITIONAL_TRAINING = "CPE342_Training_Task1_5.ipynb"
TASK_CELLS = {1: 5, 2: 6, 3: 7, 4: 8, 5: 9}
LABEL_GUARD = '''# Added packaging guard; no model or feature changes.
import csv
with (PATHS["tasks"][5] / "test.csv").open(newline="", encoding="utf-8-sig") as _header_file:
    _input_columns = next(csv.reader(_header_file))
if {"is_anomaly", "label", "target", "task5"}.intersection(_input_columns):
    raise ValueError("Task 5 accepts unlabeled features only; remove label-bearing input.")
'''


def digest(data):
    return hashlib.sha256(data).hexdigest()


def markdown(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code(text, role):
    return {"cell_type": "code", "metadata": {"packaging_role": role},
            "source": text.splitlines(keepends=True), "execution_count": None, "outputs": []}


def load(name):
    return json.loads((ORIGINALS / name).read_text(encoding="utf-8"))


def copied_cell(nb, name, index):
    cell = copy.deepcopy(nb["cells"][index])
    cell["metadata"]["original_source"] = {"path": "sources/original/" + name, "cell_index": index}
    return cell


def write_notebook(path, metadata, cells, source_name):
    for index, cell in enumerate(cells):
        cell["id"] = "ml021-" + digest((path + ":" + str(index)).encode())[:16]
    nb = {"nbformat": 4, "nbformat_minor": 5,
          "metadata": copy.deepcopy(metadata), "cells": cells}
    nb["metadata"]["ml021_packaging"] = {
        "source_path": "sources/original/" + source_name,
        "source_sha256": digest((ORIGINALS / source_name).read_bytes()),
        "experimental_code_changed": False,
        "training_executed_during_packaging": False,
    }
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    full = load(FULL)
    for task, task_index in TASK_CELLS.items():
        intro = (
            f"# ML021 - Task {task}\n\n"
            f"Extracted from `{FULL}`, zero-based cells 1, 2, 3, 4, {task_index}. "
            "Copied experimental code is unchanged and has no saved execution outputs. "
            "This is source evidence, not proof of a validation or Kaggle score.\n\n"
            "Read this folder's README and `docs/AUDIT.md` before running. "
            "The original setup requires NVIDIA L4; running all cells starts training. "
            "The added task-selection cell limits execution to this task. "
            "The all-task final submission cell is intentionally excluded.\n"
        )
        if task == 5:
            intro += ("\nTask 5 fits only unlabeled features from the supplied `test.csv` "
                      "(instruction p.23). An added header guard rejects label-bearing input. "
                      "The general no-test-training rule on p.13 and this Task-specific "
                      "instruction need to be read together; see the audit.\n")
        cells = [markdown(intro), copied_cell(full, FULL, 1), copied_cell(full, FULL, 2)]
        cells.append(code(f"# Added packaging configuration; original hyperparameters are unchanged.\nRUN_TASKS = [{task}]\n", "task_selection"))
        cells.extend(copied_cell(full, FULL, i) for i in (3, 4))
        if task == 5:
            cells.append(code(LABEL_GUARD, "unlabeled_input_guard"))
        cells.append(copied_cell(full, FULL, task_index))
        write_notebook(f"Task{task}/task{task}.ipynb", full["metadata"], cells, FULL)

    for name, destination, note in [
        (LITE, "Task4/task4_lite.ipynb",
         "Original separate Lite recipe: one holdout, not the FULL five-fold experiment. "
         "Training starts on Run all. Its role in the final baseline is not independently proven."),
        (REPLAY, "submission/reproduce_submission.ipynb",
         "CSV replay only; no model training and no Kaggle upload. The team reports Public "
         "Leaderboard 0.82365. CSV equality does not verify a leaderboard score or establish "
         "the training provenance of the embedded predictions. Original score claims below "
         "are historical source text; no leaderboard receipt was supplied."),
    ]:
        original = load(name)
        cells = [markdown("# ML021 - source provenance\n\n" + note + "\n\nSee `docs/AUDIT.md`.\n")]
        cells.extend(copied_cell(original, name, i) for i in range(len(original["cells"])))
        write_notebook(destination, original["metadata"], cells, name)

    sources = []
    for path in sorted(ORIGINALS.glob("*.ipynb"), key=lambda p: p.name.casefold()):
        nb = json.loads(path.read_text(encoding="utf-8"))
        sources.append({"path": path.relative_to(ROOT).as_posix(),
                        "sha256": digest(path.read_bytes()), "bytes": path.stat().st_size,
                        "cell_count": len(nb["cells"]),
                        "code_cells": sum(c["cell_type"] == "code" for c in nb["cells"]),
                        "saved_output_count": sum(len(c.get("outputs", [])) for c in nb["cells"])})
        if path.name == ADDITIONAL_TRAINING:
            sources[-1].update(role="additional_training_with_recorded_outputs",
                               used_to_build_legacy_task_notebooks=False,
                               historical_submission_origin_verified=False)
    pdf = ROOT / "docs" / "CPE342_Project_Instruction.pdf"
    manifest = {"schema_version": 1, "source_repository_base": "4d1cf6a",
                "import_origin": "Existing local Downloads files; filenames retained verbatim.",
                "notebooks": sources,
                "instruction_pdf": {"path": pdf.relative_to(ROOT).as_posix(),
                                    "sha256": digest(pdf.read_bytes())},
                "task_cells_zero_based": TASK_CELLS,
                "shared_cells_zero_based": [1, 2, 3, 4],
                "excluded_full_cells": {"0": "all-task introduction", "10": "requires all five tasks in one runtime"},
                "derived_notebooks": sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob("Task*/*.ipynb"))
                                     + ["submission/reproduce_submission.ipynb"]}
    (ROOT / "docs" / "source_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Built 7 derived notebooks from {len(sources)} unchanged originals; no training.")


if __name__ == "__main__":
    main()
