"""CodeAlpha Task 3: Data Visualization of the Titanic dataset."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("titanic.csv")
df["outcome"] = df.survived.map({0: "Died", 1: "Survived"})
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(2, 2, figsize=(13, 9))

sns.barplot(data=df, x="sex", y="survived", errorbar=None, ax=ax[0, 0])
ax[0, 0].set(title="Women survived far more often than men", xlabel="", ylabel="Survival rate", ylim=(0, 1))
sns.barplot(data=df, x="pclass", y="survived", hue="sex", errorbar=None, ax=ax[0, 1])
ax[0, 1].set(title="Higher class improved the odds", xlabel="Passenger class", ylabel="Survival rate", ylim=(0, 1.1))
sns.histplot(data=df, x="age", hue="outcome", multiple="stack", bins=16, ax=ax[1, 0])
ax[1, 0].set(title="Age distribution by outcome (known ages only)", xlabel="Age", ylabel="Passengers")
sns.boxplot(data=df, x="outcome", y="fare", ax=ax[1, 1])
ax[1, 1].set(title="Survivors typically paid higher fares", xlabel="", ylabel="Fare (log scale above 1)")
ax[1, 1].set_yscale("symlog")
ax[1, 1].set_ylim(bottom=0)

for a in (ax[0, 0], ax[0, 1]):
    for bars in a.containers:
        a.bar_label(bars, fmt=lambda v: f"{v:.0%}")

fig.suptitle("Who survived the Titanic? (891 passengers in this dataset)", fontsize=16, weight="bold")
fig.tight_layout()
fig.savefig("titanic_dashboard.png", dpi=150)
