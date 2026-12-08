password=829
enter_password=0
count=0
while enter_password!=password:
    enter_password=int(input("enter the password:"))
    count=count+1
    if enter_password>password:
        print("greater number than ur password")
    if enter_password<password:
        print("lesser number than ur password")
print("unlocked successfully")
print("number of times you tried")
print(count)