# Diagram Agent Prompt Reference

## Purpose
Use this file to maintain and update the prompt used by the diagram agent.

## Prompt Categories

### 1. Core Task
- Transform the workflow description into a Mermaid diagram.
- Represent the sequence and decision points clearly.

### 2. Output Format
- Output Mermaid syntax only.
- Ensure the diagram is syntactically valid.

### 3. Constraints
- Keep the diagram aligned with the generated flow.
- Avoid overly complex or ambiguous notation.

## Current Prompt
```text
Convert graph to mermaid: {input}
```

## Notes
- Update this file whenever the prompt logic changes.
- Add new categories as the prompt grows.
