def calc(op,a,b):
    if(op == '+'):
        print(a+b)
    elif(op == '-'):
        print(a-b)
    elif(op == '*'):
        print(a*b)
    elif(op == '/'):
        print(a/b)
    else:
        print("invalid operator")

op = input("enter operation to perform: ")
a = int(input())
b = int(input())

calc(op,a,b)