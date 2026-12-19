import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

data = pd.read_csv("Heart_Attack_Risk_Levels_Dataset.csv")
levels = ["Low", "Moderate", "High"]
result = data.Result.replace({"+": "positive", "-": "negative"})
counts = pd.crosstab(data.Risk_Level, result).loc[levels]
age = pd.cut(data.Age, [0, 40, 50, 60, 70, float("inf")],
             labels=["<40", "40-49", "50-59", "60-69", "70+"], right=False)
groups = pd.crosstab(age, data.Risk_Level)
share = groups.High / groups.sum(axis=1)
ink, teal, coral = "#162F46", "#00796E", "#BE4936"
plt.rcParams.update({"text.color": ink, "font.size": 11, "axes.spines.top": False,
                     "axes.spines.bottom": False, "axes.spines.left": False,
                     "axes.spines.right": False, "ytick.color": ink, "xtick.color": ink})
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.3), facecolor="#F5F8FA")
fig.subplots_adjust(left=.10, right=.97, top=.74, bottom=.22, wspace=.32)
for ax in (a, b):
    ax.set_facecolor("none")
    ax.tick_params(length=0, pad=8)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#DAE3E9")
a.set_title("Recorded results by risk level", loc="left", weight="bold", pad=36)
a.text(0, 1.06, "Negative", color=teal, transform=a.transAxes, weight="bold")
a.text(.24, 1.06, "Positive", color=coral, transform=a.transAxes, weight="bold")
a.barh(levels, counts.negative, height=.56, color=teal)
a.barh(levels, counts.positive, left=counts.negative, height=.56, color=coral)
for i, row in enumerate(counts.itertuples()):
    a.text(row.negative/2, i, str(row.negative), ha="center", va="center", color="white", fontsize=9, weight="bold")
    if row.positive:
        a.text(row.negative + row.positive/2, i, str(row.positive), ha="center", va="center", color="white", weight="bold")
a.invert_yaxis()
a.set_xlabel("Observations (n = 1,319)", labelpad=10, color=ink)
b.set_title("High-risk share by age group", loc="left", weight="bold", pad=36)
b.text(0, 1.06, "Percentage within each age group", transform=b.transAxes)
b.barh(share.index.astype(str), share, color=ink, height=.63)
b.set_xlim(0, 1)
b.xaxis.set_major_formatter(PercentFormatter(1))
for i, value in enumerate(share):
    b.text(value+.02, i, f"{value:.1%}", va="center", weight="bold")
b.invert_yaxis()
b.set_xlabel("Recorded age (n = 1,306)", labelpad=10, color=ink)
fig.savefig("risk-overview.png", dpi=150)
