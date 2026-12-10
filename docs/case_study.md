# Case Study: Auto Loan Complaint Intelligence

## Summary

On 150 held-out auto-loan complaints, AI theme labels matched my own labels 60% of the time (Cohen's kappa 0.56). The categories consumers pick when filing could match at most 33%. A free open-source classifier trained on 360 labels reached 47%. Sorting by hand took me 51 seconds per complaint, about 14 hours per 1,000.

## My role

I owned the problem definition, the human benchmark and every judgment call. An AI assistant (Claude) wrote and ran the code and produced the AI labels.

| What I did | What the AI assistant did |
|---|---|
| Framed the problem and the job to be done | Wrote and ran the Python and the web pages |
| Approved the 13 themes and ruled on all 13 practice disagreements | Drafted candidate themes and dividing lines for my review |
| Labeled 250 complaints blind and timed each one | Labeled complaints under the same rules, before seeing mine |
| Chose to report the locked-test 60%, not the friendlier 77% practice score | Computed agreement, kappa and intervals |
| Decided the trade-offs: one product, a monthly view, no company rankings | Trained the classifier and built the dashboard and prototype |

## Problem

Complaint teams at auto lenders need to know which specific problems are growing, and today that means reading narratives one at a time.

The job to be done (Christensen, *Jobs to Be Done*): a compliance analyst has to tell their director this month's top problems, with evidence. Consumer-picked categories are too broad for that job. In the test set, the CFPB issue "Managing the loan or lease" covered 56 of 150 complaints and spanned 12 of the 13 themes.

I framed the problem before choosing a tool (Repenning, problem formulation). The gap is time and specificity, not a missing model. The measured baseline is 51 seconds per complaint (median 30), about 14 hours to sort 1,000, roughly one month of auto-loan narratives in this data.

## Data

5,668 real auto-loan complaint narratives filed September 2025 to February 2026, from the CFPB Consumer Complaint Database Narratives Archive.

- The CFPB stopped publishing narratives on August 14, 2026. The live export had no text, so I switched to the public archive.
- About 3.07 million archive records were filtered to vehicle loans and leases with a narrative, in a script that can be rerun.
- Complaints are unverified allegations and not a representative sample. Results describe what complainants wrote, not how lenders behave.
- A small, focused dataset tied to one decision was enough (Ross, "You May Not Need Big Data After All"). The most valuable data was my own labels.

## Approach

1. **Split the data.** 100 practice and 300 test complaints were reserved at random with a fixed seed, before anyone read a complaint.
2. **Drafted themes.** From 160 other complaints, an AI assistant and I drafted 15 themes, then merged two small ones to get 13.
3. **Practice round.** I labeled in a page that hid the CFPB category and timed each complaint. Agreement with the AI started at 35%. I ruled on all 13 disagreements, which became 12 written dividing lines. A second practice batch reached 77%.
4. **Locked test.** I labeled the first 150 test complaints blind. The AI's labels had been saved before mine were read, and the test was scored once.
5. **Classifier.** TF-IDF with logistic regression (scikit-learn, free), trained on 360 labels from outside the test set.
6. **Dashboard and prototype.** The classifier sorted all 5,668 narratives for theme and trend charts. A triage prototype routes confident complaints and sends the rest to an analyst.

The design followed Porter's "What Is Strategy?": one product, monthly rather than real time, and no company rankings. Those were traded away so the accuracy test could be rigorous.

## Results

| Measure | Result | 95% interval |
|---|---|---|
| AI labels match my labels | 60.0% | 52.0% to 67.5% |
| AI labels, Cohen's kappa | 0.56 | 0.48 to 0.64 |
| AI labels, when the AI was confident (88) | 71.6% | |
| AI labels, when the AI flagged itself unsure (62) | 43.5% | |
| Open-source classifier matches my labels | 47.3% | |
| Open-source classifier, Cohen's kappa | 0.41 | |
| Best match from the CFPB issue | 32.7% | |
| Best match from the CFPB sub-issue (optimistic) | 48.7% | |
| Always guessing the most common theme | 12.7% | |
| My manual review time | 51 s mean, 30 s median | |

## How a lender could pilot this

At 60% agreement, a lender shouldn't sort complaints fully automatically. It could route the confident cases and send the rest to a person.

1. **Label 150 of its own complaints** under these rules to measure agreement on its own data first.
2. **Route by confidence.** In this test, 88 of 150 complaints (59%) were labeled confidently, and those matched the human 72% of the time.
3. **Check the savings.** Accepting confident labels without review would save up to about 8 of the 14 manual hours per 1,000 complaints. *This is an estimate from the test figures, not a measured result.*
4. **Re-test monthly** on a fresh sample, since complaint topics drift.

## Limitations

- **No second human reviewer yet**, so there is no ceiling to judge 60% against.
- **Dealer-defect ambiguity.** Six test complaints split on whether a defective car sold by a dealer is a sale problem or a vehicle problem. The test result is kept as scored.
- **One label per complaint**, even when a complaint describes several problems.
- **Merged themes.** Add-on products went into the sale theme and fees into the loan-cost theme, because the sample was too small to measure them separately.
- **Small classifier training set** (360 labels, 260 of them made by AI).
- **Test size.** 150 complaints gives about ±8 points, and some themes have fewer than 10 test complaints.
- **Rules shaped by practice data**, which is why the 77% practice score is reported only as calibration.

## Next steps

- Compare a second reviewer's 50 labels with mine and with the AI's.
- Test the clarified dealer-defect rule on the 100 fresh complaints.
- Grow the classifier's training set toward 1,500 labels and re-measure on the same locked test.
