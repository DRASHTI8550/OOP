class Univercity:
    univercity_name=""
    courses="b.sc,m.sc, engering,IT"
    student_name=""
    student_ID=""
    student_course=""
    
    def details(self):
        self.univercity_name=input(f"enter univercity name:{self.univercity_name} ")
        self.student_name=input(f"enter student name:{self.student_name}")
        self.student_ID=int(input(f"enter student ID: {self.student_ID}"))
        self.student_course=input(f"enter student courses:{self.student_course}")
        print("-------------------------------------------------------------------------")
    
    def student_details(self):
        print(f"univercity:{self.univercity_name} ")
        print(f"student:{self.student_name}")
        print(f"avaible courses:{self.courses}")
        print(f"student ID: {self.student_ID}")
        print(f"student courses:{self.student_course}")
        print("-------------------------------------------------------------------------")
    
u1=Univercity()
u1.details() 
u1.student_details() 




    