# --------------------------------
# create class
# --------------------------------

class Person:
    # class attribute
    name = "Guest!"
    age = 18
    
    
    # class method
    def display(self):
        print(f"Stduent Name : {self.name}")
        print(f"Stduent Age: {self.age}")
        print("---------------------------")



# --------------------------------
# create object
# --------------------------------
p1 = Person() # p1 is object of class Person
p2 = Person()
p1.name = "sakshi"

# print(p1.name)
# print(p2.name)

p1.display()
p2.display()