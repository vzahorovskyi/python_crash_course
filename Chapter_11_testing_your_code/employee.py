class Employee:
    def __init__(self, first_name, last_name, annual_salary):
        self.first_name = first_name
        self.last_name = last_name
        self.annual_salary = annual_salary
    
    def give_raise(self, salary_raise=5000):
        self.annual_salary = self.annual_salary + salary_raise
        print(self.annual_salary)

salary_raise_instance = Employee('Volodymyr', 'Zahorovskyi', 23000)
salary_raise_instance.give_raise()