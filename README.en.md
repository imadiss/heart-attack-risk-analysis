# Heart attack risk analysis

[Version française](README.md) · [Notebook in French](analysis.ipynb) · [Chart code](overview.py)

How do recorded clinical measurements vary across risk categories? This exploratory analysis uses **1,319 observations and 11 variables** to examine age, heart rate, blood pressure, blood sugar, CK-MB and troponin.

![Recorded results by risk level and percentage classified as high risk within each age group](risk-overview.png)

## Findings

- **All 765 positive results** fall in the high-risk group. That group also contains 47 negative results. The low and moderate groups contain 275 and 232 negative results respectively.
- **The share labelled high risk rises across age groups**, from 38.8% under age 40 (59 of 152) to 77.1% at age 70 or older (182 of 236). The age chart excludes 13 observations with missing age.

The charts use the raw records, grouping `+` with `positive` and `-` with `negative`. The rules used to assign risk levels are undocumented. The overlap with recorded outcomes cannot establish predictive accuracy or support individual diagnosis.

## Methods

The notebook checks types, missing values, duplicates and outliers with pandas. It then standardizes category labels, normalizes numeric variables, explores distributions with Matplotlib and uses SciPy for chi-square tests of association. Interactive Plotly charts show relationships between measurements.

## Run locally

The CSV is excluded from this repository. Place an authorized copy of the project version of `Heart_Attack_Risk_Levels_Dataset.csv` alongside `analysis.ipynb`. With Python 3.11 installed, run these commands from the repository root in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe overview.py
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

The script regenerates the overview above. Run the notebook cells in order to explore the interactive charts. Clear outputs before committing to avoid publishing individual records.

## Data provenance

The data come from **Kaggle**. The [notebook](analysis.ipynb) uses `Heart_Attack_Risk_Levels_Dataset.csv`, which contains 1,319 observations and 11 variables, including `Result`, `Risk_Level` and `Recommendation`. The specific Kaggle listing and its license remain unverified.
