import pandas as pd

# 1. Tạo DataFrame gồm 12 giao dịch (Dữ liệu mới)
data = {
    "MaHD": ["HD01","HD02","HD03","HD04","HD05","HD06","HD07","HD08","HD09","HD10","HD11","HD12"],
    "NhanVien": ["Gia Bảo", "Minh Thư", "Quang Hải", "Gia Bảo", "Thanh Trúc", "Quang Hải", 
                 "Gia Bảo", "Minh Thư", "Thanh Trúc", "Quang Hải", "Gia Bảo", "Minh Thư"],
    "SoLuong": [1, 10, 2, 4, 1, 5, 3, 12, 2, 3, 1, 5],
    "DonGia": [18000000, 150000, 2500000, 850000, 15000000, 450000, 950000, 180000, 7500000, 2500000, 18000000, 450000]
}

df = pd.DataFrame(data)

# 2. Tạo cột DoanhThu
df["DoanhThu"] = df["SoLuong"] * df["DonGia"]

# 3. Tính tổng doanh thu theo nhân viên bằng groupby()
# reset_index() giúp chuyển kết quả từ Series về DataFrame để dễ nhìn
tong_nv = df.groupby("NhanVien")["DoanhThu"].sum().reset_index()

# Sắp xếp để dễ quan sát người có doanh thu từ cao đến thấp
tong_nv = tong_nv.sort_values(by="DoanhThu", ascending=False)

# 4. Hiển thị bảng tổng hợp doanh thu sạch sẽ
print("--- TỔNG HỢP DOANH THU THEO NHÂN VIÊN ---")
print(tong_nv.to_string(index=False))

# 5. Xác định nhân viên xuất sắc nhất
nv_top = tong_nv.iloc[0]
print(f"\n--- NHÂN VIÊN XUẤT SẮC NHẤT ---")
print(f"Tên: {nv_top['NhanVien']} | Tổng doanh thu: {nv_top['DoanhThu']:,} VNĐ")