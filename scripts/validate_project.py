#!/usr/bin/env python3
"""Validate the Professional Humanizer skill structure and invariants."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = (
    "SKILL.md",
    "README.md",
    "LICENSE",
    "ATTRIBUTION.md",
    "VERSION",
    "agents/openai.yaml",
    ".github/workflows/ci.yml",
    "rules/universal.md",
    "rules/korean.md",
    "rules/english.md",
    "rules/medical.md",
    "rules/finance.md",
    "rules/academic.md",
    "rules/blog.md",
    "voice/voice-profile.md",
    "eval/semantic-preservation.md",
    "eval/factual-integrity.md",
    "eval/voice-preservation.md",
    "eval/ai-patterns.md",
    "eval/final-evaluation.md",
    "eval/report.schema.json",
    "tests/cases.json",
    "tests/korean-ai-text.md",
    "tests/korean-human-text.md",
    "tests/medical.md",
    "tests/finance.md",
    "tests/academic.md",
    "tests/voice-match.md",
    "tests/test-report.md",
    "examples/before-after-ko.md",
    "examples/before-after-en.md",
    "docs/reference-analysis.md",
    "scripts/package_skill.py",
)


def fail(message: str) -> None:
    raise SystemExit(message)


def require_files() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    if missing:
        fail("Missing required files: " + ", ".join(missing))


def validate_skill() -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
    if match is None:
        fail("SKILL.md must begin with YAML frontmatter")
    frontmatter = match.group(1)
    keys = re.findall(r"(?m)^([a-zA-Z0-9_-]+):", frontmatter)
    if keys != ["name", "description"]:
        fail(f"SKILL.md frontmatter must contain only name and description: {keys}")
    if "name: professional-humanizer" not in frontmatter:
        fail("Unexpected skill name")
    if len(skill.splitlines()) > 500:
        fail("Keep SKILL.md at 500 lines or fewer")
    if "TODO" in skill:
        fail("Remove TODO markers from SKILL.md")

    links = re.findall(r"\[[^\]]+\]\(([^)]+\.md)\)", skill)
    missing_links = [link for link in links if not (ROOT / link).is_file()]
    if missing_links:
        fail("Broken SKILL.md links: " + ", ".join(missing_links))


def validate_taxonomy() -> None:
    taxonomy = (ROOT / "rules" / "korean.md").read_text(encoding="utf-8")
    heading_matches = list(re.finditer(r"(?m)^### KOR-(\d{2}) — (.+)$", taxonomy))
    numbers = [int(match.group(1)) for match in heading_matches]
    if len(numbers) < 30:
        fail(f"Korean taxonomy must contain at least 30 patterns: {len(numbers)}")
    if numbers != list(range(1, len(numbers) + 1)):
        fail(f"Korean pattern IDs must be sequential: {numbers}")

    required_labels = (
        "- id:",
        "- name:",
        "- description:",
        "- severity:",
        "- examples:",
        "- false_positive_conditions:",
        "- rewrite_strategy:",
    )
    for index, match in enumerate(heading_matches):
        end = heading_matches[index + 1].start() if index + 1 < len(heading_matches) else len(taxonomy)
        block = taxonomy[match.start():end]
        missing = [label for label in required_labels if label not in block]
        if missing:
            fail(f"KOR-{match.group(1)} missing fields: {missing}")


def validate_weights() -> None:
    evaluation = (ROOT / "eval" / "final-evaluation.md").read_text(encoding="utf-8")
    weight_block = re.search(
        r"```yaml\n(semantic_preservation:.*?domain_appropriateness:\s*\d+)\n```",
        evaluation,
        re.DOTALL,
    )
    if weight_block is None:
        fail("Could not find evaluation weights")
    values = [int(value) for value in re.findall(r":\s*(\d+)", weight_block.group(1))]
    if len(values) != 6 or sum(values) != 100:
        fail(f"Evaluation weights must contain six axes and sum to 100: {values}")


def validate_tests() -> None:
    cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        fail("tests/cases.json must be a non-empty array")
    if len(cases) < 30:
        fail(f"Lock regression corpus must contain at least 30 cases: {len(cases)}")
    ids = [case.get("id") for case in cases if isinstance(case, dict)]
    if len(ids) != len(set(ids)):
        fail("Test case IDs must be unique")
    present_types = {case.get("type") for case in cases if isinstance(case, dict)}
    if not {"A", "B", "C"}.issubset(present_types):
        fail(f"Test corpus must include A, B, and C samples: {present_types}")
    for case in cases:
        required = {"id", "type", "domain", "source", "candidate", "expected_lock_ok"}
        missing = required - set(case)
        if missing:
            fail(f"Test case {case.get('id', '<unknown>')} missing: {sorted(missing)}")


def validate_report_schema() -> None:
    schema = json.loads((ROOT / "eval" / "report.schema.json").read_text(encoding="utf-8"))
    required = set(schema.get("required", []))
    if required != {"mode", "domain", "level", "evaluation", "decision"}:
        fail(f"Unexpected report schema requirements: {sorted(required)}")
    evaluation = schema.get("properties", {}).get("evaluation", {})
    axes = set(evaluation.get("required", []))
    expected_axes = {
        "semantic_preservation", "factual_integrity", "voice_preservation",
        "naturalness", "ai_pattern_reduction", "domain_appropriateness",
        "weighted_total", "critical_failure",
    }
    if axes != expected_axes:
        fail(f"Evaluation schema axes do not match: {sorted(axes)}")


def validate_metadata() -> None:
    metadata = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if "$professional-humanizer" not in metadata:
        fail("agents/openai.yaml default_prompt must mention $professional-humanizer")
    if "TODO" in "\n".join(
        path.read_text(encoding="utf-8")
        for path in ROOT.rglob("*.md")
        if path.is_file()
    ):
        fail("Remove TODO markers from Markdown files")


def main() -> None:
    require_files()
    validate_skill()
    validate_taxonomy()
    validate_weights()
    validate_tests()
    validate_report_schema()
    validate_metadata()
    print("Professional Humanizer project validation passed")


if __name__ == "__main__":
    main()
