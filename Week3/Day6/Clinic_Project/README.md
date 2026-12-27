# Clinic no-show prediction

Predicts which patients may miss their appointment, so clinic staff can call the riskiest ones first.
All data is made up for practice. There are no real patients.

**User story:** As a clinic manager, I want a list of high-risk appointments, so my team can use its limited calls well.

## How to run
```
python -m pip install -r requirements.txt
python train.py
python predict.py data/new_appointments.csv
python -m streamlit run app.py
```

## Results
| | Precision | Recall | F1 | Unnecessary calls |
|---|---|---|---|---|
| Rule: missed a visit before | 0.22 | 0.61 | 0.32 | 110 |
| Logistic regression | 0.36 | 0.63 | 0.46 | 57 |

Test set: 300 appointments, 51 no-shows. The model finds about as many no-shows as the simple rule (32 and 31), with about half the unnecessary calls.

## Main decisions
- **Split:** 80% train, 20% test, stratified, seed 42. Fixed cleaning first, then split, then fit.
- **Leakage:** `check_in_time` is removed. It is filled only when the patient arrives.
- **Model choice:** 5-fold cross-validation F1 on the training rows. The test set is used once.
- **Threshold:** 0.543, because the clinic can call about 30 of every 100 patients.

## Files
| File | Job |
|---|---|
| `train.py` | clean, split, compare, evaluate, save |
| `predict.py` | validate and score new rows |
| `app.py` | Streamlit app |
| `src/features.py` | columns and domain features |
| `src/schema.py` | input rules |
| `reports/` | comparison, error analysis, group check, experiment log |

See [MODEL_CARD.md](MODEL_CARD.md) for limits and responsible use, and [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md) for the columns.

## Project Setup Guide
 For Project Setup you could use the [Clinic_Project_From_Zero_English.html](Clinic_Project_From_Zero_English.html)

## Project Setup Guide
 Use this ppt for the complete project understaning [clinic-project-slides.pptx](clinic-project-slides.pptx)
