import numpy as np

def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> np.ndarray:
    rows, cols = A.shape
    if rows != cols:
        return -1

    result = np.zeros_like(b)
    
    for _ in range(n):
        result_new = np.zeros_like(result, dtype=float)           
    
        for i in range(rows):
            sum_ = 0
    
            for j in range(cols):
                if i != j:
                    sum_ += A[i, j] * result[j]
	
            result_new[i] = np.round((b[i] - sum_) / A[i, i],4)
        result = result_new.tolist()
    
    return result_new