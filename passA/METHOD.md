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
