fruit = []
print("you can add remove or sort etc with the list")

def addfruit():
    inputfruit = input().strip()
    fruit.append(inputfruit)
    print(f'{inputfruit}',"has added to the list")


def removefruit():
    deletefruit = input().strip()
    fruit.remove(deletefruit)
    print(f'{deletefruit}',"has got deleted from the list")



def viewfruit():
    if fruit:
        print(fruit)
    else:
        print("there is no fruits in the the list")

def indexfruit():
    indexinput = input()

    print(f'{ fruit.index(indexinput)}')

def main():
    while True:
        print("1. add fruit")
        print("2. remove fruit")
        print("3. view fruit")
        print("4. index fruit")
        print("5. exit")


        ans = input("write your choice: ")

        if ans == "1":

            addfruit()

        elif ans == "2":
            removefruit()
        elif ans == "3":
            viewfruit()
        elif ans == "4":
            indexfruit()
        elif ans == "5":
            print("end")
            break

if __name__ == "__main__":
    main()