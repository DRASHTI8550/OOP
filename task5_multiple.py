class University:
    
    def __init__(self,u_name,courses,u_city):
        self.university_name=u_name
        self.courses=courses
        self.university_city=u_city
        
    def university_details(self):
        print(f"university name: {self.university_name}")
        print(f"courses: {self.courses}")
        print(f"city:{self.university_city}")
        
class Company:
    
    def __init__(self,c_name,status,salary,c_city):
        self.company_name=c_name
        self.status=status
        self.salary=salary
        self.company_city=c_city
        
    def company_details(self):
        print(f"company name:{self.company_name}")
        print(f"status:{self.status}")
        print(f"salary: {self.salary}")
        print(f"company city:{self.company_city}")
        
class Empolyee(University,Company):
    
    def __init__(self, u_name, courses, u_city,e_name,age,c_name,status,salary,c_city):
        University.__init__(self, u_name, courses, u_city)
        Company.__init__(self, c_name,status,salary,c_city)
        self.empolyee_name=e_name
        self.age=age
        
        
    def empolyee_details(self):
        University.university_details(self)
        Company.company_details(self)
        print(f"empolyee name:{self.empolyee_name}")
        print(f"age:{self.age}")
        
        
e1=Empolyee("marwadi university","ai","rajkot","TCS","data analytics","50000",          "gandhinagar","drashti","20")

e1.empolyee_details()
        

        
    
        