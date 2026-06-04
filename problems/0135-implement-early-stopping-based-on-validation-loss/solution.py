from typing import Tuple
import numpy as np
import math
def early_stopping(val_losses, patience, min_delta):
    count = 0
    best = float("inf")
    best_index = 0

    for i, loss in enumerate(val_losses):
        if best - loss > min_delta:
            best = loss
            best_index = i
            count = 0
        else:
            count += 1

        if count == patience:
            return i, best_index

    return len(val_losses) - 1, best_index
        