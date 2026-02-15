import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
	# Your code here
	mean = np.mean(data, axis=0)
	std = np.std(data, axis=0)
	row, col = np.shape(data)
	temp_1 = data.copy()
	temp_2 = data.copy()
	mini = np.min(data, axis=0)
	maxi = np.max(data, axis=0)

	std[std == 0] = 1
	denom = maxi - mini
	denom[denom == 0] = 1

	standardized_data = np.round((temp_1 - mean) / std,4).tolist()

	normalized_data = np.round((temp_2 - mini) / denom, 4).tolist()
	return standardized_data, normalized_data