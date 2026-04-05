import pandas as pd

# 1. Tạo DataFrame khách hàng (Dữ liệu mới)
data = {
    "MaKH": ["KH01","KH02","KH03","KH04","KH05","KH06","KH07","KH08"],
    "TenKH": ["Nguyễn Lan", "Trần Minh", "Lê Hùng", "Phạm Hà", "Đỗ Phương", "Vũ Toàn", "Hoàng Ngọc", "Lý Tuấn"],
    "SoDonHang": [14, 6, 9, 18, 3, 11, 7, 2],
    "TongChiTieu": [28500000, 8200000, 14200000, 45000000, 3100000, 11500000, 19000000, 1500000]
}

df = pd.DataFrame(data)

# 2. Định nghĩa hàm và thêm cột XepLoaiKH
def xep_loai_kh(tien):
    if tien >= 20000000:
        return "VIP"
    elif tien >= 10000000:
        return "Than thiet"
    elif tien >= 5000000:
        return "Tiem nang"
    else:
        return "Thuong"

df["XepLoaiKH"] = df["TongChiTieu"].apply(xep_loai_kh)

# 3. Lọc danh sách khách hàng VIP và Thân thiết
print("--- DANH SÁCH KHÁCH HÀNG TRỌNG TÂM (VIP & THÂN THIẾT) ---")
df_trong_tam = df[df["XepLoaiKH"].isin(["VIP", "Than thiet"])]
print(df_trong_tam.to_string(index=False))

# 4. Sắp xếp danh sách theo TongChiTieu giảm dần
print("\n--- BẢNG XẾP HẠNG CHI TIÊU KHÁCH HÀNG ---")
df_sap_xep = df.sort_values(by="TongChiTieu", ascending=False)
print(df_sap_xep.to_string(index=False))

# 5. Tính mức chi tiêu trung bình
chi_tieu_tb = df["TongChiTieu"].mean()
print(f"\n=> Mức chi tiêu trung bình của mỗi khách hàng: {chi_tieu_tb:,.0f} VNĐ")