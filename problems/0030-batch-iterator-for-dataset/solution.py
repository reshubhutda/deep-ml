import numpy as np

def batch_iterator(X, y=None, batch_size=64):
	len_X = len(X)
	result = []
	if y is None:
		for i in range(0, len_X, batch_size):
			batch_x = X[i:i + batch_size].tolist()
			result.append(batch_x)
	else:
		for i in range(0, len_X, batch_size):
			batch_x = X[i:i + batch_size].tolist()
			batch_y = y[i:i + batch_size].tolist()
			temp = [batch_x, batch_y]
			result.append(temp)
	return result