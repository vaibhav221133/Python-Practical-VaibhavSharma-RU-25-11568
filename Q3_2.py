# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<7} {self.name:<15} {self.department:<15} "


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        return super().display_info() + f"{'Full-time':<12}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{'Part-time':<12}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        if not 0 <= attendance_factor <= 1:
            raise ValueError("Attendance factor must be between 0 and 1.")
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

    def display_info(self):
        return super().display_info() + f"{'Intern':<12}"


def main():
    # Fictional sample employees; allowances are fixed amounts in rupees.
    employees = [
        FullTimeEmployee("E01", "Aarav", "Computer Sci.", 40000, 8000, 4000, 2500),
        PartTimeEmployee("E02", "Diya", "Mathematics", 450, 60),
        Intern("E03", "Kavya", "Administration", 10000, 0.90),
        FullTimeEmployee("E04", "Rohan", "Physics", 35000, 7000, 3500, 2000),
        Intern("E05", "Ishaan", "Computer Sci.", 12000, 1.0),
    ]
    print("MONTHLY UNIVERSITY PAYROLL")
    print(f"{'ID':<7} {'Name':<15} {'Department':<15} {'Type':<12} {'Salary (INR)':>14}")
    total = 0
    for employee in employees:
        salary = employee.calculate_salary()
        print(employee.display_info() + f"{salary:>14,.2f}")
        total += salary
    print(f"\nTotal expenditure: INR {total:,.2f}")


if __name__ == "__main__":
    main()
