# LLM Scientific Ideation

Study materials for **Evidence-Grounded Scientific Ideation with LLMs in Public Health and Social Work**: 1,500 seed articles, 6,000 generated ideas, five public-health/social-work domains, and four matched workflows.

This private repository is a curated study-only release from the original [Scientific_Ideation project](https://github.com/JinYuanLi0012/Scientific_Ideation). Original study implementation and contributor attribution are preserved; this copy does not claim sole authorship or import unrelated experiments. No new public reuse license is applied.

## Download and extract

Download this repository as ZIP from **Code → Download ZIP**, extract it, then run in that folder:

```bash
python unpack_release.py
python scripts/verify_release.py
```

The eight `study_*.zip` archives are parts of one release. `unpack_release.py` checks their SHA-256 hashes and safely extracts every part into the same directory. Keep all archive parts together. Read **study_README.md** after extraction for the full data dictionary, commands, evaluation history and reproduction limits.

Included: complete code/prompts/schemas; all generated ideas and automated labels; source/candidate identifiers; 200 sampled ideas and 1,000 anonymous FINER ratings; completed 50-case future-alignment audit; paired repeat-evaluator labels; and complete supplementary result tables. Literature abstracts, copyrighted PDFs, reviewer identities/notes, credentials and unrelated studies are excluded.

The 100-case held-out evidence/PICO human audit is incomplete. Its current forms do not directly verify original source identifiers or quotations. No completed retrieval-recall audit is included. Expert-procedure and ethics statements require author confirmation. Original and revised future-evaluation procedures differ, and repeat runs had different recovery token allowances. These limitations are documented in the detailed README and protocol files. A private GitHub link does not itself provide anonymous reviewer access.
