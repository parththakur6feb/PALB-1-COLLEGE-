#Link: https://www.geeksforgeeks.org/problems/union-of-two-arrays3538/1
arr1 = [1, 3, 2, 2, 1]
arr2 = [3, 2, 2, 3, 3, 2]

union_arr = []

for x in arr1+arr2:
    if x not in union_arr:
        union_arr.append(x)
    else:
        continue

print(union_arr)
unionset = set(union_arr)

print(unionset)
