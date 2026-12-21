# Lab 2 — Kiểm định ADF và chuẩn bị dữ liệu cho ARIMA/SARIMA

Dùng kiểm định ADF để đánh giá tính dừng và chọn bậc sai phân. Kết hợp ACF/PACF để đề xuất và đánh giá mô hình.

- topic/ — Đề bài gốc (Lab 2.pdf) và hình minh họa.
- docs/ — Ghi chú giải thích kiến thức và cách đọc kết quả.
- data/ — Dữ liệu dùng để phân tích.
- notebook/ — Mã xử lý dữ liệu, phân tích và trực quan hóa.
- figures/ — Biểu đồ xuất từ notebook của bài thực hành.

## Dữ liệu theo đề Lab 2

| Phần thực hành | Tệp | Cột | Khoảng thời gian | Số tháng |
|---|---|---|---|---:|
| Bài 1–5, ARIMA | [a10.csv](data/a10.csv) | date, value | 07/1991–06/2008 | 204 |
| Nâng cao, SARIMA | [airline-passengers.csv](data/airline-passengers.csv) | Month, Passengers | 01/1949–12/1960 | 144 |

**Lưu ý về Dataset 1.** Đề ghi “Monthly Retail Sales (US)”, nhưng [liên kết trong đề](https://raw.githubusercontent.com/selva86/datasets/master/a10.csv) cung cấp chuỗi a10. Theo [tài liệu fpp2](https://pkg.robjhyndman.com/fpp2/reference/a10.html), chuỗi này ghi chi tiêu trợ cấp thuốc điều trị tiểu đường nhóm A10 của chính phủ Úc, tính bằng triệu đô la Úc. Repo giữ nguyên tệp được liên kết để mọi người có thể tái lập bài thực hành.

[Dataset 2 theo đề](https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv) ghi lượng hành khách hàng không quốc tế theo tháng, tính bằng nghìn lượt. Chu kỳ mùa vụ năm gồm 12 tháng. Dữ liệu trùng với AirPassengers của Lab 1, nhưng tên cột và định dạng ngày khác nhau.

## Thực hành

Mở từng notebook bằng Python 3 trong Jupyter và chạy từ trên xuống. Mỗi bài đọc trực tiếp CSV trong [data](data/) và lưu lại PNG khi chạy ô vẽ. Các thư viện cần dùng gồm NumPy, pandas, Matplotlib và statsmodels.

| Bài | Notebook | Tài liệu Word | Nội dung |
|---|---|---|---|
| 1 | [Khám phá a10](notebook/Ex1_a10.ipynb) | [Đọc bài](docs/Ex1_a10.docx) | Lịch tháng, xu hướng, biến động và mùa vụ |
| 2 | [ADF trên chuỗi gốc](notebook/Ex2_a10.ipynb) | [Đọc bài](docs/Ex2_a10.docx) | Giả thuyết, thống kê kiểm định, p-value và mốc tới hạn |
| 3 | [Sai phân](notebook/Ex3_a10.ipynb) | [Đọc bài](docs/Ex3_a10.docx) | So sánh sai phân tháng và sai phân kết hợp mùa vụ |
| 4 | [ACF và PACF](notebook/Ex4_a10.ipynb) | [Đọc bài](docs/Ex4_a10.docx) | Nhận dạng bậc trên tập huấn luyện |
| 5 | [ARIMA cho a10](notebook/Ex5_a10.ipynb) | [Đọc bài](docs/Ex5_a10.docx) | Hai ARIMA, đối chiếu thêm SARIMA, chẩn đoán và đánh giá |
| Nâng cao | [SARIMA cho AirPassengers](notebook/Ex6_airline_passengers.ipynb) | [Đọc bài](docs/Ex6_airline_passengers.docx) | Dự báo trên thang log, đối chiếu ARIMA trên đơn vị gốc |

Xem hình của [a10](figures/a10/) và [AirPassengers](figures/airline_passengers/).

Bài 1–3 mô tả toàn bộ mẫu theo đề. Khi xây dựng mô hình, các bài sau dùng 80% đầu theo thứ tự tháng để ước lượng và giữ phần còn lại để kiểm tra. Bài 5 dự báo 41 tháng từ 02/2005. Bài nâng cao dự báo 29 tháng từ 08/1958. Cả hai dự báo từ một mốc cố định, không cập nhật mô hình bằng kết quả thực tế trong tập kiểm tra.
