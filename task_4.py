class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours is None and rest_days is not None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment

    def salary(self):
        return self.hours * self.hourly_payment

emp1 = EmployeeSalary.get_hours(name="Ivan", hours=None, rest_days=2, email=None)
print(emp1.hours)
print(emp1.salary())

emp2 = EmployeeSalary.get_email(name="Olga", hours=35, rest_days=2, email=None)
print(emp2.email)

EmployeeSalary.set_hourly_payment(500)
emp3 = EmployeeSalary.get_hours("Petr", None, 1, None)
print(emp3.salary())
