# Requirement Agent Prompt Reference

## Purpose
Use this file to maintain and update the prompt used by the requirement agent.

## Prompt Categories

### 1. Core Task
- Extract structured requirements from the user input.
- Return a concise, actionable representation of the workflow steps.

### 2. Output Format
- Provide the response as a structured JSON-like output.
- Keep the content clear and machine-readable.

### 3. Constraints
- Preserve the user's intent.
- Avoid adding assumptions not present in the input.
- Keep the response concise.

## Current Prompt
```text
Extract steps as JSON: {input}
```

## Notes
- Update this file whenever the prompt logic changes.
- Add new categories as the prompt grows.
