# -*- coding: utf-8 -*-
"""
Created on Fri Apr  1 18:06:16 2022

@author: flare
"""

#EHN ST1 Code
import numpy as np
#DES Encryption
# =============================================================================
# format(0x97B6, '0>16b')
# format(0b1001011110110110, '0>4x')
# =============================================================================
#QUESTION 1

K1 = '4A9F'

#initial permutation
init_perm1 = [13, 26, 32, 19, 25,  8, 10,  6, 27, 16, 21, 31,  2, 14,  9, 7, 12, 24,  1,  3, 20, 18,  5, 28, 30, 22, 23, 17, 29,  4, 11, 15]
#permuted choice 1
key_perm1 = [4,  3, 13, 12, 10,  7, 14,  6, 15,  2, 11,  9,  5,  1,  8, 16] 
#permuted choice 2
subkeyperm1 = [3, 13,  7,  9,  4,  2, 16, 15, 14, 11, 12, 10,  6,  1,  5,  8] 

#code here
#do conversions with calculator windows app
# =============================================================================
# #convert to binary, must be 0xval
# def conv_bin(var):
#     return bin(var)
# 
# #convert to hex, must be 0bval
# def conv_hex(var):
#     return hex(var)
# =============================================================================

#correct format

key = '0100101010011111'

#initial permutation
perm_key = np.zeros(16,dtype=str)
for i in range(16):
    perm_key[key_perm1[i]-1]=str(key[i])
    
#print(''.join(perm_key))

#subkey1
#2 bit left shift
lskey1 = np.zeros(16,dtype=str)
lskey1[14] = perm_key[0]
lskey1[15] = perm_key[1]
for i in range(14):
    lskey1[i]=perm_key[i+2]

#print(''.join(lskey1))

#subkey permutation
perm_subkey1 = np.zeros(16,dtype=str)
for i in range(16):
    perm_subkey1[subkeyperm1[i]-1]=str(lskey1[i])

print("subkey1")
print(''.join(perm_subkey1))

#subkey2
#2 bit left shift
lskey2 = np.zeros(16,dtype=str)
lskey2[14] = lskey1[0]
lskey2[15] = lskey1[1]
for i in range(14):
    lskey2[i]=lskey1[i+2]

#print(''.join(lskey2))

#subkey permutation
perm_subkey2 = np.zeros(16,dtype=str)
for i in range(16):
    perm_subkey2[subkeyperm1[i]-1]=str(lskey2[i])

print("subkey2")
print(''.join(perm_subkey2))

#subkey3
#2 bit left shift
lskey3 = np.zeros(16,dtype=str)
lskey3[14] = lskey2[0]
lskey3[15] = lskey2[1]
for i in range(14):
    lskey3[i]=lskey2[i+2]

#print(''.join(lskey3))

#subkey permutation
perm_subkey3 = np.zeros(16,dtype=str)
for i in range(16):
    perm_subkey3[subkeyperm1[i]-1]=str(lskey3[i])

print("subkey3")
print(''.join(perm_subkey3))


#subkey4
#2 bit left shift
lskey4 = np.zeros(16,dtype=str)
lskey4[14] = lskey3[0]
lskey4[15] = lskey3[1]
for i in range(14):
    lskey4[i]=lskey3[i+2]

#print(''.join(lskey4))

#subkey permutation
perm_subkey4 = np.zeros(16,dtype=str)
for i in range(16):
    perm_subkey4[subkeyperm1[i]-1]=str(lskey4[i])

print("subkey4")
print(''.join(perm_subkey4))

#Q1.1
subkey11 = ['EE43','7CF0','0EBE','651F'] #subkeys from encryption round 1 to 4

#Q1.2
#P12 = 'A25395C4'

P12 = '10100010010100111001010111000100'

#initial permutation
perm_pt = np.zeros(32,dtype=str)
for i in range(32):
    perm_pt[init_perm1[i]-1] = str(P12[i])

print("permutated plaintext")
print(''.join(perm_pt))

#feistel round function
#round1
#left half becomes right half
lr1 = np.zeros(16,dtype=str)
for i in range(16):
    lr1[i] = perm_pt[i+16]
        
print("leftr1")
print(''.join(lr1))

