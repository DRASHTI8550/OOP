class Vehicle_details:
    name=""
    year=""
    model=""
    fuel=""
    pirce=""
    speed=""
    
    
    def vehicle(self):
         self.name=input(f"name of vehicle:{self.name}") 
         self.year=int(input(f"launching year:{self.year}"))
         print("-------------------------------------------------")
         
    def vehicle_fulldetails(self):
        self.model=input(f"enter model name: {self.model}")
        self.fuel=input(f"enter fuel name: {self.fuel}")
        self.price=int(input(f"enter price name: {self.pirce}"))
        self.speed=input(f"enter speed name: {self.speed}")
        print("--------------------------------------------------")
        
        
    def vehicle_details(self):
        print(f"name:{self.name}")
        print(f"launching year:{self.year}")
        print("-------------------------------------------------")
        
        
    def vehicle_information(self):
        print(f" model: {self.model}")
        print(f" fuel: {self.fuel}")
        print(f" price : {self.pirce}")
        print(f"speed: {self.speed}")
        print("--------------------------------------------------")
        
        
v1=Vehicle_details()
v1.vehicle()
v1.vehicle_details()
v1.vehicle_fulldetails()
v1.vehicle_information()
