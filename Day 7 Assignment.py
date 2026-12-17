numbers = {10, 20, 30, 40, 50, 10, 20, 60, 70, 80}

# Display original set
print("Original set:", numbers)

# Number of unique elements
print("Unique elements:", len(numbers))

# Add a new element
numbers.add(90)
print("After adding 90:", numbers)

# Remove an existing element
numbers.remove(30)
print("After removing 30:", numbers)

# Check whether an element exists
if 50 in numbers:
    print("50 is present in the set")
else:
    print("50 is not present in the set")

# discard() does not give an error if the element is absent
numbers.discard(100)

# Display final set
print("Final set:", numbers)



group1 = {"Python", "Java", "C", "HTML", "SQL"}
group2 = {"Python", "C++", "JavaScript", "HTML", "SQL"}

print("Group 1:", group1)
print("Group 2:", group2)

# All unique languages
print("Union:", group1 | group2)

# Common languages
print("Intersection:", group1 & group2)

# Languages only in group 1
print("Only Group 1:", group1 - group2)

# Languages only in group 2
print("Only Group 2:", group2 - group1)

# Using methods
print("Union method:", group1.union(group2))
print("Intersection method:", group1.intersection(group2))
print("Difference method:", group1.difference(group2))



numbers = {15, 25, 35, 45, 55, 65, 75, 85, 95, 10}

print("Original set:", numbers)

# Maximum number
print("Maximum:", max(numbers))

# Minimum number
print("Minimum:", min(numbers))

# Sum of elements
print("Sum:", sum(numbers))

# Number of elements
print("Length:", len(numbers))

# Remove an arbitrary element
removed = numbers.pop()
print("Removed element:", removed)
print("After pop():", numbers)

# Create an immutable set using original values
fixed_numbers = frozenset({15, 25, 35, 45, 55, 65, 75, 85, 95, 10})
print("Frozen set:", fixed_numbers)

# Remove all elements
numbers.clear()
print("After clear():", numbers)



# Accept numbers from the user
numbers = input("Enter numbers separated by spaces: ")

# Convert input into a list of integers
original_list = list(map(int, numbers.split()))

print("Original list:", original_list)

# Convert list into set
unique_set = set(original_list)
print("Unique elements:", unique_set)

# Calculate duplicates removed
duplicates = len(original_list) - len(unique_set)
print("Number of duplicates removed:", duplicates)

# Convert set back into list
unique_list = list(unique_set)
print("Unique list:", unique_list)

# Sort in ascending order
sorted_list = sorted(unique_list)
print("Ascending order:", sorted_list)


# Student IDs participating in different events
coding = {101, 102, 103, 104, 105}
sports = {103, 104, 106, 107}
cultural = {104, 105, 108, 109}

print("Coding participants:", coding)
print("Sports participants:", sports)
print("Cultural participants:", cultural)

# Students participating in all three events
all_three = coding & sports & cultural
print("Participating in all three:", all_three)

# Students participating in at least one event
at_least_one = coding | sports | cultural
print("At least one event:", at_least_one)

# Students participating only in coding
only_coding = coding - sports - cultural
print("Only coding:", only_coding)

# Coding and sports but not cultural
coding_sports = (coding & sports) - cultural
print("Coding and sports but not cultural:", coding_sports)

# Students participating in exactly one event
exactly_one = set()

for student in at_least_one:
    count = 0

    if student in coding:
        count += 1

    if student in sports:
        count += 1

    if student in cultural:
        count += 1

    if count == 1:
        exactly_one.add(student)

print("Exactly one event:", exactly_one)

# Students who did not participate in any event
all_students = {101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111}
no_participation = all_students - at_least_one

print("No event participation:", no_participation)
