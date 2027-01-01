# Titanic Exploratory Data Analysis (CodeAlpha Task 2)
Data: `titanic.csv` from the seaborn-data repository (891 passengers).

## Run
    pip install -r requirements.txt
    python eda.py

## Findings
- Survival: women 74%, men 19% (chi-square p < 0.001).
- Survival by class: 1st 63%, 2nd 47%, 3rd 24% (p < 0.001).
- Survivors paid a higher median fare (26.00 vs 10.50, p < 0.001).
- Median age was 28 in both groups; no significant difference detected (p = 0.16).
- Issues: age is missing for 177 rows, deck for 688; 116 fare outliers; 15 zero fares.

These are associations, not proof of cause. Class and fare are closely linked.
