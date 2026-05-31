# Use a small tolerance when comparing floating-point values to zero.
# Due to rounding errors during matrix operations, values that should
# mathematically be zero may appear as tiny numbers (e.g. 1e-15).
# Treating values with magnitude < 1e-10 as zero improves numerical stability.

def get_rref_from_ref(matrix):
    """
    Converts a REF matrix to Reduced Row Echelon Form (RREF)
    using Gauss-Jordan elimination.
    """
    
    nrows = len(matrix)
    ncols = len(matrix[0])
    
    for row in range(nrows-1, -1, -1):
        pivot_col = -1
        
        for c in range(ncols):
            if abs(matrix[row][c]) > 1e-10:  
                pivot_col = c
                break
        
        if pivot_col == -1:
            continue
        
        pivot_value = matrix[row][pivot_col]
        for c in range(pivot_col, ncols):
            matrix[row][c] /= pivot_value
            
            if abs(matrix[row][c]) < 1e-10:
                matrix[row][c] = 0
        
        for upper_row in range(row):
            factor = matrix[upper_row][pivot_col]
            
            for c in range(pivot_col, ncols):
                matrix[upper_row][c] -= factor * matrix[row][c]
                
                if abs(matrix[upper_row][c]) < 1e-10:
                    matrix[upper_row][c] = 0
        
    return matrix


def print_general_solution(particular_solution, null_basis):

    print("General Solution:")

    print("x =")

    print(particular_solution)

    for i, vec in enumerate(null_basis):
        print(f"+ c{i+1} * {vec}")

def get_null_space_basis(rref_matrix, pivot_cols, total_variables):
    nonpivot_cols = [
        c for c in range(total_variables)
        if c not in pivot_cols
    ]

    basis_vectors = []

    for free_col in nonpivot_cols:

        # initialize vector with zeros
        vector = [0.0] * total_variables

        # set current free variable = 1
        vector[free_col] = 1.0

        # solve pivot variables
        for row, pivot_col in enumerate(pivot_cols):

            vector[pivot_col] = -rref_matrix[row][free_col]

        basis_vectors.append(vector)

    return basis_vectors

def get_particular_solution(rref_matrix, pivot_cols, total_variables):
    solution = [0.0] * total_variables

    for row, pivot_col in enumerate(pivot_cols):
        solution[pivot_col] = rref_matrix[row][-1]

    return solution

def get_nonpivot_columns(total_cols, pivot_cols):
    return [c for c in range(total_cols) if c not in pivot_cols]

def get_pivot_columns(matrix):
    pivot_cols = []

    rows = len(matrix)
    cols = len(matrix[0]) - 1  # exclude augmented column

    for row in range(rows):
        for col in range(cols):
            if abs(matrix[row][col] - 1) < 1e-10:

                is_pivot = True

                for r in range(rows):
                    if r != row and abs(matrix[r][col]) > 1e-10:
                        is_pivot = False
                        break

                if is_pivot:
                    pivot_cols.append(col)
                    break

    return pivot_cols