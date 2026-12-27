"""Clinic no-show app.   Run:  python -m streamlit run app.py"""
from pathlib import Path

import pandas as pd
import streamlit as st

from predict import load_model, score
from src.schema import CATEGORIES

BASE = Path(__file__).resolve().parent
REPORTS = BASE / "reports"
st.set_page_config(page_title="Clinic no-show risk", layout="wide")
st.title("Clinic no-show risk")
st.caption("Practice project with made-up data. Use only to decide who gets a reminder call, "
           "never to cancel or refuse an appointment.")

if not (BASE / "models" / "no_show_model.joblib").exists():
    st.error("No saved model found. Run python train.py first.")
    st.stop()
model, meta = st.cache_resource(load_model)()
one, many, results = st.tabs(["One patient", "Upload a file", "Model results"])

with one:
    with st.form("patient"):
        a, b, c = st.columns(3)
        row = {
            "age": a.number_input("Age", 0, 110, 35),
            "distance_km": a.number_input("Distance (km)", 0.0, 200.0, 6.0),
            "sms_reminder": int(a.checkbox("SMS reminder sent", True)),
            "days_until_appointment": b.number_input("Days until appointment", 0, 90, 10),
            "previous_appointments": b.number_input("Previous appointments", 0, 200, 3),
            "previous_no_shows": b.number_input("Previous no-shows", 0, 200, 1),
            "department": c.selectbox("Department", CATEGORIES["department"]),
            "appointment_day": c.selectbox("Day", CATEGORIES["appointment_day"]),
            "time_slot": c.selectbox("Time slot", CATEGORIES["time_slot"])}
        go = st.form_submit_button("Predict", type="primary")
    if go:
        out, problems = score(pd.DataFrame([row]), model, meta["threshold"])
        if (problems["level"] == "stop").any():
            st.error("Please fix the input: " + "; ".join(problems["problem"]))
        else:
            risk = out["risk_score"].iloc[0]
            st.metric("Risk score (0 to 1)", f"{risk:.2f}")
            if out["call_patient"].iloc[0] == "yes":
                st.warning(f"Call this patient: score is at or above {meta['threshold']:.2f}.")
            else:
                st.success(f"No call needed: score is below {meta['threshold']:.2f}.")
            st.caption("The score ranks patients by risk. It is not an exact probability.")

with many:
    sample = BASE / "data" / "new_appointments.csv"
    st.download_button("Download a sample file", sample.read_bytes(), "new_appointments.csv")
    file = st.file_uploader("CSV with new appointments", type="csv")
    if file:
        try:
            out, problems = score(pd.read_csv(file), model, meta["threshold"])
        except (ValueError, pd.errors.ParserError) as e:
            st.error(f"Cannot score this file. {e}")
        else:
            if len(problems):
                st.warning(f"{len(problems)} input problems found")
                st.dataframe(problems, hide_index=True)
            st.dataframe(out, hide_index=True)
            st.download_button("Download predictions", out.to_csv(index=False), "predictions.csv")

with results:
    t = meta["test"]
    cols = st.columns(4)
    for col, name in zip(cols, ["precision", "recall", "f1", "accuracy"]):
        col.metric(f"Test {name}", f"{t[name]:.2f}")
    st.write(f"Model: **{meta['model']}**. It found {t['tp']} of {t['tp'] + t['fn']} no-shows, "
             f"with {t['fp']} unnecessary calls.")

    st.subheader("Model comparison (5-fold cross-validation)")
    st.dataframe(pd.read_csv(REPORTS / "model_comparison.csv"), hide_index=True)

    st.subheader("What if the clinic could make more calls?")
    st.caption("Uses out-of-fold training scores, not the test set.")
    oof = pd.read_csv(REPORTS / "oof_scores.csv")
    cut = st.slider("Threshold", 0.05, 0.95, float(round(meta["threshold"], 2)), 0.01)
    called = oof["score"] >= cut
    found = int((called & (oof["no_show"] == 1)).sum())
    a, b, c = st.columns(3)
    a.metric("Patients to call", f"{called.mean():.0%}")
    b.metric("No-shows found (recall)", f"{found / oof['no_show'].sum():.0%}")
    c.metric("Calls that were useful (precision)", f"{found / max(called.sum(), 1):.0%}")

    left, right = st.columns(2)
    left.subheader("What the model relies on")
    left.caption("Drop in F1 when a column is shuffled. A clue, not a cause.")
    left.bar_chart(pd.read_csv(REPORTS / "importance.csv"), x="feature", y="f1_drop",
                   horizontal=True, color="#2a78d6", sort="-f1_drop")
    right.subheader("Results by group")
    right.caption("Small groups are uncertain: read the counts first.")
    right.dataframe(pd.read_csv(REPORTS / "group_check.csv"), hide_index=True)
    st.subheader("Error analysis (median values)")
    st.dataframe(pd.read_csv(REPORTS / "error_analysis.csv"), hide_index=True)
