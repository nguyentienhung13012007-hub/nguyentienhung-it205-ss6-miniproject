# Khai báo các biến cần thiết để lưu trữ Tổng số lượng sản phẩm và Số thùng hàng hợp lệ.

sum_quatity=0
check_true=0
# Sử dụng vòng lặp để cho phép người dùng nhập liên tục số lượng của từng thùng.
while check_true:
    quatity=int (input('nhập tổng số lượng sản phẩm thùng'))
    if quatity<0:
        print('Số lượng không hợp lệ, bỏ qua thùng này!')
        continue
    elif quatity==0:
        break
    else:
        sum_quatity+=quatity
        check_true+=1
        print (f"tổng số thùng  hàng hợp lệ đã đếm :{check_true}")
        print (f"tổng số lượng sản phẩm thu được :{sum_quatity}")