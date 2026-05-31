import math

def print_matrix(matrix):
    for row in matrix:
        print(row)

def swap_rows(matrix, i, j):
    matrix[i], matrix[j] = matrix[j], matrix[i]

def copy_matrix(matrix):
    return [row[:] for row in matrix]

def matrix_vector_multiply(A, x):

    rows = len(A)
    cols = len(A[0])

    result = []

    for i in range(rows):

        total = 0

        for j in range(cols):
            total += A[i][j] * x[j]

        result.append(total)

    return result

def multiply_matrices(A, B):

    rowsA = len(A)
    colsA = len(A[0])

    rowsB = len(B)
    colsB = len(B[0])

    result = [
        [0.0 for _ in range(colsB)]
        for _ in range(rowsA)
    ]

    for i in range(rowsA):
        for j in range(colsB):
            for k in range(colsA):
                result[i][j] += A[i][k] * B[k][j]

    return result

def elementary_matrix(n, target_row, pivot_row, factor):

    E = [
        [1.0 if i == j else 0.0 for j in range(n)]
        for i in range(n)
    ]

    E[target_row][pivot_row] = -factor

    return E

def transpose(A):

    rows = len(A)
    cols = len(A[0])

    T = [
        [0.0 for _ in range(rows)]
        for _ in range(cols)
    ]

    for i in range(rows):
        for j in range(cols):
            T[j][i] = A[i][j]

    return T

def dot(u, v):

    total = 0

    for i in range(len(u)):
        total += u[i] * v[i]

    return total

def norm(v):
    return math.sqrt(dot(v, v))

def identity_matrix(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]