import math

def sigmoid(z: float) -> float:
	x = math.exp(-z)
	result = 1/(1+x)
	return result