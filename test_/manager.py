from employee import Employee


class EmployeeManager:

    def __init__(self):
        self.employees = []

    def find_by_id(self, id):
        for emp in self.employees:
            if emp.id == id:
                return emp
        return None

    def add_employee(self, employee):

        if self.find_by_id(employee.id):
            return False

        self.employees.append(employee)
        return True

    def show_all(self):

        if not self.employees:
            print("Danh sách nhân viên rỗng")
            return

        print(
            f"{'Mã NV':<10}"
            f"{'Họ tên':<20}"
            f"{'Lương ngày':<15}"
            f"{'Ngày công':<15}"
            f"{'Phụ cấp':<15}"
            f"{'Thu nhập':<20}"
            f"{'Loại':<15}"
        )

        for emp in self.employees:
            emp.display()

    def update_employee(self, id, salary, days, allowance):

        emp = self.find_by_id(id)

        if not emp:
            return False

        emp.update_info(
            salary,
            days,
            allowance
        )

        return True

    def delete_employee(self, id):

        emp = self.find_by_id(id)

        if not emp:
            return False

        self.employees.remove(emp)
        return True

    def search_employee(self, keyword):

        result = []

        for emp in self.employees:
            if keyword.lower() in emp.name.lower():
                result.append(emp)

        return result

    def statistics(self):

        result = {
            "Thấp": 0,
            "Trung bình": 0,
            "Khá": 0,
            "Cao": 0
        }

        for emp in self.employees:
            result[emp.income_type] += 1

        for key, value in result.items():
            print(key, ":", value)
