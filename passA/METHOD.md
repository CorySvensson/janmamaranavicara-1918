# Pass A method

- Start: 2026-11-24 18:11 UTC
- Input: source/scan.pdf only (no other edition, e-text, translation or web page opened).
- Tools: tools/render.sh (pdftoppm, 300 dpi grayscale); ImageMagick to split each page into overlapping top/bottom halves for viewing; high-resolution crops (pdftoppm -r 400 -x -y -W -H) saved in passA/crops/ where a reading depended on them. No OCR text was used for the transcription.
- Scope located by viewing low-resolution page images: scan p. 19 blank; text begins scan p. 20 (printed p. 1, number not printed) and ends scan p. 44 (printed p. 25).

## Conventions
- Devanagari exactly as printed; line-break hyphens kept as '-' joined to the next line; lines joined with single spaces; one space before a daṇḍa after a word; dashes closed up as printed.
- Prose: one unit per sentence-group ending in a daṇḍa. Verse: one unit per verse ending in a double daṇḍa or number. Quoted verses inside prose are separate 'verse' units with printed_number null.
- Quotation marks (‘ ’) kept as printed.

## Decision log
- Units printed as one block (several verses inside one pair of quotation marks) are split one verse per unit; the opening ‘ stays on the first verse and the closing ’ on the last.
- Introductory phrases ending without a daṇḍa before a quotation ('तथा च', 'उक्तं च ...') are their own prose unit, noted "no daṇḍa printed".
- Where the printer set a daṇḍa closed up to the word, it is normalised to one space before the daṇḍa and a note is added.
- Running heads, page numbers and signature marks are not transcribed as text; they are recorded in notes.
- Footnotes: the editor keys them by line number ('पं० ९'), with no marker in the text; the marker field records the line reference as printed and the note is attached to the unit containing that line.
- The ligature प्त in this fount closely resembles स; where context needs प्त the reading is given as प्त and the alternative listed in "uncertain". Likewise व/ब (no inner stroke visible) is listed where it matters.

## Scope and omissions
- Scan p. 19 is blank; scan p. 20 (printed p. 1, no number printed) opens with the invocation 'ॐ नमः शिवायामृतवपुषे ।' and the title heading; the text runs to scan p. 43 (printed p. 24), ending with 'समाप्तोऽयं जन्ममरणविचाराख्यो ग्रन्थः ॥'.
- Scan p. 44 (printed p. 25) has one more colophon line ('कृतिस्तत्रभवन्...वामदेवस्य ॥'), transcribed as unit 259. The rest of that page (three numbered verses about the series and its patron, marked 'तिलकम् ॥', and a dedication line 'श्रीस्वात्मचिदमृत...भूयात् ॥') is the series' closing matter, not the author's, and is NOT transcribed. Scan p. 45 is blank; scan p. 46 is the English title of the next volume.
- The editor's preface and front matter before scan p. 20 were not transcribed.

## Decision log
- Unit 28: page 5 opens 'तथा' with no 'इति' after the quotation that ends p. 4; recorded as printed.
- Unit 29: vernacular (Apabhraṃśa-type) verse transcribed letter by letter from a 400 dpi crop.
- Unit 67: 'मांसेन' recorded with a sic note (expected 'मासेन').
- Unit 73: 'वुद्बुदं' kept with व as printed (the prose above has 'बुद्बुदम्').
- Unit 154: the gloss sentence runs over the page break into p. 17 and ends at 'तात्पर्यम् ।'.
- Unit 160: an abbreviated re-quotation printed with a row of dots; dots recorded as '..........'.
- Unit 211 and 219 carry the only two footnotes in the text (p. 21, lines 9 and 19).

## What went wrong
- The first 300 dpi render of all pages ran longer than the shell timeout and finished in the background; no effect on output.
- One mistaken draft of unit 28 (an 'इति ।' unit) was prepared but never written; the record written is the corrected one.
- A first footnote crop on scan p. 40 was taken at the wrong offset (blank); it was re-taken and the blank crop overwritten.

## Totals
- 259 units: 131 prose, 123 verse, 3 heading, 2 colophon; scan pp. 20-44 (printed 1-25).
- 38 "uncertain" entries; 1 sic note; 2 footnotes; 48 crops in passA/crops/.
- End: 2026-11-24 18:27 UTC (system clock).
