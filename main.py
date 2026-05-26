# nhap vao so luong nhan su
# thong bao ghi nhan thanh cong
# can chuyen doi chuoi nhap tu nguoi dung sang so nguyen

# HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI
# HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI
print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:
    user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    if user_input.isdigit() and int(user_input) > 0:
        print("[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản.")
        break  
    else:
        print("[LỖI] Dữ liệu không hợp lệ! Vui lòng nhập một số nguyên lớn hơn 0.")

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")