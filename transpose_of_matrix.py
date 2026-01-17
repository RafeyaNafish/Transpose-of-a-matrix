rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

A = []

print("Enter values for Matrix A:")
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input()))
    A.append(row)

# create transpose matrix
transpose = []
for j in range(cols):
    row = []
    for i in range(rows):
        row.append(A[i][j])
    transpose.append(row)

print("Transpose of matrix:")
for r in transpose:
    print(r)
