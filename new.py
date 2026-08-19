import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_excel("empolyee.xlsx")
print(df)

average=df["Salary"].mean()
print(average)

highest=df["Salary"].max()
print(highest)

lowest=df["Salary"].min()
print(lowest)

total=df["Salary"].sum()
print(total)

department=df["Department"].value_counts()
print(department)

gender=df["Gender"].value_counts()
print(gender)


department.plot(kind="bar")
plt.title("Department Wise Employees")
plt.savefig("department.png")
plt.close()

