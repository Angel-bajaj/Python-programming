try:
    r = int(input("Enter rows: "))
    c = int(input("Enter columns: "))
    
    if r <= 0 or c <= 0:
        print("Invalid matrix size")
    else:
        matrix = []
        for i in range(r):
            row = []
            for j in range(c):
                row.append(int(input(f"Enter element [{i}][{j}]: ")))
            matrix.append(row)

        row_sums = [sum(row) for row in matrix]
        col_sums = [sum(matrix[i][j] for i in range(r)) for j in range(c)]

        print("Matrix:", matrix)
        print("Row sums:", row_sums)
        print("Column sums:", col_sums)

except ValueError:
    print("Invalid input!")
