import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
	# Your code here, make sure to round
	X = np.array(X)
	y = np.array(y)

	Xt = X.T

	inverse = np.linalg.inv(Xt.dot(X))
	theta = np.round(inverse.dot(Xt).dot(y),1)
	theta = np.where(theta == 0, -0.0, theta)
	return theta.tolist()