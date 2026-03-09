#!/usr/bin/env python3
"""Validate required runbook headings for all runbooks."""

from pathlib import Path
import sys

REQUIRED_HEADINGS = [
    "# Title",
    "## Applies To",
    "## Symptoms",
    "## Quick Triage",
    "## Diagnosis Steps",
    "## Root Cause Patterns",
    "## Fix / Recovery",
    "## Verification",
    "## Prevention / Hardening",
    "## References",
]


def validate_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    pos = 0

    for heading in REQUIRED_HEADINGS:
        idx = text.find(heading, pos)
        if idx == -1:
            errors.append(f"missing heading: {heading}")
        else:
            pos = idx + len(heading)

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    runbooks = sorted(root.glob("runbooks/*/*.md"))
    runbooks = [p for p in runbooks if p.name != "TEMPLATE_RUNBOOK.md"]

    if not runbooks:
        print("No runbooks found under runbooks/*/*.md")
        return 1

    failed = False
    for path in runbooks:
        errors = validate_file(path)
        if errors:
            failed = True
            rel = path.relative_to(root)
            print(f"[FAIL] {rel}")
            for err in errors:
                print(f"  - {err}")

    if failed:
        return 1

    print(f"[OK] validated {len(runbooks)} runbook files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
