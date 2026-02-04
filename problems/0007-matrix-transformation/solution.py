import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
	if(np.linalg.det(T)==0 or np.linalg.det(S)==0):
		return -1
	else:
		a1 = np.linalg.inv(T)
		transformed_matrix_1 = np.dot(a1,A)
		transformed_matrix = np.dot(transformed_matrix_1,S).tolist()
		return transformed_matrix