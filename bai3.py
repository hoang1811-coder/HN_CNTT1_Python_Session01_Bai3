# phân tích

# 1. PHÂN TÍCH INPUT / OUTPUT
# ---------------------------------
# input:
# - Họ tên bệnh nhân      -> kiểu dữ liệu: str
# - Mã bệnh án            -> kiểu dữ liệu: str
# - Khoa/Phòng khám       -> kiểu dữ liệu: str
#
# output:
# - Hiển thị Phiếu khám bệnh điện tử gồm:
#   + Họ tên bệnh nhân
#   + Mã bệnh án
#   + Khoa khám
#   + Thông báo tiếp nhận thành công



# Triển khai code

print("===== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN =====")
ho_ten = input("Nhập họ tên bệnh nhân: ")
ma_benh_an = input("Nhập mã bệnh án: ")
khoa_kham = input("Nhập khoa/phòng khám: ")

print("\n====================================")
print("      PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("====================================")

print("Họ tên bệnh nhân :", ho_ten)
print("Mã bệnh án       :", ma_benh_an)
print("Khoa khám        :", khoa_kham)

print("====================================")
print("Tiếp nhận bệnh nhân thành công!")
print("====================================")