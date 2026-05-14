import numpy as np
import math
def log_softmax(scores: list) -> np.ndarray:
	max_ = np.max(scores)
	temp_1 = [i - max_ for i in scores]
	temp_2 = np.log(sum([math.exp(i) for i in temp_1]))
	result = np.array([i - max_ - temp_2 for i in scores])
	return result
