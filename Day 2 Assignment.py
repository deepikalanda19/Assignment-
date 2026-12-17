
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)



a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("First number is equal to second:", a == b)
print("First number is not equal to second:", a != b)
print("First number is greater than second:", a > b)
print("First number is less than second:", a < b)
print("First number is greater than or equal to second:", a >= b)
print("First number is less than or equal to second:", a <= b)

if a > b:
    print("First number is greater")
elif a < b:
    print("First number is less")
else:
    print("Both numbers are equal")




a = 50
print("Initial value:", a)

a += 10
print("After += 10:", a)

a -= 5
print("After -= 5:", a)

a *= 2
print("After *= 2:", a)

a /= 5
print("After /= 5:", a)

a //= 3
print("After //= 3:", a)

a %= 4
print("After %= 4:", a)

a **= 2
print("After **= 2:", a)




age = int(input("Enter student age: "))
percentage = float(input("Enter student percentage: "))
income = float(input("Enter family annual income: "))

if age >= 18 and age <= 25 and percentage >= 85 and income < 300000:
    print("Student is eligible for scholarship")
else:
    print("Student is not eligible for scholarship")



    
languages = []

for i in range(5):
    lang = input("Enter programming language: ")
    languages.append(lang)

print("\nProgramming Languages:", languages)

search = input("Enter language to search: ")

if search in languages:
    print(search, "is available in the list")
else:
    print(search, "is not available in the list")

# String membership demonstration

text = "Python Programming"

print("Python" in text)
print("Java" in text)
print("Java" not in text)
print("Pro" in text)


