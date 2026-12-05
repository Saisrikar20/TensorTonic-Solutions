import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    N = len(A)
    M = len(A[0])

    B = np.zeros((M, N), dtype=np.array(A).dtype)
    for i in range(N):       
        for j in range(M):   
            B[j][i] = A[i][j]

    return B
