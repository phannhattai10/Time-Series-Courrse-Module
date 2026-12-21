"""Tổng hợp UCI ElectricityLoadDiagrams và ghép thời tiết Lisbon theo giờ địa phương."""
from pathlib import Path
from zipfile import ZipFile
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent / "data"
HOURS = pd.date_range("2011-01-01", "2014-12-31 23:00", freq="h", name="datetime")


def hourly_load():
    # Nhãn 00:15 là cuối khoảng 00:00–00:15. Mỗi lần đọc chỉ giữ một khối.
    pieces = []
    with ZipFile(DATA / "LD2011_2014.zip") as archive:
        entry = "LD2011_2014.txt" if "LD2011_2014.txt" in archive.namelist() else "LD2011_2014.csv"
        with archive.open(entry) as raw:
            reader = pd.read_csv(raw, sep=";", decimal=",", index_col=0,
                                 parse_dates=[0], chunksize=4096)
            for frame in reader:
                assert list(frame) == [f"MT_{i:03d}" for i in range(1, 371)]
                assert np.isfinite(frame.values).all()
                pieces.append(frame.sum(axis=1))
    kw = pd.concat(pieces)
    assert kw.index.equals(pd.date_range("2011-01-01 00:15", periods=140256, freq="15min"))
    # Tổng 370 khách hàng, lấy trung bình bốn khoảng 15 phút rồi đổi kW sang MW.
    power = kw.resample("h", closed="right", label="left").mean() / 1000
    assert power.index.equals(HOURS)
    return power.rename("load")


def local_weather():
    weather = pd.read_csv(DATA / "weather_lisbon_utc.csv", index_col="datetime_utc")
    weather.index = pd.to_datetime(weather.index, utc=True).tz_convert("Europe/Lisbon").tz_localize(None)
    # UCI áp dụng lịch 24 dòng mỗi ngày kể cả ngày chuyển giờ.
    weather = weather.groupby(level=0).mean().reindex(HOURS)
    assert weather.isna().all(axis=1).sum() == 4
    return weather.ffill(limit=1)


if __name__ == "__main__":
    frame = pd.concat([hourly_load(), local_weather()], axis=1)
    frame.index.name = "datetime"
    assert list(frame) == ["load", "temperature", "humidity", "wind_speed"]
    assert frame.index.equals(HOURS) and np.isfinite(frame.values).all()
    print(frame.describe())
    print("Giờ phụ tải bằng 0:", frame.index[frame.load == 0].tolist())
    frame.to_csv(DATA / "electricity_weather_hourly.csv", float_format="%.8f")
