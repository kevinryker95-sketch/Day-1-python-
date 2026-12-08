password = 829
enter_password = 0
count = 0

while enter_password != password and count < 3:
    enter_password = int(input("enter the password: "))
    count = count + 1
    if enter_password > password:
        print("greater number than ur password")
    if enter_password < password:
        print("lesser number than ur password")

if enter_password == password:
    print("unlocked successfully")
    print("number of times you tried")
    print(count)
else:
    print("LOCKED! 3 times thappu pannita!")
    print("Police varanga da!")