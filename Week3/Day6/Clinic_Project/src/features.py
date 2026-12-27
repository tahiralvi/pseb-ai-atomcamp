"""Column lists and domain features. Imported by train.py, predict.py and app.py."""
import pandas as pd

TARGET = "no_show"
NUM = ["age", "days_until_appointment", "distance_km", "previous_appointments",
       "previous_no_shows", "sms_reminder"]
CAT = ["department", "appointment_day", "time_slot"]
INPUT_COLUMNS = NUM + CAT
NEW_NUM = ["no_show_rate", "is_new_patient"]

# Not features:
#   appointment_id  only a label
#   check_in_time   LEAKAGE: filled only when the patient arrives
#   gender          kept out of the model, used only for the fairness check


def add_features(X: pd.DataFrame) -> pd.DataFrame:
    """Row by row only: nothing is learned from other rows, so nothing can leak."""
    X = X.copy()
    visits = X["previous_appointments"]
    X["no_show_rate"] = (X["previous_no_shows"] / visits.where(visits > 0)).fillna(0)
    X["is_new_patient"] = (visits == 0).astype(int)
    return X
