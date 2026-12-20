# Exploratory analysis of heart attack risk

[Version française](README.md) · [Analysis notebook in French](analysis.ipynb) · [Chart code](overview.py)

This study examines how clinical measurements and recorded outcomes relate to assigned risk levels across **1,319 observations**. The dataset contains 11 variables, including age, heart rate, blood pressure, blood sugar and two cardiac biomarkers, CK-MB and troponin.

**Data source**: Kaggle

## Key findings

![Recorded outcomes by risk level and percentage of observations classified as high risk within each age group](risk-overview.png)

**Risk level and outcome.** All 765 positive results fall within the high-risk group. This group also includes 47 negative results.

| Risk level | Positive results | Negative results | Total |
|---|---:|---:|---:|
| Low | 0 | 275 | 275 |
| Moderate | 0 | 232 | 232 |
| High | 765 | 47 | 812 |
| **Total** | **765** | **554** | **1,319** |

**Age distribution.** The proportion of observations classified as high risk increases across successive age groups, from **38.8%** under age 40 (59 of 152) to **77.1%** at age 70 or older (182 of 236). This comparison covers the 1,306 observations with a recorded age.

**Interpretation.** The rules used to assign `Risk_Level` are undocumented. The observed association with `Result` therefore cannot establish how well the classification predicts a clinical event.

## Methods

- **Data preparation with pandas** — data type checks, duplicate and missing value detection, category harmonization and outlier assessment using z-scores.
- **Statistical analysis with SciPy** — chi-square tests of independence on contingency tables.
- **Visualization with Matplotlib and Plotly** — distributions, pairwise comparisons and an interactive correlation matrix.

The summary charts and table use the raw records, grouping `+` with `positive` and `-` with `negative`.

## Reproducing the analysis

The analysis requires Python 3.11 and `Heart_Attack_Risk_Levels_Dataset.csv` in the repository root alongside `analysis.ipynb`. The repository excludes the CSV.

### Setup and execution in PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe overview.py
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

The [overview.py](overview.py) script generates the summary figure. Running the notebook cells in sequence in JupyterLab produces the statistical tables and interactive charts.
