# Churn Prediction and Customer Segmentation

[English notebook](Churn_Prediction_EDA_ML_Clustering_EN.ipynb) · [English report](Churn_Prediction_Report_EN.html) · [Vietnamese notebook](Churn_Prediction_EDA_ML_Clustering.ipynb) · [Vietnamese report](Churn_Prediction_Report.html)

## Business questions

1. Which recorded behaviors are associated with churn?
2. Can a classifier identify customers with a higher risk of churn?
3. Among customers who already churned, do distinct behaviors suggest different win-back offers?

The standalone [assignment CSV](churn_prediction.csv) contains **5,630 customers**, 20 columns and **948 churn labels (16.84%)**. Customer ID is excluded from the model features. After normalizing category aliases and reviewing missing values, the EDA shows that **31.7%** of customers with a complaint churned, compared with **10.9%** of customers without one. This difference describes the supplied cohort.

## Supervised prediction

Compare Logistic Regression, Random Forest and Extra Trees with stratified cross-validation on Train. Fit preprocessing within each fold and select the classification threshold from out-of-fold predictions. Evaluate the selected Extra Trees model on a stratified random holdout of 1,126 customers.

| Holdout metric | Result |
|---|---:|
| Average precision | 0.9747 |
| ROC-AUC | 0.9937 |
| Precision | 0.9072 |
| Recall | 0.9263 |
| F1 | 0.9167 |

Repeated cross-validation gives a mean AP of **0.9364**. When both complaint status and days since the last order are neutralized, holdout AP is **0.9472**. This checks sensitivity to two fields that may be recorded near churn. A genuinely later dataset with defined feature and outcome dates is needed for temporal validation.

## Segmentation of customers who churned

Fit KMeans on the 948 already churned customers. Compare cluster counts using silhouette and inertia. The selected two groups contain **221** and **727** customers. The smaller group has median tenure of 5 and a median of 7 orders, versus tenure of 1 and 2 orders in the larger group.

The silhouette score is about **0.19**, so the groups overlap substantially. Repeated subsampling gives a median adjusted Rand index of **0.978**, indicating that assignments were stable in this check. Stability concerns consistency of assignments, while silhouette describes separation. Segment-based offers are candidates for a controlled win-back experiment.

## Run and reuse

Run either notebook with the assignment CSV. The [saved bundle](Churn_Prediction_Pipelines.joblib) contains the classifier, preprocessing, decision threshold and clustering artifacts. Apply the documented category aliases before scoring new data. Use the clustering workflow with customers already labeled as churned.
