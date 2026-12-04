import numpy as np

def compute_tpr_fpr(y_true, y_pred):
    """
    Compute TPR and FPR from true and predicted binary labels.

    Args:
        y_true (array-like): Ground-truth labels (0 or 1).
        y_pred (array-like): Predicted labels (0 or 1).

    Returns:
        tuple: (tpr, fpr) as Python floats.
    """
    # TODO: compute TP, FN, FP, TN then TPR and FPR
    len_y_true = len(y_true)
    len_y_pred = len(y_pred)
    if len_y_true == len_y_pred:
        TP = FP = TN = FN = 0
        for i in range(0, len_y_true):
            if y_true[i] == y_pred[i] == 1:
                TP +=1
            elif y_true[i] == y_pred[i] == 0:
                TN +=1
            elif y_true[i] == 0 and y_pred[i] == 1:
                FP +=1
            else:
                FN +=1
        
        TPR = TP / (TP + FN) if (TP + FN) != 0 else 0.0
        FPR = FP / (FP + TN) if (FP + TN) != 0 else 0.0
        return (TPR, FPR)
    else:
        return 1

