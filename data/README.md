# Data

All complaint text comes from the public CFPB Narratives Archive. The raw archive zips (several hundred MB) are not included. To rebuild from scratch, download exports 13–15 from the [archive page](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/) into `data/raw/` and run `src/01`–`04`.

| File | What it is |
|---|---|
| `auto_narratives_split.csv` | 5,668 deduplicated vehicle-loan complaints with narratives. The `split` column is `human_practice`, `human_test_locked`, `theme_discovery` or `pool` |
| `split2.csv` | Second split of the pool: `fresh_eval` (100, never trained on) and `train_pool` (with a fixed `train_order`) |
| `human_practice_all.txt` | My practice-round labels: `complaint_id theme seconds` |
| `human_test.txt` | My 150 blind test labels: `complaint_id theme seconds` |
| `practice_round1_review.csv` | Final rulings on practice-round disagreements |
| `practice_all_compare.csv` | Practice labels, mine vs the AI's |
| `discovery_labels_claude.csv` | AI labels on the 160 theme-discovery complaints (v1 = 15 themes, v2 = 13) |
| `test_labels_claude.csv` | AI labels on the test set, saved before my labels were read, with an `unsure` flag |
| `train_labels_claude.csv` | AI labels on 100 training complaints (`unsure` and `dealer_defect` flags) |
| `test_compare.csv` | Test set: my label, AI label, CFPB issue and sub-issue |
| `test_with_classifier.csv` | The same, plus the classifier's prediction and confidence |
| `all_predictions.csv` | Classifier theme and confidence for all 5,668 complaints |
| `model_small.json` | Compact classifier (top 4,000 features) used by the browser prototype |
| `reviewer2_ids.csv` | The 50 test complaints given to a second human reviewer |

Theme numbers 1–13 follow the order in `docs/themes_and_rules.md`.
