---
id: 7
title: Refactor CLI to Continuous Menu Loop
stage: refactor
date: 2026-01-02
surface: agent
model: gemini-cli
feature: phase1-console
branch: ""
user: ""
command: ""The current CLI implementation closes after every command, which wipes the in-memory storage.Please refactor src/cli.py to use a continuous while True loop. The app should stay open, show a menu (1. Add, 2. List, etc.), and only close when I select 'Exit'. This way, I can see the tasks I add.""
labels: ["refactor", "UX"]
links:
  spec: "specs/phase1-console/spec.md"
  ticket: ""
  adr: ""
  pr: ""
files:
- "src/cli/main.py"
tests:
[]
---

## Prompt

"The current CLI implementation closes after every command, which wipes the in-memory storage.Please refactor src/cli.py to use a continuous while True loop. The app should stay open, show a menu (1. Add, 2. List, etc.), and only close when I select 'Exit'. This way, I can see the tasks I add."

## Response snapshot

I have refactored `src/cli/main.py` to use a continuous menu loop. You can test it by running `python main.py` and interacting with the menu.

## Outcome

- ✅ Impact: Improved the user experience of the CLI by providing a continuous interactive menu, allowing the in-memory state to persist across multiple commands within a single session.
- 🧪 Tests: Manual interactive testing is required.
- 📁 Files: `src/cli/main.py` was refactored.
- 🔁 Next prompts: Awaiting user confirmation and feedback on the refactored CLI.
- 🧠 Reflection: The refactoring involved replacing `argparse` with a `while True` loop and menu-driven input handling. Interactive testing is crucial to verify the continuous flow and state persistence.
