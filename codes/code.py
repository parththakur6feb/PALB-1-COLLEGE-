# * is used for unpacking the packed list.

list = [12,3,4,5]

list.sort()
print(list)

l = [i*i for i in range(1,6)]

print(l)

even = [i for i in range(1,11) if i%2 == 0]
print(even)

prime = []

for i in range (1,20):
    if i%2==0:
        continue
    else:
        # print(i)