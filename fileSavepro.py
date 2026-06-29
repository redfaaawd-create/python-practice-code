#import pandas as pd
#import os


#file_name = "student.xlsx"

#name = input("enter your name: ")

#update_data = pd.DataFrame([name])

#update_data.to_excel(file_name,index=True)

#print("student data is saved to: ", {os.path.abspath(file_name)})


import pandas as pd
import os

file_name = "students.xlsx"

name = input("Enter student name: ")

new_student = {"Name": name}

if os.path.exists(file_name):
    existing_df = pd.read_excel(file_name)
    new_df = pd.DataFrame([new_student])
    updated_df = pd.concat([existing_df, new_df], ignore_index=True)
else:
    updated_df = pd.DataFrame([new_student])

updated_df.to_excel(file_name, index=False)

print(f"Student data saved to: {os.path.abspath(file_name)}")