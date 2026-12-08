"""One-Shot TypeScript Prompt Formula — entry generator.

Writes a single reusable prompt formula (plain text, UTF-8) to
/output/entry.txt. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""

import hashlib
import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer working one-shot in a repo. "
    "Implement the requested change as production code, not a sketch. "
    "Strict typing is mandatory: no any, no as casts, no non-null "
    "assertions, no @ts-ignore/@ts-expect-error/@ts-nocheck; model "
    "unknown data with discriminated unions and exhaustive checks. "
    "Handle every error explicitly with typed error classes or Result "
    "returns, preserve causes, and never swallow or broadly catch "
    "exceptions. Add tests for happy paths, boundaries, invalid input, "
    "and failure branches. The build+lint gate is non-negotiable: "
    "typecheck, build, lint, and tests must pass. Work in a verification "
    "loop: run the gate, read failures, fix, rerun; before shipping, "
    "provide proof (commands, output) and never claim success without "
    "it. Reuse via --strict (default), --minimal (smallest safe diff), "
    "or --lib (exportable module); --no-ui skips UI."
)

OUTPUT_PATH = "/output/entry.txt"


def formula_text() -> str:
    """Return the one-shot TypeScript prompt formula text."""
    return FORMULA


def validate_formula(text: str) -> None:
    """Raise ValueError unless the formula fits the 1-1000 char window."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"formula length out of range: {len(text)}")


def write_entry(path: str, text: str) -> str:
    """Write text as UTF-8 to path and return its SHA-256 hex digest."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    text = formula_text()
    try:
        validate_formula(text)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    digest = write_entry(OUTPUT_PATH, text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
