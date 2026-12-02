while True:
    age = int(input("Your age? Type 0 to stop: "))

    if age == 0:
        print("Bye da! Program mudinjiduchu")
        break

    if age >= 18:
        print("You are adult da!")
    else:
        print("You are still young champ!")