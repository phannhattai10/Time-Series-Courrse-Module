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
