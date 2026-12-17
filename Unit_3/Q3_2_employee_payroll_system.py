# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def emp_type(self):
        return "Employee"

    def display_info(self):
        print(f"{self.emp_id:<7}{self.name:<18}{self.department:<14}"
              f"{self.emp_type():<11}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    HRA_RATE = 0.20     # 20% of base
    DA_RATE = 0.12      # 12% of base

    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.HRA_RATE
        da = self.base_salary * self.DA_RATE
        return self.base_salary + hra + da + self.bonus

    def emp_type(self):
        return "Full-time"

    def breakup(self):
        return (f"base {self.base_salary:,.0f} + HRA {self.base_salary * self.HRA_RATE:,.0f}"
                f" + DA {self.base_salary * self.DA_RATE:,.0f} + bonus {self.bonus:,.0f}")


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        # part timers don't have a fixed base salary
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def emp_type(self):
        return "Part-time"

    def breakup(self):
        return f"{self.hours_worked} hrs x Rs {self.hourly_rate}/hr"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, days_present, working_days=26):
        super().__init__(emp_id, name, department, stipend)
        self.days_present = days_present
        self.working_days = working_days

    def attendance_factor(self):
        return min(self.days_present / self.working_days, 1)

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor()

    def emp_type(self):
        return "Intern"

    def breakup(self):
        return (f"stipend {self.base_salary:,.0f} x attendance "
                f"{self.days_present}/{self.working_days} ({self.attendance_factor():.0%})")


def payroll_report(staff, month):
    print("=" * 62)
    print(f"      UNIVERSITY PAYROLL REPORT - {month}")
    print("=" * 62)
    print(f"{'ID':<7}{'Name':<18}{'Department':<14}{'Type':<11}{'Net Pay':>12}")
    print("-" * 62)
    total = 0
    by_type = {}
    for emp in staff:
        emp.display_info()                      # same call, different behaviour
        print(f"{'':7}-> {emp.breakup()}")
        pay = emp.calculate_salary()
        total += pay
        by_type[emp.emp_type()] = by_type.get(emp.emp_type(), 0) + pay
    print("-" * 62)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<50}{total:>12,.2f}")
    print("=" * 62)
    print("Expenditure by employee type:")
    for t, amt in by_type.items():
        print(f"   {t:<10}: Rs {amt:>11,.2f}  ({amt / total:.1%})")
    highest = max(staff, key=lambda e: e.calculate_salary())
    print(f"Highest paid: {highest.name} ({highest.emp_type()}) - Rs {highest.calculate_salary():,.2f}")


def main():
    staff = [
        FullTimeEmployee("F101", "Dr. Anita Rao", "CSE", 85000, bonus=5000),
        FullTimeEmployee("F102", "Rahul Mehta", "Physics", 62000),
        FullTimeEmployee("F103", "Sunita Verma", "Admin", 40000, bonus=2000),
        PartTimeEmployee("P201", "Karan Gill", "Mathematics", 650, 48),
        PartTimeEmployee("P202", "Neha Joshi", "English", 500, 36),
        Intern("I301", "Aman Tiwari", "CSE", 15000, 24),
        Intern("I302", "Priya Nair", "Library", 12000, 26),
    ]

    # option to add one more employee from keyboard
    ans = input("Add a new employee? (y/n): ").strip().lower()
    if ans == "y":
        kind = input("Type (F = full-time, P = part-time, I = intern): ").strip().upper()
        eid = input("ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        try:
            if kind == "F":
                staff.append(FullTimeEmployee(eid, name, dept, float(input("Base salary: ")),
                                              float(input("Bonus: "))))
            elif kind == "P":
                staff.append(PartTimeEmployee(eid, name, dept, float(input("Hourly rate: ")),
                                              float(input("Hours worked: "))))
            elif kind == "I":
                staff.append(Intern(eid, name, dept, float(input("Stipend: ")),
                                    int(input("Days present (out of 26): "))))
            else:
                print("Unknown type, skipping.")
        except ValueError:
            print("Invalid number entered, employee not added.")

    print()
    payroll_report(staff, "DECEMBER 2026")


if __name__ == "__main__":
    main()
