
# Khai báo biến
sum_quantity = 0
check_true = 0

# Nhập liên tục số lượng từng thùng
while True:
    quantity = int(input('Nhập số lượng sản phẩm của thùng: '))

    if quantity < 0:
        print('Số lượng không hợp lệ, bỏ qua thùng này!')
        continue

    elif quantity == 0:
        break

    else:
        sum_quantity += quantity
        check_true += 1

        print(f"Tổng số thùng hàng hợp lệ đã đếm: {check_true}")
        print(f"Tổng số lượng sản phẩm thu được: {sum_quantity}")
        
print(f"Số thùng hợp lệ: {check_true}")
print(f"Tổng số lượng sản phẩm: {sum_quantity}")