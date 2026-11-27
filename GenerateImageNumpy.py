# -*- coding: utf-8 -*-
"""
Created on Sat Nov 15 14:34:18 2025

@author: abhay
"""

import numpy as np
import matplotlib.pyplot as plt

# Create a 256x256 gradient image
width, height = 256, 256
image = np.zeros((height, width, 3), dtype=np.uint8)

# Fill the image with a horizontal gradient
for i in range(height):
    for j in range(width):
        image[i, j] = [i % 256, j % 256, (i + j) % 256]  # RGB values

# Display the image
plt.imshow(image)
plt.title("Generated Gradient Image")
plt.axis('off')
plt.show()