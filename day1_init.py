# class Student:
#     sname = "student"
#     # when create object __init__ call autometically
#     # def __init__(self): # method 1
#     #     # pass
#     #     print("This is init")
        
#     def __init__(self, name, age):
#         self.sname = name
#         self.age = age
        
#     def details(self, n):
        
#         print(f"Name : {n}")
#         print(f"Age : {self.sage}")

        
# # s1 = Student() # method 1
# s2 = Student("raj", 2)
# s2.details("sakshi")
# # s3 = Student()
# # s4 = Student()


# class student:
#     student_name=""
#     student_id=""
#     courses=""
    
#     def __init__(self,name,ID,courses):
#         # self.student_name=input(f"enter student name:{name}")
#         # self.student_id=int(input(f"enter student ID:{ID}"))
#         # self.courses=input(f"enter courses:{courses}")
        
#         self.name = name
#         self.student_id = ID
#         self.courses = courses
    
#     def student_details(self):
#         print(f"stuent name: {self.name}")
#         print(f"student ID: {self.student_id}")
#         print(f"student courses:{self.courses}")
#         print(f"---------------------------------------------------")
# while True: 
#   name=input(f"enter student name: ")
#   id=int(input(f"enter student ID: "))
#   course =input(f"enter courses: ") 
#   print(f"---------------------------------------------------")
         
#   s1=student(name, id, course)
#   s1.student_details()


class bank_acount:
    bank_holder_name=""
    password="abcd"
    ID="drashti"
    bank_balance=0

    def __init__(self,name):
        self.bank_holder_name=name
        self.password="abcd"
        self.ID="drashti"
        self.bank_balance=0
        print(f"--------------------------------------------------------")

    def bank_details(self):
        print(f"bank holder name:{self.bank_holder_name}")
        print(f"bank password:{self.password} ")
        print(f"bank ID: {self.ID}")
        print(f"your bank balance is :{person_balance}")
        print(f"---------------------------------------------------------")

    def widrow(self):
        rupees=int(input(f"how many rupees you are widrow: "))
        if rupees <= self.bank_balance:
            self.bank_balance -= rupees
            print(f"Current balance: {self.bank_balance}")
            print(f"now your bank balance is :{person_balance-rupees}")
        else:
            print("Insufficient balance")


    

    def add(self):
        self.addition=int(input(f"how many rupees you add: "))
        self.bank_balance += self.addition
        print(f"Current balance: {self.bank_balance}")

        print(f"now your current bank balance is: {person_balance+self.addition}")

        


person_name=input(f"enter bank holder name:  ")
person_password=input(f"enter password: ")
person_ID=input(f"enter ID: ")
person_balance=int(input(f"enter your current balance: "))

b1=bank_acount(person_name)


if person_password == b1.password and person_ID == b1.ID:
    print("Login successful\n")

    while True:
      option = int(input(f"1.bank blance  2.widrow 3.add \n select option: "))
      if option==1:
        b1.bank_details()
        

      elif option==2:
            b1.widrow()

      elif option==3:
            b1.add()

      else:
           print(f"enter valid option")
           break











    
  