# Comparison conventions (pass A vs pass B, KSTS XIX Janmamaraṇavicāra)

## Unit division: pass A is followed

Rule, taken from how the 1918 page sets the text:

1. **A quotation set off by the printer is its own unit.** Quoted verses and quoted prose that begin on a new, indented line form a typographic block; that block is one unit per verse (ending at a double daṇḍa or a verse number), and a quoted prose block is one unit.
2. **Flush-left prose ends a unit at every daṇḍa.** A short sentence such as 'इति ।' is a unit by itself even when the next words share its line.
3. **A lead-in that runs into a set-off quotation without a daṇḍa** ('तथा च आहुः', 'यथोक्तम्', 'तथा चोक्तं सौश्रुते', '... निरुक्तिकृतापि') is its own prose unit, because the page breaks the line there and starts the quotation on a new indented line.
4. **Prose that resumes after a set-off quotation** (for example 'इत्याद्युपक्रम्य उक्तः ।' on p. 29) starts a new unit, because the page resumes it flush-left on a new line.

This is pass A's division (259 units). Every one of pass B's 218 unit ends is also a unit end in pass A (boundaries.tsv lists only A_only rows). The 41 extra ends in pass A are 38 daṇḍas (rule 2) and 3 points where the page sets a quotation off as a block (p. 27 after 'सौश्रुते'; p. 29 before and after the quotation ‘उक्तपार्थिवान् ... पितृतः’) (rules 3 and 4). These were checked against the page images (compare/pages, not committed).

## Readings
- Each difference is settled from the page image alone, by a 600-dpi crop (upsampled from a 96-ppi scan; `compare/tools/crop.sh`, coordinates in 150-dpi pixels), compared with certain examples of the same letters, usually from the same page. Crops are in `compare/crops/` (dNNN = the reading; cmp_* = comparison letters; *_zoom/*_side = enlargements or side-by-side sheets made from those crops).
- Misprints are kept as printed. 'sic' in the evidence column means the printed form is not the expected Sanskrit; establish.py writes a sic note to the unit.
- Letter tests used in this fount: व has one flat oval counter; ब has a diagonal inner stroke with a small lower-left counter. Half-त (त्व, त्य) is a short curve; त्त (in त्त्व) hangs from the headline with a long tail. ल्लू shows two stacked C-curves; लू one C-curve with ू from its right hook. An anusvāra is a free round dot; repha + e-sign are joined strokes.

## Footnotes
Two editor's footnotes on scan p. 40, keyed by text line ('पं० ९', 'पं० १९'). The key is kept in the `marker` field and the note text starts after it (pass B's form). Each is attached to the unit that contains that text line.
