class Employee:
    def __init__(self, name, employee_id, salary, department):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.department = department

    def display_info(self):
        print("------Employee Information------\n")
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: {self.salary}")
        print(f"Department: {self.department}")

    def calculate_salary(self):
        print(f"The salary for each month: {self.salary}")

    def work(self):
        print(f"The {self.name} is working.")



class Manager(Employee):
    def __init__(self, name, employee_id, salary, department,team_size):
        super().__init__(name, employee_id, salary, department)
        self.team_size = team_size
        self.team_members = []

    def work(self):
        print(f"The team is working now.")

    def manage_team(self):
        while True:
            name = input("Enter the name of the members (q to quit): ")

            if name.lower() == "q":
                break

            self.team_members.append(name)

        print(f"The name of the members: {tuple(self.team_members)}")



class Developer(Employee):
    def __init__(self, name, employee_id, salary, department, programming_language):
        super().__init__(name, employee_id, salary, department)
        self.programming_language = programming_language

    def work(self):
        print(f"The duty is to expand the programs and to write code with {self.programming_language}")

    def write_code(self):
        writing = []

        while True:
            code = input("Enter a line of code (q to quit): ")

            if code.lower() == "q":
                break
            writing.append(code)

        print("\n".join(writing))



class HR(Employee):
    def __init__(self, name, employee_id, salary, department, recruited_employees):
        super().__init__(name, employee_id, salary, department)
        self.recruited_employees = recruited_employees

    def work(self):
        human_references = []
        while True:
            references = input("Enter the name of some references (q to quit): ")
            if references.lower() == "q":
                break

            human_references.append(references)

        print(f"Human References: {human_references}")

    def hire_employee(self):
        employees_hired_names = []
        while True:
            number = input("How many employees you want to hire? ")
            if number.isdigit() and int(number) > 0:
                number = int(number)
                break
            print("Enter a valid positive number.")

        for i in range(number):
            name = input("Enter the name of the new employee: ")
            employees_hired_names.append(name)

        print(f"New employees: {employees_hired_names}")


class Accountant(Employee):
    def __init__(self, name, employee_id, salary, department, bonus):
        super().__init__(name, employee_id, salary, department)
        self.bonus = bonus

    def calculate_salary(self):
        the_final_wage = self.salary + self.bonus
        print(f"The final wage is: {the_final_wage}")

    def work(self):
        print(f"The duty is to consider the accounts and wages.")


class ProductManager(Employee):
    def __init__(self, name, employee_id, salary, department, managed_projects):
        super().__init__(name, employee_id, salary, department)
        self.managed_projects = managed_projects

    def work(self):
        print(f"{self.department} is managing {self.managed_projects} projects now!")

    def manage_product(self):
        print(f"{self.managed_projects} projects are being managed now.")




class TeamLead(Employee):
    def __init__(self, name, employee_id, salary, department, team_members):
        super().__init__(name, employee_id, salary, department)
        self.team_members = team_members

    def work(self):
        print(f"{self.team_members} members are leading the enginnering projects now.")

    def assign_task(self):
        tasks = []
        while True:
            task = input("Enter a new task (q to quit): ")

            if task.lower() == "q":
                break
            else:
                tasks.append(task)

        print(f"List of the tasks: {tuple(tasks)}")




manager1 = Manager("Ali", 101, 50000, "Management", 5)

developer1 = Developer("Sara", 102, 40000, "IT", "Python")

hr1 = HR("Reza", 103, 35000, "HR", 10)

accountant1 = Accountant("Mina", 104, 38000, "Finance", 5000)

product_manager1 = ProductManager("Amir", 105, 45000, "Product", 3)

team_lead1 = TeamLead("Nima", 106, 42000, "Engineering", 4)



print("\n========== EMPLOYEE INFORMATION ==========\n")

manager1.display_info()
manager1.calculate_salary()

developer1.display_info()
developer1.calculate_salary()

hr1.display_info()
hr1.calculate_salary()

accountant1.display_info()
accountant1.calculate_salary()

product_manager1.display_info()
product_manager1.calculate_salary()

team_lead1.display_info()
team_lead1.calculate_salary()



print("\n========== MANAGER ==========\n")

manager1.work()
manager1.manage_team()



print("\n========== DEVELOPER ==========\n")

developer1.work()
developer1.write_code()



print("\n========== HR ==========\n")

hr1.work()
hr1.hire_employee()



print("\n========== ACCOUNTANT ==========\n")

accountant1.work()



print("\n========== PRODUCT MANAGER ==========\n")

product_manager1.work()
product_manager1.manage_product()


print("\n========== TEAM LEAD ==========\n")

team_lead1.work()
team_lead1.assign_task()


print("\n========== POLYMORPHISM ==========\n")

employees = [
    manager1,
    developer1,
    hr1,
    accountant1,
    product_manager1,
    team_lead1
]

for employee in employees:
    employee.work()