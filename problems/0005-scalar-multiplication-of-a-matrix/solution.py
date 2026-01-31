import numpy as np
def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
	a1 = matrix
	result = np.dot(a1,scalar).tolist()
	return result