# -*- coding: utf-8 -*-
"""
Created on Thu Oct 17 10:43:36 2019

@author: Flarez
"""

#imports
#import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import statistics
#dt = datetime.now()
#using Wichmann-Hill algorithm to generate random number between 1 and 0"
def rng():
    #generate 2 uniform random variables between [0,1]
    u1 = np.random.uniform(0,1)#seed1
    u2 = np.random.uniform(0,1)#seed2
    p = (-2*np.log(u2))**0.5
    X = p*np.cos(2*np.pi*u1)
    #Y = p*np.sin(2*np.pi*u1)
    # y is not required
    return X

rarray = []
samples = 100000

for i in range(samples):
    rarray.append(rng())

theoretical=[]
for x in range(samples):
    theoretical.append(np.random.normal(0,1))
    
tmean=statistics.mean(theoretical)
tsd=statistics.stdev(theoretical)
    
plt.plot(theoretical, norm(tmean,tsd).pdf(theoretical),'o',markersize=0.2, color='green')#(theoretical mean and stdv)
plt.xlabel('Probability')
plt.ylabel('Magnitude of Probability')
plt.title('PDF - Python Built-in RNG Theoretical distribution')
plt.grid()
plt.show()
