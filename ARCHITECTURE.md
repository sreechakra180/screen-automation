# Architecture: Screen Assistant

## Overview

Simple computer tasks need many clicks. Here a language model writes the plan, and the program carries it out. Turns a written request into steps on the computer.

## Diagram

```mermaid
flowchart LR
  n0["Request<br/><small>In plain words</small>"]
  n1["Language model<br/><small>Writes a JSON plan</small>"]
  n2["Check<br/><small>Only known actions</small>"]
  n3["Computer<br/><small>Mouse and keyboard</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Assistant | `test4.py` | Plan and actions |
| Dry run | `dry_run.py` | Shows the steps without doing them |

## Data flow

1. Read the request
2. Ask the model for a plan
3. Check each action
4. Run the step

## Key design decisions

- A fixed list of actions limits what the model can do

## Limitations and current status

**Status:** Demo mode - dry run without key

- The language model was not called; the plans are samples
- Clicks go to the centre of the screen, not to a found button
- It reports success even when a step was skipped
- It prints 'completed successfully' even after an unknown step
- The text typed by the program comes straight from the model, with no question to the user first
