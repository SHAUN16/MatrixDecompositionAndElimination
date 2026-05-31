import random
from matrix_utils import transpose, multiply_matrices

def generate_matrix(m, n, low=-9, high=9):
    return [
        [float(random.randint(low, high)) for _ in range(n)]
        for _ in range(m)
    ]

def generate_vector(m, low=-9, high=9):
    return [
        [float(random.randint(low, high))]
        for _ in range(m)
    ]

def augment_matrix(A, b):
    augmented = []

    for i in range(len(A)):
        augmented.append(A[i] + b[i])

    return augmented

def generate_spd_matrix(n):

    M = generate_matrix(n, n)

    Mt = transpose(M)

    A = multiply_matrices(M, Mt)

    for i in range(n):
        A[i][i] += n

    return A