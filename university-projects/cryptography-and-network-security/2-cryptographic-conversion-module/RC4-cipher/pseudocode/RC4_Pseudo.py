#initialize array:
for i = 0 to 255:
    do
    S[i] = i
    T[i] = K[i mod keylen]
    
#KSA:
j = 0
for i = 0 to 255:
    do
    j = (j + S[i] + T[i]) mod 256
    Swap (S[i], S[j])
    
#PRGA
i,j = 0
Plen = Length[plaintext]
while(Plen>0)
    do
    i = (i + 1) mod 256
    j = (j + S[i]) mod 256
    Swap (S[i], S[j])
    k = S[(S[i]+S[j]) mod 256]
    append k to Cipher output
    Plen-=1
