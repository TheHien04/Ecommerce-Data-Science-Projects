# Rà soát bốn project Machine Learning

Điểm dưới đây là ước lượng theo yêu cầu trong bốn file đề và bằng chứng trong bài. Một kết quả yếu trên tập kiểm tra vẫn có giá trị nếu quy trình đánh giá đúng và bài giải thích được giới hạn.

| Project | Ước lượng | Mức đáp ứng đề và điểm cần bảo vệ |
|---|---:|---|
| Project 1 · Churn EDA | 9–9,5/10 | Đủ năm nhóm tiêu chí. Bản Anh xác minh nguồn và phân tích độ nhạy chi tiết hơn. |
| Project 2 · Churn Prediction | Khoảng 9/10 | Đủ pipeline theo rubric và dùng Test gốc. Cần giải thích độ tin cậy của xác suất, ngưỡng và kết quả so với quy tắc đối chiếu. |
| Churn Prediction · EDA, ML, KMeans | Khoảng 9/10 | Đủ ba phần chính. Cụm dùng để đặt giả thuyết giữ chân vì độ tách cụm yếu. |
| Sales Forecasting SKU | 8,5–9/10 | Có mô hình, backtest, SHAP và đầu ra theo SKU. Đầu ra đủ ngày đã được gắn nhãn cho dòng nội suy. Sai số hằng ngày chưa đo được. |

## Project 1 · Churn EDA

- Kiểm tra quy mô, kiểu dữ liệu, missing, duplicate, phân bố nhãn và phân bố biến. IQR được dùng để rà soát các giá trị cực trị. Bài giải thích vì sao giữ các giá trị hành vi hợp lệ.
- Bộ sạch có **505.206 lượt quan sát** và **280.492 lượt churn**. Khóa phân tích là cặp phân vùng và ID. Cả hai bản xác minh Train/Test bằng checksum. Khi loại mã số xuất hiện ở cả hai phân vùng, nhóm có đồng thời hai dấu hiệu trên Test còn 567 lượt, từ 19.269 lượt. Mẫu còn lại nhỏ và có thành phần thay đổi, nên dùng kết quả chính theo khóa phân vùng và ID.
- Đọc churn theo hợp đồng, gói và trễ thanh toán cùng mẫu số. Tỷ lệ **88,22%** trong nhóm có đồng thời hai dấu hiệu trên Test mô tả dữ liệu quan sát. Tác động của chương trình giữ chân phải được đo bằng thử nghiệm.

## Project 2 · Churn Prediction

- Tiếp nối dữ liệu sạch từ Project 1. Notebook ghi rõ phần mở đầu của đề nói về giao dịch thẻ tín dụng, còn file trong bài mô tả hỗ trợ, thanh toán và sử dụng dịch vụ.
- Fit và Validation lấy từ Train gốc. Test dùng phân vùng nguồn riêng. Các phép biến đổi nằm trong pipeline và ID được loại khỏi đầu vào.
- Trên Test, Histogram Gradient Boosting đạt **AP 0,6420** và **ROC-AUC 0,7349**. Ngưỡng chốt ở Validation gắn cờ **96,91%** lượt Test và specificity chỉ **5,75%**. Bảng mới so sánh ngân sách liên hệ 5%, 10%, 20% và 30% với cả chọn ngẫu nhiên. Ở cùng khối lượng chăm sóc, quy tắc hồi cứu từ Project 1 có precision **88,22%**, so với **69,44%** của mô hình. Cần đánh giá lại quy tắc trên mẫu mới.
- Khi bảo vệ, tách khả năng xếp hạng, chất lượng xác suất và tính phù hợp của ngưỡng với ngân sách chăm sóc.

## Churn Prediction · EDA, mô hình và phân cụm

