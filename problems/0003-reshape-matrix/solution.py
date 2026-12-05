import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
        arr = np.asarray(a)
        if arr.shape[0]*arr.shape[1] != new_shape[0] *new_shape[1]:
            return []
        
        else:
            reshaped_matrix = arr.reshape(new_shape)
            reshaped_matrix.tolist()
            return reshaped_matrix