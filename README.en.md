# Exploratory analysis of heart attack risk

[Version française](README.md) · [Analysis notebook in French](analysis.ipynb)

This study examines how clinical measurements and recorded outcomes relate to assigned risk levels across **1,319 observations**. The dataset contains 11 variables, including age, heart rate, blood pressure, blood sugar and two cardiac biomarkers, CK-MB and troponin.

**Data source**: Kaggle

## Key findings

### Correlations between clinical variables

![Correlation matrix for the seven numerical variables](correlation.png)

Systolic and diastolic blood pressure show the strongest linear correlation in the matrix (**r = 0.59**). The correlation between age and troponin is weaker (**r = 0.19**).

### Age distribution

![Histogram of age after data cleaning](age.png)

The histogram shows the age distribution after data cleaning. The most frequent age interval is around 60 years.

## Methods

- **Data preparation with pandas** — data type checks, duplicate and missing value detection, category harmonization and outlier assessment using z-scores.
- **Statistical analysis with SciPy** — chi-square tests of independence on contingency tables.
- **Visualization with Matplotlib and Plotly** — distributions, pairwise comparisons and an interactive correlation matrix.

## Reproducing the analysis

The analysis requires Python 3.11 and `Heart_Attack_Risk_Levels_Dataset.csv` in the repository root alongside `analysis.ipynb`. The repository excludes the CSV.

### Setup and execution in PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

Running the notebook cells in sequence in JupyterLab produces the statistical tables and interactive charts.
