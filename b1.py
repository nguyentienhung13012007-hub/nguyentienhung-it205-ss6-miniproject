# Yêu cầu người dùng nhập vào Đơn giá của một sản phẩm và Số lượng mua.
price = float(input('nhập đơn giá của sản phẩm'))
quatity= int(input('nhập số lượng sản phẩm '))

if price>=0:
        # Tính Tổng tiền = Đơn giá * Số lượng.
    total= price*quatity
    # Áp dụng logic khuyến mãi:
    # Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
    # Nếu Tổng tiền < 1.000.000, không giảm giá.
    if total>=1000000:
        total=total*0.9
    else :
        total=total
    # In ra màn hình số tiền cuối cùng khách phải thanh toán.
    print(f"tổng tiền khách phải thanh toán: {total} VND")
else:
    print('lỗi! giá tiền không hợp lệ')