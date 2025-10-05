#Review Programming Assignment
# Program Description: Manage employee records for a company
# Name: Fikajy Hariveloniaina
# Date: October 5, 2025

#Employee class
class Employee:
    #Employee class to keep track of employee info
    # initializer
    def __init__(self, ID=-999, name = '', department = '', pay = 0.0):
        self.set_ID(ID)
        self.set_name(name)
        self.set_department(department)
        self.set_pay(pay)
    
    #getters and setters
    def get_ID(self):
        #return employee ID
        return self.ID
    def set_ID(self, ID):
        #set employee ID
        self.ID = ID
    def get_name(self):
        #return employee name
        return self.name
    def set_name(self, name):
        #set employee name
        self.name = name
    def get_department(self):
        #return employee department
        return self.department
    def set_department(self, department):
        #set employee department
        self.department = department
    def get_pay(self):
        #return employee pay
        return self.pay
    def set_pay(self, pay):
        #set employee pay
        self.pay = pay
    
    #methods
    def __str__(self):
        #return employee object in string
        return f'{self.get_ID()}\t{self.get_name()}\t{self.get_department()}\t{self.get_pay()}'
    
class EmployeeDirectory:
    #Track employee info in the directory
    def __init__(self):
        #initializer
        self.employee_list = []
        self.employee_dict = {}

    def add_employee(self, employee):
        self.employee_list.append(employee)

    def del_employee(self,employee):
        found = False
        for emp in self.employee_list:
            if emp.get_ID() == employee.get_ID():
                self.employee_list.remove(emp)
                found = True
                break
        if not found:
            print('Employee not found.')

    def read_file(self, file_name): #to read employee file and store in list
        emp_list = []
        with open(file_name, 'r') as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 4:
                    ID = int(parts[0])
                    name = parts[1]
                    department = parts[2]
                    pay = float(parts[3])
                    emp = Employee(ID, name, department, pay)
                    emp_list.append(emp)
        return emp_list
    def update_employee_dir(self, file_name): #to update employee directory from file
        self.employee_list = self.read_file(file_name)
    
    def write_to_file(self,file_name): #to write employee list to file
        with open(file_name, 'w') as file:
            for emp in self.employee_list:
                file.write(f'{emp.get_ID()} {emp.get_name()} {emp.get_department()} {emp.get_pay()}\n')
    
    def write_to_dict(self): #to write employee list to dictionary
        dummy_emp = Employee()
        for attribute_name in dummy_emp.__dict__.keys():
            self.employee_dict[attribute_name] = []

        for emp in self.employee_list:
            for attribute_name, attribute_value in emp.__dict__.items():
                self.employee_dict[attribute_name].append(attribute_value)
    
    def display_dict(self): #to display employee dictionary
        for key, value in self.employee_dict.items():
            print(f'{key}: {value}')

if __name__ == '__main__':
    try:
        directory = EmployeeDirectory()

        #Import data from the file
        directory.update_employee_dir('employees.txt')

        #Create 3 new employees
        emp1 = Employee(106, 'Emp1', 'Accounting', 56000.0)
        emp2 = Employee(107, 'Emp2', 'Sales', 80000.0)
        emp3 = Employee(108, 'Emp3', 'Marketing', 90000.0)

        #add emp1 and emp2
        directory.add_employee(emp1)
        directory.add_employee(emp2)

        #Attempt to delete emp3
        directory.del_employee(emp3)

    except Exception as ex:
        print('Error:', ex)
    finally:
        directory.write_to_file('employees.txt')
        directory.write_to_dict()
        directory.display_dict()
    

