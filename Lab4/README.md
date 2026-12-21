# Lab 4 — Dự báo điện năng tiêu thụ từ dữ liệu điện và thời tiết

So sánh VAR, XGBoost và LSTM trên chuỗi đa biến. Đánh giá sai số dự báo bằng RMSE, MAE và MAPE.

- topic/ — Đề bài gốc (Lab 4.pdf) và hình minh họa.
- docs/ — Ghi chú giải thích kiến thức và cách đọc kết quả.
- data/ — Dữ liệu dùng để phân tích.
- notebook/ — Mã xử lý dữ liệu, phân tích và trực quan hóa.
- figures/ — Biểu đồ xuất từ notebook của bài thực hành.

## Chạy hai notebook

| Bài | Phạm vi | Biểu đồ |
|---|---|---|
| [01 · Phụ tải và thời tiết](notebook/Ex1_electricity_weather.ipynb) | VAR, XGBoost, LSTM dự báo một giờ tới và trả lời sáu câu hỏi mục 11 | [5 hình](figures/basic/) |
| [02 · METR-LA](notebook/Ex2_METR_LA.ipynb) | LSTM dự báo đồng thời 207 trạm trước 15, 30 và 60 phút | [4 hình](figures/advanced/) |

Dùng Python 3.12 và cài các thư viện trong môi trường của kernel.

```bash
python -m pip install jupyterlab numpy pandas pyarrow matplotlib scikit-learn statsmodels "xgboost>=2" torch
```

Mở từng notebook trong Jupyter, chọn **Restart Kernel and Run All Cells**. Mỗi bài chạy độc lập trên CPU, ghi lại hình PNG và đối chiếu RMSE, MAE, MAPE với scikit-learn. Các bảng và hình đã được lưu trong notebook để có thể đọc ngay trên GitHub. Kết quả huấn luyện có thể thay đổi nhẹ theo phiên bản thư viện.

Cả hai bài chia theo thời gian 70/15/15 và chỉ ước lượng tham số chuẩn hóa trên train. Bài giao thông coi tốc độ 0 là thiếu, chỉ điền đầu vào và loại nhãn 0 khi tính sai số.

## Dữ liệu cho [đề Lab 4](topic/Lab%204.pdf)

| Phần | Tệp dùng trực tiếp | Kích thước và tần suất |
|---|---|---|
| Phụ tải và thời tiết | [electricity_weather_hourly.csv](data/electricity_weather_hourly.csv) | 35.064 giờ từ 01/01/2011 đến 31/12/2014 |
| Giao thông nâng cao | [METR-LA.parquet](data/METR-LA.parquet) | 34.272 mốc cách 5 phút, 207 trạm từ 01/03 đến 27/06/2012 |

### Phụ tải và thời tiết

[ElectricityLoadDiagrams20112014 của UCI](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014) chỉ có phụ tải 370 khách hàng, không có các biến khí tượng hoặc vị trí từng khách hàng. Nguồn là Artur Trindade (2015), [DOI 10.24432/C58C86](https://doi.org/10.24432/C58C86), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tệp theo giờ đã được tổng hợp và ghép thêm thời tiết.

**Giả định địa lý.** Dùng thời tiết Lisbon làm đại diện cho chuỗi tổng của nhóm khách hàng tại Bồ Đào Nha. Không diễn giải tương quan như tác động nhân quả hoặc coi đây là số đo tại từng khách hàng.

- `datetime` là đầu giờ theo lịch địa phương. Xem mỗi mốc 15 phút UCI là cuối khoảng. Ví dụ, giờ 00:00 lấy bốn bản ghi 00:15, 00:30, 00:45 và 01:00.
- `load` là tổng công suất của 370 điểm đo, lấy trung bình bốn khoảng rồi chia 1.000 để đổi kW sang MW. Một số khách hàng mới tham gia sau 2011, nên cần phân biệt thay đổi số khách hàng với tăng trưởng phụ tải.
- `temperature` (°C ở 2 m), `humidity` (% ở 2 m) và `wind_speed` (m/s ở 10 m) lấy từ [ERA5 qua Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Truy vấn gốc](https://archive-api.open-meteo.com/v1/archive?latitude=38.7223&longitude=-9.1393&start_date=2011-01-01&end_date=2014-12-31&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m&wind_speed_unit=ms&timezone=UTC&models=era5) dùng điểm 38,7223°N, 9,1393°W. Ô lưới trả về là 38,75°N, 9,25°W.
- [Bảng thời tiết UTC](data/weather_lisbon_utc.csv) được đổi sang Europe/Lisbon. Để khớp quy ước 24 giờ mỗi ngày của UCI, lấy trung bình các giờ thời tiết trùng khi đổi giờ mùa thu và dùng giờ trước cho 4 mốc vắng vào mùa xuân. Tệp ghép không còn ô trống. Giữ nguyên số liệu phụ tải tại các ngày chuyển giờ.

### Giao thông nâng cao

Đề cho chọn một trong hai bộ. METR-LA khớp yêu cầu 207 trạm. Dữ liệu từ [bản phân phối Kaggle](https://www.kaggle.com/datasets/annnnguyen/metr-la-dataset), tham khảo [DCRNN](https://github.com/liyaguang/DCRNN). Parquet giữ nguyên chỉ mục thời gian, mã trạm và giá trị tốc độ của METR-LA.h5. Có 575.302 giá trị 0, cần kiểm tra quy ước thiếu trước khi đánh giá, nhất là khi tính MAPE. Dự báo trước 15, 30 và 60 phút tương ứng 3, 6 và 12 bước.

### Đọc từ thư mục Lab4

```python
import pandas as pd

power = pd.read_csv("data/electricity_weather_hourly.csv", index_col="datetime", parse_dates=True)
traffic = pd.read_parquet("data/METR-LA.parquet")  # cần pyarrow
```

### Tái tạo dữ liệu

Hai tệp gốc lớn nằm trong data/ trên máy và được bỏ qua khi commit. Các tệp CSV và Parquet trên GitHub đủ để bắt đầu cả hai bài.

1. Tải [bản sao phụ tải trên Kaggle](https://www.kaggle.com/datasets/polucas/electricityloaddiagrams) hoặc ZIP từ UCI và lưu thành `data/LD2011_2014.zip`. [prepare_data.py](prepare_data.py) hỗ trợ cả LD2011_2014.csv và LD2011_2014.txt trong ZIP.
2. Từ Lab4 chạy `python prepare_data.py` với pandas, numpy và tzdata. Mã đọc từng khối từ ZIP và dùng tệp thời tiết UTC trong repo để tạo lại CSV theo giờ.
3. Nếu cần HDF5 gốc, tải METR-LA.h5 từ Kaggle ở trên. Để tạo lại Parquet với pandas, tables và pyarrow, dùng `pd.read_hdf("data/METR-LA.h5", key="df").rename_axis("datetime").to_parquet("data/METR-LA.parquet", compression="zstd")`.
