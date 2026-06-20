class Employee:
    def __init__(self, id, name, salary_day, work_days, allowance):
        self.__id = id
        self.__name = name
        self.__salary_day = salary_day
        self.__work_days = work_days
        self.__allowance = allowance
        self.__total_income = 0
        self.__income_type = ""

        self.calculate_income()
        self.classify_income()

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def salary_day(self):
        return self.__salary_day

    @property
    def work_days(self):
        return self.__work_days

    @property
    def allowance(self):
        return self.__allowance

    @property
    def total_income(self):
        return self.__total_income

    @property
    def income_type(self):
        return self.__income_type

    def calculate_income(self):
        self.__total_income = (
            self.__salary_day * self.__work_days
            + self.__allowance
        )

    def classify_income(self):
        income = self.__total_income

        if income < 9000000:
            self.__income_type = "Thấp"

        elif income < 15000000:
            self.__income_type = "Trung bình"

        elif income < 30000000:
            self.__income_type = "Khá"

        else:
            self.__income_type = "Cao"

    def update_info(self, salary_day, work_days, allowance):
        self.__salary_day = salary_day
        self.__work_days = work_days
        self.__allowance = allowance

        self.calculate_income()
        self.classify_income()

    def display(self):
        print(
            f"{self.__id:<10}"
            f"{self.__name:<20}"
            f"{self.__salary_day:<15}"
            f"{self.__work_days:<15}"
            f"{self.__allowance:<15}"
            f"{self.__total_income:<20}"
            f"{self.__income_type:<15}"
        )
