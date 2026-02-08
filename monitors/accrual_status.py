#!/usr/bin/env python3
import os
import re
from typing import Dict, List

DEFAULT_PATH = "failure-lab/interpretation/accrual_boundary_windows.md"
NOT_OBSERVABLE = "Not observable from current signals"


def _parse_windows(text: str) -> List[Dict[str, str]]:
    windows: List[Dict[str, str]] = []
    current: Dict[str, str] = {}
    for line in text.splitlines():
        if re.match(r"^Window\s+\d+\s*$", line):
            if current:
                windows.append(current)
                current = {}
            continue
        match = re.match(r"^\-\s*([a-zA-Z_]+):\s*(.*)$", line)
        if match:
            key = match.group(1).strip()
            value = match.group(2).strip()
            current[key] = value
    if current:
        windows.append(current)
    return windows


def _direction_from_trend(trend: str) -> str:
    normalized = trend.strip().lower()
    if normalized in {"widening", "increasing", "up"}:
        return "↑"
    if normalized in {"narrowing", "decreasing", "down"}:
        return "↓"
    if normalized in {"stable", "flat", "unchanged"}:
        return "stable"
    return NOT_OBSERVABLE


def main() -> int:
    path = os.environ.get("ACCRUAL_BOUNDARY_OUTPUT", DEFAULT_PATH)
    if not os.path.exists(path):
        windows: List[Dict[str, str]] = []
    else:
        with open(path, "r", encoding="utf-8") as handle:
            windows = _parse_windows(handle.read())

    last = windows[-1] if windows else {}
    gap_end = last.get("gap_end")
    trend = last.get("trend")

    lag_value = gap_end if gap_end else NOT_OBSERVABLE
    direction_value = _direction_from_trend(trend) if trend else NOT_OBSERVABLE

    print("ACCRUAL STATUS")
    print(f"LAG (last observed): {lag_value}")
    print(f"DIRECTION: {direction_value}")
    print(f"TIME SINCE LAST RESET: {NOT_OBSERVABLE}")
    print(f"OBSERVABILITY: {NOT_OBSERVABLE}")
    print(f"DIAGNOSTIC VALIDITY: {NOT_OBSERVABLE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
