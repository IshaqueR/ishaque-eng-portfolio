# -*- coding: utf-8 -*-
"""
Created on Tue Oct 15 19:57:17 2019

@author: Flarez
"""

#imports
import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import statistics
#using Wichmann-Hill algorithm to generate random number between 1 and 0"
def rng():
    #generate 3 variables based on system date converted to microseconds for accuracy
    #make sure values are less than 30269 for 16-bit word to fit.
    s1 = np.random.randint(0,30001)#seed1
    s2 = np.random.randint(0,30001)#seed2
    s3 = np.random.randint(0,30001)#seed3
    #use Wichmann prime numbers and multipliers as follows
    s1 = 171 * (s1 % 177) - 2 * (s1 / 177);
    if s1 < 0 :
        s1 = s1 + 30269
    s2 = 172 * (s2 % 176) - 35 * (s2 / 176);
    if s2 < 0 :
        s2 = s2 + 30307
    s3 = 170 * (s3 % 178) - 63 * (s3 / 178);
    if s3 < 0 :
        s3 = s3 + 30323
    # get the final rng value
    val = (s1/30269 + s2/30307 + s3/30323) - math.trunc(s1/30269 + s2/30307 + s3/30323)
    return val

rarray=[]
samples = 100000
for i in range(samples):
    rarray.append(rng())
    
theoretical=[]
for x in range(samples):
    theoretical.append(np.random.uniform(0,1))
    
count,bins,ignored=plt.hist(rarray,bins=50,rwidth=0.8,facecolor='blue')
plt.axis([0,1,0,2500])
plt.title('Uniformly distributed random numbers(samples=100000)')
plt.xlabel('Random number value')
plt.ylabel('Amount of random numbers')