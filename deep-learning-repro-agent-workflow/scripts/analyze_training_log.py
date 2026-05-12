#!/usr/bin/env python3
"""Analyze a sanitized training log and write a compact Markdown report."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

LOSS_RE = re.compile(r"loss=([0-9]+(?:\.[0-9]+)?)")
METRIC_RE = re.compile(r"metric_top1=([0-9]+(?:\.[0-9]+)?)")
MEM_RE = re.compile(r"gpu_mem_mb=([0-9]+)")


def parse_log(text: str) -> dict[str, object]:
    losses = [float(match.group(1)) for match in LOSS_RE.finditer(text)]
    metrics = [float(match.group(1)) for match in METRIC_RE.finditer(text)]
    memory = [int(match.group(1)) for match in MEM_RE.finditer(text)]
    warnings = [line for line in text.splitlines() if "WARNING" in line]
    errors = [line for line in text.splitlines() if "ERROR" in line or "Traceback" in line]
    return {
        "losses": losses,
        "metrics": metrics,
        "memory": memory,
        "warnings": warnings,
        "errors": errors,
    }


def trend(values: list[float]) -> str:
    if len(values) < 2:
        return "not enough data"
    if values[-1] < values[0]:
        return "decreasing"
    if values[-1] > values[0]:
        return "increasing"
    return "flat"


def build_report(log_path: Path, parsed: dict[str, object]) -> str:
    losses = parsed["losses"]
    metrics = parsed["metrics"]
    memory = parsed["memory"]
    warnings = parsed["warnings"]
    errors = parsed["errors"]

    lines = [
        "# Generated Training Log Summary",
        "",
        f"- Log file: `{log_path}`",
        f"- Loss points: {len(losses)}",
        f"- Loss trend: {trend(losses)}",
        f"- Validation metric points: {len(metrics)}",
        f"- Warnings: {len(warnings)}",
        f"- Errors: {len(errors)}",
    ]

    if losses:
        lines.append(f"- First loss: {losses[0]:.4f}")
        lines.append(f"- Last loss: {losses[-1]:.4f}")

    if metrics:
        lines.append(f"- Best top1 metric: {max(metrics):.4f}")

    if memory:
        lines.append(f"- Peak GPU memory from log: {max(memory)} MB")

    lines.extend(["", "## Warnings"])
    if warnings:
        lines.extend(f"- `{item}`" for item in warnings)
    else:
        lines.append("- None found.")

    lines.extend(["", "## Errors"])
    if errors:
        lines.extend(f"- `{item}`" for item in errors)
    else:
        lines.append("- None found.")

    lines.extend(["", "## Suggested next action"])
    if any("FileNotFoundError" in item for item in errors):
        lines.append("Check dataset paths and confirm that all validation annotation files exist before rerunning training.")
    elif errors:
        lines.append("Inspect the first error line, reproduce it with a smaller command, and fix that issue before starting another full run.")
    elif warnings:
        lines.append("Training appears to run, but review warnings and monitor whether they affect throughput or metrics.")
    else:
        lines.append("Training appears healthy from this log sample. Continue monitoring metrics and checkpoint outputs.")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="Path to a training log file")
    parser.add_argument("--out", type=Path, default=None, help="Optional Markdown output path")
    args = parser.parse_args()

    text = args.log.read_text(encoding="utf-8")
    parsed = parse_log(text)
    report = build_report(args.log, parsed)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
    else:
        print(report, end="")


if __name__ == "__main__":
    main()
