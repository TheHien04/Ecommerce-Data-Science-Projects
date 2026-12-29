# SKU Sales Forecasting

[English notebook](Sales_Forecasting_by_SKU.ipynb) · [English HTML](Sales_Forecasting_by_SKU_Report.html) · [Notebook tiếng Việt](Sales_Forecasting_by_SKU_VI.ipynb) · [HTML tiếng Việt](Sales_Forecasting_by_SKU_Report_VI.html)

## Objective and data

Forecast units shipped by date and SKU, explain individual forecasts with TreeSHAP and assess errors over replenishment lead times. The supplied `data.csv` has **48,363 shipment rows**, **676 SKUs**, six channels and **184 dates spaced two days apart**. Channel quantities are aggregated by SKU and observed date. Missing SKU rows within an observed date are treated as zero shipments, an assumption that matters if collection is incomplete.

## Validation and findings

Lag, rolling and history features use only information available at the forecast origin. The notebook evaluates seven forecasting methods over four rolling validation windows with 28-day calendar horizons. The final window was seen in an earlier project version and is reported as a reused retrospective holdout.

- Direct gradient boosting is selected on validation with **51.6% WAPE** and reaches **82.3%** in the final window. The same-weekday baseline reaches **70.5%** in that window.
- Over the final 28-day lead time, the per-SKU cumulative WAPE is **55.3%** for boosting and **31.9%** for the same-weekday baseline. The notebook also reports shortage and excess forecast units separately.
- TreeSHAP explains the fitted model globally and shows additive unit contributions to an individual raw forecast. Same-weekday historical mean is the largest global contributor in this run.

## Outputs

| File | Contents |
|---|---|
| `Sales_Forecast_SKU_14_periods.csv` | 9,464 forecasts following the source cadence. |
| `Sales_Forecast_SKU_Daily_Planning.csv` | 18,928 planning rows, with forecast and interpolated rows labeled separately. |
| `Sales_Forecast_SHAP_Global.csv` | Global SHAP importance in quantity units. |
| `Sales_Forecast_Pipeline.joblib` | Fitted models and metadata used for the forecast. |

## Tiếng Việt

Lượng giao là biến mục tiêu quan sát được. Bảng đủ 28 ngày có dùng nội suy cho các ngày xen kẽ. Muốn đo sai số hằng ngày cần nguồn ghi đủ ngày và phân biệt được ngày không bán với ngày thiếu dữ liệu. Kết quả dự báo năm 2022 là minh họa theo dữ liệu đề.
