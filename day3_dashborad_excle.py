import pandas as pd

# ----------------------------
# Sample Employee Data
# ----------------------------
data = {
    "ID": [101,102,103,104,105,106,107,108],
    "Name": ["Rahul","Priya","Aman","Riya","Vikas","Neha","Arjun","Pooja"],
    "Department": ["IT","HR","IT","Sales","HR","Sales","IT","Finance"],
    "Salary": [60000,45000,70000,55000,48000,62000,75000,52000],
    "Gender": ["Male","Female","Male","Female","Male","Female","Male","Female"]
}

df = pd.DataFrame(data)

# ----------------------------
# Summary Data
# ----------------------------
total_emp = len(df)
avg_salary = df["Salary"].mean()
max_salary = df["Salary"].max()
min_salary = df["Salary"].min()

dept = df.groupby("Department").size().reset_index(name="Employees")

# ----------------------------
# Create Excel File
# ----------------------------
writer = pd.ExcelWriter("Employee_Dashboard.xlsx", engine="xlsxwriter")

# Data Sheet
df.to_excel(writer, sheet_name="Data", index=False)

# Summary Sheet
dept.to_excel(writer, sheet_name="Summary", index=False)

workbook = writer.book
dashboard = workbook.add_worksheet("Dashboard")

# ----------------------------
# Formats
# ----------------------------
title = workbook.add_format({
    "bold": True,
    "font_size": 18,
    "align": "center",
    "bg_color": "#1F4E78",
    "font_color": "white"
})

box = workbook.add_format({
    "bold": True,
    "font_size": 12,
    "bg_color": "#D9EAD3",
    "border": 1
})

money = workbook.add_format({
    "num_format": "₹#,##0",
    "border": 1
})

# ----------------------------
# Dashboard Title
# ----------------------------
dashboard.merge_range("A1:F1", "EMPLOYEE DASHBOARD", title)

# ----------------------------
# KPI Values
# ----------------------------
dashboard.write("A3", "Total Employees", box)
dashboard.write("B3", total_emp)

dashboard.write("A4", "Average Salary", box)
dashboard.write("B4", avg_salary, money)

dashboard.write("A5", "Highest Salary", box)
dashboard.write("B5", max_salary, money)

dashboard.write("A6", "Lowest Salary", box)
dashboard.write("B6", min_salary, money)

# ----------------------------
# Department Chart
# ----------------------------
chart = workbook.add_chart({"type": "column"})

chart.add_series({
    "name": "Employees",
    "categories": "=Summary!$A$2:$A$5",
    "values": "=Summary!$B$2:$B$5",
})

chart.set_title({"name": "Department Wise Employees"})
chart.set_x_axis({"name": "Department"})
chart.set_y_axis({"name": "Employees"})

dashboard.insert_chart("D3", chart)

# ----------------------------
# Salary Chart
# ----------------------------
chart2 = workbook.add_chart({"type": "bar"})

chart2.add_series({
    "name": "Salary",
    "categories": "=Data!$B$2:$B$9",
    "values": "=Data!$D$2:$D$9",
})

chart2.set_title({"name": "Employee Salary"})

dashboard.insert_chart("D20", chart2)

writer.close()

print("Dashboard Created Successfully.")