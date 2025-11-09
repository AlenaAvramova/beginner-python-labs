person = {"name": "Alice", "age": 30, "occupation": "engineer"}
print("occupation")

#Write a Python program that:Creates a dictionary named students,
# where the keys are student names (strings),and the values are their
# average grades (floats).Include at least three students.

# Asks the user to enter a student’s name.
# If the name exists in the dictionary: print the student’s grade using an f-string.
# If the name does not exist: print a message saying "Student not found."

# Finally, print: the number of students (len(students))
# and all student names using a for loop.

students = {
    "Alice": 5.75,
    "Bob": 4.50,
    "Eli": 6.00
}

user = input("Enter student name: ")

if user in students:
    print (students [user])
    print(f"{user}'s grade is {students [user]}")
else:
    print("Student not found.")



print(f"\nTotal students: {len(students)}")
print("All students:")

for student in students:
    print(f"Name: {student}")

print(type(students))