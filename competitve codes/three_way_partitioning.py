#Link: https://www.geeksforgeeks.org/problems/three-way-partitioning/1

def partition(arr,a,b,input):
    small = [x for x in arr if x < a]
    medium = [x for x in arr if a <= x <= b]
    large = [x for x in arr if x > b]
    arrangements = small + medium + large
    if input == arrangements:
        return True
    else:
        return False

arr = [1, 2, 3, 3, 4]
a = 1
b = 2
inp = list(map(int,input().split()))
print(partition(arr,a,b,inp))