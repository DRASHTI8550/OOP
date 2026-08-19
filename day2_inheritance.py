# Parent Class or Super Class Or Master Class
class Person:
    
    def __init__(self, name, city):
        self.name = name
        self.city = city 
        
    def person_details(self):
        print(f"Name : {self.name}")
        print(f"City : {self.city}")
    
        


# Person is super class of Student 
# Person class inherited by Student Class
# child class or sub class
class Student(Person):
    # pass #nothing
    
    def __init__(self, name, city, course, age):
        super().__init__(name, city)
        self.course = course
        self.age = age
        
    def person_details(self):
        print("\n==========Student Details==========\n")
        super().person_details()
        print(f"Course : {self.course}")
        print(f"Age : {self.age}")
        print("\n===================\n")
        
class Employee(Person):
    def __init__(self, name, city, salary):
        super().__init__(name, city)
        self.salary = salary
        
    def emp_details(self):
            print("\n==========Employee Details==========\n")
            super().person_details()
            print(f"Salary : {self.salary}")
            print("\n===================\n")
            
            
      
p1 = Person("Drashti", "Surat")
s1 = Student("Sakshi", "Rajkot", "AI", 20)
e1 = Employee("Dhara", "Rajkot", 50000)

s1.person_details()
p1.person_details()
e1.emp_details()




# rules for inheritance
# parent -> child
# child -> parent (not possible)


# inheritance 
# 1. single inheritance [one super class => one sub class]
# 1. hybrid inheritance [one super class => multiple sub class]
