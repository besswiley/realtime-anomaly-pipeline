import pandas as pd
from scipy import stats

def analyze_experiment(df: pd.DataFrame, method: str = "t-test"):
    control = df[df["group"]=="control"]["metric"]
    treatment = df[df["group"]=="treatment"]["metric"]
    if method == "welch":
        t,p = stats.ttest_ind(control, treatment, equal_var=False)
    elif method == "nonparametric":
        t,p = stats.mannwhitneyu(control, treatment, alternative="two-sided")
    else:
        t,p = stats.ttest_ind(control, treatment, equal_var=True)
    lift = (treatment.mean()/control.mean()) - 1.0
    return {"method": method, "p_value": float(p), "lift": float(lift)}
