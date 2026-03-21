#Link: practice.geeksforgeeks.org/problems/kth-smallest-element/0
arr = [10, 5, 4, 3, 48, 6, 2, 33, 53, 10]

arr.sort()

k = int(input("enter k value: "))

if k == 0:
    print("indexing from 1")
elif k > len(arr):
    print("out of range")
else:
    print(arr[k-1])