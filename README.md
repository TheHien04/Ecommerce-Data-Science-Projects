# E-commerce Data Science Projects

Four notebook projects on customer retention and inventory planning. Each project includes an English and a Vietnamese notebook, an HTML report in both languages, and a guide to its data, methods, and results.

## Projects

| Project | Question | English | Tiếng Việt |
|---|---|---|---|
| 1 · Customer churn EDA | Which behaviors are associated with customer churn? | [Notebook](Project%201_EDA/Project_1_Churn_EDA_EN.ipynb) · [HTML](Project%201_EDA/Project_1_Churn_EDA_EN.html) | [Notebook](Project%201_EDA/Project_1_Churn_EDA.ipynb) · [HTML](Project%201_EDA/Project_1_Churn_EDA.html) |
| 2 · Customer churn prediction | Can a classifier prioritize outreach on the original holdout partition? | [Notebook](Project%202/Project_2_Churn_Prediction_EN.ipynb) · [HTML](Project%202/Project_2_Churn_Prediction_EN.html) | [Notebook](Project%202/Project_2_Churn_Prediction.ipynb) · [HTML](Project%202/Project_2_Churn_Prediction.html) |
| 3 · Churn prediction and segmentation | Which customers are at risk, and how do customers who already churned differ? | [Notebook](Churn%20Prediction/Churn_Prediction_EDA_ML_Clustering_EN.ipynb) · [HTML](Churn%20Prediction/Churn_Prediction_Report_EN.html) | [Notebook](Churn%20Prediction/Churn_Prediction_EDA_ML_Clustering.ipynb) · [HTML](Churn%20Prediction/Churn_Prediction_Report.html) |
| 4 · SKU sales forecasting | How many units will ship by SKU, and what drives the forecast? | [Notebook](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU.ipynb) · [HTML](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_Report.html) | [Notebook](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_VI.ipynb) · [HTML](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_Report_VI.html) |

GitHub can display notebook outputs inline. To read an HTML report in a browser, download the file from GitHub and open the downloaded copy.

## Results at a glance

| Project guide | Main result | How to read it |
|---|---|---|
| [Project 1](Project%201_EDA/README.md) | 505,206 clean observations. The two-signal group has 88.22% churn in the original Test partition. | An observation is a partition–ID pair. The descriptive rates support hypotheses for a retention pilot. |
| [Project 2](Project%202/README.md) | Holdout AP 0.6420 and ROC-AUC 0.7349. The selected threshold flags 96.91% of the holdout. | Ranking performance, probability quality and the workload caused by a threshold are separate outcomes. |
| [Churn prediction](Churn%20Prediction/README.md) | Extra Trees holdout AP 0.9747. KMeans finds two exploratory groups among 948 churned customers. | The classifier uses a random holdout. A silhouette near 0.19 indicates substantial cluster overlap. |
| [Sales forecasting](Sales%20Forecasting%20SKU/README.md) | Direct boosting WAPE 51.6% across validation and 82.3% in the final window. The same-weekday baseline reaches 70.5% in the final window. | Results are for a two-day observation cadence. The separate daily planning file marks interpolated rows. |

## Run the notebooks

Clone the repository. From its root, create an environment using Python 3.9, the version used for the saved outputs.

```bash
python3.9 -m venv .venv
source .venv/bin/activate
python -m pip install -r "Sales Forecasting SKU/requirements.txt"
```

In VS Code, open the cloned repository, select the virtual environment as the notebook kernel, and choose **Run All**. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

Project 2 reads the cleaned Project 1 data. If you want to regenerate it, run Project 1 first. The standalone Churn Prediction and Sales Forecasting projects use their own inputs. Fitted model bundles are tied to the scikit-learn environment used to save them. Re-run the relevant notebook to rebuild a bundle if you change versions.

## Phần tiếng Việt

Bốn bài lần lượt phân tích hành vi rời bỏ, xây mô hình phân loại, phân cụm khách đã churn và dự báo lượng giao hàng theo SKU. Các link ở bảng đầu mở đúng phiên bản ngôn ngữ. Đọc [bản rà soát chung](Review_Project_ML.md) để đối chiếu yêu cầu đề, kết quả và các giới hạn khi bảo vệ bài.

Most data and assignment files were supplied for coursework. Source links are recorded in the project guides where known.
