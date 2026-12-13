import random

while True:
    password = random.randint(1, 10)
    enter_password = 0
    count = 0

    print("Pudhu game start! 1 to 10 kulla guess pannu!")

    while enter_password != password and count < 3:
        enter_password = int(input("Guess pannu da: "))
        count = count + 1
        if enter_password > password:
            print("greater number!")
        if enter_password < password:
            print("lesser number!")

    if enter_password == password:
        print("unlocked successfully! Nee win da!")
    else:
        print("LOCKED! Computer win!")
        print(password)

    again = input("Thirumba vilayaduviya? yes / no: ")
    if again != "yes":
        print("Game over da! Bye!")
        break