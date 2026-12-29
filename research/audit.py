"""Rebuild the retrospective evidence tables from tracked data and model artifacts."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
SEED = 42
BOOTSTRAP_DRAWS = 1_000
PROJECT_ONE = ROOT / "Project 1_EDA/customer_churn_dataset_cleaned_EN.csv"


def proportion_interval(events, total):
    """Wilson 95% interval for a binomial proportion."""
    if total == 0:
        return "No observations"
    z = 1.959963984540054
    fraction = events / total
    denominator = 1 + z**2 / total
    center = (fraction + z**2 / (2 * total)) / denominator
    margin = z * np.sqrt(fraction * (1 - fraction) / total + z**2 / (4 * total**2)) / denominator
    return f"{fraction:.2%} [{max(0, center - margin):.2%}, {min(1, center + margin):.2%}]"


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)
    return "\n".join(lines)


def audit_eda(clean):
    rows = []
    for partition, group in clean.groupby("data_block"):
        both = group["support_calls"].ge(5) & group["payment_delay"].ge(20)
        for label, subset in [("Both signals", group[both]), ("Other observations", group[~both])]:
            churn = int(subset["churn"].sum())
            rows.append((partition, label, f"{len(subset):,}", f"{churn:,}",
                         proportion_interval(churn, len(subset))))
    return table(["Partition", "Group", "Observations", "Churn labels", "Churn rate and 95% interval"], rows)


def audit_outreach(clean):
    holdout = clean.loc[clean["data_block"].eq("Test")]
    bundle = joblib.load(ROOT / "Project 2/Project_2_Churn_Model_EN.joblib")
    actual = holdout["churn"].to_numpy(dtype=bool)
    scores = bundle["pipeline"].predict_proba(holdout[bundle["feature_columns"]])[:, 1]
    rule = (holdout["support_calls"].ge(5) & holdout["payment_delay"].ge(20)).to_numpy()
    rng = np.random.default_rng(SEED)
    ranking = np.lexsort((rng.random(len(scores)), -scores))
    ranked_contacts = np.zeros(len(scores), dtype=bool)
    ranked_contacts[ranking[:rule.sum()]] = True
    categories, frequencies = np.unique(np.column_stack([actual, rule, ranked_contacts]), axis=0, return_counts=True)

    # Multinomial counts reproduce a paired customer bootstrap for these discrete outcomes.
    counts = rng.multinomial(len(actual), frequencies / len(actual), size=BOOTSTRAP_DRAWS)
    label_column, rule_column, model_column = categories.T
    rule_precision = (counts @ (label_column & rule_column)) / (counts @ rule_column)
    model_precision = (counts @ (label_column & model_column)) / (counts @ model_column)
    gap = actual[rule].mean() - actual[ranked_contacts].mean()
    lower, upper = np.quantile(rule_precision - model_precision, [0.025, 0.975])
    return table(["Measure", "Result"], [
        ("Matched contact count per method", f"{rule.sum():,}"),
        ("Retrospective rule precision", f"{actual[rule].mean():.2%}"),
        ("Model ranking precision", f"{actual[ranked_contacts].mean():.2%}"),
        ("Paired precision difference, rule minus model", f"{100 * gap:+.2f} percentage points"),
        ("Paired bootstrap 95% interval for the difference", f"[{100 * lower:+.2f}, {100 * upper:+.2f}] percentage points"),
    ])


def audit_churn_slices():
    folder = ROOT / "Churn Prediction"
    data = pd.read_csv(folder / "churn_prediction.csv").dropna(subset=["Churn"])
    aliases = {
        "PreferredPaymentMode": {"COD": "Cash on Delivery", "CC": "Credit Card"},
        "PreferredLoginDevice": {"Phone": "Mobile Phone"},
        "PreferedOrderCat": {"Mobile": "Mobile Phone"},
        "Gender": {},
        "MaritalStatus": {},
    }
    for column, values in aliases.items():
        data[column] = data[column].astype("string").str.strip().replace(values)

    bundle = joblib.load(folder / "Churn_Prediction_Pipelines.joblib")
    _, holdout = train_test_split(data, test_size=0.20, stratify=data["Churn"], random_state=SEED)
    probability = bundle["classifier_pipeline"].predict_proba(holdout[bundle["features"]])[:, 1]
    actual = holdout["Churn"].to_numpy(dtype=bool)
    flagged = probability >= bundle["decision_threshold"]
    groups = {
        "All holdout rows": np.ones(len(holdout), dtype=bool),
        "Complaint recorded": holdout["Complain"].eq(1).to_numpy(),
        "No complaint recorded": holdout["Complain"].eq(0).to_numpy(),
    }
    rows = []
    for label, group in groups.items():
        selected = group & flagged
        positives = group & actual
        true_positives = int((selected & actual).sum())
        rows.append((label, int(group.sum()), int(positives.sum()), int(selected.sum()),
                     proportion_interval(true_positives, int(selected.sum())),
                     proportion_interval(true_positives, int(positives.sum()))))
    return table(["Holdout slice", "Rows", "Churn labels", "Flagged", "Precision and 95% interval",
                  "Recall and 95% interval"], rows)


def audit_sales_exports():
    folder = ROOT / "Sales Forecasting SKU"
    original = pd.read_csv(folder / "Sales_Forecast_SKU_14_periods.csv", dtype={"sku": str})
    daily = pd.read_csv(folder / "Sales_Forecast_SKU_Daily_Planning.csv", dtype={"SKU": str})
    model = joblib.load(folder / "Sales_Forecast_Pipeline.joblib")
    shap = pd.read_csv(folder / "Sales_Forecast_SHAP_Global.csv", index_col=0)
    source_keys = original.set_index(["date", "sku"])["forecast_qty"].sort_index()
    anchors = daily.loc[daily["estimate_type"].eq("model_forecast")].set_index(["Date", "SKU"])["qty"].sort_index()
    pd.testing.assert_series_equal(source_keys, anchors, check_names=False)
    assert source_keys.index.is_unique and not daily.duplicated(["Date", "SKU"]).any()
    assert original["forecast_method"].unique().tolist() == [model["selected_forecast_method"]]
    assert original["sku"].nunique() == len(model["sku_list"])
    assert original["date"].nunique() == model["horizon_periods"]
    assert shap.index.isin(model["selected_features"]).all()
    return table(["Artifact check", "Result"], [
        ("Selected model identity", model["selected_forecast_method"]),
        ("Unique model forecast date and SKU pairs", f"{len(source_keys):,}"),
        ("Matching daily planning anchors", f"{len(anchors):,} of {len(source_keys):,}"),
        ("Interpolated planning rows", f"{daily['estimate_type'].eq('interpolated_planning_estimate').sum():,}"),
        ("Highest global SHAP feature", shap.iloc[:, 0].idxmax()),
    ])


def main():
    destination = ROOT / "research/EVIDENCE.md"
    clean = pd.read_csv(PROJECT_ONE)
    report = f"""# Retrospective Evidence Checks

