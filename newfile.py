print("=== Student Grade Calculator ===")

name = input("Enter Student Name: ")

m1 = int(input("Enter English Marks: "))
m2 = int(input("Enter Maths Marks: "))
m3 = int(input("Enter Science Marks: "))

total = m1 + m2 + m3
average = total / 3

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")