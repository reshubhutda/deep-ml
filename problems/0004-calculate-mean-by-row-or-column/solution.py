import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
	a1 = matrix
	a2 = mode
	if(a2 == "row"):
		means = np.mean(a1, axis=1).tolist()
		return means
	elif(a2 == "column"):
		means = np.mean(a1, axis=0).tolist()
		return means
	else:
		return 0
