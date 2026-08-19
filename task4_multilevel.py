class person:
    
    def __init__(self,name,city):
        self.name=name
        self.city=city
        
    def person_details(self):
        print(f"name:{self.name}")
        print(f"city:{self.city}")
        
        
        
class student(person):
    
    def __init__(self, name, city,age, courses):
        super().__init__(name, city)
        self.age=age
        self.courses=courses
        
    def student_details(self):
        super().person_details()
        print(f"age:{self.age}")
        print(f"courses:{self.courses}")
        
        
        
class employee(student):
    
    def __init__(self, name, city, age, courses,salary, status):
        super().__init__(name, city, age, courses)
        self.salary=salary
        self.status=status
        
    def employee_details(self):
        print(f"\n======================employee details========================\n")
        super().student_details()
        print(f"salary:{self.salary}")
        print(f"status:{self.status}")
        print(f"\n===============================================================\n")
        
        
# p1=person("drashti","rajkot")
# s1=student("drashti","rajkot","20","ai")
e1=employee("drashti","rajkot","20","ai","50000","data anlatics")

# p1.person_details()
# s1.student_details()
e1.employee_details()
     
        