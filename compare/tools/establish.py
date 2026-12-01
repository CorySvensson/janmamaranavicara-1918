#!/usr/bin/env python3
"""establish.py: build established/text.json from pass A's units (the unit division chosen in compare/CONVENTIONS.md),
applying every decision in compare/decisions.tsv and keeping the editor's footnotes.

Stops with an error if
  - any row of compare/differences.tsv has no decision, or a decision is 'unresolved';
  - a decided passA string is not found exactly once in its pass-A unit;
  - after applying, the established word stream still differs from pass A or pass B anywhere that is not
    explained by a decision (i.e. a difference left unapplied);
  - the two passes' footnotes differ in a way no f-row settles.
Run from the repository root. Relative paths only."""
import csv, json, os, re, sys, difflib

def die(msg):
    sys.exit('establish.py: ERROR: ' + msg)

def norm(s):
    return ' '.join(re.sub(r'\s*([।॥])\s*', r' \1 ', s or '').split())

def load(path):
    return sorted(json.load(open(path, encoding='utf-8')), key=lambda r: r['n'])

def words(units):
    return [w for r in units for w in norm(r['deva']).split()]

A, B = load('passA/text.json'), load('passB/text.json')
diffs = list(csv.DictReader(open('compare/differences.tsv', encoding='utf-8'), delimiter='\t'))
dec = {r['id']: r for r in csv.DictReader(open('compare/decisions.tsv', encoding='utf-8'), delimiter='\t')}

# 1. every difference decided, none unresolved
for d in diffs:
    r = dec.get(d['id'])
    if r is None:
        die(f"{d['id']} has no decision")
    if r['passA'] != d['passA'] or r['passB'] != d['passB']:
        die(f"{d['id']}: decision row does not match differences.tsv")
unres = [k for k, r in dec.items() if r['decision'].strip().lower().startswith('unresolved')]
if unres:
    die('unresolved decisions (leave for the human proofreader, do not guess): ' + ', '.join(unres))

def reading(r):
    d = r['decision'].strip()
    if d == 'A': return r['passA']
    if d == 'B': return r['passB']
    if d.startswith('other:'): return d[len('other:'):].strip()
    die(f"{r['id']}: bad decision '{d}'")

# 2. apply text decisions to pass A units
units = {r['n']: json.loads(json.dumps(r)) for r in A}
text_rows = [dec[d['id']] for d in diffs]
for r in text_rows:
    u = units.get(int(r['unit_A']))
    if u is None: die(f"{r['id']}: unit {r['unit_A']} not in pass A")
    if u['deva'].count(r['passA']) != 1:
        die(f"{r['id']}: passA string found {u['deva'].count(r['passA'])} times in unit {r['unit_A']}")
    new = reading(r)
    u['deva'] = u['deva'].replace(r['passA'], new)
    note = f"compare {r['id']}: page reads '{new}' (pass A '{r['passA']}', pass B '{r['passB']}'; decision {r['decision']}); {r['evidence']}"
    if re.search(r'\bsic\b', r['evidence']):
        note = f"sic: '{new}' as printed; " + note
    u['notes'] = list(u.get('notes') or []) + [note]
    u.setdefault('settled', []).append(r['id'])   # every decision taken on this unit

est = [units[k] for k in sorted(units)]

# 3. verify: every remaining difference from A or B is one a decision accounts for
def check_against(other, label, side):
    WE, WO = words(est), words(other)
    allowed = set()
    for r in text_rows:
        new = reading(r)
        old = r['passA'] if side == 'A' else r['passB']
        if new != old: allowed.add((' '.join(norm(new).split()), ' '.join(norm(old).split())))
    seen = set()
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, WE, WO, autojunk=False).get_opcodes():
        if op == 'equal': continue
        pair = (' '.join(WE[i1:i2]), ' '.join(WO[j1:j2]))
        if pair not in allowed:
            die(f"difference vs pass {label} not covered by any decision: established '{pair[0]}' / pass {label} '{pair[1]}'")
        seen.add(pair)
    missing = allowed - seen
    if missing:
        die(f'decisions not visible in the result vs pass {label}: {sorted(missing)}')
check_against(A, 'A', 'A')
check_against(B, 'B', 'B')

# 4. footnotes: compare passes, apply f-rows, keep them
fa = [(r['n'], f) for r in A for f in (r.get('footnotes') or [])]
fb = [(r['n'], f) for r in B for f in (r.get('footnotes') or [])]
if len(fa) != len(fb): die(f'footnote count differs: A {len(fa)}, B {len(fb)}')
frows = sorted((r for k, r in dec.items() if k.startswith('f')), key=lambda r: r['id'])
for (na, x), (nb, y) in zip(fa, fb):
    if x['marker'] != y['marker']: die(f'footnote marker differs: {x["marker"]} / {y["marker"]}')
    row = next((r for r in frows if int(r['unit_A']) == na), None)
    if x['text'] != y['text'] and row is None:
        die(f'footnote at A unit {na} differs between passes and no f-row settles it')
    if row is not None:
        if row['passA'] != x['text'] or row['passB'] != y['text'] or int(row['unit_B']) != nb:
            die(f"{row['id']}: f-row does not match the passes' footnotes")
        units[na]['footnotes'] = [{'marker': x['marker'], 'text': reading(row)}]
        units[na]['notes'] = list(units[na].get('notes') or []) + [f"compare {row['id']}: footnote settled ({row['decision']}); {row['evidence']}"]
nfoot = sum(len(u['footnotes']) for u in est)
if nfoot != len(fa): die('footnotes lost')

os.makedirs('established', exist_ok=True)
json.dump(est, open('established/text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open('established/text.json', 'a', encoding='utf-8').write('\n')
print(f'established/text.json: {len(est)} units (pass A division), {len(text_rows)} readings applied, {nfoot} footnotes')
