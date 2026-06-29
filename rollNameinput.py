student = {}
totalstudent = int(input(""))
for i in range(totalstudent):
    rollinp = int(input("Enter student roll number: "))
    studentname = input("Enter student's name: ")
    if rollinp in student:
        print("The roll is incorrect try again.")
        continue

    student[rollinp] = studentname

print(student)

search_roll = int(input("Enter roll number to search: "))

if search_roll in student:
    print(f"Student with roll number {search_roll} is {student[search_roll]}")
else:
    print("Student not found.")