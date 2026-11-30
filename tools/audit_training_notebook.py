"""Read source and saved outputs of the additional notebook; never execute its cells."""

import ast
import difflib
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "sources/original/CPE342_Training_Task1_5.ipynb"
EXPECTED_SHA = "5c38df21663d7dd0e229525788ac9cbe6345bb6f99004e13e3274dd0d6ec6074"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source(cell):
    value = cell["source"]
    return value if isinstance(value, str) else "".join(value)


def outputs(cell):
    parts = []
    for output in cell.get("outputs", []):
        for value in (output.get("text", ""), output.get("data", {}).get("text/plain", "")):
            parts.append(value if isinstance(value, str) else "".join(value))
    return "\n".join(parts)


def main():
    payload = (ROOT / SOURCE).read_bytes()
    require(hashlib.sha256(payload).hexdigest() == EXPECTED_SHA, "Additional notebook bytes changed")
    notebook = json.loads(payload)
    cells = notebook["cells"]
    original = json.loads((ROOT / "sources/original/cpe342_anti_full_l4.ipynb").read_text(encoding="utf-8"))
    replay = json.loads((ROOT / "docs/verification.json").read_text(encoding="utf-8"))
    local = json.loads((ROOT / "docs/local_archive_audit.json").read_text(encoding="utf-8"))
    summary_text = outputs(cells[36]).split("Summary of Completed Tasks (CV / OOF Metrics):", 1)[1].lstrip()
    recorded_summary, _ = json.JSONDecoder().raw_decode(summary_text)
    consensus = recorded_summary["task2"]["consensus"]
    match = re.search(r"Casual → Grinder =\s*(\d+)\s*\| Casual → Social =\s*(\d+)", outputs(cells[18]))
    require(match is not None, "Recorded consensus counts missing")
    new_counts = {"1": int(match[1]), "2": int(match[2])}
    require(new_counts == {"1": consensus["casual_to_grinder"], "2": consensus["casual_to_social"]},
            "Recorded consensus counts disagree between cells 18 and 36")
    old_counts = replay["task2_changes_by_new_class"]
    config = ast.parse(source(cells[4]))
    historical_base = next(ast.literal_eval(n.value) for n in config.body if isinstance(n, ast.Assign)
                           and any(isinstance(t, ast.Name) and t.id == "HISTORICAL_BASE_CSV" for t in n.targets))
    order_tree = next(n for n in ast.parse(source(cells[18])).body
                      if isinstance(n, ast.FunctionDef) and n.name == "verify_task2_order")
    order_sha = next(n.value for n in ast.walk(order_tree) if isinstance(n, ast.Constant)
                     and isinstance(n.value, str) and re.fullmatch(r"[0-9a-f]{64}", n.value))
    require(order_sha == local["test_checks"]["task2"]["newline_joined_player_id_sha256"],
            "New Task2 order guard differs from recorded local archive order")
    comparisons = []
    for old_index, new_index in [(1, 2), (2, 4), (3, 6), (4, 8), (5, 10), (6, 12), (7, 21), (9, 34), (10, 36)]:
        before, after = source(original["cells"][old_index]), source(cells[new_index])
        comparisons.append({"old_full_cell": old_index, "new_cell": new_index,
                            "old_source_sha256": hashlib.sha256(before.encode()).hexdigest(),
                            "new_source_sha256": hashlib.sha256(after.encode()).hexdigest(),
                            "source_identical": before == after,
                            "unified_diff_line_count": len(list(difflib.unified_diff(before.splitlines(), after.splitlines())))})
    rounds = []
    for round_number, index in [(1, 14), (2, 16)]:
        tree = ast.parse(source(cells[index]))
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef))
        run = next(n for n in ast.walk(function) if isinstance(n, ast.FunctionDef) and n.name == "run_supervised")
        returned = next(n for n in reversed(run.body) if isinstance(n, ast.Return))
        recorded = consensus[f"round{round_number}"]
        rounds.append({"round": round_number, "definition_cell": index, "function": function.name,
                       "returned_expression": ast.unparse(returned.value),
                       "recorded_reference": recorded["reference"], "recorded_challenger": recorded["challenger"],
                       "recorded_promote": recorded["promote"], "recorded_dev_rows": recorded["dev_rows"],
                       "recorded_lockbox_rows": recorded["lockbox_rows"],
                       "recorded_gate_source": recorded["gate_source"],
                       "return_is_conditioned_on_promote": False})
    require(all(r["returned_expression"] == "(q[k], result)" for r in rounds), "Review Task2 return-path analysis")
    report = {
        "schema_version": 1, "scope": "Static source comparison and parsing of supplied saved outputs; no cell execution/training",
        "source": SOURCE, "source_sha256": EXPECTED_SHA, "source_bytes": len(payload),
        "cell_count": len(cells), "code_cells": sum(c["cell_type"] == "code" for c in cells),
        "saved_output_count": sum(len(c.get("outputs", [])) for c in cells),
        "recorded_execution_counts": [c.get("execution_count") for c in cells if c["cell_type"] == "code"],
        "recorded_outputs_independently_recomputed": False,
        "source_comparisons": comparisons, "task2_rounds": rounds,
        "task2_comparison": {
            "new_recorded_changes": new_counts, "new_recorded_total": sum(new_counts.values()),
            "new_baseline": "test_pred_task2_anti_lite.npy from this notebook cell 12, not the historical CSV",
            "historical_verified_changes": old_counts, "historical_verified_total": sum(old_counts.values()),
            "historical_baseline_sha256": replay["baseline_sha256"],
            "count_delta_new_minus_historical": {k: new_counts[k] - old_counts[k] for k in old_counts},
            "row_level_difference_count": None, "new_round_prediction_arrays_or_audit_csv_supplied": False,
            "historical_snapshot_origin_verified": False,
            "configured_historical_base_csv": historical_base,
            "historical_replay_success_evidence": False,
            "player_id_order_guard_sha256": order_sha, "guard_matches_recorded_local_archive_order": True,
            "player_id_to_sample_id_semantic_mapping_verified": False,
        },
        "task4": {"worker_cell": 29, "sample_id_binding_cell": 32,
                  "coded_schema": {"train": ["id", "file_name", "label"], "test": ["id", "file_name"]},
                  "coded_image_members": ["train/<file_name>", "test/<file_name>"],
                  "recorded_both_models_both_folds_complete": "Completed both models on both folds." in outputs(cells[31]),
                  "recorded_folds": recorded_summary["task4"]["folds"],
                  "sample_id_binding_assertion_in_source": True,
                  "image_zip_headers_hashes_and_mapping_receipt_supplied": False,
                  "binding_independently_executed": False},
        "train_val": {"separate_validation_csv_reader_found": any("val.csv" in source(c) or "validation.csv" in source(c)
                                                                  for c in cells if c["cell_type"] == "code"),
                      "merge_of_provided_train_and_val_proven": False,
                      "internal_cv_and_lockbox_are_not_evidence_of_provided_val_merge": True},
        "limitations": ["Saved outputs are supplied evidence, not an independently rerun experiment.",
                        "Different baselines and aggregate counts cannot identify which IDs differ.",
                        "Task2 returns the challenger even when its recorded promote flag is false; source is preserved.",
                        "Task1 Macro-F2 threshold and Task3 structural model differ from legacy source.",
                        "Task4 uses both models on folds 0 and 1, unlike legacy FULL and one-fold Lite.",
                        "Task5 original feature builder drops player_id only; use unlabeled input and the separated legacy guard."],
        "historical_submission_sha256": replay["csv_sha256"],
        "new_notebook_proven_to_produce_public_score_0_82365": False,
    }
    (ROOT / "docs/training_notebook_audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                                           encoding="utf-8", newline="\n")
    print(f"PASS: imported notebook SHA-256, static comparison and saved-output consistency ({len(cells)} cells).")
    print(f"New recorded consensus: {sum(new_counts.values())}; historical verified changes: {sum(old_counts.values())}.")
    print("No row-level equivalence, historical training provenance, or leaderboard score has been established.")


if __name__ == "__main__":
    main()
