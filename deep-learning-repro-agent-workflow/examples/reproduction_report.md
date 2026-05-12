# Reproduction Report Example

## Experiment

- Name: `repro-baseline`
- Date: `2026-05-12`
- Model: `DemoNet`
- Dataset: `demo_dataset` sanitized example
- GPUs: `0,1,2,3`
- Batch size: `16`
- Mixed precision: enabled

## Command

```bash
CUDA_VISIBLE_DEVICES=0,1,2,3 torchrun --nproc_per_node=4 train.py --config configs/baseline.yaml
```

## Result

Training started successfully, loss decreased during the first two epochs, and GPU memory remained stable. The run failed during validation because the expected validation annotation file was missing.

## Diagnosis

The most likely cause is an incomplete validation dataset layout or a wrong dataset path in the config file. The training data appears readable, so the issue is isolated to validation annotations.

## Next experiment

After fixing the validation annotation path, rerun from the latest saved checkpoint and compare validation metrics with the baseline target.
