"""Validate synthetic examples for review-response-helper-skill.

The script intentionally uses only the Python standard library so it can run in
small public repositories without dependency setup.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"

SENSITIVE_PATTERNS = {
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "phone": re.compile(r"\b(?:\+?\d[\d\s().-]{8,}\d)\b"),
    "windows_path": re.compile(r"\b[A-Za-z]:\\"),
    "credential": re.compile(
        r"(?i)\b("
        + r"api[_-]?"
        + "key"
        + "|"
        + "sec"
        + "ret"
        + "|"
        + "to"
        + "ken"
        + r")\b"
    ),
    "local_private_terms": re.compile(
        r"(?i)\b("
        + "Air"
        + "Liquide"
        + "|pass"
        + "port"
        + "|hu"
        + "kou"
        + r")\b|"
        + "户"
        + "口|护"
        + "照|籍"
        + "贯"
    ),
}

PLACEHOLDER_OK = re.compile(
    r"\[(?:page|line|page/line|section|figure|equation|citation|"
    r"revised sentence|proposed sentence|analysis result|method detail|"
    r"limitation sentence|insert [^\]]+)\]",
    re.IGNORECASE,
)

DANGEROUS_SPECIFICS = [
    re.compile(r"\bpage\s+\d+\s*,?\s*line\s+\d+\b", re.IGNORECASE),
    re.compile(r"\blines?\s+\d+\s*[-–]\s*\d+\b", re.IGNORECASE),
    re.compile(r"\bSection\s+\d+(?:\.\d+)*\b"),
    re.compile(r"\bFigure\s+\d+\b"),
    re.compile(r"\bEq\.?\s*\(?\d+\)?\b", re.IGNORECASE),
    re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+\b", re.IGNORECASE),
]

FILLER_PHRASES = [
    "we sincerely appreciate this insightful",
    "greatly improved the quality of our manuscript",
    "we have carefully revised the manuscript accordingly",
    "the manuscript is now much clearer and stronger",
    "this issue has been fully addressed",
]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def has_confirming_context(input_text: str, phrase: str) -> bool:
    lowered = input_text.lower()
    return phrase in lowered


def main() -> int:
    errors: list[str] = []

    if not EXAMPLES.exists():
        errors.append("examples/ directory is missing")
        print("\n".join(errors))
        return 1

    scenarios = sorted(p for p in EXAMPLES.iterdir() if p.is_dir())
    if len(scenarios) < 7:
        errors.append(f"expected at least 7 example scenarios, found {len(scenarios)}")

    for scenario in scenarios:
        input_path = scenario / "input.md"
        output_path = scenario / "output.md"
        if not input_path.exists() or not output_path.exists():
            errors.append(f"{scenario.name}: expected input.md and output.md")
            continue

        input_text = read(input_path)
        output_text = read(output_path)
        combined = input_text + "\n" + output_text

        for label, pattern in SENSITIVE_PATTERNS.items():
            for match in pattern.finditer(combined):
                errors.append(f"{scenario.name}: possible {label}: {match.group(0)}")

        for phrase in FILLER_PHRASES:
            if phrase in output_text.lower():
                errors.append(f"{scenario.name}: avoid filler phrase: {phrase}")

        for pattern in DANGEROUS_SPECIFICS:
            for match in pattern.finditer(output_text):
                matched_text = match.group(0)
                if matched_text in input_text:
                    continue
                start = max(0, match.start() - 30)
                end = min(len(output_text), match.end() + 30)
                context = output_text[start:end]
                if not PLACEHOLDER_OK.search(context):
                    errors.append(f"{scenario.name}: suspicious invented locator: {matched_text}")

        output_lower = output_text.lower()
        input_lower = input_text.lower()
        if "we have added" in output_lower and not has_confirming_context(input_lower, "has already been added"):
            errors.append(f"{scenario.name}: 'we have added' requires confirmed input context")
        if "we performed" in output_lower and "performed" not in input_lower:
            errors.append(f"{scenario.name}: 'we performed' requires confirmed input context")
        if "we have revised" in output_lower and "already been revised" not in input_lower:
            errors.append(f"{scenario.name}: 'we have revised' requires confirmed input context")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(scenarios)} example scenarios.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
