# AI Agent Workflow

This document describes the practical workflow used by the demo repository.

## 1. Reproduction planning

Goal: turn an ambiguous paper or GitHub repository into a concrete reproduction checklist.

Inputs:

- Paper notes or abstract.
- README and installation instructions.
- Config files.
- Training and evaluation entrypoints.

Outputs:

- Required datasets.
- Required model checkpoints.
- Python, CUDA, PyTorch, and package constraints.
- Baseline training commands.
- Evaluation metrics and expected result format.

## 2. Code and environment diagnosis

Goal: find issues before starting a long training run.

Checks:

- Missing packages or version conflicts.
- Hard-coded local paths.
- Dataset directory assumptions.
- GPU count and distributed training assumptions.
- Checkpoint loading format.
- Evaluation script compatibility.

## 3. Data preparation and synchronization

Goal: make dataset preparation repeatable and avoid failed transfers.

Checks:

- Confirm local and remote disk space before large downloads or copies.
- Keep raw data, processed data, and experiment outputs in separate directories.
- Record preprocessing commands and generated file counts.
- Upload only required processed artifacts to the training server.

## 4. Remote training management

Goal: launch training in a controlled and observable way.

Typical command pattern:

```bash
CUDA_VISIBLE_DEVICES=0,1,2,3 torchrun --nproc_per_node=4 train.py --config configs/baseline.yaml
```

Monitoring:

- `nvidia-smi` for GPU utilization and memory usage.
- Training logs for loss, learning rate, metric trends, and exceptions.
- Checkpoint directory for save frequency and file size.

## 5. Log analysis and error localization

Goal: convert raw logs into actionable next steps.

Common findings:

- CUDA out of memory: reduce batch size, enable AMP, reduce image size, or use gradient accumulation.
- Missing data: check dataset path, symlinks, preprocessing output, and file permissions.
- Dependency mismatch: check PyTorch/CUDA/package versions.
- Divergent loss: check learning rate, labels, normalization, mixed precision, and optimizer settings.

## 6. Result reporting

Goal: make every experiment reproducible later.

Each report should contain:

- Experiment name and date.
- Code version or commit hash.
- Dataset version and preprocessing notes.
- Command used to run training.
- GPU allocation.
- Key metrics.
- Failure or success summary.
- Next action.
