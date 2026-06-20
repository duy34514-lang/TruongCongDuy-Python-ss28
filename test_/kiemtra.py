from employee import Employee
from manager import EmployeeManager


manager = EmployeeManager()


def input_number(message):

    while True:
        try:
            return float(input(message))

        except:
            print("Sai kiểu dữ liệu")


def input_employee():

    while True:
        id = input("Mã NV: ")

        if id.strip():
            break

        print("Mã NV không được rỗng")

    while True:
        name = input("Tên NV: ")

        if name.strip():
            break

        print("Tên không được rỗng")

    while True:

        salary = input_number(
            "Lương ngày: "
        )

        if salary >= 0:
            break

        print("Lương phải >=0")

    while True:

        days = input_number(
            "Ngày công: "
        )

        if 0 <= days <= 31:
            break

        print("Ngày công 0-31")

    while True:

        allowance = input_number(
            "Phụ cấp: "
        )

        if allowance >= 0:
            break

        print("Phụ cấp phải >=0")

    return Employee(
        id,
        name,
        salary,
        days,
        allowance
    )


def add():

    emp = input_employee()

    if manager.add_employee(emp):
        print("Thêm thành công")

    else:
        print("Trùng mã nhân viên")


def update():

    id = input("Mã NV cần sửa: ")

    salary = input_number(
        "Lương mới: "
    )

    days = input_number(
        "Ngày công mới: "
    )

    allowance = input_number(
        "Phụ cấp mới: "
    )

    if manager.update_employee(
        id,
        salary,
        days,
        allowance
    ):
        print("Cập nhật thành công")

    else:
        print("Không tồn tại")


def delete():

    id = input("Mã NV cần xóa: ")

    emp = manager.find_by_id(id)

    if not emp:
        print("Không tồn tại")
        return

    confirm = input(
        "Bạn có chắc muốn xóa nhân viên này không? (Y/N): "
    )

    if confirm.lower() == "y":

        manager.delete_employee(id)

        print("Đã xóa")

    else:
        print("Hủy xóa")


def search():

    key = input(
        "Tên cần tìm: "
    )

    result = manager.search_employee(key)

    if not result:
        print(
            "Không tìm thấy nhân viên phù hợp"
        )
        return

    for emp in result:
        emp.display()


def menu():

    while True:

        print(
            """
================ MENU ================
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
=====================================
"""
        )

        choice = input(
            "Nhập lựa chọn: "
        )

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            add()

        elif choice == "3":
            update()

        elif choice == "4":
            delete()

        elif choice == "5":
            search()

        elif choice == "6":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống quản lý nhân sự!"
            )
            break

        else:
            print("Lựa chọn sai")


menu()
