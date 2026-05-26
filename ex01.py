print("--- Phần mềm tính tổng quỹ lương ---")

total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print("=> Kết quả: Tổng ngân sách cần chuẩn bị là:", total_budget, "VNĐ")

# Code trên đề bài sai vì khai báo total_budget ngay trong vòng lặp
# mỗi lần chạy thì total_budget bị reset về lại 0
# Vì vậy phải để việc khai báo total_budget = 0 bên ngoài