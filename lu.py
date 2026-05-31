# Use a small tolerance when comparing floating-point values to zero.
# Due to rounding errors during matrix operations, values that should
# mathematically be zero may appear as tiny numbers (e.g. 1e-15).
# Treating values with magnitude < 1e-10 as zero improves numerical stability.

from matrix_utils import identity_matrix, print_matrix

def lu_decomposition(A):
    """
    Computes the LU decomposition of a matrix, where A = LU.
    Also prints the elementary matrix corresponding to each
    elimination step.
    """

    n = len(A)

    L = [[0.0] * n for _ in range(n)]
    U = [row[:] for row in A]

    for i in range(n):
        L[i][i] = 1.0

    for pivot in range(n):

        for row in range(pivot + 1, n):

            factor = U[row][pivot] / U[pivot][pivot]

            # Generate elementary matrix for:
            # Row(row) <- Row(row) - factor * Row(pivot)
            E = identity_matrix(n)
            E[row][pivot] = -factor

            print(
                f"\nElementary matrix for eliminating "
                f"U[{row}][{pivot}] (factor = {factor}):"
            )
            print_matrix(E)

            L[row][pivot] = factor

            for col in range(pivot, n):
                U[row][col] -= factor * U[pivot][col]

                if abs(U[row][col]) < 1e-10:
                    U[row][col] = 0

    return L, U