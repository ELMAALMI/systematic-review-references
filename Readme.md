# MDRE SLR — Chart Generation Scripts

Visualisation scripts for the systematic literature review:

> **Model-Driven Reverse Engineering for Software Migration and Modernization:
> A Systematic Literature Review (2015–2025)**
>
> Authors: Billal El Maalmi, Mohamed Lahmer

## Overview

These scripts generate all 10 figures used in the PRISMA-compliant SLR paper from an
annotated Excel dataset of 150 primary studies (1,247 candidates screened across IEEE
Xplore, ACM DL, Scopus, Web of Science, and Google Scholar).

## Requirements

- Python 3.12+
- Dependencies:

```
pip install pandas matplotlib seaborn openpyxl numpy
```

## Data file

Place the Excel workbook in the `scripts/` directory (or pass its path via `--data`):

```
MDRE_SLR_150_Papers.xlsx   ← sheet name must be "SLR Papers"
```

## Usage

```bash
# Default: reads MDRE_SLR_150_Papers.xlsx, writes to figures/
python generate_charts.py

# Custom paths / resolution
python generate_charts.py --data path/to/data.xlsx --out my_figures/ --dpi 300
```

### CLI options

| Flag     | Default                    | Description                        |
|----------|----------------------------|------------------------------------|
| `--data` | `MDRE_SLR_150_Papers.xlsx` | Path to the annotated Excel file   |
| `--out`  | `figures/`                 | Output directory for PNG files     |
| `--dpi`  | `150`                      | Image resolution (use 300 for print) |

## Generated figures

| File | Description |
|------|-------------|
| `fig01_prisma_flow_diagram.png` | PRISMA 2020 four-phase flow diagram (Identification → Screening → Eligibility → Included) |
| `fig02_publications_per_year.png` | Annual distribution of primary studies, colour-coded by phase (Foundation / Growth / AI-driven) |
| `fig03_categories.png` | Horizontal bar chart of studies by thematic category |
| `fig04_approach_heatmap.png` | Heatmap of top MDE approach adoption across four time periods |
| `fig05_automation_over_time.png` | Stacked bar showing automation level (Fully Automated / Semi / Manual) per year |
| `fig06_ai_llm_trend.png` | Dual-panel: AI/LLM vs traditional MDRE counts + percentage growth trend |
| `fig07_target_technologies.png` | Top 12 target technologies by study count |
| `fig08_evaluation_methods.png` | Distribution of the top 10 evaluation methods |
| `fig09_publication_type.png` | Publication venue type (Journal / Conference / Book / Workshop) over time |
| `fig10_relevance_assessment.png` | Study relevance quality assessment (High / Medium / Low) |

## Project structure

```
scripts/
├── generate_charts.py   # main visualisation script
├── main.py              # entry-point alias
├── MDRE_SLR_150_Papers.xlsx
├── pyproject.toml
└── Readme               # this file
```

Output PNGs are written to `figures/` by default (created automatically if absent).
