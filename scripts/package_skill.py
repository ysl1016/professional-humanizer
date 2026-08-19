#!/usr/bin/env python3
"""Build a deterministic, minimal Professional Humanizer skill archive."""

from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PACKAGE_ROOT = "professional-humanizer"
REQUIRED_FILES = (
    "VERSION",
    "SKILL.md",
    "LICENSE",
    "ATTRIBUTION.md",
    "agents/openai.yaml",
    "assets/icon.svg",
    "scripts/verify_locks.py",
)
RESOURCE_GLOBS = (
    "rules/*.md",
    "voice/*.md",
    "eval/*.md",
    "eval/*.json",
)
FORBIDDEN_PARTS = {"__pycache__", ".DS_Store", "tests", "docs", "examples", ".github"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def collect_files() -> list[Path]:
    files = [ROOT / path for path in REQUIRED_FILES]
    for pattern in RESOURCE_GLOBS:
        files.extend(ROOT.glob(pattern))
    unique = sorted(set(files), key=lambda path: path.relative_to(ROOT).as_posix())
    missing = [str(path.relative_to(ROOT)) for path in unique if not path.is_file()]
    if missing:
        raise SystemExit("Missing package files: " + ", ".join(missing))
    for path in unique:
        relative = path.relative_to(ROOT)
        if FORBIDDEN_PARTS.intersection(relative.parts):
            raise SystemExit(f"Forbidden path in package: {relative}")
    return unique


def zip_info(name: str, mode: int = 0o644) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = mode << 16
    info.create_system = 3
    return info


def build_archive(output: Path) -> dict[str, object]:
    files = collect_files()
    entries: list[dict[str, object]] = []
    payloads: list[tuple[str, bytes]] = []
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        data = path.read_bytes()
        payloads.append((f"{PACKAGE_ROOT}/{relative}", data))
        entries.append({"path": relative, "size": len(data), "sha256": sha256(data)})

    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    manifest = {
        "name": PACKAGE_ROOT,
        "version": version,
        "format": "agent-skill",
        "files": entries,
    }
    manifest_data = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in payloads:
            mode = 0o755 if name.endswith("scripts/verify_locks.py") else 0o644
            archive.writestr(zip_info(name, mode), data)
        archive.writestr(zip_info(f"{PACKAGE_ROOT}/MANIFEST.json"), manifest_data)

    return {
        "ok": True,
        "output": str(output),
        "version": version,
        "file_count": len(payloads) + 1,
        "sha256": sha256(output.read_bytes()),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / "professional-humanizer.zip",
    )
    return parser.parse_args()


def main() -> None:
    result = build_archive(parse_args().output)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
