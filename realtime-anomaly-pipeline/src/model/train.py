import mlflow, pandas as pd
from sklearn.ensemble import IsolationForest
from pathlib import Path
import joblib

def train(csv_path: str = "data/sample_logs.csv", contamination: float = 0.02):
    df = pd.read_csv(csv_path)
    features = ["resp_time_ms","bytes_out","status_code","cpu","mem"]
    X = df[features].values
    model = IsolationForest(n_estimators=200, contamination=contamination, random_state=42)
    with mlflow.start_run():
        model.fit(X)
        mlflow.log_param("algorithm","isolation_forest")
        mlflow.log_metric("train_rows", len(df))
        out_path = Path("models/iforest.joblib")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, out_path)
        mlflow.log_artifact(str(out_path))

if __name__ == "__main__":
    train()
