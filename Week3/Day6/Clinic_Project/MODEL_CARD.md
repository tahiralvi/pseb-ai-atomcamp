# Model card: clinic no-show risk

| | |
|---|---|
| **Model** | Logistic regression with balanced class weights, full scikit-learn pipeline |
| **Intended use** | Rank appointments by risk so staff can make reminder calls |
| **Not for** | Cancelling, refusing, delaying or overbooking any patient's appointment |
| **Data** | 1,500 made-up appointments, 17% no-shows |
| **Removed columns** | `check_in_time` (leakage), `appointment_id` (label), `gender` (fairness check only) |
| **Cross-validation** | F1 0.415, spread (std) 0.046 |
| **Test, used once** | Precision 0.36, recall 0.63, F1 0.46 |
| **Simple rule on the same test set** | Precision 0.22, recall 0.61, F1 0.32 |

## Limitations
- Misses 19 of 51 no-shows. Typical missed patients had no earlier no-show and a short wait.
- About 2 of every 3 calls go to someone who would have come anyway.
- Logistic regression and random forest are nearly equal (CV F1 0.415 and 0.412). The difference is noise; the simpler model was kept.
- The score ranks patients. It is not an exact probability, because class weights change the scale.

## Fairness
- Recall is similar for female (16 of 25 found) and male patients (16 of 26 found).
- For age 56+, 0 of 2 no-shows were found. Two cases are too few to judge: collect more data.

## Privacy and monitoring
- No names, phone numbers or CNIC are used.
- With real data, never commit `data/` or the model file to a public repository.
- Check inputs for drift every month. Review the model if recall falls below 0.50.
