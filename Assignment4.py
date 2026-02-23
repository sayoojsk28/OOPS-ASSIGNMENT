
class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def calculate_salary(self):
     
        raise NotImplementedError("Subclasses must implement calculate_salary()")

    def display_details(self):
        print(f"Employee ID: {self.emp_id}")
        print(f"Name: {self.name}")



class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id, monthly_salary):
        super().__init__(name, emp_id)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary



class PartTimeEmployee(Employee):
    def __init__(self, name, emp_id, hours_worked, hourly_rate):
        super().__init__(name, emp_id)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate




def main():
    
    emp1 = FullTimeEmployee("Alice", 101, 5000)
    emp2 = PartTimeEmployee("Bob", 102, 80, 20)

    
    employees = [emp1, emp2]

    for emp in employees:
        print("\n--------------------")
        emp.display_details()
        print("Salary:", emp.calculate_salary())


if __name__ == "__main__":
    main()