# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

```bash
python3 tasks.py list
python3 tasks.py add "Buy groceries" [low|medium|high]
python3 tasks.py edit 1 "Buy groceries and milk"
python3 tasks.py toggle 1
python3 tasks.py priority 1 high
python3 tasks.py delete 1
python3 tasks.py suggest
```

## Architecture

Single-file CLI app (`tasks.py`). Tasks are persisted to `tasks.json` in the working directory as a list of `{"title": string, "done": bool, "priority": 1|2|3}` objects. All commands load the full list, mutate it in memory, and write it back. `list` sorts by priority descending (high first); priority defaults to `medium` (2) if omitted.
