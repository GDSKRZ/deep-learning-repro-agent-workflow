# Submission Note

You can adapt the following text for the application form.

## Short description

I built a practical AI Agent workflow for deep learning paper reproduction and experiment management. It connects paper/README analysis, repository inspection, dependency diagnosis, dataset preparation planning, remote GPU training command generation, log monitoring, error localization, and final experiment reporting.

## Impact statement

The workflow reduces repetitive manual debugging during reproduction. It helps identify missing dependencies, wrong dataset paths, CUDA or PyTorch mismatches, GPU memory issues, and unstable training trends before or during long experiments. Each run is summarized with commands, configs, logs, metrics, and next actions, which improves reproducibility and makes later comparison easier.

## Why a larger token plan is useful

This workflow often requires long-context reasoning over papers, README files, source code, config files, terminal logs, GPU status, and iterative debugging history. A single reproduction task can involve hundreds of thousands of tokens across planning, code inspection, troubleshooting, and report generation. A larger token plan would allow the workflow to handle more complete repositories and longer training logs without losing context.

## Evidence package

The repository contains a sanitized demo workflow, example prompts, toy training logs, a log analyzer script, and generated experiment reports. It can be paired with screenshots or screen recordings showing recent AI usage and real terminal-based Agent runs.
