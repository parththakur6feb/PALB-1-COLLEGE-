#Link: https://www.geeksforgeeks.org/problems/minimum-number-of-jumps1587115620/1


def min_jumps(arr):
    n = len(arr)
    if n <= 1:
        return 0
    if arr[0] == 0:
        return -1
    
    maxreach = arr[0]
    steps = arr[0]
    jumps = 1

    for i in range(1,n):
        if i == n-1:
            return jumps
        
        maxreach = max(maxreach,i+arr[i])
        steps-=1
        
        if steps == 0:
            jumps+=1
            if i >= maxreach:
                return -1
            steps = maxreach - i


arr = [1, 3, 5, 8, 9, 2, 6, 7, 6, 8, 9]
print(min_jumps(arr))
