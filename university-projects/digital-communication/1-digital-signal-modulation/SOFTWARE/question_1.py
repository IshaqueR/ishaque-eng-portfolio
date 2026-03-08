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
    
mean=statistics.mean(rarray)
sd=statistics.stdev(rarray)

tmean=statistics.mean(theoretical)
tsd=statistics.stdev(theoretical)

plt.plot(rarray, norm(mean,sd).pdf(rarray),'o',markersize=1, color='red' )#(mean, stdv)
plt.xlabel('Probability')
plt.ylabel('Magnitude of Probability')
plt.title('Probability Density - Uniform RNG')
plt.grid()
plt.show()

plt.plot(theoretical, norm(tmean,tsd).pdf(theoretical),'o',markersize=1, color='blue')#(theoretical mean and stdv)
plt.xlabel('Probability')
plt.ylabel('Magnitude of Probability')
plt.title('Probability Density - Theoretical statistics')
plt.grid()
plt.show()

print("Wichmann-Hill RNG µ is: " + str(mean))
print("Theoretical µ is: " + str(tmean))
print("Wichmann-Hill RNG σ is: " + str(sd))
print("Theoretical σ is: " + str(tsd))
print("Wichmann-Hill RNG σ² is: " + str(pow(sd,2)))
print("Theoretical σ² is: " + str(pow(tsd,2)))


    