Regenerate this file with `python research/audit.py` from the repository root after installing the documented dependencies. The audit reads the existing datasets and model artifacts and leaves the fitted models unchanged.

## 1. Churn EDA: report denominators and uncertainty

The two-signal group consists of at least five support calls and at least 20 days of payment delay. Wilson intervals summarize sampling precision under a binomial approximation. If observations are dependent or the source population is shifted, these intervals can overstate generalizability.

{audit_eda(clean)}

## 2. Churn prediction: compare at the same contact count

The original Test cohort is scored with the saved model. Its ranking is cut at the retrospective rule's contact count. The paired bootstrap resamples the two frozen decisions for the same customer. The interval measures uncertainty in this observed-cohort comparison. Rule discovery, model selection and transfer to another period are outside this estimate.

{audit_outreach(clean)}

## 3. Churn classifier: check how the threshold performs by complaint status

Use the original stratified holdout seed and the saved threshold. Precision is the share of flagged customers who churned. Recall is the share of churned customers flagged. The complaint split is a feature slice for error analysis. The intervals describe this holdout and include denominators for context.

{audit_churn_slices()}

## 4. Sales forecasting: reconcile the published artifacts

The forecast CSV and the model days in the daily planning file match by date and SKU. The checks also compare the model name, SKU coverage, horizon and SHAP feature names against the saved bundle. They establish consistency of the published outputs. Measuring daily error still requires observed daily quantities.

{audit_sales_exports()}
"""
    destination.write_text(report, encoding="utf-8")
    print(f"Wrote {destination.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
