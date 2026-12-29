# Retrospective Evidence Checks

Regenerate this file with `python research/audit.py` from the repository root after installing the documented dependencies. The audit reads the existing datasets and model artifacts and leaves the fitted models unchanged.

## 1. Churn EDA: report denominators and uncertainty

The two-signal group consists of at least five support calls and at least 20 days of payment delay. Wilson intervals summarize sampling precision under a binomial approximation. If observations are dependent or the source population is shifted, these intervals can overstate generalizability.

| Partition | Group | Observations | Churn labels | Churn rate and 95% interval |
| --- | --- | --- | --- | --- |
| Test | Both signals | 19,269 | 16,999 | 88.22% [87.76%, 88.67%] |
| Test | Other observations | 45,105 | 13,494 | 29.92% [29.50%, 30.34%] |
| Train | Both signals | 50,583 | 50,535 | 99.91% [99.87%, 99.93%] |
| Train | Other observations | 390,249 | 199,464 | 51.11% [50.96%, 51.27%] |

## 2. Churn prediction: compare at the same contact count

The original Test cohort is scored with the saved model. Its ranking is cut at the retrospective rule's contact count. The paired bootstrap resamples the two frozen decisions for the same customer. The interval measures uncertainty in this observed-cohort comparison. Rule discovery, model selection and transfer to another period are outside this estimate.

| Measure | Result |
| --- | --- |
| Matched contact count per method | 19,269 |
| Retrospective rule precision | 88.22% |
| Model ranking precision | 69.44% |
| Paired precision difference, rule minus model | +18.78 percentage points |
| Paired bootstrap 95% interval for the difference | [+18.11, +19.46] percentage points |

## 3. Churn classifier: check how the threshold performs by complaint status

Use the original stratified holdout seed and the saved threshold. Precision is the share of flagged customers who churned. Recall is the share of churned customers flagged. The complaint split is a feature slice for error analysis. The intervals describe this holdout and include denominators for context.

| Holdout slice | Rows | Churn labels | Flagged | Precision and 95% interval | Recall and 95% interval |
| --- | --- | --- | --- | --- | --- |
| All holdout rows | 1126 | 190 | 194 | 90.72% [85.81%, 94.05%] | 92.63% [88.01%, 95.56%] |
| Complaint recorded | 301 | 95 | 103 | 88.35% [80.73%, 93.21%] | 95.79% [89.67%, 98.35%] |
| No complaint recorded | 825 | 95 | 91 | 93.41% [86.35%, 96.94%] | 89.47% [81.70%, 94.18%] |

## 4. Sales forecasting: reconcile the published artifacts

The forecast CSV and the model days in the daily planning file match by date and SKU. The checks also compare the model name, SKU coverage, horizon and SHAP feature names against the saved bundle. They establish consistency of the published outputs. Measuring daily error still requires observed daily quantities.

| Artifact check | Result |
| --- | --- |
| Selected model identity | Direct boosting (squared error) |
| Unique model forecast date and SKU pairs | 9,464 |
| Matching daily planning anchors | 9,464 of 9,464 |
| Interpolated planning rows | 9,464 |
| Highest global SHAP feature | weekday_history_mean |
