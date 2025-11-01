import pandas as pd, mlflow, numpy as np
from prophet import Prophet
from pathlib import Path

def _load_series():
    # generate synthetic daily data
    dates = pd.date_range(end=pd.Timestamp.today(), periods=365, freq="D")
    y = 100 + np.sin(np.linspace(0, 12.6, len(dates))) * 10 + np.random.normal(0, 2, len(dates))
    return pd.DataFrame({"ds": dates, "y": y})

def train_and_log():
    df = _load_series()
    m = Prophet()
    with mlflow.start_run():
        m.fit(df)
        model_path = Path("models/prophet_model")
        model_path.mkdir(parents=True, exist_ok=True)
        # Save simple artifact
        with open(model_path / "README.txt","w") as f:
            f.write("Prophet model trained.")
        mlflow.log_artifacts(str(model_path))

def promote_best():
    # placeholder for registry & deployment
    print("Promote the best model (stub)")
