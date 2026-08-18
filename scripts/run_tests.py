#!/usr/bin/env python3
"""Run project validation and exact-lock regression cases."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from verify_locks import build_manifest, verify_texts


ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    validation = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_project.py")],
        check=False,
        text=True,
        capture_output=True,
    )
    if validation.returncode:
        print(validation.stdout, end="")
        print(validation.stderr, end="", file=sys.stderr)
        return validation.returncode
    print(validation.stdout, end="")

    cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
    failures: list[str] = []
    for case in cases:
        entities = case.get("manual_entities", [])
        manifest = build_manifest(case["source"], entities)
        result = verify_texts(case["source"], case["candidate"], manifest)
        actual = bool(result["ok"])
        expected = bool(case["expected_lock_ok"])
        if actual != expected:
            failures.append(
                f"{case['id']}: expected lock ok={expected}, got {actual}; "
                f"failures={result['failures']}"
            )
        else:
            print(f"PASS {case['id']} ({case['type']}/{case['domain']})")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"All {len(cases)} lock regression cases passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
