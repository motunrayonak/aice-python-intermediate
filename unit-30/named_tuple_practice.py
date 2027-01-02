from collections import namedtuple

student=namedtuple("Student",["name","age","course"])

student1=student("Ada",25,"Health Information Management")
student2=student("John",28,"computer science")

print("Accessing fields by name:")
print(student1.name)
print(student1.age)
print(student1.course)

print(student2.name)
print(student2.age)
print(student2.course)

print("Accessing field by index:")
print(student1[0])
print(student1[1])
print(student1[2])

print(student2[0])
print(student2[1])
print(student2[2])
