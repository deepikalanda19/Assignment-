
# Accept personal details
name = input("Enter full name: ")
age = int(input("Enter age: "))
gender = input("Enter gender: ")
city = input("Enter city: ")
college = input("Enter college name: ")
course = input("Enter course name: ")

# Display using commas
print("\n----- USING COMMAS -----")
print("Full Name:", name)
print("Age:", age)
print("Gender:", gender)
print("City:", city)
print("College:", college)
print("Course:", course)

# Display using f-string
print("\n----- USING F-STRING -----")
print(f"Full Name: {name}")
print(f"Age: {age}")
print(f"Gender: {gender}")
print(f"City: {city}")
print(f"College: {college}")
print(f"Course: {course}")



# Accept student details
name = input("Enter student name: ")

marks = list(map(int, input("Enter five subject marks: ").split()))

# Calculate results
total = sum(marks)
average = total / len(marks)
percentage = (total / 500) * 100

# Display using old-style % formatting
print("\n----- USING % FORMATTING -----")
print("Student Name: %s" % name)

for i in range(len(marks)):
    print("Subject %d: %d" % (i + 1, marks[i]))

print("Total Marks: %d" % total)
print("Average Marks: %.2f" % average)
print("Percentage: %.2f%%" % percentage)

# Display using format() method
print("\n----- USING FORMAT() METHOD -----")
print("Student Name: {}".format(name))

for i in range(len(marks)):
    print("Subject {}: {}".format(i + 1, marks[i]))

print("Total Marks: {}".format(total))
print("Average Marks: {:.2f}".format(average))
print("Percentage: {:.2f}%".format(percentage))



# Accept product details
product = input("Enter product name: ")
price = float(input("Enter product price: "))
discount = float(input("Enter discount percentage: "))

# Calculate discount and final price
discount_amount = price * discount / 100
final_price = price - discount_amount

# Display using f-string
print("\n----- PRODUCT BILL -----")
print(f"Product Name: {product.upper()}")
print(f"Original Price: Rs. {price:.2f}")
print(f"Discount: {discount:.1f}%")
print(f"Discount Amount: Rs. {discount_amount:.2f}")
print(f"Final Price: Rs. {final_price:.2f}")



# Accept employee details
emp_id = int(input("Enter employee ID: "))
name = input("Enter employee name: ")
department = input("Enter department: ")

basic = float(input("Enter basic salary: "))
hra = float(input("Enter HRA: "))
da = float(input("Enter DA: "))
tax = float(input("Enter professional tax: "))

# Calculate salary
total_earnings = basic + hra + da
total_deductions = tax
net_salary = total_earnings - total_deductions

# Display salary slip
print("\n" + "=" * 45)
print("{:^45}".format("EMPLOYEE SALARY SLIP"))
print("=" * 45)

print("Employee ID   : {}".format(emp_id))
print("Employee Name : {}".format(name))
print("Department    : {}".format(department))

print("-" * 45)
print("{:<25} {:>15}".format("EARNINGS", "AMOUNT"))
print("-" * 45)

print("{:<25} {:>15.2f}".format("Basic Salary", basic))
print("{:<25} {:>15.2f}".format("HRA", hra))
print("{:<25} {:>15.2f}".format("DA", da))

print("-" * 45)
print("{:<25} {:>15.2f}".format("Total Earnings", total_earnings))
print("-" * 45)

print("{:<25} {:>15}".format("DEDUCTIONS", "AMOUNT"))
print("-" * 45)

print("{:<25} {:>15.2f}".format("Professional Tax", tax))

print("-" * 45)
print("{:<25} {:>15.2f}".format("Total Deductions", total_deductions))
print("{:<25} {:>15.2f}".format("Net Salary", net_salary))
print("=" * 45)



# Create lists
products = []
quantities = []
prices = []
totals = []

# Accept five products
for i in range(5):
    print("\nEnter details for product", i + 1)

    name = input("Product name: ")
    quantity = int(input("Quantity: "))
    price = float(input("Unit price: "))

    total = quantity * price

    products.append(name)
    quantities.append(quantity)
    prices.append(price)
    totals.append(total)

# Calculate final bill
grand_total = sum(totals)

# Method 1: Printing using commas
print("\n----- USING COMMAS -----")
print("Product", "Quantity", "Unit Price", "Total Price")

for i in range(5):
    print(products[i], quantities[i], prices[i], totals[i])

print("Grand Total:", grand_total)

# Method 2: Old-style % formatting
print("\n----- USING % FORMATTING -----")
print("%-15s %10s %15s %15s" %
      ("Product", "Quantity", "Unit Price", "Total Price"))

for i in range(5):
    print("%-15s %10d %15.2f %15.2f" %
          (products[i], quantities[i], prices[i], totals[i]))

print("%-42s %15.2f" % ("Grand Total:", grand_total))

# Method 3: F-string formatting
print("\n----- USING F-STRING -----")
print(f"{'Product':<15}{'Quantity':>10}{'Unit Price':>15}{'Total Price':>15}")

for i in range(5):
    print(f"{products[i]:<15}{quantities[i]:>10}{prices[i]:>15.2f}{totals[i]:>15.2f}")

print(f"{'Grand Total:':<40}{grand_total:>15.2f}")



