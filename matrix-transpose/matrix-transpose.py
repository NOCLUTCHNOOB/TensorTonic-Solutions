import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    row, col = np.shape(A)
    b = np.zeros((col,row))
    for i in range(row):
        for j in range(col):
            b[j][i] = A[i][j]
    return b