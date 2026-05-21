# 1 phân tích 
# lí do vì đặt for không thụt lề khiến python không hiểu được logic
# theo yêu cầu thì vòng lặp ngoài nên duyệt theo chi nhánh 
# còn vòng trong duyệt theo tháng 
# code 
branch_count = int(input("Nhập sô lượng chi nhánh: "))
month_count = 3
for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
        input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đông")

    