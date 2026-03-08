import math
import numpy as np
import matplotlib.pyplot as plt
#dt = datetime.now()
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

bpsk=[]
samples = 100000#this amount of samples may take a minute or 2 to execute. reduce to see affect on graph
for i in range(samples):
    bpsk.append(round(rng()))
    
qpsk=[]
for i in range(samples):
    qpsk.append(round(rng()*3))
    
epsk=[]
for i in range(samples):
    epsk.append(round(rng()*7))
    
sqam=[]
for i in range(samples):
    sqam.append(round(rng()*15))
    
#BPSK
for i in range(samples):
    if bpsk[i]==0:
        bpsk[i]=-1
        
#QPSK
for i in range(samples):
    if qpsk[i]==0:
        qpsk[i]=1
    elif qpsk[i]==1:
        qpsk[i]=1j
    elif qpsk[i]==2:
        qpsk[i]=-1
    elif qpsk[i]==3:
        qpsk[i]=-1j
    
#8PSK
for i in range(samples):
    if epsk[i]==0:
        epsk[i]=1
    elif epsk[i]==1:
        epsk[i]=(1/(np.sqrt(2))+1j/(np.sqrt(2)))
    elif epsk[i]==2:
        epsk[i]=1j
    elif epsk[i]==3:
        epsk[i]=(-1/(np.sqrt(2))+1j/(np.sqrt(2)))
    elif epsk[i]==4:
        epsk[i]=-1
    elif epsk[i]==5:
        epsk[i]=(-1/(np.sqrt(2))-1j/(np.sqrt(2)))
    elif epsk[i]==6:
        epsk[i]=-1j
    elif epsk[i]==7:
        epsk[i]=(1/(np.sqrt(2))-1j/(np.sqrt(2)))
#16QAM
for i in range(samples):
    if sqam[i]==0:
        sqam[i]=(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))
    elif sqam[i]==1:
        sqam[i]=(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))
    elif sqam[i]==2:
        sqam[i]=(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))
    elif sqam[i]==3:
        sqam[i]=(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))
    elif sqam[i]==4:
        sqam[i]=(1/(np.sqrt(2))-1j/(np.sqrt(2)*3))
    elif sqam[i]==5:
        sqam[i]=(1/(np.sqrt(2))+1j/(np.sqrt(2)*3))
    elif sqam[i]==6:
        sqam[i]=(1/(np.sqrt(2))+1j/(np.sqrt(2)))
    elif sqam[i]==7:
        sqam[i]=(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))
    elif sqam[i]==8:
        sqam[i]=(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))
    elif sqam[i]==9:
        sqam[i]=(-1/(np.sqrt(2))+1j/(np.sqrt(2)))
    elif sqam[i]==10:
        sqam[i]=(-1/(np.sqrt(2))+1j/(np.sqrt(2)*3))
    elif sqam[i]==11:
        sqam[i]=(-1/(np.sqrt(2))-1j/(np.sqrt(2)*3))
    elif sqam[i]==12:
        sqam[i]=(-1/(np.sqrt(2))-1j/(np.sqrt(2)))
    elif sqam[i]==13:
        sqam[i]=(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))
    elif sqam[i]==14:
        sqam[i]=(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))
    elif sqam[i]==15:
        sqam[i]=(1/(np.sqrt(2))-1j/(np.sqrt(2)))
        
        
#AddNoise to symbols
EbNo_range=range(-4,9)
bpskber=[None]*13#there are 13 different BERs, including at -4 and 8
qpskber=[None]*13
epskber=[None]*13
sqamber=[None]*13

