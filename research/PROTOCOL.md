# Prospective Evaluation Protocol

This protocol defines the next evaluation for the four projects. Current results and their retrospective checks are in [Evidence Checks](EVIDENCE.md). The prospective studies require newly observed data and have yet to be run.

## 1. Validate the churn signals on a new cohort

Use a dated cohort of accounts active at a recorded observation time. Define churn and the follow-up period before inspecting outcomes. Compute the support and payment features using events strictly before the observation time. Retain one eligible snapshot per account for the primary analysis, and document exclusions and missing feature coverage.

Compare the prespecified group with at least five support calls and at least 20 days of payment delay against the rest of the cohort. Report group size, churn rate, rate difference and uncertainty. These comparisons assess reproducibility of the association. A randomized outreach pilot, with outcomes measured consistently for treatment and control, is the follow-up for estimating retention impact.

## 2. Evaluate outreach decisions under the same contact budget

At each future prediction date, apply the versioned classifier and the Project 1 rule to the same eligible account list. Fix the outreach budget and the rule for resolving ties before observing the outcomes. Include the retrospective rule, model ranking and random selection as comparators. Report:

- Churn prevalence, average precision, and a probability calibration summary.
- Precision, recall, and number of churned customers reached at the fixed contact budget.
- The paired difference between methods with an uncertainty interval. If multiple snapshots per customer are used, resample at the customer level.

If probability calibration or the operating threshold needs updating, use a separate calibration period before the final evaluation window. Record any changes to the cohort definition or the time range so the results can be reproduced.

## 3. Validate the classifier and the customer segments

For the standalone churn classifier, record the time each feature first became available and define the time window in which churn is measured. Compare the previous model against a prevalence baseline on a later holdout. Review performance with and without complaint status and days since the last order when their timing is uncertain. Report errors by complaint status alongside the denominators.

Study the KMeans segments separately among accounts with confirmed churn. Apply the fitted preprocessing and cluster assignment to the new cohort, then compare cluster sizes and profiles with the development data. If retraining the segmentation, measure stability and separation separately. Assign any segment-specific outreach by randomization when the goal is to measure the effect of the offers.

## 4. Compare daily forecasts at the replenishment horizon

Obtain a complete daily shipment feed with enough history to form multiple future forecast origins. Distinguish no shipment from missing feeds and record stockout periods. Forecast shipments by SKU and calendar date. Compare direct boosting, a same-weekday baseline and a seasonal-naive baseline using identical origins, horizons and SKU coverage.

- Fit models with information available at the forecast origin. Use a preceding validation period to choose any model settings or forecast policy.
- Evaluate at both the daily level and the cumulative supplier lead-time level. Report WAPE, MAE, signed bias and shortfall versus excess units.
- Compare methods on the same origins using paired errors. With enough origins, use a time-block sensitivity analysis and report performance for high-volume and intermittent SKUs separately.
- Define any cost-weighted selection criterion using inventory holding and shortage costs before evaluating the forecast policy. Record the final horizon, costs and comparison set alongside the results.