#right half becomes xor of subkey + xor of input
rr1 = np.zeros(16,dtype=str)
for i in range(16):
    #xor right half with subkey
    if perm_pt[i+16] == perm_subkey1[i]:
        rr1[i] = '0'
    else:
        rr1[i] = '1'
    #xor input with new right half
    if perm_pt[i] == rr1[i]:
        rr1[i] = '0'
    else:
        rr1[i] = '1'
    
print("rightr1")
print(''.join(rr1))

#round2
#left half becomes right half
lr2 = np.zeros(16,dtype=str)
for i in range(16):
    lr2[i] = rr1[i]
        
print("leftr2")
print(''.join(lr2))

#right half becomes xor of subkey + xor of input
rr2 = np.zeros(16,dtype=str)
for i in range(16):
    #xor right half with subkey
    if rr1[i] == perm_subkey2[i]:
        rr2[i] = '0'
    else:
        rr2[i] = '1'
    #xor input with new right half
    if lr1[i] == rr2[i]:
        rr2[i] = '0'
    else:
        rr2[i] = '1'
    
print("rightr2")
print(''.join(rr2))

#round3
#left half becomes right half
lr3 = np.zeros(16,dtype=str)
for i in range(16):
    lr3[i] = rr2[i]
        
print("leftr3")
print(''.join(lr3))

#right half becomes xor of subkey + xor of input
rr3 = np.zeros(16,dtype=str)
for i in range(16):
    #xor right half with subkey
    if rr2[i] == perm_subkey3[i]:
        rr3[i] = '0'
    else:
        rr3[i] = '1'
    #xor input with new right half
    if lr2[i] == rr3[i]:
        rr3[i] = '0'
    else:
        rr3[i] = '1'
    
print("rightr3")
print(''.join(rr3))

#round4
#left half becomes right half
lr4 = np.zeros(16,dtype=str)
for i in range(16):
    lr4[i] = rr3[i]
        
print("leftr4")
print(''.join(lr4))

#right half becomes xor of subkey + xor of input
rr4 = np.zeros(16,dtype=str)
for i in range(16):
    #xor right half with subkey
    if rr3[i] == perm_subkey4[i]:
        rr4[i] = '0'
    else:
        rr4[i] = '1'
    #xor input with new right half
    if lr3[i] == rr4[i]:
        rr4[i] = '0'
    else:
        rr4[i] = '1'
    
print("rightr4")
print(''.join(rr4))

#16 bit swap
#F32C3659
q1e = '11110011001011000011011001011001'

#inverse initial permutation
ans = np.zeros(32,dtype=str)
for i in range(32):
    ans[i] = q1e[init_perm1[i]-1]
    
print("ans")
print(''.join(ans))

LE12 = ['4417','988D','A06A','3659'] #LE from encryption round 1 to 4
RE12 = ['988D','A06A','3659','F32C'] #RE from encryption  round 1 to 4
C12 = 'F40D396E'

#decryption

#Q1.3
#C13 = 'FA3591E7'
C13 = '11111010001101011001000111100111'

#opposite inverse initial permutation
new_key = np.zeros(32,dtype=str)
for i in range(32):
    new_key[init_perm1[i]-1]=str(C13[i])

print("newkey")    
print(''.join(new_key))

#he doesn't do 16 bit swap for decryption
#16 bit swap
#in_key = '00101110110101110011001001111110'

#new left half from right half
#r2
ldr1 = np.zeros(16,dtype=str)
for i in range (16):
    ldr1[i] = new_key[i+16]

print("leftd1")
print(''.join(ldr1))

#right half is xor of subkey & right and then xor of ans with left
rdr1 = np.zeros(16,dtype=str)
for i in range(16):
    if new_key[i+16] == perm_subkey4[i]:
        rdr1[i] = '0'
    else:
        rdr1[i] = '1'

for i in range(16):
    if rdr1[i] == new_key[i]:
        rdr1[i] = '0'
    else:
        rdr1[i] = '1'

print("rightd1")
print(''.join(rdr1))

#r3
ldr2 = np.zeros(16,dtype=str)
for i in range (16):
    ldr2[i] = rdr1[i]

print("leftd2")
print(''.join(ldr2))

