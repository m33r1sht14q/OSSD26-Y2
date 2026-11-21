matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 1. Diagonal (3 rows -> range(3))
diagonal = [matrix[i][i] for i in range(3)]

# 2. Flattened evens (r = row, n = number)
evens = [n for r in matrix for n in r if n % 2 == 0]

print("Diagonal:", diagonal)
print("Evens:", evens)
