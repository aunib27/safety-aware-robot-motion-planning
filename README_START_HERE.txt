IEEE FULL PAPER — LOCKED SUBMITTED ABSTRACT + METHODOLOGY
=========================================================

Project scope: safety-aware reward shaping for SAC-based robot motion planning.

WHAT CHANGED FROM THE PREVIOUS FULL-PAPER DRAFT?
- Abstract is now EXACTLY the last 241-word version the user approved in chat
  (see SOURCE_APPROVED_Abstract_2026_11_07.txt).
- Methodology has been restored from the actual source LaTeX of the user's
  submitted 1-page PDF (see SOURCE_SUBMITTED_Methodology_2026_11_07.tex).
  The full section in sections/03_methodology.tex is byte-for-byte identical.
- The robot/workflow figures are in the NEW sections/03b_figures_and_settings.tex,
  without changing any Methodology wording.
- The settings table appears under Experimental Design, not in the locked text.
- Previously drafted Introduction, Related Work, Experimental Design,
  Results, Discussion, Conclusion and five original vector figures remain.
- SAC and Stable-Baselines3 references are first and second in the bibliography,
  preserving the original Methodology's [1] and [2] citations.

SUBMITTED-SOURCE NOTE
The 1-page Methodology PDF and the approved text of the abstract are different
sources. The submitted Abstract was not provided as a final PDF in this turn;
therefore the last explicitly approved 241-word chat version is the locked source.
If the actual submitted abstract is different, update only the abstract from
that actual submitted artifact before submission.

AUTHOR HEADER NOTE
The author names/emails were transcribed from the submitted Methodology PDF,
while obvious spacing and the spelling of the institution were corrected.
Please check both addresses and affiliation before final submission.

HOW TO OPEN IN OVERLEAF
1. Overleaf -> New Project -> Upload Project
2. Upload the ZIP archive
3. Open main.tex (should be recognized as the main document)
4. Recompile (pdfLaTeX)
5. Edit ONLY sections that are not locked, unless a factual correction is required.

FILE MAP
- main.tex: title, author header, LOCKED abstract and keywords, section inputs
- sections/03_methodology.tex: LOCKED original submitted methodology
- sections/03b_figures_and_settings.tex: supplementary figures for full paper
- sections/01,02,04,05,06,07: additional full-paper writing
- sections/08_references.tex: bibliography as used by main.tex
- figures/: vector figures
- source_data/: existing verified summary files
- SOURCE_APPROVED_Abstract_2026_11_07.txt: exact text reference
- SOURCE_SUBMITTED_Methodology_2026_11_07.tex: original source reference

SCIENCE LIMITATIONS
Original results use 5 dynamic fine-tuning seeds sharing one pretrained
checkpoint. Step 20 is a single-seed exploratory ablation with development
scenarios; the two types of uncertainty are not interchangeable.
