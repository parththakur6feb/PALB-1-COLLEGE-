arr = [1,2,3,4,5]

n = len(arr)
rotatedarr = []
for i in arr:
    if i == 0:
        rotatedarr.append(arr[n])
    else:   
        rotatedarr.append((i-1)%n)

print(rotatedarr)