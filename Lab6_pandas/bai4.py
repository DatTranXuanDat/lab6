import pandas as pd

# 1. Đọc tệp dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# 2. Tạo cột DiemTB (Điểm trung bình)
df["DiemTB"] = 0.4 * df["DiemQT"] + 0.6 * df["DiemThi"]

# 3. Định nghĩa hàm và tạo cột XepLoai
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.5:
        return "Trung binh"
    else:
        return "Yeu"

df["XepLoai"] = df["DiemTB"].apply(xep_loai)

# 4. Lọc các sinh viên có DiemTB >= 8 và hiển thị
print("--- Sinh viên có điểm trung bình >= 8 ---")
sv_gioi = df[df["DiemTB"] >= 8]
print(sv_gioi.to_string(index=False))

# 5. Đổi tên cột và đặt MaSV làm chỉ mục (Index)
df = df.rename(columns={"HoTen": "TenSinhVien"})
df = df.set_index("MaSV")

# 6. Hiển thị DataFrame cuối cùng
print("\n--- DataFrame sau khi đổi tên cột và đặt Index ---")
print(df.to_string())