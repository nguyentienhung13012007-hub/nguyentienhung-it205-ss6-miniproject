password="123456"
count=0
while password:
    check_password=input('Mời bạn nhập mật khẩu ')
    if check_password== password:
        print('Đăng nhập thành công!')
        break
    elif check_password !=password:
        print('Mật khẩu sai, vui lòng nhập lại!')
        count+=1
        print(f"Bạn còn {3-count} lượt nhập")
    if count>3:
        print('Tài khoản đã bị khóa!')
        break
    