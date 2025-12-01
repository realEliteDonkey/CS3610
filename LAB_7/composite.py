from abc import ABC, abstractmethod
from typing import Type

class CompanyEntity(ABC):
    @abstractmethod
    def __init__(self):
        pass

class Employee(CompanyEntity):
    def __init__(self, name: str, salary: int=0, id: int=000):
        super().__init__()
        self.name = name
        self.id = id
        self.salary = salary
        
    def doOperation(self):
        print(self.name, " doing work")

class Department(CompanyEntity):
    def __init__(self, name: str):
        super().__init__()
        self.name = name
        # departments or employees
        self.children: list[CompanyEntity] = []
        
    def add(self, employee: Employee=None, department: "Department"=None):
        if employee is not None and department is not None:
            raise ValueError("Both employee and department fields cannot be filled at once")
        if employee is not None:
            # add employee to current department instance in children
            self.children.append(employee)
        elif department is not None:
            # add nested department to current department instance in children
            self.children.append(department)
            
    def doOperation(self, children: list[CompanyEntity]):
        for child in children:
            if isinstance(child, Employee):
                child.doOperation()
            elif isinstance(child, Department):
                child.doOperation(child.children)
                
    def get_total_salary(self):
        total = 0
        for child in self.children:
            if isinstance(child, Employee):
                total += child.salary
            elif isinstance(child, Department):
                total += child.get_total_salary()
        return total


class Company:
    #  CompanyA
    #    _RootDept
    #        _Dept_A
    #            John
    #            Bob
    #        _Dept_B
    #            Max
    #            Dan
    #                _Dept_C
    #                    Mindi
    
    def __init__(self, dept: Department):
        # departments
        self.department_root: Department = dept
    
    def getTotalSalary(self):
        return self.department_root.get_total_salary()
    

        
    


def main():
    root_department = Department("Operations Management")
    company_a = Company(root_department) 
    
    department_a = Department("Department A")
    department_b = Department("Department B")
    company_a.department_root.add(department_a)
    company_a.department_root.add(department_b)
    
    for department in company_a.department_root.children:
        if department.name == "Department A":
            department.add(Employee("John", 30000))
            department.add(Employee("Bob", 50000))
        if department.name == "Department B":
            department.add(Employee("Max", 100000))
            department.add(Employee("Dan", 200000))
            dept_c = Department("Department C")
            dept_c.add(Employee("Mindi", 300000))    
            department.add(dept_c)
            
    company_a.department_root.doOperation(root_department.children)



main()