# -*- coding: utf-8 -*-
"""
Created on Sat Nov 15 14:27:41 2025

@author: abhay
"""

import numpy as np

def isIdentity(mat, N):
    for row in range(N):
        for col in range(N):
            if (row == col and 
                mat[row][col] != 1):
                return False;
            elif (row != col and 
                  mat[row][col] != 0):
                return False;
    return True;


# Create a 1D NumPy array
a = np.array([1, 2, 3, 4, 5])
print("Original array:", a)

# Perform element-wise operations
b = a * 2
print("Array multiplied by 2:", b)

# Create a 2D array (matrix)
matrix = np.array([[1, 0,0,0], [0,1,0,0],[0,0,1,0], [0,0,0,1]])
print("2D array:\n", matrix)

# Transpose the matrix
transpose = matrix.T
print("Transposed matrix:\n", transpose)

# Compute mean and standard deviation
mean_val = np.mean(a)
std_dev = np.std(a)
print("Mean:", mean_val)
print("Standard Deviation:", std_dev)

# Compute Norm-2 along rows
x_norm = np.linalg.norm(matrix, ord=2, axis=1, keepdims=False)
print("L2 Norm for First Row: ",x_norm[0])
print("L2 Norm for Second Row: ",x_norm[1])

# to check if given matrix is identity or not
print("Identity Status: ", isIdentity(matrix, matrix.shape[0])) 



