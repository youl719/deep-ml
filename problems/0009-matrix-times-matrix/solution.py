def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
              import numpy as np
              arr1,arr2 = np.asarray(a), np.asarray(b)
              if arr1.shape[1]!= arr2.shape[0]:
                return -1
            
              return arr1 @ arr2 