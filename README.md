# MDRE systematic review references

Replication package for:

**Model-Driven Reverse Engineering for Software Migration and Modernization: A Systematic Literature Review (2015–2025)**

## Main files

- `MDRE_replication_rules.xlsx` — included studies, excluded records, screening audit, coding rules, and search strings
- `csv/` — the same main tables as CSV

## Current included set

- Source extraction rows: 150
- Former manuscript filter: 97
- Included studies after the rule check: 20

A study is included only when it is primary MDRE or architecture-recovery research, peer-reviewed, published from January 2015 to March 2025, and confirmed by bibliographic metadata.

## Sheets in `MDRE_replication_rules.xlsx`

| Sheet | Content |
|-------|---------|
| README | How to read the file |
| Summary | Counts and unfinished checks |
| Eligibility_rules | Inclusion and exclusion rules |
| Included_studies | The 20 retained studies with verified metadata |
| Decision_counts | Decision frequencies |
| Descriptive_counts | Counts computed only from the included studies |
| Screening_audit | All 150 source rows with the decision |
| Excluded_records | Rows not included, with the reason |
| Related_reviews | Prior reviews kept for related work only |
| Coding_dictionary | Publication type, automation, evaluation, tools, relevance |
| QA_rubric | Full-text quality criteria |
| QA_pending | Blank score sheet; full-text assessment is not done |
| Search_strings | Original concepts and the revised validation string |
| Search_hits | Per-database hits marked not recorded |

## Rules applied

- Secondary reviews, standards, and background sources are not primary studies.
- Preprints are not treated as peer-reviewed.
- Wrong DOIs are corrected only when the replacement record matches the study.
- Unconfirmed records, including IDs 21 and 103, are excluded rather than guessed.
- Search-hit counts, full-text quality scores, technique frequencies, and challenge frequencies are not invented.

Per-database search-hit counts from the original searches were not retained and are marked as not recorded.

Earlier extraction and chart files are kept in `archive/`.
