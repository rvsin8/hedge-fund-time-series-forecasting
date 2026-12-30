#!/usr/bin/env python3
"""Inspect saved notebook output metadata without running any code or loading data."""
import argparse
import json
from pathlib import Path


def audit(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells")
    if not isinstance(cells, list):
        raise ValueError("missing notebook cells")
    errors = []
    code_cells = 0
    unexecuted = 0
    for index, cell in enumerate(cells, start=1):
        if cell.get("cell_type") != "code":
            continue
        code_cells += 1
        unexecuted += cell.get("execution_count") is None
        for output in cell.get("outputs", []):
            if output.get("output_type") == "error":
                errors.append({"cell": index, "type": output.get("ename", "error")})
    return {
        "cells": len(cells),
        "code_cells": code_cells,
        "unexecuted_code_cells": unexecuted,
        "saved_errors": errors,
        "executed": False,
        "verified_model": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", type=Path, nargs="?",
                        default=Path(__file__).resolve().parents[1] / "notebooks/analysis.ipynb")
    args = parser.parse_args()
    try:
        report = audit(args.notebook)
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return 1 if report["saved_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
