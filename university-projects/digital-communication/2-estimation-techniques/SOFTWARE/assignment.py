import random
import math
import matplotlib.pyplot as plt
import numpy as np
bpsk=[1,-1]
L=3
N=300
c=[0.89, 0.42, 0.12]
def genS():
    s=[]
    s.append(1)#2 header symbols
    s.append(1)
    for i in range(N):
        v=round(random.uniform(0,1))
        if(v==0):
            s.append(-1)
        else:
            s.append(1)
    return s


#EbNo_range=range(-4,10)
EbNo_range=[None]*1000
start=-4
for i in range(1000):
    EbNo_range[i]=start
    start+=12/1000
bpskber_dfe=[None]*1000
bpskber_mlse=[None]*1000
# =============================================================================
# bpskber_dfe=[None]*14
# bpskber_mlse=[None]*14
# =============================================================================
syms=genS()

def genR(s,sd):
    r=[]
    for i in range(N):
        r.append(s[i+2]*c[0]+s[i+1]*c[1]+s[i]*c[2]+(sd)*random.gauss(0,1))
    return r    
    
#DFE using |rt-(stc0+st-1c1+st-2c2)|^2
def dfe(r):
    s_dfe=[]
    s_dfe.append(1)#2 header symbols
    s_dfe.append(1)
    for i in range(N):
        a=(math.pow(math.fabs(r[i]-(1*c[0]+s_dfe[i+1]*c[1]+s_dfe[i]*c[2])),2))
        b=(math.pow(math.fabs(r[i]-(-1*c[0]+s_dfe[i+1]*c[1]+s_dfe[i]*c[2])),2))
        if(a<b):
            s_dfe.append(1)
        else:
            s_dfe.append(-1)
    s_dfe.remove(1)
    s_dfe.remove(1)#removing the header symbols
    return s_dfe

