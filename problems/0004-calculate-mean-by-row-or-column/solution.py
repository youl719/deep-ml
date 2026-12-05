def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    import numpy as np 
    arr = np.asarray(matrix)
    if mode == 'column':
        means = arr.mean(axis = 0) 
    elif mode == 'row':
        means = arr.mean(axis = 1) 
    means.tolist()
    return means