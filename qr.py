# Use a small tolerance when comparing floating-point values to zero.
# Due to rounding errors during matrix operations, values that should
# mathematically be zero may appear as tiny numbers (e.g. 1e-15).
# Treating values with magnitude < 1e-10 as zero improves numerical stability.

from matrix_utils import dot, norm
def qr_decomposition(A):
    """
    Computes the QR decomposition of a matrix, where A = QR.
    """

    m = len(A)
    n = len(A[0])

    Q = [[0.0]*n for _ in range(m)]
    R = [[0.0]*n for _ in range(n)]

    columns = []

    for j in range(n):
        col = [A[i][j] for i in range(m)]
        columns.append(col)

    q_vectors = []

    for j in range(n):

        v = columns[j][:]

        for i in range(j):

            R[i][j] = dot(q_vectors[i], columns[j])

            for k in range(m):
                v[k] -= R[i][j] * q_vectors[i][k]

        R[j][j] = norm(v)

        q = [v[k] / R[j][j] for k in range(m)]

        q_vectors.append(q)

    for j in range(n):
        for i in range(m):
            Q[i][j] = q_vectors[j][i]

    return Q, R
