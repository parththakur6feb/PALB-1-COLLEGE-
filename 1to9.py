num = int(input("enter number between 1 to 9: "))

l = ["one","two","three","four","five","six","seven","eight","nine"]

if num > 9 or num <= 0:
    print("out of range")
else:
    print(l[num-1])

