#Link: https://leetcode.com/problems/search-insertposition/description/?envType=problem-list-v2&envId=array

def search(nums,target):
    left = 0
    right = len(nums) - 1 
    
    while left <= right:
        mid = (left+right)//2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left

nums = [1,3,4,6]
target = 5

print(search(nums,target))


# def search(nums,target):
#     for i in range(0,len(nums)):
#         if nums[i] >= target:
#             return i
#     return len(nums)


# print(search(nums,target))