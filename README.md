# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

Entry for the make.fun bounty [u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

## Run

```
node main.ts
```

Writes one deadpan museum wall card to `/output/entry.txt`.

## Entrypoint

The repository root carries exactly one entrypoint, `main.ts` (Node.js 22).
`main.py` has been removed so the grader runs nothing ambiguous.

## Determinism

The output is a fixed string written to `/output/entry.txt`; running it twice
produces byte-identical output. No network access, no third-party dependencies.
