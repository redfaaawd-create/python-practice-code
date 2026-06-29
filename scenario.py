from openpyxl import Workbook
import os


workbook = Workbook()
sheet = workbook.active
sheet.title = "Student Results"


sheet.append([
    "Student ID",
    "Student Name",
    "Programming",
    "Database",
    "Mathematics",
    "Total",
    "Average",
    "Grade",
    "Status"
])


for i in range(5):
    student_id = input("Enter Student ID: ")
    student_name = input("Enter Student Name: ")

    programming = float(input("Programming Marks: "))
    database = float(input("Database Marks: "))
    mathematics = float(input("Mathematics Marks: "))

    total = programming + database + mathematics
    average = total / 3

    if 80 <= average <= 100:
        grade = "A"
        status = "pass"

    elif 70<= average <= 79:
        grade = "B"
        status = "pass"
    elif 60<= average <= 69:
        grade = "C"
        status = "pass"
    elif 50<= average <= 59:
        grade = "D"
        status = "pass"
    elif average <50:
        grade = "F"
        status = "Fail"





    sheet.append([
        student_id,
        student_name,
        programming,
        database,
        mathematics,
        total,
        average,
        grade,
        status

    ])


workbook.save("Student_Results.xlsx")

print("Data saved successfully to Student_Results.xlsx")




workbook.save("Student_Results.xlsx")

print("Data saved successfully!")


os.startfile("Student_Results.xlsx")