for i in range(0,13):
    EbNo=EbNo_range[i]
    ebno=10**(EbNo/10.0)
    bpsk_sd=1/np.sqrt(2*ebno)
    qpsk_sd=1/np.sqrt(4*ebno)
    epsk_sd=1/np.sqrt(6*ebno)
    sqam_sd=1/np.sqrt(8*ebno)
    rbpsk=bpsk+bpsk_sd*np.random.randn(samples)#each receiveed symbol contains noise
    rqpsk=qpsk+qpsk_sd*(np.random.randn(samples)+1j*np.random.randn(samples))
    repsk=epsk+epsk_sd*(np.random.randn(samples)+1j*np.random.randn(samples))
    rsqam=sqam+sqam_sd*(np.random.randn(samples)+1j*np.random.randn(samples))
    bpskerr=0
    qpskerr=0
    epskerr=0
    sqamerr=0
    #convert all received symbols with noise back to bits.
    for z in range(samples):
        #bpsk
        if (rbpsk[z]<0):
            rbpsk[z]=-1
        elif (rbpsk[z]>=0):
            rbpsk[z]=1
        if (rbpsk[z]!=bpsk[z]):
            bpskerr=bpskerr+1
        symbol=0
        sq=complex(10,0)
        if (abs(rqpsk[z]-1))<abs(sq):
            symbol=1
            sq=rqpsk[z]-1
        if (abs(rqpsk[z]-1j))<abs(sq):
            symbol=1j
            sq=rqpsk[z]-1j
        if (abs(rqpsk[z]-(-1)))<abs(sq):
            symbol=-1
            sq=rqpsk[z]-(-1)
        if (abs(rqpsk[z]-(-1j)))<abs(sq):
            symbol=-1j
        rqpsk[z]=symbol
        if(rqpsk[z]!=qpsk[z]):
            qpskerr=qpskerr+1
        symbol=0
        se=complex(10,0)
        if (abs(repsk[z]-1))<abs(se):
            symbol=1
            se=repsk[z]-1
        if (abs(repsk[z]-(1/(np.sqrt(2))+1j/(np.sqrt(2)))))<abs(se):
            symbol=(1/(np.sqrt(2))+1j/(np.sqrt(2)))
            se=repsk[z]-(1/(np.sqrt(2))+1j/(np.sqrt(2)))
        if (abs(repsk[z]-1j))<abs(se):
            symbol=1j
            se=repsk[z]-1j
        if (abs(repsk[z]-(-1/(np.sqrt(2))+1j/(np.sqrt(2)))))<abs(se):
            symbol=(-1/(np.sqrt(2))+1j/(np.sqrt(2)))
            se=repsk[z]-(-1/(np.sqrt(2))+1j/(np.sqrt(2)))
        if (abs(repsk[z]-(-1)))<abs(se):
            symbol=-1
            se=repsk[z]-(-1)
        if (abs(repsk[z]-(-1/(np.sqrt(2))-1j/(np.sqrt(2)))))<abs(se):
            symbol=(-1/(np.sqrt(2))-1j/(np.sqrt(2)))
            se=repsk[z]-(-1/(np.sqrt(2))-1j/(np.sqrt(2)))
        if (abs(repsk[z]-(-1j)))<abs(se):
            symbol=-1j
            se=repsk[z]-(-1j)
        if (abs(repsk[z]-(1/(np.sqrt(2))-1j/(np.sqrt(2)))))<abs(se):
            symbol=(1/(np.sqrt(2))-1j/(np.sqrt(2)))
        repsk[z]=symbol
        if(repsk[z]!=epsk[z]):
            epskerr=epskerr+1
        symbol=0
        ss=complex(10,0)
        if(abs(rsqam[z]-(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(1/(np.sqrt(2))-1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(1/(np.sqrt(2))-1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(1/(np.sqrt(2))-1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(1/(np.sqrt(2))+1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(1/(np.sqrt(2))+1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(1/(np.sqrt(2))+1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(1/(np.sqrt(2))+1j/(np.sqrt(2)))))<abs(ss):
            symbol=(1/(np.sqrt(2))+1j/(np.sqrt(2)))
            ss=rsqam[z]-(1/(np.sqrt(2))+1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))))<abs(ss):
            symbol=(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))
            ss=rsqam[z]-(1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))))<abs(ss):
            symbol=(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))
            ss=rsqam[z]-(-1/(np.sqrt(2)*3)+1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(-1/(np.sqrt(2))+1j/(np.sqrt(2)))))<abs(ss):
            symbol=(-1/(np.sqrt(2))+1j/(np.sqrt(2)))
            ss=rsqam[z]-(-1/(np.sqrt(2))+1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(-1/(np.sqrt(2))+1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(-1/(np.sqrt(2))+1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(-1/(np.sqrt(2))+1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(-1/(np.sqrt(2))-1j/(np.sqrt(2)*3))))<abs(ss):
            symbol=(-1/(np.sqrt(2))-1j/(np.sqrt(2)*3))
            ss=rsqam[z]-(-1/(np.sqrt(2))-1j/(np.sqrt(2)*3))
        if(abs(rsqam[z]-(-1/(np.sqrt(2))-1j/(np.sqrt(2)))))<abs(ss):
            symbol=(-1/(np.sqrt(2))-1j/(np.sqrt(2)))
            ss=rsqam[z]-(-1/(np.sqrt(2))-1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))))<abs(ss):
            symbol=(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))
            ss=rsqam[z]-(-1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))))<abs(ss):
            symbol=(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))
            ss=rsqam[z]-(1/(np.sqrt(2)*3)-1j/(np.sqrt(2)))
        if(abs(rsqam[z]-(1/(np.sqrt(2))-1j/(np.sqrt(2)))))<abs(ss):
            symbol=(1/(np.sqrt(2))-1j/(np.sqrt(2)))
        rsqam[z]=symbol
        if(rsqam[z]!=sqam[z]):
            sqamerr=sqamerr+1
    bpskber[i]=1.0*bpskerr/samples
    qpskber[i]=1.0*qpskerr/samples
    epskber[i]=1.0*epskerr/samples
    sqamber[i]=1.0*sqamerr/samples

plt.plot(EbNo_range, bpskber, 'b')
plt.plot(EbNo_range, qpskber, 'k')
plt.plot(EbNo_range, epskber, 'g')
plt.plot(EbNo_range, sqamber, 'r')
plt.gca().legend(('BPSK','QPSK','8PSK','16QAM'))
plt.axis([-4, 8, 1e-6, 1])
plt.xscale('linear')
plt.yscale('log')
plt.xlabel('EbNo(dB)')
plt.ylabel('BER')
plt.grid()
plt.title('BER performance')
plt.show()

# =============================================================================
# X = [i.real for i in rec_epsk]
# Y = [i.imag for i in rec_epsk]
# plt.scatter(X,Y, color='blue')
# plt.axis([-2,2,-2,2])
# plt.grid()
# plt.show()
# np.random.normal(0,1)
# =============================================================================
