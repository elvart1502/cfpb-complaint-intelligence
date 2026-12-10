# Test round results (locked test set, first 150 complaints)

Run 2026-11-20. Human labels: Elvina, 150 complaints, final 13-theme rules. Claude labels: made 2026-11-14 under the same rules, before any human test label was read.

| Measure | Result |
|---|---|
| Complaints compared | 150 |
| Same theme | 90 (60.0%), 95% CI 52.0%-67.5% |
| Cohen's kappa | 0.56 (bootstrap 95% CI 0.48-0.64), conventionally "moderate" |
| Agreement when Claude was confident | 71.6% (88 complaints) |
| Agreement when Claude flagged unsure | 43.5% (62 complaints) |
| Human review time | 128 min total; mean 51 s, median 30 s per complaint |

Baseline: the consumer-picked CFPB category. Mapping each CFPB issue to its most common human theme matches at most 32.7% of complaints; each sub-issue, at most 48.7% (optimistic, fitted on the same data). The largest CFPB issue, "Managing the loan or lease" (56 of 150), spans 12 of the 13 themes.

Largest disagreement: human "Getting the loan" vs Claude "Vehicle defect", 6 complaints (defective car sold by a dealer). The rules do not say which wins. Gap to fix for future labeling; not re-scored, because the test set is locked.

Practice round 2 (78 complaints, rules shaped partly by practice data) reached 77% / kappa 0.74. Reported as calibration only.
