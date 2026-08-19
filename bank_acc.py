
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

    def widrow(self, amount):
        if amount <= self.bank_balance:
            self.bank_balance -= amount
            print(f"Current balance: {self.bank_balance}")
        else:
            print("Insufficient balance")
        print(f"now your bank balance is :{person_balance-amount}")


    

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
            amount=int(input(f"how many rupees you are widrow: "))
            b1.widrow(amount)

      elif option==3:
            b1.add()

      else:
           print(f"enter valid option")
           break
