class Vehicle:
    name = ""
    type = ""
    model = ""
    # color =""
    # isStart = True
    # isStop = True
    # type_of_flue = "Petrol"
    
    
    def vehicle_name(self):
        print(f"Name : {self.name}")
        print(f"Model : {self.model}")
        
    def vehicle_details(self):
        self.type = input("Enter Vahicle type : ")
        self.name = input("Enter Vahicle Name  : ")
        self.model = input("Enter Vahicle model  : ")
        
        print("-----------------------------")
        self.vehicle_full_detail()

    def vehicle_full_detail(self):
        print(f"Type : {self.type}")
        print(f"Name : {self.name}")
        print(f"Model : {self.model}")
        # print(f"Color : {self.color}")
        # print(f"Type of flue : {self.type_of_flue}")
        # print(f"isStart ?: {self.isStart}")
        # print(f"isStop ? : {self.isStop}")
      
class Pertrol_pump:
    pass # nothing

v1 = Vehicle() #create object
v1.vehicle_details()
print("-----------------------------")

# v1.vehicle_name()
# print("-----------------------------")

# v1.vehicle_full_detail()
# print("-----------------------------")

p1 = Pertrol_pump()
