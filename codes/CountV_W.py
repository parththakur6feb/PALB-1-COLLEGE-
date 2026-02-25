inp = str(input("enter: "))

inp = inp.lower()
countV = 0
countW = 0

for x in inp:
    if x in "aeiou":
        countV+=1
    elif inp.isalpha():
        countW+=1

print(countV)
print(countW)