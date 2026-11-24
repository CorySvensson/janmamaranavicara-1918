# Pass B: method

Janmamaraṇavicāra of Vāmadeva, KSTS XIX (Bombay 1918). Pass B made independently of pass A: nothing in `passA/` was opened, listed, searched or compared, and no pass A commit contents were viewed.

## Inputs and tools

- Only input: `source/scan.pdf`. No other edition, e-text, translation or web page was used. No OCR was run in this pass.
- Rendering: `tools/render.sh` to `passB/pages/` (100 dpi overview of pp. 1-50; 250 dpi for pp. 18-46). Contact sheets (ImageMagick `montage`) were used only to locate the text.
- `tools/strips_b.py` (pass B helper): cuts each 250-dpi page into four overlapping horizontal strips so every line could be read at a legible size.
- `tools/crop_b.sh` (pass B helper): 400-dpi crops (`pdftoppm -r 400 -x -y -W -H`) for small or doubtful letters. Every crop relied on is kept in `passB/crops/` and named in the unit's notes or uncertain entry.
- `tools/add_record.py` writes units; `tools/batch_b.py` (pass B helper) adds units in groups of five and commits each group.
- All page images were viewed with the Read tool and every letter was read by eye.

## Extent

- Text: scan pp. 20-44 (printed pp. 1-25). It opens on scan p. 20 with the invocation `ॐ नमः शिवायामृतवपुषे ।`, the title and author line, and the numbered opening verse 1. It ends on scan p. 43 with `समाप्तोऽयं जन्ममरणविचाराख्यो ग्रन्थः ॥` and on scan p. 44 with the colophon line `कृतिस्तत्रभवन्...वामदेवस्य ॥`.
- Pages opened: 1-50 at overview size; 15-19 and 44-48 to fix the boundaries; 20-44 read in full.
- Left out: the English prefatory note (to scan p. 15), the editor's Sanskrit benediction and Sanskrit bhūmikā (scan pp. 16-18), the blank p. 19, the running heads and page numbers, the printer's signature marks (२ on p. 28, ३ on p. 36, ४ on p. 44), the editor's three series verses with 'तिलकम् ॥' and the closing dedication `श्रीस्वात्मचिदमृतवपुःशंकरार्पणं भूयात् ॥` on scan p. 44 (I took these to be the editor's), and pp. 45 onward (blank, then the KSTS XX title).

## Conventions

- Devanagari as printed. Quotation marks ‘ ’ kept as printed. Avagraha ऽ, dash – and comma kept as printed.
- Line-break hyphens kept as '-' joined to the next line; hyphens printed inside a line are also kept (noted).
- One space between joined lines; one space before a daṇḍa that follows a word. Where the print sets a daṇḍa without a space, I put one in and said so in the notes.
- Verses: one unit per verse up to the double daṇḍa. Half-verses and quarter-verses quoted alone are their own verse units. A six-pāda verse (unit 77) is kept as one unit.
- Quoted prose definitions or śruti lines set off as indented blocks are kind "other".
- Prose: one unit per daṇḍa-ended sentence group. A lead-in ('तथा हि', 'उक्तं च', 'यथोक्तम्' and the like) that runs straight into a quotation without a daṇḍa is its own prose unit.
- Misprints are kept as printed, with a 'sic' note. Doubtful letters keep the best reading, with the alternative given in 'uncertain'.
- Footnotes: two editor's footnotes on scan p. 40 (printed p. 21), keyed by line ('पं० ९', 'पं० १९'). They are attached to units 179 and 185.
- The type's स / प्त and व / ब pairs were checked against certain examples on the same page, at 400 dpi where needed. In this type the e-sign with a reph (पूर्वे, सर्वे) prints with a dot-like tail. I read it as plain े, not as an anusvāra.

## Decisions and problems

- Unit 24 is a vernacular (Apabhraṃśa) verse, transcribed letter by letter.
- Corrections made on rechecking 400-dpi crops: unit 141 (विषय, not त्रिषय), unit 145 (श्रुतावुक्ताः), unit 187 (स्मराम्यहम्; the स्म ligature only looks as if it had ā), unit 159 (पूर्वे).
- Unit 191 has 'श्रीमतरहस्यतिलके' printed without द्. It is kept as printed with a note only, because I am not sure it is a misprint.

## Totals

- 218 units: 121 verse, 84 prose, 8 other, 3 heading, 2 colophon.
- Uncertain readings: 16 entries in 15 units (46, 51, 53, 72, 74, 77×2, 83, 85, 87, 96, 122, 185, 188, 204, 217).
- Sic notes: 6 (units 56, 61, 122, 161, 178, 216).
- Footnotes: 2 (units 179, 185).
- Crops kept: 52 files in `passB/crops/`.
- Times: session started 2026-11-24 13:27 EST; transcription finished 13:46 EST by the system clock.
