FULL PAPER OVERLEAF - HOW TO USE

1. Overleaf > New Project > Upload Project > upload the ZIP that accompanies this README.
2. Open main.tex; edit author names, institution, and INSERT VERIFIED EMAILS.
   The current author line was carried forward from the uploaded methodology PDF,
   but EMAILS WERE NOT GUESSED; do not submit before replacing the placeholder.
3. Sections live in sections/01_introduction.tex through sections/07_conclusion.tex.
4. figures/ has five original vector figures generated from your environment
   specification and audited experiment CSVs. Fig. 1 is explicitly a SCHEMATIC.
5. Citations compile directly from sections/08_references.tex. references.bib is included as an editable bibliography backup.
6. Click Recompile (pdfLaTeX). Download PDF.

CONTENT AUDIT NOTES
- Main study: 5 dynamic fine-tuning seeds (shared 100K reaching checkpoint),
  100 matched scenarios per seed per policy. Not 5 independent pretrainings.
- OOD fast/reversal: exploratory selected motion shifts, same 5 models.
- Step 20: separate one-seed 150K dynamic pilot, 400 DEVELOPMENT scenarios;
  bootstrap intervals are scenario-only, not robustness confirmation.
- Do not compare Step20 success numbers as a direct 50K-to-150K causal gain.
- Do not state physical safety guarantees or IEEE safety standard compliance.
- Review the near-miss metric definition against the evaluation helper source.
- This is a working FULL-PAPER DRAFT, not a substitute for author factual review.
- Aim at IEEE conference template; actual page limit depends on course/venue.
- The illustrated arm pose is schematic, not an observed rollout from a model.

SOURCE DATA USED
/mnt/data/final_methodology_review/final_results_table.csv
/mnt/data/final_methodology_review/paired_seed_confidence_intervals.csv
/mnt/data/final_training_audit_2026/METHODOLOGY_AND_TRAINING_AUDIT.md
/mnt/data/step20_audit/computed_model_summary.csv
/mnt/data/step20_audit/paired_transition_tests.csv
/mnt/data/step20_audit/STEP20_PAIRED_FACTORIAL_AUDIT.md
Your uploaded Yan et al. (2025) paper was used as literature reference.
