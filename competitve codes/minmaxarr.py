#Link: https://www.geeksforgeeks.org/problems/find-minimum-and-maximumelement-in-an-array4428/1
arr = [2,3,1,5,61,4]

maxnum = arr[0]
minnum = arr[0]

for a in arr:
    if a > maxnum:
        maxnum = a
    elif a < minnum:
        minnum = a

print(minnum)
print(maxnum)