import pandas as pd

# Đọc tệp CSV
df = pd.read_csv("diem_sinhvien.csv")

print("--- 5 dòng đầu ---")
print(df.head(5).to_string(index=False))

print("\n--- 5 dòng cuối ---")
print(df.tail(5).to_string(index=False))

print("\n--- Thông tin dữ liệu (Rút gọn) ---")
# Thay vì dùng df.info(), ta in thủ công để không bị dính dòng memory usage
print(f"Tổng số dòng: {len(df)}")
print(f"Kiểu dữ liệu từng cột:\n{df.dtypes.to_string()}")

print("\n--- Thống kê mô tả ---")
# Loại bỏ dòng dtype cuối bảng describe
print(df.describe().to_string())

print("\n--- Kích thước dữ liệu ---")
print(f"Số dòng: {df.shape[0]}")
print(f"Số cột: {df.shape[1]}")

print("\n--- Danh sách tên cột ---")
print(", ".join(df.columns.tolist()))