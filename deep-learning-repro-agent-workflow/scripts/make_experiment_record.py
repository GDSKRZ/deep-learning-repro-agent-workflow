#!/usr/bin/env python3
"""Create a simple Markdown experiment record."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path


def build_record(name: str, dataset: str, gpus: str, command: str) -> str:
    created = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return f"""# Experiment Record: {name}

## Metadata

- Created: {created}
- Dataset: `{dataset}`
- GPUs: `{gpus}`
- Status: pending

## Command

```bash
{command}
```

## Checklist

- [ ] Code version recorded.
- [ ] Dataset path verified.
- [ ] Disk space checked before large file operations.
- [ ] GPU memory checked before launch.
- [ ] Logs and checkpoints saved.
- [ ] Final metrics summarized.

## Notes

Add observations, errors, and next actions here.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="Experiment name")
    parser.add_argument("--dataset", required=True, help="Dataset name or path alias")
    parser.add_argument("--gpus", default="0", help="GPU IDs, for example 0 or 0,1,2,3")
    parser.add_argument(
        "--command",
        default="CUDA_VISIBLE_DEVICES=0 python train.py --config configs/baseline.yaml",
        help="Training command to record",
    )
    parser.add_argument("--out", type=Path, required=True, help="Output Markdown file")
    args = parser.parse_args()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(build_record(args.name, args.dataset, args.gpus, args.command), encoding="utf-8")


if __name__ == "__main__":
    main()
