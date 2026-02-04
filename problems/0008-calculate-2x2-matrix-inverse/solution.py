import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    if(np.linalg.det(matrix)==0):
        return None
    else:
        det = np.linalg.det(matrix)
        top_left = matrix[1][1]
        top_right = -matrix[0][1]
        bottom_left = -matrix[1][0]
        bottom_right = matrix[0][0]
        inverse_result = np.dot(1/det,[[top_left,top_right],[bottom_left, bottom_right]])
        return inverse_result