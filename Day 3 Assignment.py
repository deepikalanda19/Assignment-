
name = input("Enter your full name: ")
city = input("Enter your city: ")
college = input("Enter your college name: ")

print("\nStudent Information")

print("Full Name:", name)
print("City:", city)
print("College Name:", college)

print("\nString Lengths")

print("Name Length:", len(name))
print("City Length:", len(city))
print("College Length:", len(college))

print("Student Name: " + name + " from " + city)





word = input("Enter a word: ")

print("First character:", word[0])
print("Last character:", word[-1])

print("First three characters:", word[:3])
print("Last three characters:", word[-3:])

print("Reverse string:", word[::-1])

print("String length:", len(word))



                            
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

join = str1 + str2
space = str1 + " " + str2
repeat = str1 * 5

print("Joined Strings:", join)
print("Strings with Space:", space)
print("First String Repeated 5 Times:", repeat)

print("Uppercase:", space.upper())
print("Lowercase:", space.lower())


                            
name = input("Enter your full name: ")

clean = name.strip()

print("\nOriginal Name:", name)
print("Cleaned Name:", clean)

print("Uppercase:", clean.upper())
print("Lowercase:", clean.lower())
print("Title Case:", clean.title())

print("Number of Characters:", len(clean))

names = clean.split()

print("First Name:", names[0])
print("Last Name:", names[-1])



                            
sentence = input("Enter a sentence: ")

characters = len(sentence)
words = len(sentence.split())
spaces = sentence.count(" ")

vowels = 0
consonants = 0
digits = 0

for ch in sentence.lower():

    if ch in "aeiou":
        vowels += 1

    elif ch.isalpha():
        consonants += 1

    elif ch.isdigit():
        digits += 1

print("\nTotal Characters:", characters)
print("Total Words:", words)
print("Total Spaces:", spaces)
print("Total Vowels:", vowels)
print("Total Consonants:", consonants)
print("Total Digits:", digits)


