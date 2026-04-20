def transpose(matrix):
    n = len(matrix)
    result = []

    for i in range(n):
        row = []
        for j in range(n):
            row.append(matrix[j][i])
        result.append(row)
    return result    



mat = [[1,2,3],[4,5,6],[7,8,9]]

t = transpose(mat)
for row in t:
    print(row)
