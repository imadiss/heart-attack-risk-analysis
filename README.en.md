# Exploratory analysis of heart attack risk

[Version française](README.md) · [Analysis notebook in French](analysis.ipynb)

This study examines how clinical measurements and recorded outcomes relate to assigned risk levels across **1,319 observations**. The dataset contains 11 variables, including age, heart rate, blood pressure, blood sugar and two cardiac biomarkers, CK-MB and troponin.

**Data source**: Kaggle

## Key findings

### Age and risk levels

| Age distribution | Risk levels |
|:---:|:---:|
| ![Age histogram after data cleaning](age.png) | ![Proportion of observations in each risk category](risk-levels.png) |

The most frequent age interval is around 60 years. Across the sample, **61.6%** of observations fall in the high-risk category, **20.8%** in the low-risk category and **17.6%** in the moderate-risk category.

### Correlations between clinical variables

| Correlation matrix | Systolic and diastolic blood pressure |
|:---:|:---:|
| ![Correlations between the seven numerical variables](correlation.png) | ![Scatter plot of systolic and diastolic blood pressure](blood-pressure.png) |

Systolic and diastolic blood pressure show the strongest linear correlation in the matrix (**r = 0.59**). The scatter plot shows how individual measurements vary around this trend.

### Heart rate and troponin

| Heart rate by risk level and sex | Troponin by result |
|:---:|:---:|
| ![Heart rate distributions across groups](heart-rate.png) | ![Troponin distributions for positive and negative results](troponin.png) |

Median heart rates are similar across the three risk categories. The positive group has a higher median troponin level, although the two distributions overlap.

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
