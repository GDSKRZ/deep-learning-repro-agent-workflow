# Deep Learning Reproduction Agent Workflow

A sanitized demo repository showing how an AI Agent workflow can support deep learning paper reproduction, remote GPU training, environment debugging, log analysis, and experiment reporting.

This repository is intentionally safe to publish. It contains templates, toy logs, and demo scripts only. Replace the sample logs and reports with your own sanitized materials before submitting evidence.

## Why this project exists

Deep learning reproduction often fails because the work is split across papers, README files, config files, datasets, training scripts, GPU servers, and long terminal logs. This demo shows a practical Agent workflow that keeps those steps connected:

1. Read the paper, README, and configs.
2. Identify data, dependency, and environment requirements.
3. Plan local data preparation and remote server synchronization.
4. Generate safe training commands for available GPUs.
5. Monitor logs and diagnose failures.
6. Summarize metrics, errors, configs, and next actions.

## Agent roles

| Agent | Responsibility | Typical inputs | Typical outputs |
| --- | --- | --- | --- |
| Research Agent | Extract reproduction requirements | Paper notes, README, config files | Dataset list, metrics, hyperparameters |
| Code Agent | Inspect training code and dependencies | Repository tree, import errors, scripts | Environment risks, entrypoints, patch suggestions |
| Data Agent | Plan dataset preparation and sync | Dataset docs, local paths, disk space | Storage checklist, preprocessing steps |
| Training Agent | Generate and monitor training runs | GPU status, training commands, logs | Launch commands, runtime diagnosis |
| Evaluation Agent | Compare and summarize results | Metrics, checkpoints, logs | Reproduction report, next experiment plan |

## Repository structure

```text
deep-learning-repro-agent-workflow/
  README.md
  workflow.md
  submission_note.md
  evidence_guide.md
  examples/
    sample_agent_prompt.md
    sanitized_training_log.txt
    log_analysis_report.md
    reproduction_report.md
  scripts/
    analyze_training_log.py
    make_experiment_record.py
  templates/
    experiment_record_template.md
    issue_report_template.md
  outputs/
    experiment_summary_example.md
```

## Quick start

Run the toy log analyzer:

```bash
python scripts/analyze_training_log.py examples/sanitized_training_log.txt --out outputs/experiment_summary_generated.md
```

Create a structured experiment record:

```bash
python scripts/make_experiment_record.py --name repro-baseline --dataset demo-dataset --gpus 0,1,2,3 --out outputs/repro-baseline.md
```

## What this demonstrates

- Long-context reading across project files, commands, and logs.
- Multi-step Agent workflow from reproduction planning to training diagnosis.
- Practical terminal-oriented outputs instead of simple chat-only answers.
- Repeatable experiment records for later comparison.
- Safe handling of remote servers, private paths, and credentials by keeping examples sanitized.

## Suggested evidence to attach with this repository

For an application form, pair this GitHub repository with:

1. A screenshot of recent AI/Codex/ChatGPT usage.
2. A short screen recording of the Agent workflow analyzing code and logs.
3. A terminal screenshot showing log analysis or remote training diagnosis.
4. Sanitized experiment records generated from this repository.

## Safety notes

- Do not commit API keys, SSH private keys, server passwords, dataset licenses, or private logs.
- Redact usernames, IP addresses, absolute private paths, and access tokens.
- Keep private research code outside this public demo unless you have permission to publish it.
