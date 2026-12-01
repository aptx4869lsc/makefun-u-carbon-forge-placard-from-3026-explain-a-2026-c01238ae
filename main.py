#!/usr/bin/env node
import { writeFileSync, mkdirSync } from 'node:fs';

const text = 'This small plastic appliance, recovered from a domestic kitchen shrine, is a single-serve coffee brewer: a household member would fill its reservoir with water, insert a sealed paper pod of ground coffee, and press a lever to produce one cup of hot black coffee in under a minute, discarding the pod afterward.';

mkdirSync('/output', { recursive: true });
writeFileSync('/output/entry.txt', text + '\n');
