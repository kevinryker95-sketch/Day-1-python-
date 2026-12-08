password=829
enter_password=0
while enter_password!=password:
    enter_password=int(input("enter the password: "))
    if enter_password>password:
        print("greater number than ur password")
    if enter_password<password:
        print("lesser number than ur password")
print("unlocked successfully")