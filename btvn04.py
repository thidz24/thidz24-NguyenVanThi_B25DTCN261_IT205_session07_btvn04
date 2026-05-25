quantity = int(input("Nhập số lượng phiếu đăng ký: "))

if quantity <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(quantity):
        print("\n--- Phiếu {i + 1} ---")
        sign_up = input("Nhập thông tin đăng ký: ")

        fields = sign_up.split("|")

        if len(fields) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        name = fields[0].strip()
        course = fields[1].strip()
        id = fields[2].strip()
        email = fields[3].strip()

        name = name.title()
        course = course.title()
        id = id.upper()
        email = email.lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm = id + "_" + course.upper().replace(" ", "-")

        print("----- PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA -----")
        print("Học viên  : ",name)
        print("Khóa học  : ",course)
        print("Mã học viên: ",id)
        print("Email     : ",email)
        print("Mã xác nhận: ",confirm)
            