
# Accept student details
name = input("Enter full name: ")
age = int(input("Enter age: "))
gender = input("Enter gender: ")
city = input("Enter city: ")
college = input("Enter college name: ")
course = input("Enter course name: ")

# Display student information
print("\n----- STUDENT INFORMATION -----")
print("Full Name   :", name)
print("Age         :", age)
print("Gender      :", gender)
print("City        :", city)
print("College     :", college)
print("Course      :", course)
print("--------------------------------")



# Accept two integer values
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Arithmetic operations
print("\n----- CALCULATOR RESULTS -----")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Floor Division:", a // b)
    print("Modulus:", a % b)
else:
    print("Division is not possible")
    print("Floor Division is not possible")
    print("Modulus is not possible")

print("Exponentiation:", a ** b)





# Accept five numbers
numbers = list(map(int, input("Enter five numbers separated by spaces: ").split()))

# Display original list
print("Original list:", numbers)

# First and last elements
print("First element:", numbers[0])
print("Last element:", numbers[-1])

# Calculate sum
print("Sum:", sum(numbers))

# Maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# Calculate average
average = sum(numbers) / len(numbers)
print("Average:", average)



# Accept student information
name = input("Enter student name: ")
student_id = int(input("Enter student ID: "))

# Accept five subject marks
marks = list(map(int, input("Enter five subject marks: ").split()))

# Accept attendance percentage
attendance = float(input("Enter attendance percentage: "))

# Calculate results
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

# Display student details
print("\n----- STUDENT MARKS REPORT -----")
print("Student Name:", name)
print("Student ID:", student_id)
print("Subject Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Attendance:", attendance, "%")
print("--------------------------------")



# Accept ten integer values
numbers = tuple(map(int, input("Enter ten numbers separated by spaces: ").split()))

# Display original tuple
print("Original tuple:", numbers)

# First and last elements
print("First element:", numbers[0])
print("Last element:", numbers[-1])

# Sum and average
print("Sum:", sum(numbers))

average = sum(numbers) / len(numbers)
print("Average:", average)

# Maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# Find even numbers
even_numbers = [n for n in numbers if n % 2 == 0]
print("Even numbers:", even_numbers)

# Find odd numbers
odd_numbers = [n for n in numbers if n % 2 != 0]
print("Odd numbers:", odd_numbers)

# Search for a particular number
search = int(input("Enter number to search: "))

if search in numbers:
    print(search, "is present in the tuple")
else:
    print(search, "is not present in the tuple")



