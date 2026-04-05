import pandas as pd

# 1. Tạo DataFrame gồm 8 sản phẩm (Đã cập nhật tên và giá thực tế hơn)
data = {
    "MaSP": ["SP01", "SP02", "SP03", "SP04", "SP05", "SP06", "SP07", "SP08"],
    "TenSP": ["Chuột không dây", "Bàn phím cơ", "Màn hình 24 inch", "USB 64GB", 
              "Laptop Gaming", "Loa Bluetooth", "Tai nghe chống ồn", "Webcam 1080p"],
    "LoaiHang": ["Phụ kiện", "Phụ kiện", "Thiết bị", "Phụ kiện", 
                 "Thiết bị", "Thiết bị", "Phụ kiện", "Thiết bị"],
    "DonGia": [250000, 1200000, 3500000, 180000, 22000000, 850000, 1500000, 950000],
    "SoLuongTon": [45, 12, 6, 100, 4, 15, 8, 5]
}

df = pd.DataFrame(data)

# 2. Tạo cột GiaTriTonKho = DonGia * SoLuongTon
df["GiaTriTonKho"] = df["DonGia"] * df["SoLuongTon"]

# 3. Hiển thị sản phẩm có DonGia > 500,000
print("--- Sản phẩm có Đơn giá > 500.000 ---")
df_gia_cao = df[df["DonGia"] > 500000]
print(df_gia_cao.to_string(index=False))

# 4. Sắp xếp sản phẩm theo GiaTriTonKho giảm dần
print("\n--- Danh sách sắp xếp theo Giá trị tồn kho giảm dần ---")
df_sap_xep = df.sort_values(by="GiaTriTonKho", ascending=False)
print(df_sap_xep.to_string(index=False))

# 5. Lọc các sản phẩm có SoLuongTon < 10 (Cần nhập hàng gấp)
print("\n--- Sản phẩm sắp hết hàng (Số lượng tồn < 10) ---")
df_can_nhap = df[df["SoLuongTon"] < 10]
print(df_can_nhap.to_string(index=False))