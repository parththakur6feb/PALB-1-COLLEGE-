a = int(input("enter side a: "))
b = int(input("enter side b: "))
c = int(input("enter side c: "))

if a <= 0 or b <= 0 or c <= 0 or not (a + b > c and a + c > b and b + c > a):
    print("Invalid Triangle")
else:
    if a==b==c:
        print("equilateral")
    elif a == b or b == c or a == c:
        print("isoceles")
    else:
        print("scalene")
    
