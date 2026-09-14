# Supplementary material index

The three manuscript appendices contain the methods and results used in the paper. This index locates the corresponding data, complete outputs and implementation details in the study package.

Download all eight `study_*.zip` parts and run `python unpack_release.py` as described in [README.md](README.md). Paths below refer to the extracted files. Existing numbered CSV filenames are retained so that analysis scripts continue to find their outputs; the first column gives the table number in the submitted appendix.

## Tables in Supplementary Appendix 3

| Table | Subject | Files after extraction |
|---|---|---|
| S1–S2 | Pooled held-out support and paired comparisons | `data/citation_gap_ideation/heldout_evaluations.jsonl.gz` and each `data/multitopic_runs/<domain>/heldout_evaluations.jsonl.gz`; `experiments/citation_gap_ideation/heldout_evidence.py` |
| S3–S4 | Alignment definitions and paired comparisons | `outputs/future_alignment_primary_2024plus_v2/workflow_rates.csv` and `pairwise_comparisons.csv`; the same directory includes `domain_rates.csv` |
| S5 | 50-pair human alignment audit | `data/human_audits/future_alignment_50.csv`; `results/human_audits/future_alignment_50/confirmation_rates.csv` and `interreviewer_agreement.csv` |
| S6 | 100-idea human held-out/PICO audit | `data/human_audits/heldout_pico_100_paired.csv`; `results/human_audits/heldout_pico_100/proportions.csv`, `interreviewer_agreement.csv` and `human_automated_agreement.csv` |
| S7 | Repeated automated evaluation | `data/evaluator_repeat/paired_labels.csv`; `results/evaluator_repeat/stability_summary.json` and `workflow_rate_comparison.csv` |
| S8 | Temporal-provenance sensitivity | `results/supplementary/s9_temporal_provenance_sensitivity.csv`, `s9_temporal_provenance_match_audit.csv` and `s9_temporal_provenance_summary.json` |
| S9 | Evidence-packet characteristics | `results/supplementary/s10_packet_characteristics.csv`, `s10_packet_record_detail.csv`, `s10_bm25_by_rank.csv` and `s10_packet_characteristics_summary.json` |
| S10 | FINER reliability | `results/supplementary/s11_icc_four_variants.csv` |
| S11 | All primary FINER contrasts and global tests | `results/supplementary/s12_complete_finer_contrasts.csv` and `s12_global_workflow_tests.csv` |
| S12 | FINER model diagnostics | `results/supplementary/s13_primary_model_diagnostics.csv`, `s13_composite_model_diagnostics.csv`, `s13_proportional_odds_diagnostics.csv`, `s13_ethics_sparse_category_diagnostic.csv` and `s13_workflow_by_domain_tests.csv` |
| S13 | Idea-level and presentation-order sensitivity | `results/supplementary/s14_idea_level_global_tests.csv`, `s14_idea_level_contrasts.csv`, `s14_idea_level_estimated_means.csv` and `s14_presentation_order_sensitivity.csv` |

The primary FINER file contains all 36 comparisons: six workflow contrasts for each of the five dimensions and the composite. For dimensions, use `odds_ratio`, `or_ci95_low` and `or_ci95_high`; for the composite, use the mean difference in `estimate` and its `ci95_low`/`ci95_high` interval. Both raw and Holm-adjusted P values are included.

## Additional supporting detail

| Material | Files after extraction |
|---|---|
| Domain-level corpus counts | `results/supplementary/corpus_counts.csv`; identifiers in `data/corpus_identifiers/` |
| Domain-level held-out support | `results/supplementary/heldout_support_by_domain.csv`; each domain run also contains `heldout_analysis_summary.json` and the individual evaluation records |
| Alignment combined with held-out support | All intersections and paired comparisons remain in `outputs/future_alignment_primary_2024plus_v2/`; temporal-provenance intersections remain in `results/supplementary/s9_temporal_provenance_sensitivity.csv` |
| Human alignment subgroups and response patterns | `results/human_audits/future_alignment_50/descriptive_by_domain_workflow_stratum.csv`, `human_automated_label_agreement.csv`, `q1_no_q2_yes_cases.csv`, `disagreements.csv` and `seed_cluster_bootstrap_sensitivity.csv` |
| Held-out audit classification metrics and disagreements | `results/human_audits/heldout_pico_100/classification_by_reviewer_reference.csv`, `disagreements.csv`, `workflow_domain_descriptive.csv`, `human_agreement_by_automated_category.csv` and `supporting_record_overlap.csv`; complete counts are in `summary.json` |
| Audit sampling, question wording and interval implementation | `protocol/human_evaluation/future_alignment_50_protocol.md`, `future_alignment_50_questions.csv` and `heldout_pico_100_protocol.md`; runnable interval calculations and resampling rules in `analysis/human_audits/` |
| Complete generation and evaluation prompts | `experiments/citation_gap_ideation/prompts.py`, `schemas.py`, `validation.py`, `config.py` and `llm.py`; `protocol/output_schemas.json` |
| Evaluation versions, request settings and retry counts | `protocol/evaluator_templates/`, `protocol/evaluation_version_rates.csv`; `results/supplementary/retry_processing_audit_summary.json`, `retry_reconstructed_resource_totals.csv`, `retry_final_state_completeness.csv` and `retry_generation_state_detail.csv`; each domain run retains its manifests |
| FINER written instructions and rating anchors | `protocol/human_evaluation/FINER_scoring_guide.csv`, `evaluator_instructions.csv` and `expert_procedures.md` |
| Raw FINER ratings and full statistical outputs | `results/finer/decoded_finer_ratings.csv`, the other files in `results/finer/`, and analysis scripts in `analysis/finer/` |
| BM25 reconstruction and lexical coverage terms | `results/supplementary/s10_bm25_reconstruction_audit.csv`; `analysis/source_audits/build_s9_s10_retry_audits.py` |
| Intermediate gap outputs and their scoring rules | `gap_evaluations.jsonl.gz` in each domain run; `experiments/citation_gap_ideation/prompts.py` and `validation.py` |

Corpus counts use domain-specific historical corpora and the primary later-study window of January 1, 2024 through July 17, 2026. A record can occur in more than one domain. The count and domain-support files summarize the retained corpus records and domain-specific held-out results.

`study_results.zip` contains `results/` and `outputs/`. `study_shared_data.zip` contains corpus identifiers, human-audit data, FINER sample ideas and paired repeat labels. Each `study_records_<domain>.zip` contains that domain's generation and evaluation records. `study_code_protocol.zip` contains scripts, prompts, protocols and documentation.

See `study_README.md` for analysis commands, source-text reconstruction and the scope of each human evaluation.
