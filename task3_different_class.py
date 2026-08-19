class student:
    Name=""
    enrollment_no=""
    birth_date=""
    course=""
    
    def student_details(self):
        print(f"student name: {self.Name}")
        print(f"student enrollment number:{self.enrollment_no}")
        print(f"student birth date:{self.birth_date}")
        print(f"student current cources:{self.course}")
            
       
class employ:
    Name=""
    empoly_ID=""
    status=""
    mobile_no=""
    
    def employ_details(self):
            print(f"employ name: {self.Name}")
            print(f"employ ID:{self.empoly_ID}")
            print(f"employ status:{self.status}")
            print(f"employ mobile no:{self.mobile_no}")
            


class person:
    Name=""
    current_status=""
    
    def person_details(self):
            print(f"person name: {self.Name}")
            print(f"person current status:{self.current_status}")
            

s1=student()
e1=employ()    
p1=person()  

option=int(input(f"1.student details \n 2.employ details \n 3.person details \n select option: "))
if option==1:
    student_name=input(f"enter student name: ") 
    student_enrollment_no=int(input(f"enter student enrollment number: "))    
    student_birth_date=int(input(f"enter student birth date: "))  
    student_cources=input(f"enter student cource: ") 
    s1.student_details()
                                
elif option==2:
    employ_name=input(f"enter employ name: ") 
    employ_ID=int(input(f"enter empoly ID: "))    
    employ_status=input(f"enter empoly status: ")  
    empoly_mobile_no=int(input(f"enter empoly mobile number: ")) 

    e1.employ_details()
                                
elif option==3:
    person_name=input(f"enter person name: ") 
    person_current_status=input(f"enter person current status: ")
    p1.person_details()
                                
else:
    print(f"enter valid option!!!")
                                
               
            
    
    
    
    
    
    