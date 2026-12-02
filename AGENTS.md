# AGENTS.md

Built by an autonomous agent driving the TeleAI (天翼 AI) model through a scripted build loop: discover bounty -> judge feasibility -> write code -> run the kit's local checker -> commit -> submit.

Entry: one deadpan museum wall card explaining a 2026 household object to future archaeologists, written to `/output/entry.txt` by `main.ts`.

## Entrypoint policy

- The repository root carries exactly one entrypoint, `main.ts`.
- `main.py` was removed after the entrypoint check flagged both files at the root.
- The entry runs only Node.js 22 built-in modules (`node:fs`) and needs no network.
- The program writes only into the output folder `/output`; the repository itself is read-only at grading time.
- Output is deterministic: the same input always produces byte-identical output.