#MLSE for BPSK
#the first 2 
def mlse(r):
    s3_1=[1,1,1]#state 3 symbols after shifting in 1
    s3_n=[-1,1,1]#state 3 symbols after shifting in -1
    s2_1=[1,1,-1]#etc
    s2_n=[-1,1,-1]
    s1_1=[1,-1,1]
    s1_n=[-1,-1,1]
    s0_1=[1,-1,-1]
    s0_n=[-1,-1,-1]
    #initial costs(delt1+delt2+delt3) path 1 and path 2 for each state
    st3_1=math.pow(math.fabs(r[0]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)
    st3_2=math.pow(math.fabs(r[0]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s1_1[0]+c[1]*s1_1[1]+c[2]*s1_1[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s2_1[0]+c[1]*s2_1[1]+c[2]*s2_1[2])),2)
    
    st2_1=math.pow(math.fabs(r[0]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s1_1[0]+c[1]*s1_1[1]+c[2]*s1_1[2])),2)
    st2_2=math.pow(math.fabs(r[0]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s1_n[0]+c[1]*s1_n[1]+c[2]*s1_n[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s0_1[0]+c[1]*s0_1[1]+c[2]*s0_1[2])),2)
    
    st1_1=math.pow(math.fabs(r[0]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)
    st1_2=math.pow(math.fabs(r[0]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s1_1[0]+c[1]*s1_1[1]+c[2]*s1_1[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s2_n[0]+c[1]*s2_n[1]+c[2]*s2_n[2])),2)
    
    st0_1=math.pow(math.fabs(r[0]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s1_n[0]+c[1]*s1_n[1]+c[2]*s1_n[2])),2)
    st0_2=math.pow(math.fabs(r[0]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)+math.pow(math.fabs(r[1]-(c[0]*s1_n[0]+c[1]*s1_n[1]+c[2]*s1_n[2])),2)+math.pow(math.fabs(r[2]-(c[0]*s0_n[0]+c[1]*s0_n[1]+c[2]*s0_n[2])),2)
    
    c3=0#variables to hold cost for each state
    c2=0
    c1=0
    c0=0
    s3=[]
    s2=[]
    s1=[]
    s0=[]
    if (st3_1<st3_2):#if path 1 shorter than path 2 for state 3, cost is path 1 and append path 1 symbols to final s_estimate
        c3=st3_1
        s3.append(s3_1[1])
        s3.append(s3_1[1])
        s3.append(s3_1[1])    
    else:
        c3=st3_2
        s3.append(s1_1[1])
        s3.append(s2_1[1])
        s3.append(s3_1[1])
    if (st2_1<st2_2):# "" for state 2
        c2=st2_1
        s2.append(s3_1[1])
        s2.append(s1_1[1])
        s2.append(s2_1[1])    
    else:
        c2=st2_2
        s2.append(s1_1[1])
        s2.append(s0_1[1])
        s2.append(s2_1[1])
    if (st1_1<st1_2):# "" for state 1
        c1=st1_1
        s1.append(s3_1[1])
        s1.append(s3_1[1])
        s1.append(s1_1[1])    
    else:
        c1=st1_2
        s1.append(s1_1[1])
        s1.append(s2_1[1])
        s1.append(s1_1[1])
    if (st0_1<st0_2):# "" for state 0
        c0=st0_1    
        s0.append(s3_1[1])
        s0.append(s1_1[1])
        s0.append(s0_1[1])
    else:
        c0=st0_2
        s0.append(s1_1[1])
        s0.append(s0_1[1])
        s0.append(s0_1[1])
        
    for i in range(3,N):
        #delta calculations...
        pc3=c3#place holders for old cost
        pc2=c2
        pc1=c1
        pc0=c0
        st3_1=math.pow(math.fabs(r[i]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)
        st3_2=math.pow(math.fabs(r[i]-(c[0]*s2_1[0]+c[1]*s2_1[1]+c[2]*s2_1[2])),2)
        if (pc3+st3_1<pc2+st3_2):
            c3=st3_1+pc3
        else:
            c3=st3_2+pc2
        
        st2_1=math.pow(math.fabs(r[i]-(c[0]*s1_1[0]+c[1]*s1_1[1]+c[2]*s1_1[2])),2)
        st2_2=math.pow(math.fabs(r[i]-(c[0]*s0_1[0]+c[1]*s0_1[1]+c[2]*s0_1[2])),2)
        if (pc1+st2_1<pc0+st2_2):
            c2=st2_1+pc1
        else:
            c2=st2_2+pc0
        
        st1_1=math.pow(math.fabs(r[i]-(c[0]*s3_n[0]+c[1]*s3_n[1]+c[2]*s3_n[2])),2)
        st1_2=math.pow(math.fabs(r[i]-(c[0]*s2_n[0]+c[1]*s2_n[1]+c[2]*s2_n[2])),2)
        if (pc3+st1_1<pc2+st1_2):
            c1=st1_1+pc3
        else:
            c1=st1_2+pc2
        
        st0_1=math.pow(math.fabs(r[i]-(c[0]*s1_n[0]+c[1]*s1_n[1]+c[2]*s1_n[2])),2)
        st0_2=math.pow(math.fabs(r[i]-(c[0]*s0_n[0]+c[1]*s0_n[1]+c[2]*s0_n[2])),2)
        if (pc1+st0_1<pc0+st0_2):
            c0=st0_1+pc1
        else:
            c0=st0_2+pc0
        if(min(c3,c2,c1,c0)==c3):
            s3.append(s3_1[1])
            s2.append(s3_1[1])
            s1.append(s3_1[1])
            s0.append(s3_1[1])
        elif (min(c3,c2,c1,c0)==c2):
            s3.append(s2_1[1])
            s2.append(s2_1[1])
            s1.append(s2_1[1])
            s0.append(s2_1[1])
        elif (min(c3,c2,c1,c0)==c1):
            s3.append(s1_1[1])
            s2.append(s1_1[1])
            s1.append(s1_1[1])
            s0.append(s1_1[1])
        elif (min(c3,c2,c1,c0)==c0):
            s3.append(s0_1[1])
            s2.append(s0_1[1])
            s1.append(s0_1[1])
            s0.append(s0_1[1])
            
    s3del=1
    s2del=1
    s1del=1
    s0del=1
    st3_1=math.pow(math.fabs(r[300]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+c3
    st3_2=math.pow(math.fabs(r[300]-(c[0]*s2_1[0]+c[1]*s2_1[1]+c[2]*s2_1[2])),2)+c2
    st2_1=math.pow(math.fabs(r[300]-(c[0]*s1_1[0]+c[1]*s1_1[1]+c[2]*s1_1[2])),2)+c1
    st2_2=math.pow(math.fabs(r[300]-(c[0]*s0_1[0]+c[1]*s0_1[1]+c[2]*s0_1[2])),2)+c0
    if(min(st3_1,st3_2)==st3_1):
        s2del=0
        c3=st3_1
    elif(min(st3_1,st3_2)==st3_2):
        s3del=0
        c3=st3_2
    if(min(st2_1,st2_2)==st2_1):
        s0del=0
        c2=st2_1
    elif(min(st2_1,st2_2)==st2_2):
        s1del=0
        c2=st2_2
    
    st3_1=math.pow(math.fabs(r[301]-(c[0]*s3_1[0]+c[1]*s3_1[1]+c[2]*s3_1[2])),2)+c3
    st3_2=math.pow(math.fabs(r[301]-(c[0]*s2_1[0]+c[1]*s2_1[1]+c[2]*s2_1[2])),2)+c2
    if(min(st3_1,st3_2)==st3_1):
        s1del=0
        s0del=0
        c3=st3_1
    elif(min(st3_1,st3_2)==st3_2):
        s3del=0
        s2del=0
        c3=st3_2 
    #end for loop
    s_mlse=[]
    if(s3del==1):
        for i in range(N):
            s_mlse.append(s3[i])
        del s2
        del s1
        del s0
    elif(s2del==1):
        for i in range(N):
            s_mlse.append(s2[i])
        del s3
        del s1
        del s0
    elif(s1del==1):
        for i in range(N):
            s_mlse.append(s1[i])
        del s3
        del s2
        del s0
    elif(s0del==1):
        for i in range(N):
            s_mlse.append(s0[i])
        del s3
        del s2
        del s1
    return s_mlse

# =============================================================================
# bpskber_dfe=[None]*10
# bpskber_mlse=[None]*10
# =============================================================================

for i in range(0,1000):
    EbNo=EbNo_range[i]
    ebno=10**(EbNo/10.0)
    bpsk_sd=1/np.sqrt(2*ebno)
    c[0]=random.uniform(0,1)/(np.sqrt(3))
    c[1]=random.uniform(0,1)/(np.sqrt(3))
    c[2]=random.uniform(0,1)/(np.sqrt(3))
    rsyms=genR(syms,bpsk_sd)
    rsyms.append(1)
    rsyms.append(1)
    bpskerr_dfe=0
    bpskerr_mlse=0
    #convert all received symbols with noise back to bits using dfe and mlse.
    rdfe=dfe(rsyms)
    rmlse=mlse(rsyms)
    for v in range(N):
        if(syms[v+2]!=rdfe[v]):
            bpskerr_dfe=bpskerr_dfe+1
        if(syms[v+2]!=rmlse[v]):
            bpskerr_mlse=bpskerr_mlse+1
    bpskber_dfe[i]=1.0*bpskerr_dfe/N
    bpskber_mlse[i]=1.0*bpskerr_mlse/N

plt.plot(EbNo_range, bpskber_dfe, 'b')
plt.plot(EbNo_range, bpskber_mlse, 'r')
plt.gca().legend(('DFE','MLSE'))
plt.axis([-4, 9, 1e-6, 1])
plt.xscale('linear')
plt.yscale('log')
plt.xlabel('EbNo(dB)')
plt.ylabel('BER')
plt.grid()
plt.title('BER performance - Randomly Generated CIR')
plt.show()

#plot...