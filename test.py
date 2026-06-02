staffs = []
next_id = 101


while True:
    print("""
    ===========================================
          QUẢN LÝ NHÂN SỰ - STAFF MANAGER
    ===========================================
        1. Thêm nhân viên mới
        2. Danh sách nhân viên
        3. Tìm nhân viên (theo mã)
        4. Xóa nhân viên khỏi hệ thống
        5. Thoát chương trình
    ===========================================
""")
    
    choice = int(input("Vui lòng chọn chức năng từ (1-5): "))

    match choice:
        case 5:
            print("Thoát chương trinh!!!")
            break
        case 1:  
            name = input("Nhập tên nhân viên: ").strip()

            while name == "":
                print("Tên không được để trống!")
                name = input("Nhập lại tên: ").strip()

            while True:
                try:
                    salary = float(input("Nhập lương: "))
                    if salary > 0:
                        break
                    print("Lương phải lớn hơn 0!")
                except:
                    print("Vui lòng nhập số hợp lệ!")

            employee = {
                "id": next_id,
                "name": name,
                "salary": salary
            }

            staffs.append(employee)

            print(f"Thêm nhân viên thành công! ID: {next_id}")

            next_id += 1
          
        case 2:
            if len(staffs) == 0:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print("\n{:<10}{:<25}{:<15}".format("ID", "TÊN NHÂN VIÊN", "MỨC LƯƠNG"))

                for emp in staffs:
                    print("{:<10}{:<25}{:<15}".format(
                        emp["id"],
                        emp["name"],
                        emp["salary"]
                    ))
        case 3:
            search_id = int(input("Nhập ID cần tìm: "))

            found = False

            for emp in staffs:
                if emp["id"] == search_id:
                    print(emp)
                    found = True
                    break

            if not found:
                print(f"Không tìm thấy nhân viên có ID {search_id}!")
        case _:
            print("Lựa chọn không hợp lệ!!! Vui lòng chọn lại")