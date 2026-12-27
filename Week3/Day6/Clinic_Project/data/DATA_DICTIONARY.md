# Data dictionary

`appointments.csv`: 1,512 rows, one row per appointment. Practice data, made up.

| Column | Meaning | Known before the visit? |
|---|---|---|
| appointment_id | Row label | Yes, but not a feature |
| age | Age in years | Yes |
| gender | Female / Male | Yes, used for the fairness check |
| department | General, Dental, Skin, Eye, Heart | Yes |
| appointment_day | Monday to Saturday | Yes |
| time_slot | Morning, Afternoon, Evening | Yes |
| days_until_appointment | Days between booking and visit | Yes |
| distance_km | Distance from home to clinic | Yes |
| previous_appointments | Earlier appointments | Yes |
| previous_no_shows | Earlier appointments missed | Yes |
| sms_reminder | 1 = SMS reminder sent | Yes |
| check_in_time | Time the patient arrived | **No** |
| no_show | **Target:** 1 = did not come | No |

Known problems: 12 duplicate rows, 4 impossible ages, 75 missing distances, 30 missing departments.
