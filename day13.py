import random

password = random.randint(1, 10)
enter_password = 0
count = 0

while enter_password != password and count < 3:
    enter_password = int(input("1 to 10 kulla oru number yosichu podu: "))
    count = count + 1
    if enter_password > password:
        print("greater number!")
    if enter_password < password:
        print("lesser number!")

if enter_password == password:
    print("unlocked successfully! Nee kandupudichita!")
    print("number of times you tried")
    print(count)
else:
    print("LOCKED! 3 times thappu pannita!")
    print("Computer yosicha number:")
    print(password)