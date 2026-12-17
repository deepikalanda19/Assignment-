
student = (101, "Deepika", 21, "B.Sc", "ABC College")

print("Complete Student Details:", student)

print("Student ID:", student[0])
print("Student Name:", student[1])
print("Age:", student[2])
print("Course:", student[3])
print("College Name:", student[4])

print("Total Elements:", len(student))

# Negative indexing
print("Last Element:", student[-1])
print("Second Last Element:", student[-2])




numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)

print("Original Tuple:", numbers)

print("First Element:", numbers[0])

print("Last Element:", numbers[-1])

print("First Five Elements:", numbers[:5])

print("Last Five Elements:", numbers[-5:])

print("Elements from Index 2 to 7:", numbers[2:8])

print("Reverse Tuple:", numbers[::-1])

print("Even Index Positions:", numbers[::2])

print("Total Elements:", len(numbers))




tuple1 = ("Python", "Java", "C", "C++", "PHP")

tuple2 = ("JavaScript", "Ruby", "Swift", "Go", "Kotlin")

print("First Tuple:", tuple1)
print("Second Tuple:", tuple2)

# Combine both tuples
combined = tuple1 + tuple2
print("Combined Tuple:", combined)

# Repeat first tuple three times
repeat = tuple1 * 3
print("Repeated Tuple:", repeat)

# Membership operators
print("Python in tuple1:", "Python" in tuple1)
print("Python not in tuple2:", "Python" not in tuple2)

# Total number of elements
print("Total Elements:", len(combined))

# Find position of a language
print("Position of Java:", tuple1.index("Java"))

# Count occurrences
languages = ("Python", "Java", "Python", "C", "Python")

print("Python Count:", languages.count("Python"))




# Tuple Packing
employee = (101, "Rahul", "IT", "Developer", 30000)

print("Original Employee Tuple:", employee)

# Tuple Unpacking
emp_id, name, department, designation, salary = employee

print("\nEmployee Details")

print("Employee ID:", emp_id)
print("Employee Name:", name)
print("Department:", department)
print("Designation:", designation)
print("Salary:", salary)

# Update salary by creating a new tuple
new_salary = 40000

updated_employee = (emp_id, name, department, designation, new_salary)

print("\nUpdated Employee Details")

print("Employee ID:", updated_employee[0])
print("Employee Name:", updated_employee[1])
print("Department:", updated_employee[2])
print("Designation:", updated_employee[3])
print("Updated Salary:", updated_employee[4])




numbers = []

# Accept ten numbers
for i in range(10):
    num = int(input("Enter number: "))
    numbers.append(num)

# Convert list into tuple
data = tuple(numbers)

print("\nOriginal Tuple:", data)

# Maximum and minimum
print("Highest Number:", max(data))
print("Lowest Number:", min(data))

# Sum and average
total = sum(data)
average = total / len(data)

print("Sum:", total)
print("Average:", average)

# Ascending order
ascending = tuple(sorted(data))
print("Ascending Order:", ascending)

# Descending order
descending = tuple(sorted(data, reverse=True))
print("Descending Order:", descending)

# Search for a number
search = int(input("\nEnter number to search: "))

if search in data:
    print(search, "is available in the tuple")
else:
    print(search, "is not available in the tuple")

# Second largest number
unique = sorted(set(data))

if len(unique) >= 2:
    print("Second Largest Number:", unique[-2])
else:
    print("Second largest number does not exist")



