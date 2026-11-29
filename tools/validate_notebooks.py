"""Offline notebook/schema, syntax and source-integrity checks. Never executes cells."""

import ast
import hashlib
import json
import warnings
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
EMBEDDED_CODE = {"COLAB_RUNTIME_SOURCE", "TASK4_LIB", "TASK4_RUN", "WORKER_SOURCE", "worker_source"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source(cell):
    value = cell["source"]
    return value if isinstance(value, str) else "".join(value)


def check_syntax(text, location):
    tree = ast.parse(text, filename=location)
    compile(tree, location, "exec")  # Compile only, never execute.
    count = 0
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        if any(isinstance(t, ast.Name) and t.id in EMBEDDED_CODE for t in node.targets):
            embedded = ast.literal_eval(node.value)
            count += 1 + check_syntax(embedded, location + "/embedded")
    return count


def main():
    manifest = json.loads((ROOT / "docs/source_manifest.json").read_text(encoding="utf-8"))
    for entry in manifest["notebooks"] + [manifest["instruction_pdf"]]:
        check(sha256(ROOT / entry["path"]) == entry["sha256"], "Source checksum mismatch: " + entry["path"])
    archive_entries = {entry["path"]: entry for entry in manifest["notebooks"]}
    paths = sorted(p for p in ROOT.rglob("*.ipynb") if not {".venv", "tmp", ".ipynb_checkpoints"}.intersection(p.parts))
    expected = {e["path"] for e in manifest["notebooks"]} | set(manifest["derived_notebooks"])
    check({p.relative_to(ROOT).as_posix() for p in paths} == expected, "Unexpected/missing notebook inventory")
    copied = embedded = code_cells = 0
    for path in paths:
        raw = json.loads(path.read_text(encoding="utf-8"))
        # Archives retain their original bytes, including legacy v4.0 cells without IDs.
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            nbformat.validate(nbformat.from_dict(raw))
        is_derived = path.relative_to(ROOT).as_posix() in manifest["derived_notebooks"]
        if not is_derived:
            entry = archive_entries[path.relative_to(ROOT).as_posix()]
            check(len(raw["cells"]) == entry["cell_count"], "Archive cell count changed")
            check(sum(len(c.get("outputs", [])) for c in raw["cells"]) == entry["saved_output_count"],
                  "Archive output count changed")
        if is_derived:
            metadata = raw["metadata"]["ml021_packaging"]
            check(sha256(ROOT / metadata["source_path"]) == metadata["source_sha256"], "Derived source mismatch")
        mapped_indices = []
        roles = []
        for index, cell in enumerate(raw["cells"]):
            origin = cell.get("metadata", {}).get("original_source")
            role = cell.get("metadata", {}).get("packaging_role")
            if origin:
                original = json.loads((ROOT / origin["path"]).read_text(encoding="utf-8"))["cells"][origin["cell_index"]]
                for key in ("cell_type", "source", "execution_count", "outputs"):
                    check(cell.get(key) == original.get(key), f"Changed copied {key}: {path}:{index}")
                mapped_indices.append(origin["cell_index"])
                copied += 1
            if cell["cell_type"] == "code":
                code_cells += 1
                embedded += check_syntax(source(cell), f"{path.name}:cell{index}")
                if is_derived:
                    check(not cell.get("outputs"), f"Unexpected stored result: {path}:{index}")
                    check(cell.get("execution_count") is None, f"Unexpected execution count: {path}:{index}")
                    check(origin is not None or role in {"task_selection", "unlabeled_input_guard"}, "Unmapped experimental code")
            if role:
                roles.append(role)
        if path.name in {f"task{i}.ipynb" for i in range(1, 6)}:
            task = int(path.stem[-1])
            check(mapped_indices == [1, 2, 3, 4, manifest["task_cells_zero_based"][str(task)]], "Task dependencies/order changed")
            check(roles == (["task_selection", "unlabeled_input_guard"] if task == 5 else ["task_selection"]), "Unexpected packaging cells")
            selector = next(c for c in raw["cells"] if c.get("metadata", {}).get("packaging_role") == "task_selection")
            check(ast.literal_eval(ast.parse(source(selector)).body[0].value) == [task], "Incorrect task selection")
        print("PASS", path.relative_to(ROOT).as_posix())
    print(f"Validated {len(paths)} notebooks, {code_cells} code cells, {embedded} embedded programs, {copied} copied cells.")
    print("Schema, compilation and provenance only; no training, data download or score verification.")


if __name__ == "__main__":
    main()
