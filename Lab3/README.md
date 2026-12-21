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

## Notebook thực hành

| Bài | Tài liệu | Nội dung | Biểu đồ |
|---|---|---|---|
| [Cơ bản](notebook/Ex1_AEP_hourly.ipynb) | [Word, 8 trang](docs/Ex1_AEP_hourly.docx) | 7 bước dự báo trước một giờ, độ quan trọng của biến trễ, ảnh hưởng của số lag và 3 câu hỏi trong đề | [4 hình](figures/basic/) |
| [Nâng cao](notebook/Ex2_AEP_hourly.ipynb) | [Word, 8 trang](docs/Ex2_AEP_hourly.docx) | Thống kê trượt, TimeSeriesSplit, Random Forest và dự báo đệ quy 24 giờ | [5 hình](figures/advanced/) |

Mỗi bài chạy độc lập. Mở notebook bằng Jupyter, chọn kernel Python 3 rồi chạy từ đầu. Nếu thiếu thư viện, cài trong kernel bằng `%pip install numpy pandas matplotlib scikit-learn xgboost` và khởi động lại kernel. Khi chạy các ô vẽ, ảnh PNG sẽ được lưu lại trong thư mục tương ứng.

## Quy ước đánh giá

- Gộp các nhãn giờ trùng bằng trung bình và lập lịch địa phương theo giờ. Chỉ dùng giá trị gần nhất trong quá khứ để điền đầu vào tại giờ vắng. Loại các đích thiếu khỏi huấn luyện và chấm điểm.
- Bỏ 168 giờ đầu để có đủ lịch sử cho mọi cấu hình. Chia theo thời gian 80/20, không xáo trộn. Tập kiểm tra bắt đầu lúc 15:00 ngày 28/10/2015.
- Dự báo một bước được cập nhật bằng số đo mới ở mỗi giờ. Dự báo đệ quy 24 bước chỉ dùng lịch sử có sẵn trước mỗi khối rồi đưa dự báo vào các bước kế tiếp. Hai cách đánh giá phục vụ hai tình huống khác nhau.
