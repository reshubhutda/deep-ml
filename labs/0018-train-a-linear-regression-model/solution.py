import numpy as np

def train(X, y, W, b):
    """
    Train linear regression weights on standardized data.
    
    Args:
        X: numpy array of shape (n_samples, n_features) -- standardized features
        y: numpy array of shape (n_samples,) -- standardized targets
        W: numpy array of shape (n_features,) -- initial random weights
        b: float -- initial bias (0.0)
    
    Returns:
        W: numpy array of shape (n_features,) -- trained weights
        b: float -- trained bias
    """
    # TODO: implement your training strategy here
    m, n = X.shape
    epochs =  1000
    lr = 0.01
    loss_history = []
    for i in range(epochs):
        y_pred = X @ W + b
        error = y_pred - y
        loss = np.mean(error**2)
        loss_history.append(loss)
        grad_W = (2 / m) * (X.T @ error)
        grad_b = (2 / m) * np.sum(error)
        W = W - lr*grad_W
        b = b - lr*grad_b
    return (W,b)
    # You can use ANY approach: gradient descent, normal equation,
    
    # momentum, adaptive learning rates, mini-batching, etc.
    
