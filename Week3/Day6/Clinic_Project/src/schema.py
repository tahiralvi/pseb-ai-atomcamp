"""Input rules. Used every time the model receives new rows."""
import pandas as pd

RANGES = {"age": (0, 110), "days_until_appointment": (0, 90), "distance_km": (0, 200),
          "previous_appointments": (0, 200), "previous_no_shows": (0, 200),
          "sms_reminder": (0, 1)}
CATEGORIES = {
    "department": ["Dental", "Eye", "General", "Heart", "Skin"],
    "appointment_day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    "time_slot": ["Morning", "Afternoon", "Evening"]}


def validate(df: pd.DataFrame) -> pd.DataFrame:
    """Return one line per problem. 'stop' = do not score this row, 'warn' = score and flag."""
    missing = [c for c in [*RANGES, *CATEGORIES] if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    problems = []

    def add(mask, column, level, text):
        for i in df.index[mask]:
            problems.append({"row": i, "column": column, "value": str(df.at[i, column]),
                             "level": level, "problem": text})

    for col, (low, high) in RANGES.items():
        number = pd.to_numeric(df[col], errors="coerce")
        add(df[col].isna(), col, "warn", "missing value")
        add(df[col].notna() & number.isna(), col, "stop", "not a number")
        add((number < low) | (number > high), col, "stop", f"outside {low} to {high}")
    for col, allowed in CATEGORIES.items():
        add(df[col].isna(), col, "warn", "missing value")
        add(df[col].notna() & ~df[col].isin(allowed), col, "warn", "unknown category")

    visits = pd.to_numeric(df["previous_appointments"], errors="coerce")
    missed = pd.to_numeric(df["previous_no_shows"], errors="coerce")
    add(missed > visits, "previous_no_shows", "stop", "more no-shows than appointments")
    return pd.DataFrame(problems, columns=["row", "column", "value", "level", "problem"])
