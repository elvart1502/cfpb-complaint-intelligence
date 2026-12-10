# Pipeline

Run the scripts from inside `src/`. They read from and write to `../data/`.

| Step | Script | What it does |
|---|---|---|
| 1 | `01_extract_vehicle_loans.py <zip> <out.csv>` | Streams a CFPB archive zip and keeps vehicle-loan complaints |
| 2 | `02_profile_export.py <csv>` | Row counts, narrative coverage, date range |
| 3 | `03_combine_and_dedupe.py <out.csv> <in1.csv> ...` | Combines the exports, drops duplicate IDs, keeps complaints with a narrative, and profiles them |
| 4 | `04_split_data.py <in.csv> <out.csv> <discovery.txt>` | Drops duplicate narratives, then fixes the practice, test and discovery splits with a seed, **before anyone reads a complaint** |
| 5 | `05_save_ai_discovery_labels.py` | Saves the AI labels for theme discovery and prints theme frequencies |
| 6 | `06_save_ai_test_labels.py` | Saves AI test labels (written before the human test labels existed) |
| 7 | `07_score_locked_test.py` | Scores AI vs human on the locked test, and tabulates CFPB issue vs human theme for the category baseline |
| 8 | `08_second_split.py` | After scoring, splits the unused pool into fresh_eval and train_pool |
| 9 | `09_save_ai_train_labels.py` | Saves AI training labels |
| 10 | `10_train_classifier.py` | Trains TF-IDF + logistic regression, evaluates, scores all complaints, exports the browser model |
| 11 | `11_compare_second_reviewer.py <reviewer2.csv>` | Second reviewer vs me and the AI vs me on the same 50 complaints |
| - | `compare_labels.py <a.csv> <b.csv>` | General agreement, kappa and confusion table between two label sets |
