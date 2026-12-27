"""Score new rows in a fresh session.   Run:  python predict.py data/new_appointments.csv"""
import json
import sys
from pathlib import Path

import joblib
import pandas as pd

from src.features import INPUT_COLUMNS, NUM
from src.schema import validate

BASE = Path(__file__).resolve().parent


def load_model():
    model = joblib.load(BASE / "models" / "no_show_model.joblib")
    meta = json.loads((BASE / "models" / "metadata.json").read_text(encoding="utf-8"))
    return model, meta


def score(df, model, threshold):
    """Return (results, problems). Rows with a 'stop' problem are not scored."""
    df = df.reset_index(drop=True)
    problems = validate(df)
    stop = set(problems.loc[problems["level"] == "stop", "row"])
    warn = set(problems.loc[problems["level"] == "warn", "row"])
    ok = ~df.index.isin(stop)
    out = df.copy()
    out["risk_score"] = float("nan")
    if ok.any():
        X = df.loc[ok, INPUT_COLUMNS].copy()
        X[NUM] = X[NUM].apply(pd.to_numeric)      # one bad cell can turn a column into text
        out.loc[ok, "risk_score"] = model.predict_proba(X)[:, 1]
    out["call_patient"] = [("yes" if r >= threshold else "no") if good else "not scored"
                           for r, good in zip(out["risk_score"], ok)]
    out["check"] = ["fix input" if i in stop else "warning" if i in warn else "ok"
                    for i in out.index]
    out["risk_score"] = out["risk_score"].round(3)
    return out.sort_values("risk_score", ascending=False), problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python predict.py data/new_appointments.csv")
    model, meta = load_model()
    try:
        results, problems = score(pd.read_csv(sys.argv[1]), model, meta["threshold"])
    except ValueError as e:
        sys.exit(f"Cannot score this file. {e}")
    if len(problems):
        print("Input problems found:\n", problems.to_string(index=False), "\n")
    (BASE / "output").mkdir(exist_ok=True)
    results.to_csv(BASE / "output" / "predictions.csv", index=False)
    show = [c for c in ["appointment_id", "risk_score", "call_patient", "check"] if c in results]
    print(results[show].to_string(index=False))
    print("\nSaved output/predictions.csv")
