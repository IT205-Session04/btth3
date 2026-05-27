quantity = int(input("Số lượng hóa đơn trong ca: "))
max_bill = 0
min_bill = 0
for i in range (1,quantity+1):
    value = int(input(f"Nhập giá trị hóa đơn thức {i}: "))
    if i == 1:
        max_bill = value
        min_bill = value
    else:
        if value > max_bill:
            max_bill = value
        if value < min_bill:
            min_bill = value
print("Kết quả kiểm toán ca rikkei store")
print(f"Hóa đơn có giá trị cao nhất: {max_bill} VND")
print(f"Hóa đơn có giá trị nhỏ nhất: {min_bill} VND ")    