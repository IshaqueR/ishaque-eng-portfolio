# -*- coding: utf-8 -*-
"""
Created on Mon Mar 28 21:59:16 2022

@author: flare
"""

#Hill Cipher
#hill cipher uses the formula C = P K mod 26 to encrypt
#here C is the cipher, K is the key and the answer is mod 26

import numpy as np

alpha = [chr(i).upper() for i in range(97,123)]

#print(alpha)

#depending on the size of the key matrix, thats how many
#letters have to be encrypted at a time

#key matrix
K1 =np.array([[9, 7,11,13],[ 4, 7, 5, 6],[ 2,21,14, 9],[ 3,23,21, 8]])

#inverse matrix
Ki1 = np.array([[2,15,22, 3],[15, 0,19, 3],[ 9, 9, 3,11],[17, 0, 4, 7]])

P11 = 'ENCRYPTTHISMESSAGEUSINGTHEHILLCIPHER'

C12 = 'JKGLGUCSIUWIKOIBYXPPIPDMVBTIWPHSYZGC'

def encrypt(plaintext,key):
    pt = np.zeros(4)
    encr = []
    for i in range(0,len(plaintext),4):
        pt[0]=alpha.index(plaintext[i])
        pt[1]=alpha.index(plaintext[i+1])
        pt[2]=alpha.index(plaintext[i+2])
        pt[3]=alpha.index(plaintext[i+3])
        
        C = pt.dot(key)
        for j in range(len(C)):
            encr.append(alpha[int(C[j]%26)])
    return ''.join(encr)

def decrypt(cipher,key):
    pt = np.zeros(4)
    decr = []
    for i in range(0,len(cipher),4):
        pt[0]=alpha.index(cipher[i])
        pt[1]=alpha.index(cipher[i+1])
        pt[2]=alpha.index(cipher[i+2])
        pt[3]=alpha.index(cipher[i+3])
        
        C = pt.dot(key)
        for j in range(len(C)):
            decr.append(alpha[int(C[j]%26)])
    return decr