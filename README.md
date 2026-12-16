# Evidence-Grounded Scientific Ideation with LLMs in Public Health and Social Work

This repository accompanies a comparison of four ways to generate research ideas across five public health and social work domains. The study paired the four workflows on 300 seed selections per domain, yielding 6,000 ideas.

## Getting started

Select **Code → Download ZIP** and extract the download. Leave the eight `study_*.zip` archives together. From the repository directory, run the following commands with Python 3.11 or later.

```bash
python unpack_release.py
python scripts/verify_release.py
```

The first command unpacks the study files. The second checks the archived labels, ratings and reported counts. Both run offline using the Python standard library.

## Finding the materials

- The [supplementary index](SUPPLEMENT_INDEX.md) maps Tables S1–S13 to data files and analysis scripts.
- After extraction, open `study_README.md` for installation and analysis commands.
- The package includes the prompts, generated ideas, source identifiers, automated evaluations, 1,000 FINER ratings and two human audits covering 50 idea–study pairs and 100 ideas.
