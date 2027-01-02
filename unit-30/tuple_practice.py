student_record=("Ada",25,"Health Information Management","Lagos")

name,age,course,location=student_record
print("Student Record:")
print(name)
print(age)
print(course)
print(location)

a="Lagos"
b="Abuja"

print("\nBefore swapping:")
print("a=",a)
print("b=",b)

a,b=b,a

print("\nAfter swapping:")
print("a=",a)
print("b=",b)
print("\nis Lagos in the student record?")
print("Lagos" in student_record)
