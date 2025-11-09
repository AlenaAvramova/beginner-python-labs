#tuple
people = [ 
    ("Jenny", 22, "student"),
    ("John", 29, "teacher"),
    ("Beth", 20, "student"),
    ("Stan", 24, "assistant")
    ]

print(people[0])
print(people[0][0])
print("")

for person in people:
    print(person[2])

print(type(person))