"""
Train, compare, evaluate and save.   Run:  python train.py

Order matters:
  clean with fixed rules -> split -> compare with CV on train -> choose model
  -> choose threshold on train -> ONE final check on test -> save
"""
import json
from datetime import date
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score, make_scorer,
                             precision_score, recall_score)
from sklearn.model_selection import (StratifiedKFold, cross_val_predict, cross_validate,
                                     train_test_split)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

from src.features import CAT, INPUT_COLUMNS, NEW_NUM, NUM, TARGET, add_features
from src.schema import RANGES

SEED = 42
CALL_CAPACITY = 0.30          # business limit: staff can call 30 of every 100 patients
SCORING = {"f1": "f1", "recall": "recall", "accuracy": "accuracy",
           "precision": make_scorer(precision_score, zero_division=0)}
BASE = Path(__file__).resolve().parent
MODELS, REPORTS = BASE / "models", BASE / "reports"


def load_data():
    """Fixed rules only. Anything LEARNED from data (median, scale) belongs in the pipeline."""
    df = pd.read_csv(BASE / "data" / "appointments.csv")
    rows = len(df)
    df = df.drop_duplicates(subset="appointment_id").sort_values("appointment_id")
    low, high = RANGES["age"]
    bad_age = ~df["age"].between(low, high)
    df["age"] = df["age"].mask(bad_age)        # impossible age -> missing
    print(f"Rows {rows} -> {len(df)} | impossible ages: {bad_age.sum()}")
    return df.reset_index(drop=True)


def make_pipeline(model):
    prep = ColumnTransformer([
        ("num", Pipeline([("fill", SimpleImputer(strategy="median")),
                          ("scale", StandardScaler())]), NUM + NEW_NUM),
        ("cat", Pipeline([("fill", SimpleImputer(strategy="most_frequent")),
                          ("onehot", OneHotEncoder(handle_unknown="ignore"))]), CAT)])
    return Pipeline([("features", FunctionTransformer(add_features)),
                     ("prep", prep), ("model", model)])


def scores(y, pred):
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return {"accuracy": round(accuracy_score(y, pred), 3),
            "precision": round(precision_score(y, pred, zero_division=0), 3),
            "recall": round(recall_score(y, pred), 3), "f1": round(f1_score(y, pred), 3),
            "tp": int(tp), "fp": int(fp), "fn": int(fn), "tn": int(tn)}


