
print("Name: Deepika")
print("Age: 21")
print("Qualification: Degree")
print("College Name: ABC College")
print("City: Hyderabad")




name = input("Enter student name: ")

m1 = float(input("Enter subject 1 marks: "))
m2 = float(input("Enter subject 2 marks: "))
m3 = float(input("Enter subject 3 marks: "))
m4 = float(input("Enter subject 4 marks: "))
m5 = float(input("Enter subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print("\nStudent Name:", name)
print("Subject 1:", m1)
print("Subject 2:", m2)
print("Subject 3:", m3)
print("Subject 4:", m4)
print("Subject 5:", m5)
print("Total Marks:", total)
print("Average Marks:", average)





name = input("Enter your name: ")
age = input("Enter your age: ")
qualification = input("Enter your qualification: ")
college = input("Enter your college name: ")
city = input("Enter your city: ")
email = input("Enter your email: ")

print("\n========== PERSONAL PROFILE ==========")
print("Name          :", name)
print("Age           :", age)
print("Qualification :", qualification)
print("College Name  :", college)
print("City          :", city)
print("Email         :", email)
print("======================================")





p1 = input("Enter product 1 name: ")
q1 = int(input("Enter quantity: "))
price1 = float(input("Enter price: "))

p2 = input("Enter product 2 name: ")
q2 = int(input("Enter quantity: "))
price2 = float(input("Enter price: "))

p3 = input("Enter product 3 name: ")
q3 = int(input("Enter quantity: "))
price3 = float(input("Enter price: "))

p4 = input("Enter product 4 name: ")
q4 = int(input("Enter quantity: "))
price4 = float(input("Enter price: "))

p5 = input("Enter product 5 name: ")
q5 = int(input("Enter quantity: "))
price5 = float(input("Enter price: "))

cost1 = q1 * price1
cost2 = q2 * price2
cost3 = q3 * price3
cost4 = q4 * price4
cost5 = q5 * price5

total = cost1 + cost2 + cost3 + cost4 + cost5

print("\n========== SHOPPING BILL ==========")
print(p1, "=", cost1)
print(p2, "=", cost2)
print(p3, "=", cost3)
print(p4, "=", cost4)
print(p5, "=", cost5)

print("-----------------------------------")
print("Final Bill Amount:", total)
print("===================================")







emp_id = input("Enter employee ID: ")
name = input("Enter employee name: ")
department = input("Enter department: ")

basic = float(input("Enter basic salary: "))

hra = basic * 20 / 100
da = basic * 10 / 100

gross = basic + hra + da

print("\n========== EMPLOYEE SALARY DETAILS ==========")

print("Employee ID :", emp_id)
print("Employee Name :", name)
print("Department :", department)

print("Basic Salary :", basic)
print("HRA (20%) :", hra)
print("DA (10%) :", da)
print("---------------------------------------------")
print("Gross Salary :", gross)

print("=============================================")


