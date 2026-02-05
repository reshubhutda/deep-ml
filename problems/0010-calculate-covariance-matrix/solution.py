import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
	a1 = np.cov(vectors).tolist()
	return a1