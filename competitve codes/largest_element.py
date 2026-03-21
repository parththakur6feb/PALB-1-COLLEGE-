#Link: https://www.geeksforgeeks.org/problems/largest-element-inarray4009/0?utm_source=youtube&utm_medium=collab_striver_ytdescription&utm_campaign=largest-element-in-array


arr = [1, 8, 7, 56, 90]
# n = len(arr)
# arr.sort()
# print(arr[n-1])
maxnum = arr[0]
for x in arr:
    if x > maxnum:
        maxnum = x

print(maxnum)
