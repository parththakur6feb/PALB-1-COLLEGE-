service = int(input("enter service years: "))
salary = int(input("enter salary: "))

if service>=5:
    if salary <= 50000:
        salary+=salary*0.15
        print(salary)
    else:
        salary+=salary*0.1
        print(salary)
else:
    print("no bonus")
        