student = []
print("Hi welcome to this app. you have to press the numeric numbers on your keyboard")


def addstudent():
    print("add student")
    name = input("write the student name: ").strip()
    student.append(name)
    print(f'{name},has added to the list')


def removestudent():
    print("removestudent")
    deletestudent = input()
    student.remove(deletestudent)


def viewstudent():
    print("view all students")
    if student:
        print(student)
    else:
        print("there is no students here..")

def indexstudent():
    print("indexstudent")
    studentindx = input()
    print(student.index(studentindx))


def exitstudent():
    print("exit")


def main():
    while True:
        print("---------------------------------------------------------------------")
        print("1. add student")
        print("2. remove student")
        print("3. view student")
        print("4. index student")
        print("5. exit")
        answer = input("write here your choice: ").strip()
        if answer == "1":
            addstudent()
        elif answer == "2":
            removestudent()
        elif answer == "3":
            viewstudent()
        elif answer == "4":
            indexstudent()
        elif answer == "5":
            exitstudent()
            print("good bye!")
            break


if __name__ == "__main__":
    main()

