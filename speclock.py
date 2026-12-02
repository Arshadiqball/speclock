"""speclock — failing checks must exist before an edit is allowed."""
from __future__ import annotations


def checks_from_spec(lines: list[str]) -> list[str]:
    checks = []
    for line in lines:
        if not line.startswith("check:"):
            continue
        name = line.removeprefix("check:").strip()
        if not name:
            raise ValueError("blank check")
        if name in checks:
            raise ValueError("duplicate check")
        checks.append(name)
    if not checks:
        raise ValueError("spec has no checks")
    return checks


def allow_edit(spec_checks: list[str], failing: set[str]) -> None:
    missing = [name for name in spec_checks if name not in failing]
    if missing:
        raise RuntimeError("checks must exist and fail before edits: " + ", ".join(missing))