- Đã sửa lỗi căn index làm bảng nhãn hiện NaN, đồng bộ các trung vị hành vi và sửa mô tả danh mục cụm 0 ở cả hai ngôn ngữ.
- Chọn mô hình bằng cross-validation trên Train. Ngưỡng lấy từ dự đoán ngoài fold. AP Test **0,9747** đến từ phép chia ngẫu nhiên. Thiếu mốc ghi nhận đặc trưng và nhãn nên chưa đánh giá được dự báo theo thời gian.
- KMeans chạy riêng trên **948 khách đã churn**. Silhouette khoảng **0,19** cho thấy cụm chồng lấn. ARI trung vị **0,978** và nhỏ nhất **0,910** qua 20 lần lấy mẫu lại cho thấy cách gán cụm khá ổn định trong bộ dữ liệu này. ARI cao đo sự nhất quán của cách gán nhãn, còn silhouette thấp đo độ tách yếu. Cụm 0 có **221** khách, Fashion chiếm **37,6%** và Mobile Phone **18,6%**. Cụm 1 có **727** khách, Mobile Phone chiếm **72,8%**.

## Sales Forecasting SKU

- Đề yêu cầu Date, SKU, qty và SHAP. Notebook có ví dụ tra cứu và SHAP toàn cục, từng dự báo. Có **9.464 dự báo** cho 676 SKU trên 14 ngày theo nhịp dữ liệu.
- File kế hoạch đủ 28 ngày có **18.928 dòng**. Giá trị giữa hai ngày được hỗ trợ dùng nội suy theo SKU và được gắn nhãn riêng. Dữ liệu nguồn cách 2 ngày, nên chưa đo được sai số hằng ngày.
- Mô hình được chọn đạt **51,6% WAPE** qua bốn cửa sổ validation và **82,3%** trên giai đoạn cuối đã được xem trong bản trước. Trung bình theo cùng thứ trong tuần đạt **70,5%** trên giai đoạn cuối. Cần giữ baseline để đối chiếu trên dữ liệu mới.
- Sai số chính vẫn tính hai ngày có số dòng giao hàng bất thường. Kết quả độ nhạy được trình bày riêng. Cần đối chiếu dữ liệu giao hàng và tồn kho để xác định nguyên nhân.

- Bảng theo kỳ nhập hàng 14 và 28 ngày cộng dồn riêng từng SKU. Ở kỳ 28 ngày trên giai đoạn cuối, WAPE là **55,3%** với boosting và **31,9%** với trung bình theo cùng thứ. Baseline giảm lượng dự báo dư và tăng lượng dự báo thiếu. Cần chi phí của hai dạng sai số để chọn chính sách tồn kho.

## Các bản tiếng Việt và tiếng Anh

| Project | Tiếng Việt | Tiếng Anh |
|---|---|---|
| Project 1 | [Notebook](Project%201_EDA/Project_1_Churn_EDA.ipynb) · [HTML](Project%201_EDA/Project_1_Churn_EDA.html) | [Notebook](Project%201_EDA/Project_1_Churn_EDA_EN.ipynb) · [HTML](Project%201_EDA/Project_1_Churn_EDA_EN.html) |
| Project 2 | [Notebook](Project%202/Project_2_Churn_Prediction.ipynb) · [HTML](Project%202/Project_2_Churn_Prediction.html) | [Notebook](Project%202/Project_2_Churn_Prediction_EN.ipynb) · [HTML](Project%202/Project_2_Churn_Prediction_EN.html) |
| Churn Prediction | [Notebook](Churn%20Prediction/Churn_Prediction_EDA_ML_Clustering.ipynb) · [HTML](Churn%20Prediction/Churn_Prediction_Report.html) | [Notebook](Churn%20Prediction/Churn_Prediction_EDA_ML_Clustering_EN.ipynb) · [HTML](Churn%20Prediction/Churn_Prediction_Report_EN.html) |
| Sales Forecasting | [Notebook](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_VI.ipynb) · [HTML](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_Report_VI.html) | [Notebook](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU.ipynb) · [HTML](Sales%20Forecasting%20SKU/Sales_Forecasting_by_SKU_Report.html) |
