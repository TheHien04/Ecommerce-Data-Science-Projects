# Project 1 · Customer Churn EDA

[English notebook](Project_1_Churn_EDA_EN.ipynb) · [English HTML](Project_1_Churn_EDA_EN.html) · [Notebook tiếng Việt](Project_1_Churn_EDA.ipynb) · [HTML tiếng Việt](Project_1_Churn_EDA.html)

## Objective and data

Identify usage, support, payment and subscription patterns associated with customer churn, then turn those findings into testable retention actions. The supplied CSV combines the original Train and Test files. The notebooks verify file partitions using checksums and analyze records at the partition–ID level. An ID may reappear in the other partition. [Dataset source](https://www.kaggle.com/datasets/muhammadshahidazeem/customer-churn-dataset)

- Input: `customer_churn_dataset.csv`.
- Cleaned outputs: `customer_churn_dataset_cleaned.csv` and `customer_churn_dataset_cleaned_EN.csv`. Project 2 accepts either.
- Main analysis: audit missing values and duplicates, standardize categories, validate ranges, review extreme observations using IQR, then compare numeric distributions, category churn rates, correlations and combined risk signals.

## Findings

The cleaned data contains **505,206 observations** and **280,492 churn labels**. In the original Test partition, the **19,269 observations** with at least five support calls and at least twenty days of payment delay have **88.22% churn**. Monthly-contract churn differs sharply between the two partitions, so the notebook reports both sample sizes and partition-specific rates.

The sensitivity check shows how excluding IDs repeated across partitions changes the sample. Only **567** observations remain in the Test two-signal group under that filter. The main analysis uses the partition–ID key. Use the findings to design a controlled outreach pilot and confirm outcomes on active customers with recorded observation dates.

## Tiếng Việt

Bài rà chất lượng dữ liệu, kiểm tra phân phối và phân tích churn theo từng nhóm. Khi trình bày, đọc tỷ lệ cùng mẫu số và phân biệt tín hiệu mô tả với hiệu quả thật của chương trình giữ chân.
