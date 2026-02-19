import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    # Your code here
    # 1. Calculate the mean (μ)
    data_mean = np.mean(data, axis=0)
    # 2. Calculate the standard deviation (σ)
    data_std = np.std(data, axis=0)

    # 3. Apply the Z-score formula to each element
    z_scores = (data - data_mean) / data_std

    covariance = np.cov(z_scores, rowvar=False)

    eig_val, eig_vec = np.linalg.eigh(covariance)

    idx = np.argsort(eig_val)[::-1]
    eig_val = eig_val[idx]
    eig_vec = eig_vec[:,idx]

    components = eig_vec[:,:k]
    for i in range(components.shape[1]):
        vec = 