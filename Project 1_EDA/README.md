# Project 1: Customer Churn Exploratory Data Analysis

[English notebook](Project_1_Churn_EDA_EN.ipynb) · [English report](Project_1_Churn_EDA_EN.html) · [Vietnamese notebook](Project_1_Churn_EDA.ipynb) · [Vietnamese report](Project_1_Churn_EDA.html)

## Business question

Which customer behaviors are associated with churn, and which patterns suggest an intervention worth testing? The analysis examines support interactions, payment delays, usage, spending and subscription details.

## Data and observation key

The assignment CSV combines the original Train and Test partitions from the customer churn dataset. The notebooks verify the partitions using checksums. Customer IDs can repeat across partitions, so the observation key is the **source partition and customer ID**. [Original dataset](https://www.kaggle.com/datasets/muhammadshahidazeem/customer-churn-dataset)

| Partition | Clean observations | Churn labels |
|---|---:|---:|
| Original Train | 440,832 | 249,999 |
| Original Test | 64,374 | 30,493 |
| Combined | **505,206** | **280,492** |

## Analysis workflow

1. Audit data types, missing values, duplicate records, identifier reuse and target prevalence.
2. Normalize category labels and check numeric ranges. Review extreme values with the interquartile range and retain observations that fall within valid business ranges.
3. Compare distributions and churn rates across the source partitions. Show group counts alongside rates and examine correlations with the churn label.
4. Examine the combined signal of support calls and payment delay. Recalculate the result after excluding numeric IDs that occur in both partitions to see how the population and estimate change.

## Findings and proposed action

In the original Test partition, **19,269 observations** had at least five support calls and at least 20 days of payment delay. **88.22%** were labeled churned. Excluding numeric IDs that also appear in the other partition reduces this Test group to **567 observations**, a smaller and different population. The primary analysis therefore uses the partition and ID together.

The notebooks also show that monthly-contract churn differs sharply between Train and Test. Use the support and payment findings to formulate a pilot on active accounts. Track whether customer outreach resolves the issue and lowers subsequent churn relative to a control group.

## Run and reuse

Run either notebook against [the supplied CSV](customer_churn_dataset.csv). The [Vietnamese cleaned export](customer_churn_dataset_cleaned.csv) and [English cleaned export](customer_churn_dataset_cleaned_EN.csv) preserve the source partition and are accepted by [Project 2](../Project%202/README.md).
