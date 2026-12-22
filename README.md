# Phân tích dữ liệu chuỗi thời gian

Bốn bài thực hành bằng Python, từ nhận biết xu hướng và mùa vụ đến dự báo phụ tải điện và tốc độ giao thông. Repo gồm **22 notebook**, **22 tài liệu Word tiếng Việt** và **61 biểu đồ PNG**. Mỗi bài có dữ liệu sẵn để chạy lại trên CPU.

**Nếu mới bắt đầu**, hãy mở [bài ACF và PACF của Lab 1](Lab1/notebook/Ex1_airpassengers.ipynb) và đọc cùng [hướng dẫn tính tay](Lab1/docs/Ex1_airpassengers.docx). Bạn có thể xem kết quả đã lưu ngay trên GitHub hoặc [cài môi trường](#cai-dat) để tự thay đổi tham số.

## Bản đồ bài thực hành

| Lab | Câu hỏi chính | Notebook | Tài liệu và kết quả |
|---|---|---|---|
| [1. Khám phá chuỗi](Lab1/README.md) | Quá khứ và mùa vụ cho biết gì về giá trị tiếp theo? | [12 bài](Lab1/notebook/) | [Đề PDF](Lab1/topic/Lab%201.pdf) · [Word](Lab1/docs/) · [28 hình](Lab1/figures/) |
| [2. ARIMA và SARIMA](Lab2/README.md) | Khi nào cần sai phân và chọn bậc mô hình thế nào? | [6 bài](Lab2/notebook/) | [Đề PDF](Lab2/topic/Lab%202.pdf) · [Word](Lab2/docs/) · [15 hình](Lab2/figures/) |
| [3. XGBoost cho phụ tải điện](Lab3/README.md) | Dự báo giờ tới khác dự báo cả ngày ra sao? | [2 bài](Lab3/notebook/) | [Đề PDF](Lab3/topic/Lab%203.pdf) · [Word](Lab3/docs/) · [9 hình](Lab3/figures/) |
| [4. Dự báo đa biến](Lab4/README.md) | Kết hợp nhiều chuỗi có giúp giảm sai số không? | [2 bài](Lab4/notebook/) | [Đề PDF](Lab4/topic/Lab%204.pdf) · [Word](Lab4/docs/) · [9 hình](Lab4/figures/) |

Mỗi thư mục lab có cùng cấu trúc. `topic/` chứa đề gốc, `data/` chứa dữ liệu, `notebook/` chứa mã và kết quả, `figures/` chứa ảnh do notebook xuất ra, còn `docs/` giải thích công thức, ví dụ và cách đọc biểu đồ. Tệp Word và notebook tương ứng có cùng tên trước phần mở rộng.

<a id="cai-dat"></a>
## Cài môi trường

Dùng **Python 3.12** và Git. Nếu đã có bản sao repo, mở terminal tại thư mục chứa README này và bỏ qua bước tải.

```bash
git clone --branch main https://github.com/phannhattai10/Time-Series-Courrse-Module.git
cd Time-Series-Courrse-Module
```

### 1. Tạo môi trường ảo

Chọn một nhóm lệnh phù hợp với hệ điều hành. Các lệnh đặt môi trường bên cạnh thư mục repo để Git không theo dõi thư viện đã cài.

**Windows PowerShell**

```powershell
py -3.12 -m venv ..\.venv-timeseries
..\.venv-timeseries\Scripts\Activate.ps1
```

**macOS hoặc Linux**

```bash
python3.12 -m venv ../.venv-timeseries
source ../.venv-timeseries/bin/activate
```

### 2. Cài thư viện từ requirements.txt

Từ thư mục chứa [requirements.txt](requirements.txt), chạy các lệnh sau trong môi trường vừa kích hoạt. Chỉ cần cài một lần cho cả 4 lab.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```

Nếu `pip check` báo `No broken requirements found.` thì các gói đã cài thỏa mãn các phụ thuộc đã khai báo. Khi cập nhật repo, chạy lại lệnh cài với `-r requirements.txt` nếu tệp này thay đổi.

- **Mở và chạy notebook** bằng JupyterLab và IPython kernel. NBClient và nbformat hỗ trợ chạy tự động và kiểm tra cấu trúc notebook.
- **Lab 1–2** dùng NumPy, pandas, Matplotlib, SciPy và statsmodels để khám phá chuỗi và xây dựng mô hình thống kê.
- **Lab 3–4** dùng thêm scikit-learn và XGBoost. Lab 4 dùng PyTorch cho LSTM và PyArrow để đọc Parquet. PyTorch có thể mất nhiều thời gian tải. Cả hai bài đều chạy được trên CPU.

### 3. Mở JupyterLab

Từ thư mục gốc repo, chạy trong cùng terminal đã kích hoạt môi trường.

```bash
python -m jupyterlab
```

1. Trong trình duyệt, mở `Lab1/notebook/Ex1_airpassengers.ipynb`. Chọn kernel Python của môi trường vừa tạo.
2. Chọn **Kernel → Restart Kernel and Run All Cells**. Chạy từ đầu để các ô sau có đủ dữ liệu và biến trung gian.
3. Kiểm tra đồ thị ACF/PACF trong notebook và ảnh PNG trong [Lab1/figures/airpassengers](Lab1/figures/airpassengers/). Mỗi lần chạy lại có thể ghi đè các ảnh cùng tên.
4. Với các bài khác, mở notebook tương ứng và làm tương tự. Các bài chạy độc lập. Giữ nguyên cấu trúc thư mục để mã tìm được dữ liệu.

Nếu dùng **VS Code**, mở cả thư mục repo, cài tiện ích Python và Jupyter, mở tệp `.ipynb`, chọn **Select Kernel** trỏ đến Python trong `.venv-timeseries` rồi chọn **Run All**.

Khi học xong, dừng JupyterLab bằng `Ctrl+C` trong terminal và gõ `deactivate`. Lần sau chỉ cần kích hoạt lại môi trường rồi mở JupyterLab.

## Nội dung chi tiết

### Lab 1 — Khám phá và phân rã chuỗi thời gian

Thực hiện cùng sáu bài trên [lượng hành khách theo tháng](Lab1/data/AirPassengers.csv) và [nhiệt độ thấp nhất theo ngày ở Melbourne](Lab1/data/daily-min-temperatures.csv). So sánh theo cùng số thứ tự để thấy ý nghĩa của một bước trễ thay đổi theo tần suất lấy mẫu.

| Bài | Nội dung thực hành | Hành khách | Nhiệt độ |
|---|---|---|---|
| 1 | Đọc ACF và PACF đến 40 độ trễ | [Mở bài](Lab1/notebook/Ex1_airpassengers.ipynb) | [Mở bài](Lab1/notebook/Ex1_daily_min_temperatures.ipynb) |
| 2 | Mô phỏng 1.000 điểm nhiễu trắng và đọc dải 95% | [Mở bài](Lab1/notebook/Ex2_airpassengers.ipynb) | [Mở bài](Lab1/notebook/Ex2_daily_min_temperatures.ipynb) |
| 3 | Phân rã STL thành xu hướng, mùa vụ và phần dư | [Mở bài](Lab1/notebook/Ex3_airpassengers.ipynb) | [Mở bài](Lab1/notebook/Ex3_daily_min_temperatures.ipynb) |
| 4 | So sánh cách điền dữ liệu thiếu và phát hiện ngoại lệ | [Mở bài](Lab1/notebook/Ex4_airpassengers.ipynb) | [Mở bài](Lab1/notebook/Ex4_daily_min_temperatures.ipynb) |
| 5 | Đọc thống kê trượt, đồ thị mùa vụ và bản đồ nhiệt | [Mở bài](Lab1/notebook/Ex5_airpassengers.ipynb) | [Mở bài](Lab1/notebook/Ex5_daily_min_temperatures.ipynb) |
| 6 | Tổng hợp bằng chứng và đánh giá dự báo một bước | [Mở bài](Lab1/notebook/Ex6_airpassengers.ipynb) | [Mở bài](Lab1/notebook/Ex6_daily_min_temperatures.ipynb) |

Giữ cả hai tệp CSV trong `Lab1/data/` vì bài nhiễu trắng của chuỗi nhiệt độ còn đối chiếu với chuỗi hành khách.

### Lab 2 — Tính dừng, sai phân và lựa chọn mô hình

Năm bài đầu dùng [a10.csv](Lab2/data/a10.csv), gồm 204 tháng chi tiêu trợ cấp thuốc điều trị tiểu đường tại Úc. Tên dữ liệu trong đề khác với nội dung tệp được liên kết. Xem [giải thích nguồn a10](Lab2/README.md) trước khi diễn giải kết quả.

1. [Khám phá chuỗi](Lab2/notebook/Ex1_a10.ipynb) và nhận diện xu hướng, mùa vụ.
2. [Kiểm định ADF](Lab2/notebook/Ex2_a10.ipynb) và đọc p-value cùng giá trị tới hạn.
3. [Thử sai phân](Lab2/notebook/Ex3_a10.ipynb) theo tháng và theo mùa.
4. [Phân tích ACF/PACF](Lab2/notebook/Ex4_a10.ipynb) trên tập huấn luyện để đề xuất bậc mô hình.
5. [So sánh ARIMA và SARIMA](Lab2/notebook/Ex5_a10.ipynb), kiểm tra phần dư và dự báo 41 tháng.
6. [Bài nâng cao](Lab2/notebook/Ex6_airline_passengers.ipynb) dùng [airline-passengers.csv](Lab2/data/airline-passengers.csv) để dự báo 29 tháng, so sánh SARIMA trên thang log với ARIMA sau khi đưa dự báo về đơn vị gốc.

Hai bài cuối giữ 20% số tháng cuối để kiểm tra và dự báo từ một mốc cố định. Việc so sánh sử dụng cùng giai đoạn kiểm tra cho các mô hình trong từng bài.

### Lab 3 — Dự báo phụ tải theo giờ bằng XGBoost

[AEP_hourly.csv](Lab3/data/AEP_hourly.csv) có 121.273 dòng. Trước khi tạo biến trễ, cần sắp xếp thời gian, xử lý 4 mốc giờ lặp và 27 mốc vắng để mỗi bước thực sự tương ứng một giờ.

- [Cơ bản](Lab3/notebook/Ex1_AEP_hourly.ipynb) dự báo phụ tải giờ kế tiếp, đánh giá tầm quan trọng của biến trễ và thử các độ dài lịch sử khác nhau. Mỗi giờ có thể cập nhật đầu vào bằng số đo mới.
- [Nâng cao](Lab3/notebook/Ex2_AEP_hourly.ipynb) thêm thống kê trượt, dùng `TimeSeriesSplit`, so sánh với Random Forest và dự báo đệ quy 24 giờ. Trong mỗi khối 24 giờ, mô hình dùng chính dự báo trước đó để tính bước sau.

### Lab 4 — Dự báo đa biến với VAR, XGBoost và LSTM

- [Cơ bản](Lab4/notebook/Ex1_electricity_weather.ipynb) dùng [35.064 giờ phụ tải và thời tiết](Lab4/data/electricity_weather_hourly.csv). So sánh VAR, XGBoost và LSTM với lịch sử 24 giờ để dự báo phụ tải giờ tới. Bài kiểm tra đóng góp của từng biến thời tiết, đánh giá cuốn chiếu và trả lời sáu câu hỏi trong đề. Thời tiết Lisbon làm đại diện cho nhóm khách hàng tại Bồ Đào Nha.
- [Nâng cao](Lab4/notebook/Ex2_METR_LA.ipynb) dùng [METR-LA](Lab4/data/METR-LA.parquet) với 207 trạm, mỗi lần đo cách nhau 5 phút. LSTM dùng 13 mốc từ đầu đến cuối một giờ và dự báo trực tiếp trước 15, 30 và 60 phút. Bài coi tốc độ 0 là thiếu, chỉ điền dữ liệu đầu vào và loại nhãn thiếu khi tính sai số.

Hai bài chia dữ liệu theo thời gian thành 70% huấn luyện, 15% chọn mô hình và 15% kiểm tra. Các tệp CSV và Parquet trong repo đã đủ để chạy. Chỉ cần xem [cách tái tạo dữ liệu Lab 4](Lab4/README.md) khi muốn xử lý lại từ nguồn gốc.

## Đọc kết quả và xử lý lỗi thường gặp

**MAE** cho biết độ lệch tuyệt đối trung bình theo đơn vị gốc. **RMSE** nhấn mạnh các lần dự báo lệch nhiều. **MAPE** biểu diễn sai số tương đối theo phần trăm và nhạy với giá trị thực gần 0. Khi so sánh mô hình, hãy giữ cùng biến đích, thời hạn dự báo, tập kiểm tra và quy tắc xử lý dữ liệu thiếu.

| Hiện tượng | Cách kiểm tra |
|---|---|
| `ModuleNotFoundError` | Chạy `import sys` rồi `print(sys.executable)` trong notebook. Nếu đường dẫn không thuộc môi trường vừa tạo, đổi kernel. Cài lại từ thư mục gốc bằng `python -m pip install -r requirements.txt` trong môi trường đã kích hoạt rồi khởi động lại kernel. |
| `FileNotFoundError` | Kiểm tra tệp trong `LabN/data/` của đúng lab. Nếu chỉ tải riêng notebook, hãy tải cả repo và mở lại tệp trong thư mục `notebook/`. |
| Không đọc được `METR-LA.parquet` | Kiểm tra PyArrow bằng `python -m pip show pyarrow` trong môi trường vừa tạo và xác nhận notebook dùng đúng kernel. |
| Huấn luyện LSTM lâu hoặc thiếu RAM | Chạy từng notebook Lab 4 trên CPU, tắt kernel của bài trước để giải phóng bộ nhớ. Thời gian chạy và kết quả có thể thay đổi theo phần cứng và phiên bản thư viện. |
