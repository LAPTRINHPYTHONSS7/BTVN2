# 1. Dữ liệu đầu vào (Legacy Code)
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# 2. Thực hiện chuẩn hóa dữ liệu bằng cách gán lại giá trị mới vào biến
# Họ tên: Xóa khoảng trắng 2 đầu và viết hoa chữ cái đầu mỗi từ
student_name = student_name.strip().title()

# Mã học viên: Xóa khoảng trắng 2 đầu và viết hoa toàn bộ
student_code = student_code.strip().upper()

# Email: Xóa khoảng trắng 2 đầu và viết thường toàn bộ
email = email.strip().lower()

# 3. Hiển thị kết quả ra Console
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)