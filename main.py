#!/usr/bin/env node
import { writeFileSync, mkdirSync } from 'node:fs';

const text = 'This device, recovered from a domestic shrine, is a single-use acoustic alarm: a plastic horn, 11 centimeters long, which a household member would squeeze by the bulb at its base to emit a shrill tone whenever a door was left open, a kettle forgotten, or a child called home for dinner.';

mkdirSync('/output', { recursive: true });
writeFileSync('/output/entry.txt', text + '\n');
# rev 3
