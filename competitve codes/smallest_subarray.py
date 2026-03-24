# Link: https://www.geeksforgeeks.org/problems/smallest-subarray-with-sum-greaterthan-x5651/1


def smallest_subarray_greater_than_x(arr,x):
    n = len(arr)
    current_sum = 0
    min_len = float('inf')
    left = 0

    for right in range(n):
        current_sum+=arr[right]
        while current_sum > x:
            current_len = right - left + 1
            if current_len < min_len:
                min_len = current_len
            current_sum -= arr[left]
            left += 1
    return min_len if min_len != float('inf') else 0
         
x = 51
arr = [1, 4, 45, 6, 0, 19]
print(smallest_subarray_greater_than_x(arr,x))