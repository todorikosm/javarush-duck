class Employee:
    def get_salary(self):
        return 1000

class FullTimeEmployee(Employee):
    def get_salary(self):
        return 5000

class PartTimeEmployee(Employee):
    def get_salary(self):
        return 3000

class Intern(Employee):
    pass

def print_salary(employee):
    print(employee.get_salary())

employees = [FullTimeEmployee(), PartTimeEmployee(), Intern()]

for employee in employees:
    print_salary(employee)