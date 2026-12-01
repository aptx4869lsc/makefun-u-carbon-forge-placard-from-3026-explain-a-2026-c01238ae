#!/usr/bin/env node
import { writeFileSync, mkdirSync } from 'node:fs';

const text = 'This beige plastic kettle, its handle worn smooth by a thousand hurried mornings, heated water for tea: a household member filled it from the tap, clicked it onto its base, and walked away until it screamed, leaving the water too hot for the delicate leaves it was meant to serve.';

mkdirSync('/output', { recursive: true });
writeFileSync('/output/entry.txt', text + '\n');
// rev 14: sole entrypoint (main.py removed), unchanged Node 22 script
