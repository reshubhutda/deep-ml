import numpy as np
def matrixmul(a:list[list[int|float]], b:list[list[int|float]])-> list[list[int|float]]:
    cols_a = len(a[1])
    cols_b = len(b[1])
    if(cols_a==cols_b):
        c = np.matmul(a,b)
        return c
    else:
        return -1