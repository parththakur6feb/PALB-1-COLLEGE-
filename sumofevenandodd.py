#wap in python to print sum of odd and even nums upto n

num = int(input())

sumofodd = 0
sumofeven = 0

for i in range(1,num+1):
    if i%2==0:
        sumofeven+=i
    else:
        sumofodd+=i

print("sumofeven - ",sumofeven)
print("sumofodd - ",sumofodd)