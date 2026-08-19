import mysql.connector as ms

mydb = ms.connect(
    host="localhost",
    user="root",
    password="admin",
    database="company"
    )

cur = mydb.cursor()
print(f"\n database connected sucessfully!!!\n")

class Empolyee:
    
    def add_empolyee(self):
        emp_id = int(input("Enter Employee ID: "))
        name=input(f"enter name:")
        age=int(input(f"enter age:"))
        gender=input(f"enter gender: ")
        department=input(f"enter department: ")
        salary=int(input(f"enter salary: "))
        city=input(f"enter city: ")
    
        sql="""
        INSERT INTO empolyee
        (emp_id,name,age,gender,department,salary,city)
        VALUES(%s,%s,%s,%s,%s,%s,%s)
        """
        value=( emp_id,name,age,
            gender,
            department,
            salary,
            city
                )
            
        
    
        cur.execute(sql, value)
        mydb.commit()
    
        print(f"empolyee add succesfully!!")
        
        
    def display_empolyee(self):
        sql="SELECT*FROM empolyee"
        cur.execute(sql)
        data=cur.fetchall()
        # if len(data) == 0:
        #     print(f"\n no record found!!\n")
            
        # else:
        #     print(f"emp_id\tname\tage\tgender\tdepartment\tsalary\tcity")
            
           
        for i in data:
            print(f"{i[0]}\t{i[1]}\t{i[2]}\t{i[3]}\t{i[4]}\t{i[5]}\t{i[6]}\t\n")
            
             
    def search_details(self):
        name=input(f"enter empolyee name: ")
        
        sql="SELECT*FROM empolyee"
        cur.execute(sql)
        data=cur.fetchall()
        if len(data) == 0:
            print(f"\n no record found!!\n")       
        else:
            print(f"emp_id\tname\tage\tgender\tdepartment\tsalary\tcity")
        
        for i in data:
            if name == i[1]:
                print(f"{i[0]}\t{i[1]}\t{i[2]}\t{i[3]}\t{i[4]}\t{i[5]}\t{i[6]}\t\n")
                
                
    def delete_details(self):
        self.display_empolyee()
        
        print("--------------- Delete Data -----------------")
        del_emp_id=int(input(f"enter empolyee id which data you want to delete? : "))
    
        
        sql=f"DELETE FROM empolyee where emp_id = {del_emp_id}"
        cur.execute(sql)
        mydb.commit()
        
        
        
        print("--------------- After Delete Data -----------------")
        self.display_empolyee()
        
        
    def update_details(self):
        self.display_empolyee()
        
        print("------------------update data ----------------------")
        update_emp_id=int(input(f"enter empolyee id which data you want to update ?: "))
        
        name=input(f"enter name:")
        age=int(input(f"enter age:"))
        gender=input(f"enter gender: ")
        department=input(f"enter department: ")
        salary=int(input(f"enter salary: "))
        city=input(f"enter city: ")
        
        # sql=f"UPDATE empolyee SET where emp_id ="
        sql=f"""UPDATE empolyee SET 
        name = '{name}', age = {age}, gender = '{gender}', department ='{department}',
        salary = {salary}, city = '{city}'
        where emp_id = {update_emp_id}"""
        
        
        cur.execute(sql)
        mydb.commit()
                
        
       
        print("------------------After update data ----------------------")
        self.display_empolyee()
        
        
    def department_wise_list(self):
        sql="SELECT DISTINCT(department) from empolyee"
        cur.execute(sql)
        data=cur.fetchall()
        for i in data:
            print(i[0])
        
        
        print("-----------------list of department----------------")
        d_w_list=input(f"enter which department list u want to see? : ")
        sql=f"SELECT * FROM empolyee where department='{d_w_list}'"
        cur.execute(sql)
        
        data=cur.fetchall()
        if len(data) == 0:
            print(f"\n no record found!!\n")       
        else:
            print(f"emp_id\tname\tage\tgender\tdepartment\tsalary\tcity")
                
        for i in data:
            print(f"{i[0]}\t{i[1]}\t{i[2]}\t{i[3]}\t{i[4]}\t{i[5]}\t{i[6]}\t\n")
            
            
    def higher_salary(self):
        sql="SELECT MAX(salary) FROM empolyee"
        cur.execute(sql)  
        data=cur.fetchall()
        for i in data:
            print(i[0])    
            
    def lowest_salary(self):
        sql="SELECT MIN(salary) FROM empolyee"
        cur.execute(sql)  
        data=cur.fetchall()
        for i in data:
            print(i[0])    
            
    def empolyee_count(self):
        sql="SELECT COUNT(name) FROM empolyee"  
        cur.execute(sql)
        data=cur.fetchall()
        for i in data:
            print(i[0])  
            
    def salary(self):
        sql="SELECT*FROM empolyee where salary>50000"  
        cur.execute(sql)
        data=cur.fetchall()
        for i in data:
            print(f"{i[0]}\t{i[1]}\t{i[2]}\t{i[3]}\t{i[4]}\t{i[5]}\t{i[6]}\t\n")
        
  
while True:                  
    e1=Empolyee()
    option=int(input(f"1.Add Empolyee \n2.Display Empolyee \n3.Search Employee \n4.Delete Empolyee \n5.Update Data \n6.List of department \n7.Higher Salary \n8.Lowest Salary \n9. Count Empolyee \n10.Salary Greater Than  \n11.Exit \nSelect Option: "))
    if option==1:
        e1.add_empolyee()
        
    elif option==2:
        e1.display_empolyee()
        
    elif option==3:
        e1.search_details()
        
    elif option==4:
        e1.delete_details()
    
    elif option==5:
        e1.update_details()
        
    elif option==6:
        e1.department_wise_list()
        
    elif option==7:
        e1.higher_salary()
        
    elif option==8:
        e1.lowest_salary()
        
    elif option==9:
        e1.empolyee_count()
        
    elif option==10:
        e1.salary()
        
    elif option==11:
        print(f"THANK YOU!!")
        break
        
    else:
        print(f"enter valid option!!")
        




    

        

