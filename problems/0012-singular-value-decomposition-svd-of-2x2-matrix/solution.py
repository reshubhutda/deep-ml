import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.
    
    Args:
        A: A 2x2 numpy array
    
    Returns:
        Tuple (U, S, Vt) where A ≈ U @ diag(S) @ Vt
        - U: 2x2 orthogonal matrix
        - S: length-2 array of singular values
        - Vt: 2x2 orthogonal matrix (transpose of V)
    """
    # Your code here
    #Step 1 - Symmetric Matrix
    B = np.dot(A.T,A)

    #Step 2 - Finding Angle
    if(B[0][0]==B[1][1]):
        Theta = np.pi/4
    else:
        Theta = 0.5 * np.arctan(2*B[0][1] / (B[0][0] - B[1][1]))
    
    #Step 3 - Rotation Matrix
    c = np.cos(Theta)
    s = np.sin(Theta)
    V = np.array([[c,-s],[s,c]], dtype=float)

    #Step 4 - Rotate B
    D = V.T @ B @ V
    rows, cols = np.shape(D)

    #Step 5 - Extracting Singular Values
    s1 = np.sqrt(max(D[0,0], 0))
    s2 = np.sqrt(max(D[1,1], 0))
    S = np.array([s1,s2], dtype=float)
    
    #Step 6 - Sorting
   