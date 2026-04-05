import pandas as pd

# 1. Tạo bộ dữ liệu mới (đã đổi mới giá trị)
data = {
    "MaSV": ["SV01","SV02","SV03","SV04","SV05","SV06","SV07","SV08","SV09","SV10"],
    "GioTuHoc": [4.5, 1.5, 3.0, 5.0, 2.0, 1.0, 3.5, 2.5, 0.5, 4.0],
    "SoBuoiNghi": [0, 3, 1, 0, 2, 4, 1, 2, 6, 1],
    "DiemCC": [10, 7, 9, 10, 8, 6, 9.5, 8.5, 4, 9],
    "DiemCuoiKy": [9.0, 6.5, 8.0, 9.5, 7.0, 5.5, 8.5, 7.5, 4.5, 8.5]
}

df = pd.DataFrame(data)

# 2. Tính cột DiemTB
df["DiemTB"] = 0.3 * df["DiemQT"] + 0.7 * df["DiemThi"] if "DiemQT" in df else 0.3 * df["DiemCC"] + 0.7 * df["DiemCuoiKy"]

# 3. Phân nhóm NhomHocTap bằng hàm apply (axis=1)
def phan_nhom(row):
    if row["GioTuHoc"] >= 3 and row["SoBuoiNghi"] <= 1:
        return "Tich cuc"
    elif row["GioTuHoc"] >= 2 and row["SoBuoiNghi"] <= 2:
        return "Binh thuong"
    else:
        return "Can ho tro"

df["NhomHocTap"] = df.apply(phan_nhom, axis=1)

# 4. Hiển thị dữ liệu sạch sẽ (không dtypes)
print("--- DANH SÁCH KHẢO SÁT SINH VIÊN ---")
print(df.to_string(index=False))

print("\n--- SINH VIÊN CHĂM CHỈ (Tự học > 2h & Nghỉ <= 2 buổi) ---")
df_loc = df[(df["GioTuHoc"] > 2) & (df["SoBuoiNghi"] <= 2)]
print(df_loc.to_string(index=False))