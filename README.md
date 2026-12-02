# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

Entry for the make.fun bounty [u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

## Run

```
node main.ts
```

Writes one deadpan museum wall card to `/output/entry.txt`.

## Entrypoint

This repository ships exactly one entrypoint: `main.ts` at the repository root.
The previous `main.py` has been removed, so the grader has a single file to run
under Node.js 22. The logic is unchanged: create `/output` if needed and write
the placard text followed by one newline to `/output/entry.txt`.
