
import pandas as pd
import os
import openpyxl
student = {}






def save_student():
    file_name = "studentM.xlsx"

    name = input("Enter student name: ")
    rolli = int(input("Enter here the roll of the student: "))

    student = {"Name": name, "Roll": rolli}

    if os.path.exists(file_name):
        existing_df = pd.read_excel(file_name)
        new_df = pd.DataFrame([student])
        updated_df = pd.concat([existing_df, new_df], ignore_index=True)
    else:
        updated_df = pd.DataFrame([student])

    updated_df.to_excel(file_name, index=False)
    print(f"Student data saved to: {os.path.abspath(file_name)}")






def display_student_excel():
    file_name = "studentM.xlsx"


    if not os.path.isfile(file_name):
        print(f"File '{file_name}' not found.")
        return


    df = pd.read_excel(file_name)


    if df.empty:
        print("No student data found.")
    else:
        for index, row in df.iterrows():
            print(f"Name: {row['Name']}, Roll: {row['Roll']}")


def update_excel_by_input():
    filepath = "studentM.xlsx"

    # Get user input
    try:
        target_roll = int(input("Enter the existing Roll Number to update: "))
    except ValueError:
        print("❌ Invalid input for roll number.")
        return

    new_name = input("Enter the new name: ")

    try:
        new_roll = int(input("Enter the new roll number: "))
    except ValueError:
        print("❌ Invalid input for new roll number.")
        return

    # Load Excel
    try:
        wb = openpyxl.load_workbook(filepath)
        ws = wb.active
    except Exception as e:
        print(f"❌ Failed to open file: {e}")
        return

    # Search and update
    for row in ws.iter_rows(min_row=2):  # Skip header row
        roll_cell = row[1]  # Roll is in column A
        name_cell = row[0]  # Name is in column B

        if roll_cell.value == target_roll:
            roll_cell.value = new_roll
            name_cell.value = new_name
            print(f"✅ Updated: Roll {target_roll} -> {new_roll}, Name -> {new_name}")
            wb.save(filepath)
            print(f"📁 File saved: {filepath}")
            return
def delete_student():
    file_name = "studentM.xlsx"

    if not os.path.exists(file_name):
        print("File does not exist. No students to delete.")
        return

    roll_to_delete = int(input("Enter the roll number of the student to delete: "))


    df = pd.read_excel(file_name)


    if roll_to_delete not in df["Roll"].values:
        print(f"No student found with roll number {roll_to_delete}.")
        return


    df = df[df["Roll"] != roll_to_delete]


    df.to_excel(file_name, index=False)
    print(f"Student with roll number {roll_to_delete} has been deleted.")
while True:

    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Search Student by Roll No")
    print("3. Update Student Name")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Exit")


    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        save_student()
    elif choice == "2":
        print("s")
    elif choice == "3":
        update_excel_by_input()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        display_student_excel()

    elif choice == '6':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please select from 1 to 9.")

