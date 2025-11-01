import pandas as pd
import numpy as np

def simulate(n=1000, lift=0.05, seed=42):
    rng = np.random.default_rng(seed)
    control = rng.normal(100, 15, n)
    treatment = rng.normal(100*(1+lift), 15, n)
    df = pd.DataFrame({
        "unit_id": range(2*n),
        "group": ["control"]*n + ["treatment"]*n,
        "metric": np.concatenate([control, treatment]),
        "timestamp": pd.Timestamp.utcnow()
    })
    return df
