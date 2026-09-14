# LLM Scientific Ideation

Study materials for **Evidence-Grounded Scientific Ideation with LLMs in Public Health and Social Work**, covering 1,500 seed articles, 6,000 generated ideas, five domains and four workflows.

Study data updated 13 September 2026; supplementary index updated 14 September 2026.

This private repository contains the study code and disclosure materials. The original implementation is from the [Scientific_Ideation project](https://github.com/JinYuanLi0012/Scientific_Ideation), with contributor attribution retained.

## Download and use

Select **Code → Download ZIP**, extract the download, then run:

```bash
python unpack_release.py
python scripts/verify_release.py
```

Keep all eight `study_*.zip` files together. The first command extracts the study files; the second checks the data and reported results.

The package includes code, prompts, generated ideas, automated labels, bibliographic identifiers, 1,000 FINER ratings of 200 ideas, the completed 50-case future-alignment audit, the completed 100-case held-out/PICO audit, repeated-evaluation results and supplementary tables. Both reviewers' completed assessments are retained separately for each human audit. The future-alignment data include the two original questions and a separate joint sensitivity analysis.

Use the [supplementary material index](SUPPLEMENT_INDEX.md) to locate the submitted tables, corpus counts, audit details, complete FINER results and prompts. See **study_README.md** after extraction for analysis commands and methods. The protocol directory describes the completed human evaluations and confirmed expert procedures. Literature abstracts and original reviewer workbooks are not included.
