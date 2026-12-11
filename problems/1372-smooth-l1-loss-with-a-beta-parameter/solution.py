import numpy as np

def smooth_l1(pred, target, beta=1.0, reduction='mean'):
    """
    Elementwise Smooth L1 loss.

    Args:
        pred, target: arrays of the same shape
        beta: transition point between the quadratic and linear branches (> 0)
        reduction: 'mean', 'sum', or 'none'

    Returns:
        float for 'mean'/'sum', array for 'none'
    """
    x = np.abs(np.asarray(pred) - np.asarray(target))
    if beta <= 0:
        raise ValueError("Beta must be greater than 0")
    
    loss = np.where(x < beta, (0.5 * x**2) / beta, x - 0.5 * beta)

    if reduction == 'mean':
        return float(np.mean(loss))

    elif reduction == 'sum':
        return float(np.sum(loss))

    elif reduction == 'none':
        return loss

    else:
        raise ValueError("Invalid reduction")