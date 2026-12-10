# Auto Loan Complaint Intelligence

**Can AI sort consumer complaints into useful themes well enough for a compliance team to rely on it?** This project measures that on 5,668 real auto-loan complaints from the CFPB, against a blind human benchmark, and ships a working triage prototype.

![Triage prototype: queue of complaints that need a person, and a monthly brief for the director](docs/img/triage_prototype.png)

## Results at a glance

All figures are on 150 held-out complaints that I labeled blind. The test set was locked before anyone read it and scored once.

| Approach | Matches my labels | Cohen's kappa |
|---|---|---|
| AI (LLM) theme labels | **60.0%** (95% CI 52.0–67.5%) | 0.56 |
| AI labels, when the AI was confident (88 of 150) | 71.6% | |
| Free open-source classifier (TF-IDF + logistic regression, 360 training labels) | 47.3% | 0.41 |
| Best possible match from the CFPB issue the consumer picked | 32.7% | |
| Always guessing the most common theme | 12.7% | |

**Manual baseline:** 51 seconds per complaint on average (median 30), about **14 hours per 1,000 complaints**, timed on every label.

**Takeaway:** consumer-picked categories are too broad to tell a director what is going wrong. The CFPB issue "Managing the loan or lease" covered 56 of 150 test complaints and spanned 12 of the 13 themes. AI labels are much more specific but not accurate enough to run unsupervised. Routing confident cases automatically and sending the rest to a person is the realistic design, and the prototype implements it.

## What's in this repo

```
├── README.md
├── docs/
│   ├── case_study.md                # problem, approach, results, limitations
│   ├── themes_and_rules.md          # the 13 themes, tie-break rule, 12 dividing lines
│   ├── practice_review_decisions.md # how each practice disagreement was ruled
│   ├── locked_test_results.md       # the one-time test scoring
│   └── img/
├── data/                            # see data/README.md
├── src/                             # numbered pipeline, see src/README.md
├── results/                         # tables behind the dashboard
└── prototype/                       # the triage tool (runs fully in the browser)
```

## The 13 themes

Payment posting errors · Credit report dispute · Repossession conduct · Balance owed after repossession · Title, lien release, and payoff paperwork · Hardship help denied · Interest, fees, and loan cost · Getting the loan: application, sale, and add-ons · Loan is not mine · Collection calls and treatment · Vehicle defect · Prove-the-debt demands · Other or unclear

Each complaint gets one primary theme. The full definitions and rules are in [docs/themes_and_rules.md](docs/themes_and_rules.md).

## Method in brief

1. **Data.** I filtered the CFPB Narratives Archive (about 3.07 million records) to vehicle loans and leases with a written narrative, filed September 2025 to February 2026, then removed duplicates, leaving 5,668 complaints.
2. **Split first.** I reserved random practice, test and theme-discovery sets with a fixed seed before anyone read a complaint.
3. **Themes.** Drafted from 160 discovery complaints, refined through a practice round, with every disagreement ruled on and written down as a rule.
4. **Locked test.** I labeled 150 test complaints blind and timed each one. The AI's labels were saved before mine were read.
5. **Classifier.** A free scikit-learn model trained only on labels from outside the test set. A compact copy runs in the browser.
6. **Prototype.** A triage queue with confidence routing and one-click analyst correction, plus a monthly brief.

## Try the prototype locally

```bash
cd prototype
python3 -m http.server 8000
# open http://localhost:8000
```

It loads 240 real complaints as demo data, or you can upload your own CSV with a text column such as `Consumer complaint narrative`. Everything is processed in the browser, and nothing is uploaded. The lender name "Northgate Auto Finance" is fictional.

## Reproduce the numbers

```bash
pip install -r requirements.txt
cd src
python3 10_train_classifier.py   # retrains, re-scores the locked test, rewrites data/all_predictions.csv
```

## Limitations

- **No human-to-human ceiling yet.** A second reviewer is labeling 50 test complaints, so it isn't yet known how close 60% is to what two people would agree on.
- **Dealer-defect ambiguity.** The rules didn't settle whether a defective car sold by a dealer is a sale problem or a vehicle problem. Six test complaints split on exactly this. The test result is kept as scored.
- **One label per complaint**, even when a complaint describes several real problems.
- **Small classifier training set** (360 labels, 260 of them made by AI), so the classifier inherits AI errors.
- **Complaints are unverified allegations** and not a representative sample of borrowers or lenders.

More detail is in the [case study](docs/case_study.md).

## Tools and cost

Python, pandas, scikit-learn, and plain HTML and JavaScript. The total cost was $0. The AI labels were produced with an AI assistant (Claude), which also wrote the code under my direction. I defined the problem, approved the themes, ruled on every disagreement, and produced the human benchmark. The split of work is in the case study.

## Data source

[CFPB Consumer Complaint Database Narratives Archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/). The CFPB scrubs personal information from narratives before publishing them (for example "XXXX"). The CFPB stopped publishing new narratives on August 14, 2026.
