import pandas as pd

# 1. Đọc file dữ liệu và hiển thị thông tin tổng quan
df = pd.read_csv("diem_sinhvien.csv")
print("--- Thông tin tổng quan về dữ liệu ---")
print(f"Số lượng sinh viên: {len(df)}")
print(f"Danh sách các cột: {', '.join(df.columns)}")

# 2. Tính cột DiemTB và cột XepLoai
df["DiemTB"] = 0.4 * df["DiemQT"] + 0.6 * df["DiemThi"]

def phân_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.5:
        return "Trung binh"
    else:
        return "Yeu"

df["XepLoai"] = df["DiemTB"].apply(phân_loai)

# 3. Lọc sinh viên Khá trở lên (Gioi, Kha) và sắp xếp DiemTB giảm dần
# Dùng isin để lọc nhiều giá trị cùng lúc
ket_qua = df[df["XepLoai"].isin(["Gioi", "Kha"])]
ket_qua = ket_qua.sort_values(by="DiemTB", ascending=False)

# 4. Hiển thị kết quả ra màn hình (Sử dụng to_string để bỏ dtypes)
print("\n--- Danh sách sinh viên đạt loại Khá trở lên (Sắp xếp giảm dần) ---")
print(ket_qua.to_string(index=False))

# 5. Lưu kết quả ra tệp CSV
# encoding="utf-8-sig" giúp file CSV hiển thị đúng tiếng Việt khi mở bằng Excel
ket_qua.to_csv("ketqua_xuly.csv", index=False, encoding="utf-8-sig")

print("\n=> Hệ thống: Đã lưu file 'ketqua_xuly.csv' thành công!")