# Sample Agent Prompt

Use this prompt as a safe demo input.

```text
I want to reproduce a deep learning paper from a GitHub repository. Please act as a multi-agent research assistant.

First, inspect the README, config files, and training entrypoints. Identify the dataset requirements, dependency risks, GPU assumptions, training commands, evaluation metrics, and likely failure points.

Then analyze the provided training log. Summarize whether training is healthy, identify errors or warnings, explain the most likely cause, and provide only the next concrete debugging step.

Please keep the output structured as:
1. Reproduction plan
2. Environment risks
3. Data preparation checklist
4. Training command
5. Log diagnosis
6. Next action
```
