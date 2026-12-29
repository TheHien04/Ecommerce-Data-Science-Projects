# Project 2: Customer Churn Prediction

[English notebook](Project_2_Churn_Prediction_EN.ipynb) · [English report](Project_2_Churn_Prediction_EN.html) · [Vietnamese notebook](Project_2_Churn_Prediction.ipynb) · [Vietnamese report](Project_2_Churn_Prediction.html)

## Objective

Build a churn classifier and evaluate whether its rankings can help a retention team with limited contact capacity. This project uses the cleaned customer observations from [Project 1](../Project%201_EDA/README.md), which describe customer attributes, usage, support and payments.

## Training and evaluation

| Step | Design |
|---|---|
| Data split | Split the original Train partition into fit and validation sets. Reserve all 64,374 observations from the original Test partition for holdout evaluation. |
| Preprocessing | Impute and encode inside scikit-learn pipelines. Scale numeric features where appropriate. Exclude customer ID and partition labels from model inputs. |
| Model comparison | Evaluate a prior-based Dummy classifier, Logistic Regression and Histogram Gradient Boosting. Select the model and decision threshold on validation. |
| Holdout analysis | Report average precision, ROC-AUC, confusion matrix, precision, recall, specificity, F1 and Brier score. Compare outreach strategies at fixed contact budgets. |

## Results and implications

| Holdout measure | Selected model |
|---|---:|
| Average precision | 0.6420 |
| ROC-AUC | 0.7349 |
| Precision at the validation threshold | 48.81% |
| Recall at the validation threshold | 99.87% |
| Test observations flagged | 96.91% |

The high recall comes with a workload close to contacting the entire holdout. At a **10% contact budget**, model ranking has **67.61% precision**. The expected precision of random selection is **47.37%**. The retrospective support and payment rule from Project 1 has **88.22% expected precision** at that budget when ties are resolved randomly within a rule group.

The rule was explored on this dataset. Compare it and the model prospectively on a new cohort before using either for customer contact. Confirm that each feature is available before the prediction date and evaluate probability calibration on that cohort.

## Run and reuse

Run after generating a cleaned CSV in Project 1, or use either checked-in cleaned export. The notebooks expect ten predictor fields and save the fitted pipeline, feature order and validation threshold. The [English bundle](Project_2_Churn_Model_EN.joblib) and [Vietnamese bundle](Project_2_Churn_Model.joblib) can be loaded with the repository's documented scikit-learn version.
