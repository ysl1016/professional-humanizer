#!/usr/bin/env python3
"""Run project validation and exact-lock regression cases."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from package_skill import PACKAGE_ROOT, build_archive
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

    with tempfile.TemporaryDirectory() as temporary_directory:
        archive_path = Path(temporary_directory) / "professional-humanizer.zip"
        package_result = build_archive(archive_path)
        with zipfile.ZipFile(archive_path) as archive:
            names = archive.namelist()
        required_entries = {
            f"{PACKAGE_ROOT}/SKILL.md",
            f"{PACKAGE_ROOT}/agents/openai.yaml",
            f"{PACKAGE_ROOT}/MANIFEST.json",
        }
        if not required_entries.issubset(names):
            print("Installable archive is missing required entries", file=sys.stderr)
            return 1
        forbidden = ("/README.md", "/tests/", "/docs/", "/examples/", "__pycache__")
        leaked = [name for name in names if any(marker in name for marker in forbidden)]
        if leaked:
            print(f"Installable archive contains development files: {leaked}", file=sys.stderr)
            return 1
        print(
            f"PASS installable package ({package_result['file_count']} files, "
            f"version {package_result['version']})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
