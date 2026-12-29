# SKU Sales Forecasting

[English notebook](Sales_Forecasting_by_SKU.ipynb) · [English report](Sales_Forecasting_by_SKU_Report.html) · [Vietnamese notebook](Sales_Forecasting_by_SKU_VI.ipynb) · [Vietnamese report](Sales_Forecasting_by_SKU_Report_VI.html)

## Objective and source data

Forecast units shipped by SKU and date, explain selected predictions with TreeSHAP, and assess the risks of underforecasting and overforecasting during replenishment. The [source CSV](data.csv) contains **48,363 shipment records**, **676 SKUs**, six sales channels and **184 dates**, all spaced two calendar days apart. It ends on **January 2, 2022**.

Sum quantities across channels for each SKU and observed date. The pipeline treats a missing SKU row on an observed date as zero shipments and clips negative corrections before aggregation. Shipments can understate demand during a stockout. A calendar date absent from the source has no observed target for this evaluation.

## Forecast design

- Build lag, rolling, calendar and activity features using information available before each forecast origin.
- Compare four historical baselines, recursive Random Forest and two direct gradient boosting models. Direct models use the forecast step and calendar date to predict each horizon using history fixed at the origin.
- Select the model by pooled WAPE across four rolling validation windows. Each window covers 28 calendar days. The last 28-day window is reported separately as a reused retrospective holdout.
- Use TreeSHAP for global feature importance and a local waterfall explanation. The base value and feature contributions sum to the raw model output before rounding.

## Results

| Method | Rolling validation WAPE | Final window WAPE | Final 28-day cumulative WAPE per SKU |
|---|---:|---:|---:|
| Direct boosting with squared error | **51.6%** | 82.3% | 55.3% |
| Same-weekday mean | 52.8% | **70.5%** | **31.9%** |

Direct boosting was selected on validation. The same-weekday mean performs better in the final window and produces fewer excess forecast units, while direct boosting produces fewer missed units over the 28-day cumulative horizon. Choosing a replenishment policy also requires the costs of shortages and excess inventory. The forecast ranking should be reassessed in a fresh period with stock availability and daily shipment history.

## Outputs and lookup

| Artifact | Contents |
|---|---|
| [Source-cadence forecast](Sales_Forecast_SKU_14_periods.csv) | 9,464 forecasts over 14 supported dates and 676 SKUs. |
| [Daily planning estimates](Sales_Forecast_SKU_Daily_Planning.csv) | 18,928 rows. A status distinguishes model forecast dates from dates estimated by interpolation. |
| [SHAP importance](Sales_Forecast_SHAP_Global.csv) | Mean absolute feature contributions in shipped units. |
| [Model bundle](Sales_Forecast_Pipeline.joblib) | Fitted models, feature order, selected method and shipment history. |

Run either notebook with the [documented dependencies](requirements.txt). The lookup accepts ISO date strings and SKU codes, returns a quantity for supported pairs and reports the reason for missing forecasts. The January 2022 exports demonstrate the workflow on the supplied data. Daily forecast accuracy requires observed quantities on intervening days.
