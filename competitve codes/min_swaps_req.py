#Link: https://www.geeksforgeeks.org/problems/minimum-swaps-required-to-bring-allelements-less-than-or-equal-to-k-together4847/1


def min_swaps(arr,k):
    bad = 0
    count = 0
    n = len(arr)
    
    count = sum(1 for x in arr if x <= k)

    bad = sum(1 for x in arr[:count] if x > k)
    
    ans = bad

    for i in range(1,n-count+1):
        if arr[i-1] > k:
            bad-=1
        
        if arr[i+count-1] > k:
            bad+=1
    ans = min(ans,bad)
    return ans
    


arr = [2, 4, 5, 3, 6, 1, 8]
k = 6
print(min_swaps(arr,k))
