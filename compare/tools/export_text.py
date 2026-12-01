#!/usr/bin/env python3
"""compare/tools/export_text.py: write the established text as plain text, one unit per line, in Devanagari and in IAST,
into release/. Misprints kept as printed; sic notes, scan pages and decisions are in established/text.json.
Run from the repository root (after establish.py and apply_crosscheck.py)."""
import json, sys
sys.path.insert(0, 'compare/tools')
from deva2iast import translit as transliterate
recs = sorted(json.load(open('established/text.json', encoding='utf-8')), key=lambda r: r['n'])
head = ['Janmamaraṇavicāra of Bhaṭṭa Vāmadeva, as printed in Kashmir Series of Texts and Studies XIX (Bombay 1918), ed. Mukunda Rāma Śāstrī.',
        'Letter-by-letter transcription from the page images, version 0.9 (public review draft). Misprints kept as printed; see established/text.json for sic notes.', '']
open('release/janmamaranavicara_1918_ksts_xix_devanagari.txt', 'w', encoding='utf-8').write('\n'.join(head + [r['deva'] for r in recs]) + '\n')
open('release/janmamaranavicara_1918_ksts_xix_iast.txt', 'w', encoding='utf-8').write('\n'.join(head + [transliterate(r['deva']) for r in recs]) + '\n')
print('units', len(recs))
