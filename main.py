from input_generator import generate_matrix, generate_vector, augment_matrix, generate_spd_matrix
from matrix_utils import print_matrix, matrix_vector_multiply, multiply_matrices, transpose
from ref import get_ref
from rref import get_rref_from_ref, get_nonpivot_columns, get_null_space_basis, get_particular_solution, get_pivot_columns, print_general_solution
from lu import lu_decomposition
from cholesky import cholesky_decomposition
from qr import qr_decomposition

def run_q1a(m = 6, n = 9):
    A = generate_matrix(m, n)
    b = generate_vector(m)

    print("A::")
    print_matrix(A)

    print("b::")
    print_matrix(b)

    augmentedMatrix = augment_matrix(A, b)

    print("Original Augmented Matrix:")
    print_matrix(augmentedMatrix)

    # find row echelon form of the matrix by Gaussian elimination
    ref_matrix = get_ref(augmentedMatrix)
    print("Augmented Matrix after gaussian elimination:")
    print_matrix(ref_matrix)
    
    # find reduced row echelon form of the matrix by Gauss-Jordan elimination
    rref_matrix = get_rref_from_ref(ref_matrix)
    print("Augmented Matrix after gauss-jordan elimination:")
    print_matrix(rref_matrix)
    return rref_matrix, A, b

def run_q1b(m = 6, n = 9):
    rref_matrix, A, b = run_q1a(m , n)
    pivot_cols = get_pivot_columns(rref_matrix)
    print("Pivot columns:", pivot_cols)

    nonpivot_cols = get_nonpivot_columns(n, pivot_cols)

    print("Non-pivot columns:", nonpivot_cols)

    particular_solution = get_particular_solution(
        rref_matrix,
        pivot_cols,
        n
    )

    print("Particular solution:")
    print(particular_solution)

    null_basis = get_null_space_basis(
        rref_matrix,
        pivot_cols,
        n
    )

    print("Null space basis vectors:")

    for vec in null_basis:
        print(vec)
    
    return particular_solution, null_basis, A, b
    

def run_q1c(m = 6, n = 9):
    particular_solution, null_basis, A, b = run_q1b(m, n)
    print_general_solution(particular_solution, null_basis)

    Axp = matrix_vector_multiply(A, particular_solution)

    print("A * particular_solution:")
    print(Axp)

    print("b:")
    print([row[0] for row in b])

    for vec in null_basis:

        result = matrix_vector_multiply(A, vec)

        print("A * null vector:")
        print(result)

def run_q2a():
    n = 4

    A = generate_spd_matrix(n)

    print("A:")
    print_matrix(A)

    L, U = lu_decomposition(A)

    print("L:")
    print_matrix(L)

    print("U:")
    print_matrix(U)

    LU = multiply_matrices(L, U)

    print("L * U:")
    print_matrix(LU)

def run_q2b():
    n = 4

    A = generate_spd_matrix(n)
    
    print("A:")
    print_matrix(A)
    
    L = cholesky_decomposition(A)

    print("Cholesky L:")
    print_matrix(L)

    Lt = transpose(L)

    LLt = multiply_matrices(L, Lt)

    print("L * L^T:")
    print_matrix(LLt)

def run_q2c():
    A = generate_matrix(7, 5)

    print("A:")
    print_matrix(A)

    Q, R = qr_decomposition(A)

    print("Q:")
    print_matrix(Q)

    print("R:")
    print_matrix(R)

    QR = multiply_matrices(Q, R)

    print("Q * R:")
    print_matrix(QR)

def run():
    print("BITS WILP ASSIGNMENT 1 - MFML")

    print("Choose number for what you want to try:")
    print("1.a")
    print("1.b")
    print("1.c")
    print("2.a")
    print("2.b")
    print("2.c")

    choice = input()
    
    switcher = {
        "1.a": run_q1a,
        "1.b": run_q1b,
        "1.c": run_q1c,
        "2.a": run_q2a,
        "2.b": run_q2b,
        "2.c": run_q2c
    }
    
    program =switcher.get(choice)
    if program:
        print("Running program:: ", program.__name__)
        program()
    else:
        print("unknown choice")


run()














