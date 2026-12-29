# Churn Prediction and Customer Segmentation

[English notebook](Churn_Prediction_EDA_ML_Clustering_EN.ipynb) · [English HTML](Churn_Prediction_Report_EN.html) · [Notebook tiếng Việt](Churn_Prediction_EDA_ML_Clustering.ipynb) · [HTML tiếng Việt](Churn_Prediction_Report.html)

## Objective and data

Use the standalone `churn_prediction.csv` dataset to describe behavior associated with churn, train a classifier, and segment customers who already churned. The dataset contains **5,630 customers** across 20 columns, with **948 churn labels (16.84%)**. Customer ID is excluded from model inputs.

## Method and results

- Audit missing values and normalize equivalent category labels. Compare churn by complaints, preferred categories and customer behavior.
- Compare Logistic Regression, Random Forest and Extra Trees using stratified cross-validation. Choose the decision threshold from out-of-fold predictions. On the random holdout, Extra Trees reaches **0.9747 AP** and **0.9937 ROC-AUC**. The notebook reports repeated validation, a bootstrap AP interval and sensitivity to the complaint and last-order timing fields.
- Fit KMeans separately on churned customers. The selected **two clusters** contain **221** and **727** customers. Median ARI across 20 subsamples is **0.978**, while silhouette is about **0.19**. Assignments are fairly stable under this sampling check, and the groups still overlap in feature space.

The saved bundle contains the classifiers' preprocessing pipeline and threshold, plus the KMeans preprocessing and fitted clustering model. Apply the notebook's category normalization before inference. Verify when features are recorded and use a future holdout to assess performance over time.

## Tiếng Việt

Phần phân loại dự đoán nguy cơ churn. Phần KMeans chỉ mô tả khách đã churn để đề xuất thử nghiệm tái kích hoạt theo nhóm. Dùng nhóm đối chứng để đo hiệu quả thực của ưu đãi.
