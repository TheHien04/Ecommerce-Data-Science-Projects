# Project 2 · Customer Churn Prediction

[English notebook](Project_2_Churn_Prediction_EN.ipynb) · [English HTML](Project_2_Churn_Prediction_EN.html) · [Notebook tiếng Việt](Project_2_Churn_Prediction.ipynb) · [HTML tiếng Việt](Project_2_Churn_Prediction.html)

## Objective and workflow

Train a classifier using the cleaned observations from [Project 1](../Project%201_EDA/README.md). The notebooks load either cleaned CSV and preserve the original Test partition. Fit and validation are split inside the original Train partition. The assignment introduction mentions credit cards, while this project follows the Project 1 data on customer attributes, support, usage and payments.

Numeric and categorical preprocessing are applied in scikit-learn pipelines. The notebook compares a prior-based Dummy, Logistic Regression and Histogram Gradient Boosting. Model and threshold selection take place on validation. Holdout evaluation includes AP, ROC-AUC, precision, recall, F1, specificity, confusion matrices and a Brier score.

## Results and outreach decision

Histogram Gradient Boosting reaches **0.6420 AP** and **0.7349 ROC-AUC** on the original Test partition. The validation threshold flags **96.91%** of Test, with specificity near **5.75%**. This is a difficult workload for a retention team despite near-perfect recall.

The budget analysis compares model ranking, random selection and a retrospective rule from Project 1 at the same contact capacity. At 10% capacity, model precision is **67.61%** and expected rule precision is **88.22%**. The rule was explored using this dataset, so compare both approaches on a new period before choosing an outreach policy.

## Tiếng Việt

Bài lưu pipeline đã fit, danh sách biến và ngưỡng để minh họa suy luận. Khi bảo vệ, giải thích riêng khả năng xếp hạng, độ tin cậy của xác suất và số khách bị gắn cờ ở ngưỡng đã chọn.
