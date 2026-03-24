#Link: https://www.geeksforgeeks.org/problems/find-the-median0527/1

def median(arr):
    arr.sort()
    print(arr)
    n = len(arr)
    low = 0
    high = n
    mid = low+high//2
    if n%2 == 0:
        median = (arr[mid]+(arr[mid-1]))/2
    else:
        median = arr[mid]
    return median

arr = [90, 100, 78, 89, 67]
print(median(arr))
