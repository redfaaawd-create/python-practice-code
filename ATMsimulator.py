
pin = 1234
def correct():
  while True:
      balance = 1000
      total = 0
      minus = 0
      print("1)you are successfully logined!!")
      print("2)check bank balance")
      print("3)Deposit money")
      print("4)Withdraw money")
      print("5)Exit code")
      choose = int(input("write 1,2,3,4 to use the functions upward: "))
      if choose == 1:
          print(balance)

      elif choose == 2:
          deposit = int(input("Write here the money you want to deposit: "))
          total = balance + deposit
          print(total)

      elif choose == 3:
          witdraw = int(input("Write here the number you want to withdraw: "))
          if balance < witdraw:
              print("Insufficient transaction")

          else:
              minus = balance - witdraw
              print(minus)

      elif choose == 4:
          print("Thank you for using Yasar's ATM:)")
          exit()


for i in range(4):
    pininp = int(input("Write here the pin: "))


    if i == 3:
        print("Wrong password")
        exit()




    if pininp == pin:
        correct()
        break



















