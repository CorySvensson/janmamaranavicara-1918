# Janmamaraṇavicāra of Bhaṭṭa Vāmadeva: the 1918 Kashmir Series print, transcribed letter by letter from the page images

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

> न जायते म्रियते वा विपश्चिन् नायं कुतश्चिन् न बभूव कश्चित् ।\
> अजो नित्यः शाश्वतोऽयं पुराणो न हन्यते हन्यमाने शरीरे ॥
>
> na jāyate mriyate vā vipaścin nāyaṃ kutaścin na babhūva kaścit |\
> ajo nityaḥ śāśvato 'yaṃ purāṇo na hanyate hanyamāne śarīre ||
>
> *The knowing self is not born and does not die. It came from nowhere and became no one. Unborn, eternal, everlasting, ancient, it is not slain when the body is slain.*

> *These editions are dedicated to Śiva and Śakti, who answered me in a time of need when all I had to offer was a plea for help. To the sages who first taught these words, the gurus who passed them on, the scribes who copied them leaf by leaf, and the families, temples and libraries who kept them safe over the centuries, so that we may read them today. To my family, who gave me the time and space to do this work. And to those who have passed from this life into the next: not lost, only gone on ahead.*
>
> *May all who read them find the same grace.*

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the Janmamaraṇavicāra of Bhaṭṭa Vāmadeva, as printed in Kashmir Series of Texts and Studies XIX (Srinagar, printed at Bombay, 1918), edited by Mukunda Rāma Śāstrī (1860-1921, per the Deutsche Nationalbibliothek authority record GND 1130592227; the title page spells the name Mukund Rām Shāstrī). The print is in the public domain.

It records what is printed: misprints are kept and marked *sic* in the notes with the expected form; the editor's two footnotes (readings of a manuscript he calls क० पु०, "the Ka manuscript") are kept in `established/text.json`, and a vernacular verse (unit 29, scan p. 24; Apabhraṃśa or a related vernacular, not checked by a specialist) is kept as printed. It is not a translation and not a critical edition.

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`, fixed before the first transcription commit).

## Files
- `release/`: the established text in Devanagari and IAST (plain text, one unit per line). Hyphens: as printed, including hyphens at line ends inside a word (for example अव-लम्बमानो), so a word search may need to ignore '-'; the print's dash is written –.
- `established/text.json`: every unit with its scan page, printed page, notes, *sic* flags and the decisions that settled it.
- `passA/`, `passB/`: the two independent transcriptions (they divided the text into units differently; the established text follows pass A's division, see `compare/CONVENTIONS.md`), each with its method and the page crops it used.
- `compare/`: the machine comparison of the two passes (`differences.tsv`, `boundaries.tsv`), every difference settled from the page image (`decisions.tsv`, crops in `compare/crops/`), the conventions (`CONVENTIONS.md`), a cross-check that used an outside e-text only to point at places worth re-reading (`CROSSCHECK.md`, `crosscheck_decisions.tsv`), and the scripts (`compare/tools/`).
- `source/SHA256.txt`: the fingerprint of the scan used (Internet Archive scan SP_4070, binding KSTS XIX, XX and XXIV). The scan itself is not stored here.

## How to check any unit yourself
1. Download the scan from the Internet Archive and compare its SHA-256 with `source/SHA256.txt`.
2. Look up the unit in `established/text.json`; open the scan page given in `scan_page` and read it against our text.
3. To rebuild from the two passes, run from the repository root, in order: `python3 compare/diff_passes.py`, `python3 compare/tools/establish.py`, `python3 compare/tools/apply_crosscheck.py`, `python3 compare/tools/export_text.py`.

## Limits
- Both passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural: an outside human proofreader is the condition for version 1.0.
- The comparison found two readings and one rendering where both passes were wrong, and the cross-check one more (a dropped repha) (`compare/CROSSCHECK.md`). They are fixed, with crops. Units 113 (a stacked letter read as व, probably a misprint for प), 129 and 188 are flagged for the proofreader.
- A machine OCR comparison (Surya, an open-source OCR program) was used only to point to unexpected letters, which were then re-read on the page; see `CHANGELOG.md`.
- Third-party e-text readings are not reproduced; only our own decisions are recorded.

## Report a correction
Give the unit number and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1918 print itself is public domain.

**How to credit** (the attribution requested under CC BY 4.0): "Transcription: Cory Svensson, Akṣara Editions (https://github.com/CorySvensson/janmamaranavicara-1918), CC BY 4.0". How to cite in scholarship: `CITATION.cff`.
