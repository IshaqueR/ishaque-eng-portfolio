import random
import math
import matplotlib.pyplot as plt
import numpy as np

N=100000#100 generated bits
def genbits():
    s=[]
    for i in range(N):
        s.append(round(random.uniform(0,1)))
    return s

def xor(a,b):
    if(a==b):
        return 0
    return 1

def conv(bits):
    s=[0,0,0]
    out=[[0 for j in range(3)] for k in range(N+2)]
    for i in range(N+2):
        s[2]=s[1]
        s[1]=s[0]
        s[0]=bits[i]
        out[i][0]=s[0]
        out[i][1]=xor(s[0],s[1])
        out[i][2]=xor(s[0],xor(s[1],s[2]))
    return out

def noise(bits,sd):
    out=[[0 for j in range(3)] for k in range(N+2)]
    for i in range(N):
        out[i][0]=bits[i][0]+sd*random.gauss(0,1)
        out[i][1]=bits[i][1]+sd*random.gauss(0,1)
        out[i][2]=bits[i][2]+sd*random.gauss(0,1)
        if(out[i][0]<0.5):
            out[i][0]=0
        else:
            out[i][0]=1
        if(out[i][1]<0.5):
            out[i][1]=0
        else:
            out[i][1]=1
        if(out[i][2]<0.5):
            out[i][2]=0
        else:
            out[i][2]=1
    return out
#function to convert bit to bipolar form, i.e. 1-->1 and 0-->-1.
def bipolar(conv):
    out=[[0 for j in range(3)] for k in range(N+2)]
    for i in range (N+2):
        if(conv[i][0]==1):
            out[i][0]=1
        elif(conv[i][0]==0):
            out[i][0]=-1
        if(conv[i][1]==1):
            out[i][1]=1
        elif(conv[i][1]==0):
            out[i][1]=-1
        if(conv[i][2]==1):
            out[i][2]=1
        elif(conv[i][2]==0):
            out[i][2]=-1
    return out

