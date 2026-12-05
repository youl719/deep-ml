def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    import numpy as np
    X= np.asarray(vectors)
    X= X.T
    N = X.shape[0]
    demeaned_X= X - X.mean(axis = 0)
    Cov_matrix = (demeaned_X.T @ demeaned_X)/(N-1)
    return Cov_matrix