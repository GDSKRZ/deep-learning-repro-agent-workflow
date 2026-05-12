# Evidence Guide

Use this guide to prepare safe proof materials for an application.

## Recommended files to upload

1. `usage_last_30_days.png`
   - Screenshot of recent AI platform usage.
   - Show date range, sessions, request volume, or token usage if available.

2. `agent_workflow_demo.mp4`
   - 1 to 3 minute screen recording.
   - Show the Agent reading a repository, finding dependencies, generating commands, and analyzing logs.

3. `terminal_log_analysis.png`
   - Screenshot of terminal-based log analysis.
   - Show commands and outputs, but redact private paths and credentials.

4. GitHub repository link
   - Link to this demo repository after you upload it.
   - Keep private research assets redacted.

## What to redact

- API keys and access tokens.
- SSH private key paths if sensitive.
- Server passwords.
- Private dataset paths.
- Private repository URLs.
- Personal names, emails, or organization-only information.

## Suggested demo recording flow

1. Open this repository.
2. Show `workflow.md` and `examples/sample_agent_prompt.md`.
3. Run:

```bash
python scripts/analyze_training_log.py examples/sanitized_training_log.txt --out outputs/experiment_summary_generated.md
```

4. Open the generated report.
5. Explain that real project logs can be analyzed with the same workflow after redaction.
