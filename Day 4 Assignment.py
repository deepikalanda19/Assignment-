
marks = [80, 90, 75, 85, 70]

print("Complete Marks List:", marks)

print("First Subject Mark:", marks[0])
print("Last Subject Mark:", marks[-1])

total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)

print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))





numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print("Original List:", numbers)

print("First Five Elements:", numbers[:5])

print("Last Five Elements:", numbers[-5:])

print("Elements from Index 2 to 6:", numbers[2:7])

print("Reverse Order:", numbers[::-1])

print("Even Index Positions:", numbers[::2])

print("Odd Index Positions:", numbers[1::2])

print("Total Elements:", len(numbers))




list1 = ["Python", "Java", "C", "C++", "PHP"]

list2 = ["JavaScript", "Ruby", "Swift", "Go", "Kotlin"]

print("First List:", list1)
print("Second List:", list2)

# Combine both lists
combined = list1 + list2
print("Combined List:", combined)

# Repeat first list three times
repeat = list1 * 3
print("Repeated List:", repeat)

# Check Python availability
print("Python in list1:", "Python" in list1)
print("Python not in list2:", "Python" not in list2)

# Total number of elements
print("Total Elements:", len(combined))

# Update one element
list1[1] = "HTML"

print("Updated First List:", list1)
print("Second List:", list2)



cart = ["Rice", "Sugar", "Oil", "Soap", "Milk"]

print("Initial Shopping Cart:", cart)

# Add one product
cart.append("Bread")
print("After append:", cart)

# Add two products
cart.extend(["Biscuits", "Juice"])
print("After extend:", cart)

# Remove one product
cart.remove("Sugar")
print("After remove:", cart)

# Update an existing product
cart[1] = "Wheat"
print("After update:", cart)

# Insert a product at a specific position
cart.insert(2, "Tea")
print("After insert:", cart)

# Remove the last product
cart.pop()
print("After pop:", cart)

# Final shopping cart
print("\nFinal Shopping Cart:", cart)
print("Total Products:", len(cart))




numbers = []

for i in range(10):
    num = int(input("Enter number: "))
    numbers.append(num)

print("\nOriginal List:", numbers)

# Ascending order
ascending = sorted(numbers)
print("Ascending Order:", ascending)

# Descending order
descending = sorted(numbers, reverse=True)
print("Descending Order:", descending)

# Even numbers
even = []

for n in numbers:
    if n % 2 == 0:
        even.append(n)

print("Even Numbers:", even)

# Odd numbers
odd = []

for n in numbers:
    if n % 2 != 0:
        odd.append(n)

print("Odd Numbers:", odd)

# Second largest and second smallest
unique = sorted(set(numbers))

if len(unique) >= 2:
    print("Second Largest:", unique[-2])
    print("Second Smallest:", unique[1])
else:
    print("Second largest and smallest do not exist")




