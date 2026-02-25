unit = int(input("enter units used: "))

bill = 0

if unit <= 100:
    bill = unit*3
elif unit <= 200:
    bill = 100*3
    bill+=(unit-100)*5
else:
    bill = 100*3
    bill+= 100*5
    bill+=(unit-200)*7

print(bill)