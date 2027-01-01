# MDRE replication package

This package lists the **97 primary studies** used in the article.

## Files

- `MDRE_97_studies.xlsx` — included studies, records outside the 97-study corpus, and descriptive counts
- `csv/included_studies.csv` — the 97 studies
- `csv/records_not_in_97.csv` — source rows that are not in the article corpus
- `csv/summary.csv` — corpus counts

## Corpus rule

A study is in the article corpus when it is in `data/source/MDRE_Papers.xlsx`, published from 2015 to 2025, and not categorised as a systematic review. That filter yields 97 studies:

- Foundation, 2015–2020: 59
- Growth, 2021–2023: 22
- Emerging AI/LLM, 2024–March 2025: 16
- Journal: 51
- Conference: 42

The earlier 20-study rule-check package is kept in `../replication_20/` and is not the article corpus.
