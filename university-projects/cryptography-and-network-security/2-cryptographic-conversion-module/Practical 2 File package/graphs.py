# -*- coding: utf-8 -*-
"""
Created on Sat Apr 16 03:45:32 2022

@author: flare
"""

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import pandas as pd
from scipy import stats
import statistics

#converting a matrix to a list
def mat_to_list(matrix):
    out = []
    for j in range(len(matrix[0])):
        for i in range(len(matrix)):
            out.append(matrix[i][j])
    return out

def plot_pixel_dist(imageFile,out):
    
    b, g, r    = imageFile[:, :, 0], imageFile[:, :, 1], imageFile[:, :, 2] # For RGB image1
    v = mat_to_list(b)
    v.extend(mat_to_list(g))
    v.extend(mat_to_list(r))
    
    # Creating histogram
    fig1, ax = plt.subplots(figsize =(7, 5))
    ax.hist(v, bins = 256)
    plt.xlabel("Pixels")
    plt.ylabel("Frequency of Occurence")
    plt.savefig(out)
    plt.grid()
    plt.show()
    s = pd.Series(v)
    c = s.value_counts()
    print("entropy: ",stats.entropy(c))
    print("mean: ",statistics.mean(v))
    print("standard deviation: ",np.std(v))
    
    
image1 = np.asarray(Image.open("images/A.jpg").convert('RGB'))
plot_pixel_dist(image1,"output1.jpg")
image2 = np.asarray(Image.open("images/A_encr.jpg").convert('RGB'))
plot_pixel_dist(image2,"output2.jpg")
image3 = np.asarray(Image.open("images/B.jpg").convert('RGB'))
plot_pixel_dist(image3,"output3.jpg")
image4 = np.asarray(Image.open("images/B_encr.jpg").convert('RGB'))
plot_pixel_dist(image4,"output4.jpg")
image5 = np.asarray(Image.open("images/C.jpg").convert('RGB'))
plot_pixel_dist(image5,"output5.jpg")
image6 = np.asarray(Image.open("images/C_encr.jpg").convert('RGB'))
plot_pixel_dist(image6,"output6.jpg")


