import numpy as np
from typing import List, Tuple

def k_fold_cross_validation(n_samples: int, k: int = 3, shuffle: bool = True) -> List[Tuple[List[int], List[int]]]:
    """
    Generate train/test index splits for k-fold cross-validation.
    
    Args:
        n_samples: Total number of samples in the dataset
        k: Number of folds (default 5)
        shuffle: Whether to shuffle indices before splitting (default True)
    
    Returns:
        List of (train_indices, test_indices) tuples
    """
    folds = []
    if(n_samples%k==0):
        fold_size = (n_samples//k)
        train_size = n_samples - fold_size
        test_size = fold_size
        samples = np.arange(n_samples)
        if shuffle:
            np.random.shuffle(samples)
        samples = samples.tolist()
        for i in range(0, n_samples, fold_size):
            folds.append(samples[i:i+fold_size])

    splits = []

    for i in range(k):
        test = folds[i]
        train = []
        for j in range(k):
   