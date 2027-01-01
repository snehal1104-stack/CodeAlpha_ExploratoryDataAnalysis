"""CodeAlpha Task 2: Exploratory Data Analysis of the Titanic dataset."""
import pandas as pd
from scipy import stats

df = pd.read_csv("titanic.csv")

def title(t):
    print(f"\n=== {t} ===")

title("Questions")
print("1. Did survival differ by sex?\n2. Did survival differ by passenger class?\n3. Did age or fare relate to survival?")

title("Structure")
print("Rows, columns:", df.shape)
print(df.dtypes)
print(df.describe().round(2))

title("Data issues")
print("Missing values:\n", df.isna().sum()[lambda s: s > 0])
print("Rows identical to an earlier row:", df.duplicated().sum(),
      "(kept: there is no passenger ID, so they may be different people)")
q1, q3 = df.fare.quantile([0.25, 0.75])
print("Fare outliers (1.5 x IQR):", (df.fare > q3 + 1.5 * (q3 - q1)).sum())
print("Zero fares:", (df.fare == 0).sum())

title("Patterns")
for col in ["sex", "pclass", "embark_town", "alone"]:
    print(df.groupby(col).survived.agg(["count", "mean"]).round(3), "\n")
print(df.pivot_table(index="sex", columns="pclass", values="survived").round(3))

title("Hypothesis tests (alpha = 0.05)")
for col in ["sex", "pclass"]:
    chi2, p, dof, _ = stats.chi2_contingency(pd.crosstab(df[col], df.survived))
    print(f"Survival vs {col}: chi2={chi2:.2f}, dof={dof}, p={p:.3g}")
for col in ["age", "fare"]:
    a = df.loc[df.survived == 1, col].dropna()
    b = df.loc[df.survived == 0, col].dropna()
    u, p = stats.mannwhitneyu(a, b)
    print(f"{col}: median survived={a.median():.2f}, died={b.median():.2f}, Mann-Whitney p={p:.3g}")
