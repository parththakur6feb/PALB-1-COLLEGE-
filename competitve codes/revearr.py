#Link : https://www.geeksforgeeks.org/problems/reverse-an-array/1

arr = [1,2,3,4,5,6]
# arr.reverse()
# print(arr)  

n = len(arr) 
arr1 = [a for a in arr[::-1]]
print(arr1)

