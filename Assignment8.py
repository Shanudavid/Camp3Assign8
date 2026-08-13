from abc import ABC,abstractmethod
class Employee(ABC):
     def __init__(self,BasicSalary):
       self._BasicSalary=BasicSalary
     @abstractmethod
     def CalcualteSalary(self):
          pass
     def DisplayBasicSalary(self):
         print("The Basic Salary is",self._BasicSalary)
         
class FullTimeEmployee(Employee):
     def CalcualteSalary(self):
        HRA=0.20*self._BasicSalary
        print("HRA=",HRA)
        DA=0.10*self._BasicSalary
        print("DA=",DA)
        TotalSalary=self._BasicSalary+HRA+DA
        print("The Full Time Employee salary is",TotalSalary)

ObjFullTimeEmployee=FullTimeEmployee(30000)
ObjFullTimeEmployee.DisplayBasicSalary()
ObjFullTimeEmployee.CalcualteSalary()



# FullTimeEmployee salary calculation: 
# • HRA = 20% of basic salary 
# • DA = 10% of basic salary 
# • Total Salary = Basic + HRA + DA
     
     
          

