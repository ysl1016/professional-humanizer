#!/usr/bin/env python3
"""Extract and verify exact semantic/factual locks in source and rewritten text."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable


PATTERNS: dict[str, re.Pattern[str]] = {
    "url": re.compile(r"https?://[^\s<>\[\]{}\"']+"),
    "doi": re.compile(
        r"(?<![A-Za-z0-9_])10\.\d{4,9}/[-._;()/:A-Z0-9]+(?![A-Za-z0-9_])",
        re.IGNORECASE,
    ),
    "citation": re.compile(
        r"\[(?:\d+(?:\s*[-,]\s*\d+)*)\]"
        r"|\((?:[A-Z][A-Za-z'-]+(?:\s+et\s+al\.)?,?\s+\d{4}[a-z]?)\)"
    ),
    "date": re.compile(
        r"(?<![A-Za-z0-9_])\d{4}[-./년]\s?\d{1,2}(?:[-./월]\s?\d{1,2}일?)?"
        r"|(?<![A-Za-z0-9_])(?:Q[1-4]\s*\d{4}|FY\s*\d{2,4})(?![A-Za-z0-9_])",
        re.IGNORECASE,
    ),
    "time": re.compile(
        r"(?<![A-Za-z0-9_])(?:[01]?\d|2[0-3]):[0-5]\d(?::[0-5]\d)?"
        r"(?![A-Za-z0-9_])"
    ),
    "ticker": re.compile(
        r"(?<![A-Za-z0-9_])\$[A-Z]{1,6}(?![A-Za-z0-9_])"
        r"|(?<![A-Za-z0-9_])(?:NYSE|NASDAQ|KOSPI|KOSDAQ)\s*:\s*"
        r"[A-Z0-9]{1,10}(?![A-Za-z0-9_])"
    ),
    "number": re.compile(
        r"(?<![A-Za-z0-9_.-])[-+]?(?:₩|\$|€|£)?\d[\d,]*(?:\.\d+)?"
        r"(?:\s?(?:%|％|%p|pp|bp|bps|mg|g|kg|µg|mcg|mL|L|mmHg|bpm|"
        r"회|명|건|원|달러|배|년|개월|주|일|시간|분|초|억|만))?"
        r"(?![A-Za-z0-9_.-])",
        re.IGNORECASE,
    ),
    "direct_quote": re.compile(
        r"“[^”\n]+”|‘[^’\n]+’|\"[^\"\n]+\"|'[^'\n]+'"
    ),
}

TRAILING_URL_PUNCTUATION = ".,;:!?)]}”’"


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalize_match(kind: str, value: str) -> str:
    if kind == "url":
        return value.rstrip(TRAILING_URL_PUNCTUATION)
    return value


def extract_auto_locks(text: str) -> dict[str, Counter[str]]:
    result: dict[str, Counter[str]] = {}
    for kind, pattern in PATTERNS.items():
        values = [normalize_match(kind, match.group(0)) for match in pattern.finditer(text)]
        result[kind] = Counter(value for value in values if value)
    return result


def load_entities(path: Path | None) -> list[str]:
    if path is None:
        return []
    raw = path.read_text(encoding="utf-8")
    try:
        value = json.loads(raw)
    except json.JSONDecodeError:
        value = [line.strip() for line in raw.splitlines() if line.strip()]
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise SystemExit("Entity file must be a JSON string array or one entity per line")
    return value


def build_manifest(text: str, manual_entities: Iterable[str] = ()) -> dict[str, object]:
    auto = extract_auto_locks(text)
    locks: list[dict[str, object]] = []
    for kind in PATTERNS:
        for value, count in sorted(auto[kind].items()):
            locks.append({"type": kind, "text": value, "count": count})

    seen: set[str] = set()
    for entity in manual_entities:
        entity = entity.strip()
        if not entity or entity in seen:
            continue
        seen.add(entity)
        locks.append(
            {"type": "protected_entity", "text": entity, "count": text.count(entity)}
        )

    return {
        "version": 1,
        "source_sha256": sha256_text(text),
        "locks": locks,
    }


def counter_from_manifest(manifest: dict[str, object], kind: str) -> Counter[str]:
    output: Counter[str] = Counter()
    for item in manifest.get("locks", []):
        if isinstance(item, dict) and item.get("type") == kind:
            value = item.get("text")
            count = item.get("count")
            if isinstance(value, str) and isinstance(count, int):
                output[value] = count
    return output


def verify_texts(
    source: str,
    candidate: str,
    manifest: dict[str, object],
    *,
    ignore_source_hash: bool = False,
) -> dict[str, object]:
    failures: list[dict[str, object]] = []
    expected_hash = manifest.get("source_sha256")
    actual_hash = sha256_text(source)
    if not ignore_source_hash and expected_hash != actual_hash:
        failures.append(
            {
                "type": "source_hash",
                "expected": expected_hash,
                "actual": actual_hash,
                "message": "The source does not match the lock manifest",
            }
        )

    source_auto = extract_auto_locks(source)
    candidate_auto = extract_auto_locks(candidate)

    for kind in PATTERNS:
        expected = counter_from_manifest(manifest, kind)
        if expected != source_auto[kind]:
            failures.append(
                {
                    "type": "manifest_drift",
                    "category": kind,
                    "message": "Manifest locks do not match the current source",
                }
            )
        all_values = set(expected) | set(candidate_auto[kind])
        for value in sorted(all_values):
            expected_count = expected[value]
            actual_count = candidate_auto[kind][value]
            if expected_count != actual_count:
                failures.append(
                    {
                        "type": "lock_mismatch",
                        "category": kind,
                        "text": value,
                        "expected_count": expected_count,
                        "actual_count": actual_count,
                    }
                )

    for item in manifest.get("locks", []):
        if not isinstance(item, dict) or item.get("type") != "protected_entity":
            continue
        value = item.get("text")
        expected_count = item.get("count")
        if not isinstance(value, str) or not isinstance(expected_count, int):
            failures.append({"type": "invalid_manifest_item", "item": item})
            continue
        actual_count = candidate.count(value)
        if actual_count != expected_count:
            failures.append(
                {
                    "type": "lock_mismatch",
                    "category": "protected_entity",
                    "text": value,
                    "expected_count": expected_count,
                    "actual_count": actual_count,
                }
            )

    return {
        "ok": not failures,
        "source_sha256": actual_hash,
        "candidate_sha256": sha256_text(candidate),
        "failure_count": len(failures),
        "failures": failures,
        "note": "Exact-lock verification does not replace semantic claim review.",
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    extract_parser = subparsers.add_parser("extract", help="Create a lock manifest")
    extract_parser.add_argument("source", type=Path)
    extract_parser.add_argument("--output", required=True, type=Path)
    extract_parser.add_argument("--entity", action="append", default=[])
    extract_parser.add_argument("--entities-file", type=Path)

    verify_parser = subparsers.add_parser("verify", help="Verify a rewrite")
    verify_parser.add_argument("source", type=Path)
    verify_parser.add_argument("candidate", type=Path)
    verify_parser.add_argument("--manifest", required=True, type=Path)
    verify_parser.add_argument("--ignore-source-hash", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.command == "extract":
        source = args.source.read_text(encoding="utf-8")
        entities = list(args.entity) + load_entities(args.entities_file)
        manifest = build_manifest(source, entities)
        args.output.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(json.dumps({"ok": True, "lock_count": len(manifest["locks"])}, ensure_ascii=False))
        return 0

    source = args.source.read_text(encoding="utf-8")
    candidate = args.candidate.read_text(encoding="utf-8")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    result = verify_texts(
        source,
        candidate,
        manifest,
        ignore_source_hash=args.ignore_source_hash,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
