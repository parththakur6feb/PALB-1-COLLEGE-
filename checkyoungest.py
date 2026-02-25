ram =  int(input("enter ram's age: "))
shyam = int(input("enter shyam's age: "))
ajay = int(input("enter ajays's age: "))


if ram>=shyam:
    if ram>=ajay:
        print("ram is the biggest")
    else:
        print("ajay is the biggest")
else:
    if shyam>=ajay:
        print("shyam is the biggest")
    else:
        print("ajay is the greatest")