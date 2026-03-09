# round constants
K =    ['428a2f98d728ae22', '7137449123ef65cd', 'b5c0fbcfec4d3b2f', 'e9b5dba58189dbbc',
            '3956c25bf348b538', '59f111f1b605d019', '923f82a4af194f9b', 'ab1c5ed5da6d8118',
            'd807aa98a3030242', '12835b0145706fbe', '243185be4ee4b28c', '550c7dc3d5ffb4e2',
            '72be5d74f27b896f', '80deb1fe3b1696b1', '9bdc06a725c71235', 'c19bf174cf692694',
            'e49b69c19ef14ad2', 'efbe4786384f25e3', '0fc19dc68b8cd5b5', '240ca1cc77ac9c65',
            '2de92c6f592b0275', '4a7484aa6ea6e483', '5cb0a9dcbd41fbd4', '76f988da831153b5',
            '983e5152ee66dfab', 'a831c66d2db43210', 'b00327c898fb213f', 'bf597fc7beef0ee4',
            'c6e00bf33da88fc2', 'd5a79147930aa725', '06ca6351e003826f', '142929670a0e6e70',
            '27b70a8546d22ffc', '2e1b21385c26c926', '4d2c6dfc5ac42aed', '53380d139d95b3df',
            '650a73548baf63de', '766a0abb3c77b2a8', '81c2c92e47edaee6', '92722c851482353b',
            'a2bfe8a14cf10364', 'a81a664bbc423001', 'c24b8b70d0f89791', 'c76c51a30654be30',
            'd192e819d6ef5218', 'd69906245565a910', 'f40e35855771202a', '106aa07032bbd1b8',
            '19a4c116b8d2d0c8', '1e376c085141ab53', '2748774cdf8eeb99', '34b0bcb5e19b48a8',
            '391c0cb3c5c95a63', '4ed8aa4ae3418acb', '5b9cca4f7763e373', '682e6ff3d6b2b8a3',
            '748f82ee5defb2fc', '78a5636f43172f60', '84c87814a1f0ab72', '8cc702081a6439ec',
            '90befffa23631e28', 'a4506cebde82bde9', 'bef9a3f7b2c67915', 'c67178f2e372532b',
            'ca273eceea26619c', 'd186b8c721c0c207', 'eada7dd6cde0eb1e', 'f57d4f7fee6ed178',
            '06f067aa72176fba', '0a637dc5a2c898a6', '113f9804bef90dae', '1b710b35131c471b',
            '28db77f523047d84', '32caab7b40c72493', '3c9ebe0a15c9bebc', '431d67c49c100d4c',
            '4cc5d4becb3e42b6', '597f299cfc657e2a', '5fcb6fab3ad6faec', '6c44198c4a475817']
message = "Hi!"
binary_message = ""

# converting message to binary
for i in message:
    binary_message += bin(ord(i))[2:].zfill(8)

# append 1 and calculate required zeros then pad
original_message = binary_message
binary_message += "1"

while((len(binary_message) + 128)%1024 != 0):
    binary_message += "0"
    
# append length of original message
binary_message += bin(len(original_message))[2:].zfill(128)
hex_message = hex(int(binary_message,2))[2:].upper()

# initialising hash buffer(hex)
H0_prev = "6A09E667F3BCC908"
H1_prev = "BB67AE8584CAA73B"
H2_prev = "3C6EF372FE94F82B"
H3_prev = "A54FF53A5F1D36F1"
H4_prev = "510E527FADE682D1"
H5_prev = "9B05688C2B3E6C1F"
H6_prev = "1F83D9ABFB41BD6B"
H7_prev = "5BE0CD19137E2179"
    
# circular right shift by n bits    
def ROTR(input,n):
    return int(input[-n:] + input[:-n],2)


# shift right by n-bits. pad n zeros
def SHR(input,n):
    return int(input,2)>>n

def sigma_0(hex_value):
    # convert to binary for processing
    binary = ""
    
    for i in hex_value:
        binary += bin(int(i,16))[2:].zfill(4)
    
    return (ROTR(binary,1) ^ ROTR(binary,8) ^ SHR(binary,7))
         
def sigma_1(hex_value):
    # convert to binary for processing
    binary = ""
    
    for i in hex_value:
        binary += bin(int(i,16))[2:].zfill(4)
    
    return (ROTR(binary,19) ^ ROTR(binary,61) ^ SHR(binary,6))
    
# creating Wt
W = []

# W0 - W15 taken directly
for i in range(0,256,16):
    W.append(hex_message[i:i+16])
    
# print(W)
    
for t in range(16,80):
    temp = (sigma_1(W[t-2])+int(W[t-7],16)+sigma_0(W[t-15])+int(W[t-16],16))%2**64
    W.append(hex(temp)[2:].zfill(16))


# initialising working variables
a = H0_prev
b = H1_prev
c = H2_prev
d = H3_prev
e = H4_prev
f = H5_prev
g = H6_prev
h = H7_prev

# hex inputs
def Ch(e,f,g):
    return (int(e,16)&int(f,16))^(~int(e,16)&int(g,16)) 


def Maj(a,b,c):
    return ((int(a,16)&int(b,16))^(int(a,16)&int(c,16))^(int(b,16)&int(c,16)))


def Sigma_0(a):
    # convert to binary for processing
    binary = ""
    
    for i in a:
        binary += bin(int(i,16))[2:].zfill(4)
        
    return ROTR(binary,28) ^ ROTR(binary,34) ^ ROTR(binary,39)


def Sigma_1(e):
    # convert to binary for processing
    binary = ""
    
    for i in e:
        binary += bin(int(i,16))[2:].zfill(4)
        
    return ROTR(binary,14) ^ ROTR(binary,18) ^ ROTR(binary,41)


# processing - round function
for t in range(80):
    T1 = (int(h,16) + Ch(e,f,g) + Sigma_1(e) + int(W[t],16) + int(K[t],16))%2**64
    T2 = (Sigma_0(a) + Maj(a,b,c))%2**64
    h = g
    g = f
    f = e
    e = hex((int(d,16) + T1)%2**64)[2:].zfill(16)
    d = c
    c = b
    b = a
    a = hex((T1 + T2)%2**64)[2:].zfill(16)


H0_prev = hex((int(H0_prev,16) + int(a,16))%2**64)[2:].zfill(16).upper()
H1_prev = hex((int(H1_prev,16) + int(b,16))%2**64)[2:].zfill(16).upper()
H2_prev = hex((int(H2_prev,16) + int(c,16))%2**64)[2:].zfill(16).upper()
H3_prev = hex((int(H3_prev,16) + int(d,16))%2**64)[2:].zfill(16).upper()
H4_prev = hex((int(H4_prev,16) + int(e,16))%2**64)[2:].zfill(16).upper()
H5_prev = hex((int(H5_prev,16) + int(f,16))%2**64)[2:].zfill(16).upper()
H6_prev = hex((int(H6_prev,16) + int(g,16))%2**64)[2:].zfill(16).upper()
H7_prev = hex((int(H7_prev,16) + int(h,16))%2**64)[2:].zfill(16).upper()

print(H0_prev)
print(H1_prev)
print(H2_prev)
print(H3_prev)
print(H4_prev)
print(H5_prev)
print(H6_prev)
print(H7_prev)
    
            
        
    
