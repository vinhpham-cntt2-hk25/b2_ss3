import sys

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(f"--- Đang xử lý nhân viên số {employee_number} ---")
    
    # Kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    # Kiểm tra điều kiện ngày công bằng 0
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("-----------------------------------------\n")
        continue  # ĐÚNG: Bỏ qua toàn bộ code phía dưới, nhảy sang nhân viên tiếp theo
        
    # Phần code phía dưới chỉ được chạy nếu working_days khác 0
    bonus_amount = working_days * 200000
    print(f"-> Đã gửi Email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng!")
    print("-----------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")