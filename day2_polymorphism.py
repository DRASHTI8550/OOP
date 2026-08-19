class student:
    student_name =""
    student_enrollment_no=0
    student_birth_date=""
    student_cources=""
    
    def person_details(self):
        self.student_name=input(f"enter student name: ") 
        self.student_enrollment_no=int(input(f"enter student enrollment number: "))    
        self.student_birth_date=input(f"enter student birth date: ")  
        self.student_cources=input(f"enter student cource: ") 
        print(f"student name: {self.student_name}")
        print(f"student enrollment number:{self. student_enrollment_no}")
        print(f"student birth date:{self.student_birth_date}")
        print(f"student current cources:{self.student_cources}")
            
       
class employ:
    Name=""
    empoly_ID=""
    status=""
    mobile_no=""
    
    def person_details(self):
        self.empoly_name=input(f"enter employ name: ") 
        self.empoly_ID=int(input(f"enter empoly ID: "))    
        self.empoly_status=input(f"enter empoly status: ")  
        self.empoly_mobile_no=int(input(f"enter empoly mobile number: ")) 
        print(f"employ name: {self.empoly_name}")
        print(f"employ ID:{self.empoly_ID}")
        print(f"employ status:{self.empoly_status}")
        print(f"employ mobile no:{self.empoly_mobile_no}")
            


class person:
    Name=""
    current_status=""
    
    def person_details(self):
        self.person_name=input(f"enter person name: ") 
        self.person_current_status=input(f"enter person current status: ")
        print(f"person name: {self.person_name}")
        print(f"person current status:{self. person_current_status}")
            

s1=student()
e1=employ()    
p1=person()  

option=int(input(f"1.student details \n 2.employ details \n 3.person details \n select option: "))
if option==1:
    s1.person_details()
                                
elif option==2:
    e1.person_details()
                                
elif option==3:
    p1.person_details()
                                
else:
    print(f"enter valid option!!!")
                                
               
    
    
    
    
    
    