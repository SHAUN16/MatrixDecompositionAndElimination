# Use a small tolerance when comparing floating-point values to zero.
# Due to rounding errors during matrix operations, values that should
# mathematically be zero may appear as tiny numbers (e.g. 1e-15).
# Treating values with magnitude < 1e-10 as zero improves numerical stability.

def get_ref(matrix):
    """
    Converts a matrix to Row Echelon Form (REF) using Gaussian elimination.
    """
    
    nrows = len(matrix)
    ncols = len(matrix[0])
    
    pivot_row = 0
    
    for col in range(ncols-1):
        if pivot_row >= nrows:
            break
        
        temp_pivot_row = pivot_row
        
        while temp_pivot_row < nrows and abs(matrix[temp_pivot_row][col]) < 1e-10:
            temp_pivot_row += 1
            
        if temp_pivot_row == nrows:
            continue
                
        if temp_pivot_row != pivot_row:
            matrix[temp_pivot_row], matrix[pivot_row] = matrix[pivot_row], matrix[temp_pivot_row]
        
        for lower_row in range(pivot_row+1, nrows):
            factor = matrix[lower_row][col] / matrix[pivot_row][col]
            
            for c in range(col, ncols):
                matrix[lower_row][c] -= matrix[pivot_row][c] * factor
            
                if abs(matrix[lower_row][c]) < 1e-10:
                    matrix[lower_row][c] = 0
        
        pivot_row += 1
        
    return matrix