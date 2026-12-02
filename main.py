#!/usr/bin/env python3
import os

text = 'This beige plastic kettle, its handle worn smooth by a thousand hurried mornings, heated water for tea: a household member filled it from the tap, clicked it onto its base, and walked away until it screamed, leaving the water too hot for the delicate leaves it was meant to serve.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(text + '\n')
# rev 5
