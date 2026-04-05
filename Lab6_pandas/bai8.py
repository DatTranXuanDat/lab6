import pandas as pd

# 1. Tạo DataFrame gồm 10 hóa đơn bán hàng (Cập nhật dữ liệu mới)
data = {
    "MaHD": ["HD01","HD02","HD03","HD04","HD05","HD06","HD07","HD08","HD09","HD10"],
    "NgayBan": ["2026-04-01","2026-04-01","2026-04-02","2026-04-02","2026-04-03",
                "2026-04-03","2026-04-04","2026-04-04","2026-04-05","2026-04-05"],
    "TenSP": ["Laptop Pro", "Chuột bay", "Màn hình 4K", "Ổ cứng SSD", "Loa Marshall", 
              "Tai nghe Sony", "Laptop Pro", "Webcam 4K", "Bàn phím LED", "Màn hình 4K"],
    "SoLuong": [1, 8, 2, 5, 2, 4, 1, 3, 10, 1],
    "DonGia": [25000000, 450000, 8500000, 1200000, 5500000, 3200000, 25000000, 1500000, 650000, 8500000],
    "NhanVien": ["Gia Bảo", "Minh Thư", "Gia Bảo", "Quang Hải", "Thanh Trúc", 
                 "Đức Anh", "Gia Bảo", "Quang Hải", "Minh Thư", "Đức Anh"]
}

df = pd.DataFrame(data)

# 2. Tạo cột ThanhTien = SoLuong * DonGia
df["ThanhTien"] = df["SoLuong"] * df["DonGia"]

# 3. Hiển thị 5 hóa đơn có giá trị cao nhất
print("--- TOP 5 HÓA ĐƠN CÓ GIÁ TRỊ CAO NHẤT ---")
top_5_hd = df.sort_values(by="ThanhTien", ascending=False).head(5)
print(top_5_hd.to_string(index=False))

# 4. Lọc các hóa đơn có ThanhTien >= 3,000,000
print("\n--- CÁC GIAO DỊCH LỚN (>= 3.000.000 VNĐ) ---")
df_giao_dich_lon = df[df["ThanhTien"] >= 3000000]
print(df_giao_dich_lon.to_string(index=False))

# 5. Tính tổng doanh thu toàn bộ bảng
tong_doanh_thu = df["ThanhTien"].sum()
print(f"\n=> TỔNG DOANH THU CỬA HÀNG: {tong_doanh_thu:,} VNĐ")