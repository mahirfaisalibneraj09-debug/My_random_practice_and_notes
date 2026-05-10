with open("guest.csv", "r") as file:
    for line in file:
        name, dish=line.rstrip().split(",")
        print(f"{name} has brought {dish}")