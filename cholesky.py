import math

def cholesky_decomposition(A):
    """
    Computes the Cholesky decomposition of a symmetric positive
    definite matrix, where A = LLᵀ.
    """

    n = len(A)

    L = [[0.0]*n for _ in range(n)]

    for i in range(n):

        for j in range(i+1):

            summation = 0

            for k in range(j):
                summation += L[i][k] * L[j][k]

            if i == j:

                L[i][j] = math.sqrt(
                    A[i][i] - summation
                )

            else:

                L[i][j] = (
                    A[i][j] - summation
                ) / L[j][j]

    return L