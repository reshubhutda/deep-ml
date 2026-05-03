import math
import numpy as np
def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
	prediction = []
	for x in features:
		dot = np.dot(x,weights)
		z = dot + bias
		z_sigmoid = round(1/(1+math.exp(-z)),4)
		prediction.append(z_sigmoid)
	MSE = round(np.sum((np.subtract(prediction,labels)**2))/len(labels),4)
	return prediction, MSE