# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

Entry for the make.fun bounty [u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

## Run

```
node main.ts
```

Writes one deadpan museum wall card to `/output/entry.txt`.

## Entrypoint

- The repository root carries exactly one entrypoint, `main.ts`.
- `main.py` was removed after the entrypoint check flagged both files at the root.
- The entry runs only Node.js 22 built-in modules (`node:fs`) and needs no network.

## Determinism

Running `node main.ts` twice produces byte-identical output.
