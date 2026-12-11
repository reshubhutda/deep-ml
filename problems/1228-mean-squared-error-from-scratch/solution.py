import torch

def mse(pred, target):
    """
    Compute mean squared error between pred and target.

    Args:
        pred (torch.Tensor): Predicted values.
        target (torch.Tensor): Ground-truth values (same shape as pred).

    Returns:
        float: Mean of squared differences.
    """
    # TODO
    y_pred = pred.flatten()
    y_target = target.flatten()
    squared_diff = (y_pred - y_target)**2
    return float(sum(squared_diff)/len(squared_diff))
