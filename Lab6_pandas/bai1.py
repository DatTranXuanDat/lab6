import pandas as pd

diem_sinh_vien = pd.Series(
    [8.2, 7.5, 9.5, 6.0, 8.8], 
    index=["Nguyễn An", "Trần Bình", "Lê Chi", "Phạm Đạt", "Hoàng Yến"]
)

print("Danh sách điểm sinh viên:")
print(diem_sinh_vien.to_string())

print("\nHai sinh viên đầu tiên:")
print(diem_sinh_vien.head(2).to_string())

print("\nĐiểm lớn nhất:", diem_sinh_vien.max())
print("Điểm trung bình:", diem_sinh_vien.mean())

print("\nSinh viên có điểm >= 8:")
# Lọc xong rồi mới chuyển sang string để in
ket_qua_loc = diem_sinh_vien[diem_sinh_vien >= 8]
print(ket_qua_loc.to_string())