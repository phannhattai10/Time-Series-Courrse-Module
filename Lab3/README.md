# Lab 3 — Dự báo chuỗi thời gian bằng XGBoost

Tạo các biến trễ để dự đoán giá trị tiếp theo. Chia dữ liệu theo thời gian, huấn luyện XGBoost và xác định độ trễ nào đóng góp nhiều nhất cho dự báo.

- topic/ — Đề bài gốc (Lab 3.pdf) và hình minh họa.
- docs/ — Ghi chú giải thích kiến thức và cách đọc kết quả.
- data/ — Dữ liệu dùng để phân tích.
- notebook/ — Mã xử lý dữ liệu, phân tích và trực quan hóa.
- figures/ — Biểu đồ xuất từ notebook của bài thực hành.

## Dữ liệu thực hành

Đề chọn [AEP_hourly.csv](data/AEP_hourly.csv) trong bộ [Hourly Energy Consumption trên Kaggle](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption?select=AEP_hourly.csv). Dùng cột Datetime làm mốc thời gian và AEP_MW làm biến cần dự báo, tính bằng MW.

Tệp gốc gồm 121.273 dòng từ 01/10/2004 01:00 đến 03/08/2018 00:00. Hai cột không có ô trống. Các dòng chưa được sắp tăng dần theo thời gian. Khi đối chiếu với lịch từng giờ chưa gắn múi giờ, có 4 mốc giờ lặp và 27 mốc giờ vắng.

Trước khi tạo biến trễ, hãy sắp xếp theo Datetime và kiểm tra các mốc lặp hoặc vắng, kể cả khả năng liên quan đến đổi giờ theo mùa. Dịch một dòng trong CSV gốc chưa chắc tương ứng với một giờ.
