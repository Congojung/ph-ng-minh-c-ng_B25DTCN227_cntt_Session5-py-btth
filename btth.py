# Bài tập: Quản lý Nhân sự - Thống kê ngày làm việc nhân viên
# ------------------------------------------------------------
# Phân tích yêu cầu:
# 1. Nhập số lượng nhân viên.
# 2. Với mỗi nhân viên: nhập tên và số ngày làm việc (0 → 22).
# 3. Kiểm tra dữ liệu hợp lệ:
#    - Nếu <0 hoặc >22 → báo "Dữ liệu không hợp lệ" và bỏ qua (continue).
# 4. Nếu số ngày làm = 0 → báo "Nhân viên nghỉ toàn bộ tháng".
# 5. Hiển thị biểu đồ trực quan bằng dấu * (bắt buộc dùng nested loop).
# 6. Thống kê mức độ làm việc:
#    - ≥18 ngày → "Làm việc chăm chỉ"
#    - <10 ngày → "Làm việc ít"
#    - còn lại → "Làm việc bình thường"

# ------------------------------------------------------------
# Nhập số lượng nhân viên
n = int(input("Nhập số lượng nhân viên: "))

# Duyệt từng nhân viên
for i in range(1, n+1):
    name = input("\nNhập tên nhân viên: ")
    days = int(input("Nhập số ngày làm: "))

    # Kiểm tra dữ liệu hợp lệ
    if days < 0 or days > 22:
        print("Dữ liệu không hợp lệ, bỏ qua nhân viên này.")
        continue

    # Kiểm tra nghỉ toàn bộ
    if days == 0:
        print(f"{name}: Nhân viên nghỉ toàn bộ tháng")
        continue

    # Hiển thị biểu đồ ngày làm việc bằng dấu *
    print(f"{name}: ", end="")
    for row in range(1):              # vòng lặp ngoài (chỉ 1 hàng)
        for col in range(days):       # vòng lặp trong (số ngày làm)
            print("*", end="")
    print()  # xuống dòng sau khi in xong biểu đồ

    # Thống kê mức độ làm việc
    if days >= 18:
        print("Làm việc chăm chỉ")
    elif days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")
