# -*- coding: utf-8 -*-
"""
Created on Mon Mar 28 20:55:15 2022

@author: flare
"""
#ceasar cipher shifts all letters by an index 'key'
#and mod 26 to ensure that the index is valid
#by default make the key = 3


alpha = [chr(i).lower() for i in range (97,123)]

#Ceaser Cipher
def encrypt(plaintext,key):
    #make plaintext clean
    pt = []
    for i in range(len(plaintext)):
        if plaintext[i].lower() in alpha:
            pt.append(plaintext[i].lower())
            
    #encrypt the clean plaintext by shifting it with the key
    encr = []
    for i in range(len(pt)):    
        encr.append(alpha[(alpha.index(pt[i])+key)%26])
    return encr

def decrypt(cipher, key):
    #ensure cipher is lower
    cipher = cipher.lower()
    decr = []
    #do opposite of encrypt
    for i in range(len(cipher)):
        decr.append(alpha[(alpha.index(cipher[i])-key)%26])
    return decr
