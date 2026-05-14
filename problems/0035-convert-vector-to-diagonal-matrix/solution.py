import numpy as np

def make_diagonal(x):
	len_ = len(x)
	identity = np.eye(len_, dtype=float)
	result = x * identity
	return result