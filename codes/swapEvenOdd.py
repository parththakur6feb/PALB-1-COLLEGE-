matrix = [[i*j for j in range(0,2)] for i in range(0,2)]

n = len(matrix)

for i in range(n-1):
    for j in range(n-1):
        matrix[i][j],matrix[i+1][j+1] = matrix[i+1][j+1],matrix[i][j]

print(matrix)