import pandas as pd

# 1. Tạo DataFrame quản lý kho (Dữ liệu mới)
data = {
    "MaSP": ["SP01","SP02","SP03","SP04","SP05","SP06"],
    "TenSP": ["Máy tính bảng", "Tai nghe BT", "Bàn phím cơ", "Ổ cứng Di động", "Loa Thông minh", "Camera An ninh"],
    "TonDau": [10, 25, 15, 30, 12, 20],
    "NhapThem": [5, 15, 10, 20, 8, 5],
    "DaBan": [12, 32, 18, 45, 15, 10],
    "DonGia": [8500000, 1200000, 2500000, 3200000, 4500000, 1800000]
}

df = pd.DataFrame(data)

# 2. Tính toán các cột tồn kho
df["TonCuoi"] = df["TonDau"] + df["NhapThem"] - df["DaBan"]
df["GiaTriTonCuoi"] = df["TonCuoi"] * df["DonGia"]

# 3. Hiển thị bảng tổng hợp sạch sẽ
print("--- BẢNG QUẢN LÝ NHẬP - XUẤT - TỒN ---")
print(df.to_string(index=False))

# 4. Lọc các sản phẩm sắp hết hàng (TonCuoi <= 5)
print("\n--- CẢNH BÁO: SẢN PHẨM SẮP HẾT HÀNG (Tồn cuối <= 5) ---")
df_can_nhap = df[df["TonCuoi"] <= 5]
print(df_can_nhap.to_string(index=False))

# 5. Tìm sản phẩm có giá trị tồn cuối lớn nhất
# idxmax() trả về chỉ mục của dòng có giá trị lớn nhất
sp_gia_tri_max = df.loc[df["GiaTriTonCuoi"].idxmax()]

print("\n--- SẢN PHẨM CÓ GIÁ TRỊ TỒN KHO LỚN NHẤT ---")
print(f"Tên sản phẩm: {sp_gia_tri_max['TenSP']}")
print(f"Số lượng tồn: {sp_gia_tri_max['TonCuoi']}")
print(f"Tổng giá trị: {sp_gia_tri_max['GiaTriTonCuoi']:,} VNĐ")