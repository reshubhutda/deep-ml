import numpy as np

def to_categorical(x, n_col=None):
	result = []
	if n_col is None:
		highest_value = np.max(x)+1
		for i in x:
			temp = [0.]*highest_value
			temp[i]=1
			result.append(temp)
	else:
		for i in x:
			temp = [0.]*n_col
			temp[i]=1
			result.append(temp)
	return result
