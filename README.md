# Screen Assistant

Turns a written request into steps on the computer.

<!-- demo:start -->
[![Watch the demo of Screen Assistant](https://sreechakra180.github.io/project-videos/screen-automation/thumb.jpg)](https://sreechakra180.github.io/project-videos/screen-automation/)

**[Watch the video](https://sreechakra180.github.io/project-videos/screen-automation/)** (2:54, AI voice) · [Google Drive](https://drive.google.com/file/d/1YHpIhY3T_ifwEM8_JC8ryWYras6GIcBK/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/screen-automation/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Demo mode - dry run without key
<!-- demo:end -->

## The problem

Simple computer tasks need many clicks. Here a language model writes the plan, and the program carries it out.

## What it does

- Plan as a list of steps
- Opens programs, types, searches
- Skips actions it does not know
- Dry run without any risk

## How it works

```mermaid
flowchart LR
    n00["Request<br/>In plain words"]
    n10["Language model<br/>Writes a JSON plan"]
    n20["Check<br/>Only known actions"]
    n30["Computer<br/>Mouse and keyboard"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

| Part | Where | What it does |
|---|---|---|
| Assistant | `test4.py` | Plan and actions |
| Dry run | `dry_run.py` | Shows the steps without doing them |

## Design decisions

- A fixed list of actions limits what the model can do

## Run it

```
pip install groq pyautogui python-dotenv
python dry_run.py
```

## Built with

Python, Groq, PyAutoGUI

## Known limits

- The language model was not called; the plans are samples
- Clicks go to the centre of the screen, not to a found button
- It reports success even when a step was skipped