def viterbi(bits):
    #assume states from state diagram is correct and that the convolutional
    #encoder added noise to the bits.
    #states have been converted to bipolar
    s00_0=[-1,-1,-1]
    s00_1=[1,1,1]
    s01_0=[-1,-1,1]
    s01_1=[1,1,-1]
    s10_0=[-1,1,1]
    s10_1=[1,-1,-1]
    s11_0=[-1,1,-1]
    s11_1=[1,-1,1]
    bbit=bipolar(bits)
    #calculate initial costs at t3
    st00_1=math.pow(math.fabs(s00_0[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[0][2]),2)+math.pow(math.fabs(s00_0[0]-bbit[1][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[1][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[1][2]),2)+math.pow(math.fabs(s00_0[0]-bbit[2][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[2][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[2][2]),2)
    st00_2=math.pow(math.fabs(s00_1[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[0][2]),2)+math.pow(math.fabs(s10_0[0]-bbit[1][0]),2)+math.pow(math.fabs(s10_0[1]-bbit[1][1]),2)+math.pow(math.fabs(s10_0[2]-bbit[1][2]),2)+math.pow(math.fabs(s01_0[0]-bbit[2][0]),2)+math.pow(math.fabs(s01_0[1]-bbit[2][1]),2)+math.pow(math.fabs(s01_0[2]-bbit[2][2]),2)
    st01_1=math.pow(math.fabs(s00_0[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[0][2]),2)+math.pow(math.fabs(s00_1[0]-bbit[1][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[1][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[1][2]),2)+math.pow(math.fabs(s10_0[0]-bbit[2][0]),2)+math.pow(math.fabs(s10_0[1]-bbit[2][1]),2)+math.pow(math.fabs(s10_0[2]-bbit[2][2]),2)
    st01_2=math.pow(math.fabs(s00_1[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[0][2]),2)+math.pow(math.fabs(s10_1[0]-bbit[1][0]),2)+math.pow(math.fabs(s10_1[1]-bbit[1][1]),2)+math.pow(math.fabs(s10_1[2]-bbit[1][2]),2)+math.pow(math.fabs(s11_0[0]-bbit[2][0]),2)+math.pow(math.fabs(s11_0[1]-bbit[2][1]),2)+math.pow(math.fabs(s11_0[2]-bbit[2][2]),2)
    st10_1=math.pow(math.fabs(s00_0[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[0][2]),2)+math.pow(math.fabs(s00_0[0]-bbit[1][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[1][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[1][2]),2)+math.pow(math.fabs(s00_1[0]-bbit[2][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[2][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[2][2]),2)
    st10_2=math.pow(math.fabs(s00_1[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[0][2]),2)+math.pow(math.fabs(s10_0[0]-bbit[1][0]),2)+math.pow(math.fabs(s10_0[1]-bbit[1][1]),2)+math.pow(math.fabs(s10_0[2]-bbit[1][2]),2)+math.pow(math.fabs(s01_1[0]-bbit[2][0]),2)+math.pow(math.fabs(s01_1[1]-bbit[2][1]),2)+math.pow(math.fabs(s01_1[2]-bbit[2][2]),2)
    st11_1=math.pow(math.fabs(s00_0[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[0][2]),2)+math.pow(math.fabs(s00_1[0]-bbit[1][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[1][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[1][2]),2)+math.pow(math.fabs(s10_1[0]-bbit[2][0]),2)+math.pow(math.fabs(s10_1[1]-bbit[2][1]),2)+math.pow(math.fabs(s10_1[2]-bbit[2][2]),2)
    st11_2=math.pow(math.fabs(s00_1[0]-bbit[0][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[0][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[0][2]),2)+math.pow(math.fabs(s10_1[0]-bbit[1][0]),2)+math.pow(math.fabs(s10_1[1]-bbit[1][1]),2)+math.pow(math.fabs(s10_1[2]-bbit[1][2]),2)+math.pow(math.fabs(s11_1[0]-bbit[2][0]),2)+math.pow(math.fabs(s11_1[1]-bbit[2][1]),2)+math.pow(math.fabs(s11_1[2]-bbit[2][2]),2)
    
    c00=0#variables for holding cost.
    c01=0
    c10=0
    c11=0
    
    s00=[]
    s01=[]
    s10=[]
    s11=[]
    
    if(st00_1<st00_2):
        c00=st00_1
        s00.append(0)
        s00.append(0)
        s00.append(0)
    else:
        c00=st00_2
        s00.append(1)
        s00.append(0)
        s00.append(0)
    if(st01_1<st01_2):
        c01=st01_1
        s01.append(0)
        s01.append(1)
        s01.append(0)
    else:
        c01=st01_2
        s01.append(1)
        s01.append(1)
        s01.append(0)
    if(st10_1<st10_2):
        c10=st10_1
        s10.append(0)
        s10.append(0)
        s10.append(1)
    else:
        c10=st10_2
        s10.append(1)
        s10.append(0)
        s10.append(1)
    if(st11_1<st11_2):
        c11=st11_1
        s11.append(0)
        s11.append(1)
        s11.append(1)
    else:
        c11=st11_2
        s11.append(1)
        s11.append(1)
        s11.append(1)
        
    for i in range(3,N):
        #viterbi algorithm
        pc00=c00#place holders for old cost
        pc01=c01
        pc10=c10
        pc11=c11
        st00_1=math.pow(math.fabs(s00_0[0]-bbit[i][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[i][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[i][2]),2)
        st00_2=math.pow(math.fabs(s01_0[0]-bbit[i][0]),2)+math.pow(math.fabs(s01_0[1]-bbit[i][1]),2)+math.pow(math.fabs(s01_0[2]-bbit[i][2]),2)
        if(pc00+st00_1<pc01+st00_2):
            c00=st00_1+pc00
        else:
            c00=st00_2+pc01
        
        st01_1=math.pow(math.fabs(s10_0[0]-bbit[i][0]),2)+math.pow(math.fabs(s10_0[1]-bbit[i][1]),2)+math.pow(math.fabs(s10_0[2]-bbit[i][2]),2)
        st01_2=math.pow(math.fabs(s11_0[0]-bbit[i][0]),2)+math.pow(math.fabs(s11_0[1]-bbit[i][1]),2)+math.pow(math.fabs(s11_0[2]-bbit[i][2]),2)
        if(pc10+st01_1<pc11+st01_2):
            c01=st01_1+pc10
        else:
            c01=st01_2+pc11
        
        st10_1=math.pow(math.fabs(s00_1[0]-bbit[i][0]),2)+math.pow(math.fabs(s00_1[1]-bbit[i][1]),2)+math.pow(math.fabs(s00_1[2]-bbit[i][2]),2)
        st10_2=math.pow(math.fabs(s01_1[0]-bbit[i][0]),2)+math.pow(math.fabs(s01_1[1]-bbit[i][1]),2)+math.pow(math.fabs(s01_1[2]-bbit[i][2]),2)
        if(pc00+st10_1<pc01+st10_2):
            c10=st10_1+pc00
        else:
            c10=st10_2+pc01
        
        st11_1=math.pow(math.fabs(s10_1[0]-bbit[i][0]),2)+math.pow(math.fabs(s10_1[1]-bbit[i][1]),2)+math.pow(math.fabs(s10_1[2]-bbit[i][2]),2)
        st11_2=math.pow(math.fabs(s11_1[0]-bbit[i][0]),2)+math.pow(math.fabs(s11_1[1]-bbit[i][1]),2)+math.pow(math.fabs(s11_1[2]-bbit[i][2]),2)
        if(pc10+st11_1<pc11+st11_2):
            c11=st11_1+pc10
        else:
            c11=st11_2+pc11

        if(min(c00,c01,c10,c11)==c00):
            s00.append(0)
            s01.append(0)
            s10.append(0)
            s11.append(0)
        elif(min(c00,c01,c10,c11)==c01):
            s00.append(0)
            s01.append(0)
            s10.append(0)
            s11.append(0)
        elif(min(c00,c01,c10,c11)==c10):
            s00.append(1)
            s01.append(1)
            s10.append(1)
            s11.append(1)
        elif(min(c00,c01,c10,c11)==c11):
            s00.append(1)
            s01.append(1)
            s10.append(1)
            s11.append(1)
            
    s00d=1
    s01d=1
    s10d=1
    s11d=1
    st00_1=math.pow(math.fabs(s00_0[0]-bbit[100][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[100][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[100][2]),2)+c00
    st00_2=math.pow(math.fabs(s01_0[0]-bbit[100][0]),2)+math.pow(math.fabs(s01_0[1]-bbit[100][1]),2)+math.pow(math.fabs(s01_0[2]-bbit[100][2]),2)+c01
    if(st00_1<st00_2):
        c00=st00_1
        s01d=0
    else:
        c00=st00_2
        s00d=0
    
    st01_1=math.pow(math.fabs(s10_0[0]-bbit[100][0]),2)+math.pow(math.fabs(s10_0[1]-bbit[100][1]),2)+math.pow(math.fabs(s10_0[2]-bbit[100][2]),2)+c10
    st01_2=math.pow(math.fabs(s11_0[0]-bbit[100][0]),2)+math.pow(math.fabs(s11_0[1]-bbit[100][1]),2)+math.pow(math.fabs(s11_0[2]-bbit[100][2]),2)+c11
    if(st01_1<st01_2):
        c01=st01_1
        s11d=0
    else:
        c01=st01_2
        s10d=0
    
    st00_1=math.pow(math.fabs(s00_0[0]-bbit[101][0]),2)+math.pow(math.fabs(s00_0[1]-bbit[101][1]),2)+math.pow(math.fabs(s00_0[2]-bbit[101][2]),2)+c00
    st00_2=math.pow(math.fabs(s01_0[0]-bbit[101][0]),2)+math.pow(math.fabs(s01_0[1]-bbit[101][1]),2)+math.pow(math.fabs(s01_0[2]-bbit[101][2]),2)+c01
    if(st00_1<st00_2):
        c00=st00_1
        s10d=0
        s11d=0
    else:
        c00=st00_2
        s00d=0
        s01d=0
    
    decoded=[]
    if(s00d==1):
        for i in range(N):
            decoded.append(s00[i])
    elif(s01d==1):
        for i in range(N):
            decoded.append(s01[i])
    elif(s10d==1):
        for i in range(N):
            decoded.append(s10[i])
    elif(s11d==1):
        for i in range(N):
            decoded.append(s11[i])
    return decoded

cir=[0.89, 0.42, 0.12]
def dfebits(bits):
    s=[]
    s.append(1)
    s.append(1)
    for i in range(N):
        if (bits[i]==1):
            s.append(1)
        else:
            s.append(-1)
    return s
def genR(s,sd):
    r=[]
    for i in range(N):
        r.append(s[i+2]*cir[0]+s[i+1]*cir[1]+s[i]*cir[2]+(sd)*random.gauss(0,1))
    return r    
#DFE using |rt-(stc0+st-1c1+st-2c2)|^2
def dfe(r):
    s_dfe=[]
    s_dfe.append(1)#2 header symbols
    s_dfe.append(1)
    for i in range(N):
        a=(math.pow(math.fabs(r[i]-(1*cir[0]+s_dfe[i+1]*cir[1]+s_dfe[i]*cir[2])),2))
        b=(math.pow(math.fabs(r[i]-(-1*cir[0]+s_dfe[i+1]*cir[1]+s_dfe[i]*cir[2])),2))
        if(a<b):
            s_dfe.append(1)
        else:
            s_dfe.append(0)
    s_dfe.remove(1)
    s_dfe.remove(1)
    return s_dfe
EbNo_range=range(-4,12)

ber_conv=[None]*16
ber_awgn=[None]*16

bers=[]
for i in range(16):
    EbNo=EbNo_range[i]
    ebno=10**(EbNo/10.0)
    bpsk_sd=1/np.sqrt(2*ebno)
    a=genbits()
    a.append(0)
    a.append(0)
    b=conv(a)
    c=noise(b,bpsk_sd)
    d=dfebits(a)
    rsyms=genR(d,bpsk_sd)
    mydec=viterbi(c)
    mydfe=dfe(rsyms)
    berconv=0
    berawgn=0
    for v in range(N):
        if(a[v]!=mydec[v]):
            berconv=berconv+1
        if(a[v]!=mydfe[v]):
            berawgn=berawgn+1
    ber_conv[i]=1.0*berconv/N
    ber_awgn[i]=1.0*berawgn/N
    
plt.plot(EbNo_range, ber_conv, 'b')
plt.plot(EbNo_range, ber_awgn, 'r')
plt.gca().legend(('Coded bits with noise','Uncoded bits with noise'))
plt.axis([-4, 12, 1e-6, 1])
plt.xscale('linear')
plt.yscale('log')
plt.xlabel('EbNo(dB)')
plt.ylabel('BER')
plt.grid()
plt.title('BER performance - Convolutional coding')
plt.show()