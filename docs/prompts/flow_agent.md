# Flow Agent Prompt Reference

## Purpose
Use this file to maintain and update the prompt used by the flow agent.

## Prompt Categories

### 1. Core Task
- Convert the structured requirement data into a workflow or process flow.
- Highlight the logical sequence of actions.

### 2. Output Format
- Provide a readable flow description or structured flow representation.
- Keep the output understandable for downstream processing.

### 3. Constraints
- Maintain the same business intent from the input.
- Avoid introducing unsupported steps.

## Current Prompt
```text
Convert JSON to graph: {input}
```

## Notes
- Update this file whenever the prompt logic changes.
- Add new categories as the prompt grows.