#right half is xor of subkey & right and then xor of ans with left
rdr2 = np.zeros(16,dtype=str)
for i in range(16):
    if rdr1[i] == perm_subkey3[i]:
        rdr2[i] = '0'
    else:
        rdr2[i] = '1'

for i in range(16):
    if rdr2[i] == ldr1[i]:
        rdr2[i] = '0'
    else:
        rdr2[i] = '1'

print("rightd2")
print(''.join(rdr2))

#r4
ldr3 = np.zeros(16,dtype=str)
for i in range (16):
    ldr3[i] = rdr2[i]

print("leftd3")
print(''.join(ldr3))

#right half is xor of subkey & right and then xor of ans with left
rdr3 = np.zeros(16,dtype=str)
for i in range(16):
    if rdr2[i] == perm_subkey2[i]:
        rdr3[i] = '0'
    else:
        rdr3[i] = '1'

for i in range(16):
    if rdr3[i] == ldr2[i]:
        rdr3[i] = '0'
    else:
        rdr3[i] = '1'

print("rightd3")
print(''.join(rdr3))

#r5
ldr4 = np.zeros(16,dtype=str)
for i in range (16):
    ldr4[i] = rdr3[i]

print("leftd4")
print(''.join(ldr4))

#right half is xor of subkey & right and then xor of ans with left
rdr4 = np.zeros(16,dtype=str)
for i in range(16):
    if rdr3[i] == perm_subkey1[i]:
        rdr4[i] = '0'
    else:
        rdr4[i] = '1'

for i in range(16):
    if rdr4[i] == ldr3[i]:
        rdr4[i] = '0'
    else:
        rdr4[i] = '1'

print("rightd4")
print(''.join(rdr4))

#16 bit swap here

q1d = '11101011000001010101110010011001'

#inverse init permutation
dans = np.zeros(32,dtype=str)
for i in range(32):
    dans[i] = q1d[init_perm1[i]-1]
    
print("dans")
print(''.join(dans))

LD13 = ['327E','2ED7','79B6','59DF'] #LD from decryption round 1 to 4
RD13 = ['2ED7','79B6','59DF','5C99'] #RD from decryption round 1 to 4
P13 = '2C6D3F48'


# =============================================================================
# #QUESTION 2
# 
# K2 = 'D93B'
# 
# sbox2 = \
# [['B','C','A','8'],
#  ['D','2','6','F'],
#  ['3','E','0','4'],
#  ['5','9','7','1']]
# 
# isbox2 = \
# [['A','F','5','8'],
#  ['B','C','6','E'],
#  ['3','D','2','0'],
#  ['1','4','9','7']]
#  
#  
# #Q2.1
# subkey21 = ['XXXX','XXXX','XXXX','XXXX'] #subkeys for encryption. unpack the key matrix.
# 
# #Q2.2
# P22 = 'C7AF'
# #unpack the state matrix for the answers below.
# subbytes22 = ['XXXX','XXXX','XXXX'] #state matrix after subbytes output for encryption round 1 to 3. unpack the state matrix.
# swaprows22 = ['XXXX','XXXX','XXXX'] #state matrix after swaprows output for encryption round 1 to 3. unpack the state matrix.
# swapcols22 = ['XXXX','XXXX','XXXX'] #state matrix after swapcols output for encryption round 1 to 3. unpack the state matrix.
# addroundkey22 = ['XXXX','XXXX','XXXX','XXXX'] #state matrix after addroundkey output for encryption round 1 to 3. unpack the state matrix.
# C22 = 'XXXX'
# 
# 
# #Q2.3
# C23 = '287F'
# #unpack the state matrix for the answers below.
# addroundkey23 = ['XXXX','XXXX','XXXX','XXXX'] #state matrix after addroundkey output for decryption round 1 to 3. unpack the state matrix.
# invswapcols23 = ['XXXX','XXXX','XXXX'] #state matrix after invswapcols output for decryption round 1 to 3. unpack the state matrix.
# invswaprows23 = ['XXXX','XXXX','XXXX'] #state matrix after invswaprows output for decryption round 1 to 3. unpack the state matrix.
# invsubbytes23 = ['XXXX','XXXX','XXXX'] #state matrix after invsubbytes output for decryption round 1 to 3. unpack the state matrix.
# P23 = 'XXXX'
# 
# =============================================================================
