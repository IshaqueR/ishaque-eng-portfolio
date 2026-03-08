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
samples = 500000

for i in range(samples):
    rarray.append(rng())

mean=statistics.mean(rarray)
sd=statistics.stdev(rarray)

plt.plot(rarray, norm(mean,sd).pdf(rarray),'o',markersize=0.012,color='blue' )#(mean, stdv)
plt.xlabel('Probability')
plt.ylabel('Magnitude of Probability')
plt.title('Probability Density - Gaussian RNG')
plt.grid()
plt.show()

x=np.arange(-4,4,0.001)
f=np.exp(-1/2*x**2)/np.sqrt(2*np.pi)
plt.plot(x,f,'r')
plt.xlabel('Probability')
plt.ylabel('Magnitude of Probability')
plt.title('PDF - Marsaglia-Bray Theoretical distribution')
plt.grid()
plt.show()

tmean=statistics.mean(x)
tsd=statistics.stdev(x);

print("Marsaglia-Bray RNG µ is: " + str(mean))
print("Theoretical µ is: " + str(tmean))
print("Marsaglia-Bray RNG σ is: " + str(sd))
print("Theoretical σ is: " + str(tsd))
print("Marsaglia-Bray RNG σ² is: " + str(pow(sd,2)))
print("Theoretical σ² is: " + str(pow(tsd,2)))