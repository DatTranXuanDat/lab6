import pandas as pd

data = {
    "MaSV": ["B2001", "B2002", "B2003", "B2004", "B2005"],
    "HoTen": ["Gia Bảo", "Minh Thư", "Quang Hải", "Thanh Trúc", "Đức Anh"],
    "Lop": ["KTPM1", "KTPM1", "KTPM2", "KTPM2", "KTPM1"],
    "DiemQT": [8.2, 7.5, 6.8, 9.2, 8.0],
    "DiemThi": [7.8, 8.5, 7.0, 8.8, 9.0]
}

df = pd.DataFrame(data)

print("--- DataFrame ban đầu ---")
print(df.to_string(index=False))

print("\n--- Chọn cột HoTen và DiemThi ---")
print(df[["HoTen", "DiemThi"]].to_string(index=False))

df["DiemTB"] = 0.4 * df["DiemQT"] + 0.6 * df["DiemThi"]

print("\n--- DataFrame sau khi thêm cột DiemTB ---")
print(df.to_string(index=False))