def main():
    MODELS.mkdir(exist_ok=True)
    REPORTS.mkdir(exist_ok=True)
    df = load_data()
    train, test = train_test_split(df, test_size=0.2, stratify=df[TARGET], random_state=SEED)
    X, y = train[INPUT_COLUMNS], train[TARGET]
    X_test, y_test = test[INPUT_COLUMNS], test[TARGET]
    print(f"Train {len(train)}, test {len(test)}, no-show share {y.mean():.1%}")

    # 1. Compare on the SAME folds. The test set is not touched here.
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    candidates = {
        "Baseline: always shows up": DummyClassifier(strategy="most_frequent"),
        "Logistic regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
        "Decision tree": DecisionTreeClassifier(max_depth=4, class_weight="balanced",
                                                random_state=SEED),
        "Random forest": RandomForestClassifier(n_estimators=200, min_samples_leaf=10,
                                                class_weight="balanced", random_state=SEED)}
    rows = []
    for name, model in candidates.items():
        r = cross_validate(make_pipeline(model), X, y, cv=cv,
                           scoring=SCORING,
                           return_train_score=True)
        rows.append({"model": name, "cv_f1": r["test_f1"].mean(), "cv_f1_std": r["test_f1"].std(),
                     "train_f1": r["train_f1"].mean(), "cv_precision": r["test_precision"].mean(),
                     "cv_recall": r["test_recall"].mean(), "cv_accuracy": r["test_accuracy"].mean()})
    # The simple rule learns nothing, but we score it on the same folds to be fair.
    rule = (X["previous_no_shows"] >= 1).astype(int)
    folds = [scores(y.iloc[i], rule.iloc[i]) for _, i in cv.split(X, y)]
    f = pd.DataFrame(folds)
    rows.insert(1, {"model": "Rule: missed a visit before", "cv_f1": f["f1"].mean(),
                    "cv_f1_std": f["f1"].std(ddof=0), "train_f1": f["f1"].mean(),
                    "cv_precision": f["precision"].mean(), "cv_recall": f["recall"].mean(),
                    "cv_accuracy": f["accuracy"].mean()})
    table = pd.DataFrame(rows).round(3)
    table.to_csv(REPORTS / "model_comparison.csv", index=False)
    print(table.to_string(index=False))

    # 2. Choose the model by CV F1 only.
    best = table[table["model"].isin(list(candidates)[1:])].sort_values("cv_f1").iloc[-1]["model"]
    model = make_pipeline(candidates[best])

    # 3. Choose the threshold from out-of-fold scores on train: call the riskiest 30%.
    oof = cross_val_predict(model, X, y, cv=cv, method="predict_proba")[:, 1]
    threshold = round(float(pd.Series(oof).quantile(1 - CALL_CAPACITY)), 3)
    pd.DataFrame({"score": oof.round(4), "no_show": y.values}).to_csv(
        REPORTS / "oof_scores.csv", index=False)

    # 4. Final check: test set, once.
    model.fit(X, y)
    risk = model.predict_proba(X_test)[:, 1]
    pred = (risk >= threshold).astype(int)
    result = scores(y_test, pred)
    base_test = scores(y_test, (X_test["previous_no_shows"] >= 1).astype(int))
    print(f"\nChosen: {best}, threshold {threshold}")
    print("Test, model:", result)
    print("Test, rule :", base_test)

    # 5. Error analysis, group check, importance.
    checked = test.assign(risk=risk.round(3), predicted=pred)
    checked["result"] = "correct: came"
    checked.loc[(checked[TARGET] == 1) & (pred == 1), "result"] = "found no-show"
    checked.loc[(checked[TARGET] == 1) & (pred == 0), "result"] = "missed no-show"
    checked.loc[(checked[TARGET] == 0) & (pred == 1), "result"] = "false alarm"
    errors = checked.groupby("result")[NUM].median()
    errors.insert(0, "patients", checked["result"].value_counts())
    errors.round(1).to_csv(REPORTS / "error_analysis.csv")
    print("\nMedian values by result\n", errors.round(1).to_string())

    checked["age_group"] = pd.cut(checked["age"], [-1, 17, 35, 55, 110],
                                  labels=["0-17", "18-35", "36-55", "56+"])
    groups = []
    for col in ["gender", "age_group"]:
        for value, g in checked.groupby(col, observed=True):
            s = scores(g[TARGET], g["predicted"])
            groups.append({"group": f"{col}: {value}", "patients": len(g),
                           "no_shows": s["tp"] + s["fn"], "found": s["tp"],
                           "recall": s["recall"], "precision": s["precision"]})
    pd.DataFrame(groups).to_csv(REPORTS / "group_check.csv", index=False)
    print("\n", pd.DataFrame(groups).to_string(index=False))

    imp = permutation_importance(model, X_test, y_test, scoring="f1", n_repeats=10,
                                 random_state=SEED)
    importance = pd.DataFrame({"feature": INPUT_COLUMNS, "f1_drop": imp.importances_mean.round(3)})
    importance = importance.sort_values("f1_drop", ascending=False)
    importance.to_csv(REPORTS / "importance.csv", index=False)
    print("\n", importance.to_string(index=False))

    # 6. Save the WHOLE pipeline, its metadata and one line in the experiment log.
    joblib.dump(model, MODELS / "no_show_model.joblib")
    cv_row = table.set_index("model").loc[best]
    meta = {"model": best, "threshold": threshold, "call_capacity": CALL_CAPACITY, "seed": SEED,
            "sklearn_version": sklearn.__version__, "trained_on": str(date.today()),
            "train_rows": len(train), "test_rows": len(test), "cv_f1": float(cv_row["cv_f1"]),
            "cv_f1_std": float(cv_row["cv_f1_std"]), "test": result, "test_rule": base_test,
            "input_columns": INPUT_COLUMNS}
    (MODELS / "metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    log = REPORTS / "experiments.csv"
    pd.DataFrame([{"date": meta["trained_on"], "model": best, "seed": SEED,
                   "cv_f1": meta["cv_f1"], "threshold": threshold, "test_f1": result["f1"]}]
                 ).to_csv(log, mode="a", header=not log.exists(), index=False)
    print("\nSaved models/no_show_model.joblib and models/metadata.json")


if __name__ == "__main__":
    main()
