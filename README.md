# E-commerce Data Science Projects

Four projects on customer retention and inventory planning, from exploratory analysis to model evaluation and forecast interpretation. Project 1 prepares the data used by Project 2. The churn segmentation and sales forecasting projects use separate datasets.

## Project directory

| Project | English notebook and report | Vietnamese notebook and report |
|---|---|---|
| [1. Customer Churn EDA](Project%201_EDA/README.md) | [Notebook](Project%201_EDA/Project_1_Churn_EDA_EN.ipynb) · [HTML](Project%201_EDA/Project_1_Churn_EDA_EN.html) | [Notebook](Project%201_EDA/Project_1_Churn_EDA.ipynb) · [HTML](Project%201_EDA/Project_1_Churn_EDA.html) |
| [2. Customer Churn Prediction](Project%202/README.md) | [Notebook](Project%202/Project_2_Churn_Prediction_EN.ipynb) · [HTML](Project%202/Project_2_Churn_Prediction_EN.html) | [Notebook](Project%202/Project_2_Churn_Prediction.ipynb) · [HTML](Project%202/Project_2_Churn_Prediction.html) |
| [3. Churn Prediction and Segmentation](Churn%20Prediction/README.md) | [Notebook](Churn%20Prediction/Churn_Prediction_EDA_ML_Clustering_EN.ipynb) · [HTML](Churn%20Prediction/Churn_Prediction_Report_EN.html) | [Notebook](Churn%20Prediction/Churn_Prediction_EDA_ML_Clustering.ipynb) · [HTML](Churn%20Prediction/Churn_Prediction_Report.html) |
| [4. SKU Sales Forecasting](Sales%20Forecasting%20SKU/README.md) | [Notebook](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU.ipynb) · [HTML](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_Report.html) | [Notebook](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_VI.ipynb) · [HTML](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_Report_VI.html) |

GitHub can render the notebooks with their saved outputs. Download an HTML report and open it in a browser to read the report without running Python.

## Questions and findings

| Project | Question | Result and interpretation |
|---|---|---|
| 1. Churn EDA | Which behaviors are associated with churn? | The cleaned dataset contains **505,206 observations**. On the original Test partition, **88.22%** of observations with at least five support calls and at least 20 days of payment delay were labeled churned. This is a descriptive finding for designing a retention trial. |
| 2. Churn prediction | Can a classifier prioritize customers within a contact budget? | Histogram Gradient Boosting reaches **0.6420 average precision** and **0.7349 ROC-AUC** on the original Test partition. The threshold selected on validation flags **96.91%** of Test, motivating a separate evaluation at fixed outreach budgets. |
| 3. Churn and segmentation | Which customers are at risk, and how do customers who already churned differ? | Extra Trees reaches **0.9747 average precision** on a stratified random holdout. KMeans finds two groups among 948 churned customers. A silhouette score near **0.19** indicates substantial overlap between the groups. |
| 4. Sales forecasting | How many units will ship by SKU, and which inputs drive that forecast? | Direct boosting reaches **51.6% WAPE** across rolling validation and **82.3%** in the final window. The same-weekday baseline reaches **70.5%** in the final window. The evaluation follows the source's two-day observation cadence. |

The two churn classification projects use different datasets and holdout designs. Their scores describe performance within their own experiments. Average precision measures how well predicted scores rank churned customers. WAPE is total absolute forecast error divided by total actual units, with smaller values indicating better forecasts.

## Reproduce the work

The saved outputs were generated with Python 3.9. From the repository root, create an environment and install the shared dependencies.

```bash
git clone https://github.com/TheHien04/Ecommerce-Data-Science-Projects.git
cd Ecommerce-Data-Science-Projects
python3.9 -m venv .venv
source .venv/bin/activate
python -m pip install -r "Sales Forecasting SKU/requirements.txt"
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`. In VS Code, open the repository, select the environment as the notebook kernel, and choose **Run All**. Run Project 1 before Project 2 if you want to regenerate the cleaned data. Projects 3 and 4 can run independently.

## Repository contents

- **Project 1** includes the input CSV and two cleaned exports. The language versions assign different display labels to the same source partitions.
- **Project 2** includes the classification notebooks, reports and fitted model bundles. Its data comes from Project 1.
- **Churn Prediction** includes its own input CSV and a bundle containing the classifier, decision threshold and clustering artifacts.
- **Sales Forecasting SKU** includes shipment data, forecasts at the source cadence, a daily planning scenario with interpolation flags, a SHAP summary and a fitted model bundle.

Use the documented dependency versions to load the saved model bundles. The project guides identify the tables and outputs to inspect when reproducing each result.

## Research evidence and follow-up

[Retrospective evidence checks](research/EVIDENCE.md) include churn-rate intervals, a paired comparison at equal outreach capacity, complaint-slice error analysis, and checks that the published sales forecasts match the planning and model artifacts. Reproduce these tables with `python research/audit.py`. The [prospective evaluation protocol](research/PROTOCOL.md) specifies how to test the conclusions on newly collected data.
