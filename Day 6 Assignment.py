
student = {
    "student_id": 101,
    "name": "Deepika",
    "age": 21,
    "course": "B.Sc",
    "college": "ABC College"
}

print("Complete Student Dictionary:", student)

print("\nStudent Details")

print("Student ID:", student["student_id"])
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])
print("College:", student["college"])

print("\nDictionary Keys:", student.keys())

print("Dictionary Values:", student.values())

print("Total Elements:", len(student))




languages = {
    "Python": "Guido van Rossum",
    "Java": "James Gosling",
    "C": "Dennis Ritchie",
    "C++": "Bjarne Stroustrup",
    "JavaScript": "Brendan Eich"
}

print("Original Dictionary:", languages)

# Access creator of Python
print("\nPython Creator:", languages["Python"])

# Add a new language
languages["Ruby"] = "Yukihiro Matsumoto"
print("\nAfter Adding:", languages)

# Update creator information
languages.update({"Java": "James Gosling"})
print("\nAfter Updating:", languages)

# Remove one language
languages.pop("C++")
print("\nAfter Removing:", languages)

# Check language availability
print("\nPython exists:", "Python" in languages)

print("PHP exists:", "PHP" in languages)

# Final dictionary
print("\nFinal Dictionary:", languages)




products = {
    "Rice": 60,
    "Sugar": 45,
    "Oil": 150,
    "Soap": 35,
    "Milk": 30
}

print("Original Dictionary:", products)

# Display product names
print("\nProduct Names:", products.keys())

# Display product prices
print("Product Prices:", products.values())

# Display key-value pairs
print("Product Details:", products.items())

# Number of products
print("Total Products:", len(products))

# Copy dictionary
copy_products = products.copy()

print("\nCopied Dictionary:", copy_products)

# Clear copied dictionary
copy_products.clear()

print("\nAfter Clearing Copy:", copy_products)

# Display both dictionaries
print("\nOriginal Dictionary:", products)
print("Copied Dictionary:", copy_products)



employees = {
    101: 20000,
    102: 25000,
    103: 30000,
    104: 22000,
    105: 28000
}

print("Original Employee Details:", employees)

# Search employee
emp_id = int(input("\nEnter employee ID to search: "))

if emp_id in employees:
    print("Employee Salary:", employees.get(emp_id))
else:
    print("Employee not found")

# Update employee salary
update_id = int(input("\nEnter employee ID to update: "))

if update_id in employees:
    new_salary = float(input("Enter new salary: "))
    employees.update({update_id: new_salary})
    print("Salary Updated Successfully")
else:
    print("Employee not found")

# Remove employee
remove_id = int(input("\nEnter employee ID to remove: "))

if remove_id in employees:
    employees.pop(remove_id)
    print("Employee Removed Successfully")
else:
    print("Employee not found")

# Display all employee details
print("\nFinal Employee Details")

for emp, salary in employees.items():
    print("Employee ID:", emp, "Salary:", salary)

# Calculate salary details
if len(employees) > 0:
    salaries = list(employees.values())

    print("\nTotal Salary:", sum(salaries))
    print("Highest Salary:", max(salaries))
    print("Lowest Salary:", min(salaries))
else:
    print("No employee records available")


    
paragraph = input("Enter a paragraph: ")

# Convert to lowercase
paragraph = paragraph.lower()

# Remove unnecessary spaces
paragraph = paragraph.strip()

# Split paragraph into words
words = paragraph.split()

# Create empty dictionary
frequency = {}

# Count word frequency
for word in words:
    frequency[word] = frequency.get(word, 0) + 1

# Display word frequency
print("\nWord Frequencies:")

for word, count in frequency.items():
    print(word, ":", count)

# Find most repeated word
if len(frequency) > 0:
    highest = max(frequency.values())

    print("\nMost Repeated Word:")

    for word, count in frequency.items():
        if count == highest:
            print(word, ":", count)

# Display words appearing only once
print("\nWords Appearing Only Once:")

for word, count in frequency.items():
    if count == 1:
        print(word)







