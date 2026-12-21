# Lab 1 — Khám phá và phân rã chuỗi thời gian

Phân tích ACF/PACF, so sánh với nhiễu trắng và tách xu hướng, mùa vụ, phần dư. Kiểm tra dữ liệu thiếu và ngoại lệ trước khi đánh giá khả năng dự báo.

- topic/ — Đề bài gốc (Lab 1.png và Lab 1.pdf) và hình minh họa.
- docs/ — Ghi chú giải thích kiến thức và cách đọc kết quả.
- data/ — Dữ liệu dùng để phân tích.
- notebook/ — Mã xử lý dữ liệu, phân tích và trực quan hóa.
- figures/ — Biểu đồ PNG theo từng bộ dữ liệu, gồm airpassengers/ và daily_min_temperatures/.

## Tài liệu và mã theo bài

| Bài | AirPassengers | Nhiệt độ Melbourne |
|---|---|---|
| 1. ACF và PACF | [Word](docs/Ex1_airpassengers.docx) / [Notebook](notebook/Ex1_airpassengers.ipynb) | [Word](docs/Ex1_daily_min_temperatures.docx) / [Notebook](notebook/Ex1_daily_min_temperatures.ipynb) |
| 2. Nhiễu trắng | [Word](docs/Ex2_airpassengers.docx) / [Notebook](notebook/Ex2_airpassengers.ipynb) | [Word](docs/Ex2_daily_min_temperatures.docx) / [Notebook](notebook/Ex2_daily_min_temperatures.ipynb) |
| 3. Phân rã STL | [Word](docs/Ex3_airpassengers.docx) / [Notebook](notebook/Ex3_airpassengers.ipynb) | [Word](docs/Ex3_daily_min_temperatures.docx) / [Notebook](notebook/Ex3_daily_min_temperatures.ipynb) |
| 4. Chất lượng dữ liệu | [Word](docs/Ex4_airpassengers.docx) / [Notebook](notebook/Ex4_airpassengers.ipynb) | [Word](docs/Ex4_daily_min_temperatures.docx) / [Notebook](notebook/Ex4_daily_min_temperatures.ipynb) |
| 5. Đọc biểu đồ | [Word](docs/Ex5_airpassengers.docx) / [Notebook](notebook/Ex5_airpassengers.ipynb) | [Word](docs/Ex5_daily_min_temperatures.docx) / [Notebook](notebook/Ex5_daily_min_temperatures.ipynb) |
| 6. Đánh giá dự báo | [Word](docs/Ex6_airpassengers.docx) / [Notebook](notebook/Ex6_airpassengers.ipynb) | [Word](docs/Ex6_daily_min_temperatures.docx) / [Notebook](notebook/Ex6_daily_min_temperatures.ipynb) |

## Chạy lại bài thực hành

Mở một notebook trong notebook/ bằng Jupyter với Python 3, cài numpy, pandas, matplotlib và statsmodels nếu cần. Chọn Restart Kernel and Run All Cells để chạy từ đầu. Mỗi ô vẽ tự tạo thư mục đích và lưu lại ảnh PNG cùng tên ở 160 dpi. Giữ cả hai tệp CSV trong data/ vì bài 2 về nhiệt độ cũng so sánh ACF với AirPassengers.

## Nội dung theo đề

1. Khám phá dữ liệu và phân tích ACF/PACF đến 40 độ trễ.
2. Mô phỏng 1.000 điểm nhiễu trắng và đối chiếu ACF với dải 95%.
3. Phân rã STL theo tháng và kiểm tra phần dư.
4. So sánh hai cách điền dữ liệu thiếu, sàng lọc ngoại lệ và vẽ trước, sau xử lý.
5. Vẽ chuỗi, thống kê trượt 12 bước, đồ thị mùa vụ và bản đồ nhiệt.
6. Tổng hợp kết quả và đánh giá khả năng dự báo trước một bước.
