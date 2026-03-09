# -*- coding: utf-8 -*-
"""
Created on Tue Apr 19 01:19:36 2022

@author: flare
"""

import numpy as np
from PIL import Image
import string
from multiprocessing import Process
import numba

def Hex(val):
    return "0x{:02X}".format(val)

#load a state list with values ranging from 0 to 255 in hex
def generate_state_array(key):
    S = np.zeros(256, dtype = object)
    for i in range(len(S)):
        S[i] = Hex(i)
        
    j = 0
    for i in range(len(S)):
        j = (j + int(S[i],16) + (int(key[i % len(key)],16))) % 256
        temp = S[j]
        S[j] = S[i]
        S[i] = temp
        
    return S

#returns a stream to xor with the plaintext
def pseudo_random_generation(S, size):
    K = []
    i = 0
    j = 0
    while(size>0):
        i = (i+1) % 256
        j = (j + int(S[i],16)) % 256
        temp = S[j]
        S[j] = S[i]
        S[i] = temp
        K.append(S[(int(S[i],16) + int(S[j],16)) % 256])
        size -=1
    return S,K

def string_to_hex(inp):
    out = []
    for i in range(len(inp)):
        out.append(Hex(ord(inp[i])))
    return out

#xors 2 lists that contain hex strings/objects
def xor_list(in1,in2):
    out = []
    for i in range(len(in1)):
        out.append("0x{:02X}".format(int(in1[i],16)^int(in2[i],16)))
    return out

def hex_to_out(inp):
    out = []
    for i in range(len(inp)):
        out.append("{:02X}".format(int(inp[i],16)))
    return out

def hex_to_asc(inp):
    out = []
    for i in range(len(inp)):
        out.append(chr(int(inp[i],16)))
    return ''.join(out)
     
def prepare_image(plaintext):
    output = []
    for i in range(len(plaintext)):
        for j in range(len(plaintext[0])):
            output.append(Hex(plaintext[i][j]))
    return output
   
#converting a matrix to a list for xor operations
def mat_to_list(matrix):
    out = []
    for j in range(len(matrix[0])):
        for i in range(len(matrix)):
            out.append(matrix[i][j])
    return out

def hex_to_pixels(inp):
    out = []
    for i in range(len(inp)):
        out.append(int(inp[i],16))
        
    return out

def build_image(b,g,r,height,width):
    out = np.zeros((height,width,3),dtype = np.uint8)
    index = 0
    for i in range(height):
        for j in range(width):
                out[i][j][0] = b[index]
                out[i][j][1] = g[index]
                out[i][j][2] = r[index]
                index+=1
    return out
   
def RC4_Encrypt(inspect_mode, plaintext, key):
    if(inspect_mode):
        if type(plaintext) == str:
            #convert key to correct format
            key = string_to_hex(key)
            #generate a sTable containing values according to the key
            sTable = generate_state_array(key)
            #create a stream as long as the plaintext to encrypt that
            ptlength = len(plaintext)
            sTable,stream = pseudo_random_generation(sTable, ptlength)
            plaintext = string_to_hex(plaintext)
            cipher = xor_list(plaintext, stream)
            #change format for output purposes
            sTable = np.array(hex_to_out(sTable))
            cipher = hex_to_asc(cipher)
            
            return sTable, cipher
        
        
    elif(not inspect_mode):
        if type(plaintext) == str:
            #convert key to correct format
            key = string_to_hex(key)
            #generate a sTable containing values according to the key
            sTable = generate_state_array(key)
            #create a stream as long as the plaintext to encrypt that
            ptlength = len(plaintext)
            sTable,stream = pseudo_random_generation(sTable, ptlength)
            plaintext = string_to_hex(plaintext)
            cipher = xor_list(plaintext, stream)
            cipher = hex_to_asc(cipher)
            
            return cipher
        
        elif type(plaintext) == np.ndarray:
            #split the image into 3 layers
            b, g, r    = plaintext[:, :, 0], plaintext[:, :, 1], plaintext[:, :, 2] # For RGB image
            #next prepare the plaintext by converting the pixels to hex values
            height = len(b)
            width = len(b[0])
            b = prepare_image(b)
            g = prepare_image(g)
            r = prepare_image(r)
         
            #convert key to correct format
            key = string_to_hex(key)
            #generate a sTable containing values according to the key
            sTable = generate_state_array(key)
            #create a stream as long as the plaintext to encrypt that
            ptlength = len(b)
            
            sTable,stream = pseudo_random_generation(sTable, ptlength)
            
            bcipher = xor_list(b, stream)
            gcipher = xor_list(g, stream)
            rcipher = xor_list(r, stream)
            
            #now convert all the hex values back to pixel values
            bcipher = hex_to_pixels(bcipher)
            gcipher = hex_to_pixels(gcipher)
            rcipher = hex_to_pixels(rcipher)
            
            #then put the image back in its original shape
            encrypted_image = build_image(bcipher,gcipher,rcipher,height,width)

            return encrypted_image
            
            
        return 0

def RC4_Decrypt(inspect_mode, ciphertext, key):
    if(inspect_mode):
        if type(ciphertext) == str:
            #convert key to correct format
            key = string_to_hex(key)
            #generate a sTable containing values according to the key
            sTable = generate_state_array(key)
            #create a stream as long as the ciphertext to decrypt that
            ctlength = len(ciphertext)
            sTable,stream = pseudo_random_generation(sTable, ctlength)
            ciphertext = string_to_hex(ciphertext)
            pt = xor_list(ciphertext, stream)
            #change format for output purposes
            sTable = np.array(hex_to_out(sTable))
            pt = hex_to_asc(pt)
            
            return sTable, pt
        
        
    elif(not inspect_mode):
        if type(ciphertext) == str:
            #convert key to correct format
            key = string_to_hex(key)
            #generate a sTable containing values according to the key
            sTable = generate_state_array(key)
            #create a stream as long as the ciphertext to decrypt that
            ctlength = len(ciphertext)
            sTable,stream = pseudo_random_generation(sTable, ctlength)
            ciphertext = string_to_hex(ciphertext)
            pt = xor_list(ciphertext, stream)
            pt = hex_to_asc(pt)
            
            return pt
        
        elif type(ciphertext) == np.ndarray:
            #split the image into 3 layers
            b, g, r    = ciphertext[:, :, 0], ciphertext[:, :, 1], ciphertext[:, :, 2] # For RGB image
            #next prepare the ciphertext by converting the pixels to hex values
            height = len(b)
            width = len(b[0])
            b = prepare_image(b)
            g = prepare_image(g)
            r = prepare_image(r)
         
            #convert key to correct format
            key = string_to_hex(key)
            #generate a sTable containing values according to the key
            sTable = generate_state_array(key)
            #create a stream as long as the plaintext to encrypt that
            ctlength = len(b)
            
            sTable,stream = pseudo_random_generation(sTable, ctlength)
            
            bdec = xor_list(b, stream)
            gdec = xor_list(g, stream)
            rdec = xor_list(r, stream)
            
            #now convert all the hex values back to pixel values
            bdec = hex_to_pixels(bdec)
            gdec = hex_to_pixels(gdec)
            rdec = hex_to_pixels(rdec)
            
            #then put the image back in its original shape
            decrypted_image = build_image(bdec,gdec,rdec,height,width)

            return decrypted_image


#test code
if __name__ == "__main__":
    #state array S
    inspect_mode = False
    #key = chr(1) + chr(2) + chr(3) + chr(4) + chr(5) + chr(6) + chr(7) + chr(8)
    key ='2294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294229422942294'
    #plaintext = "I'm Pickel Rick!I¶'Ó\wàmß#Å¯òÆ[h:kàà|È~õþê¤wh¿µ±<!ìZ!ø8p¨í:©qÆæ d "
    plaintext = "I'm Pickel Rick!"
    cipher = RC4_Encrypt(inspect_mode, plaintext, key)
    #print(cipher)
    #image encryption here
    inspect_mode = False
    key = '0f1571c947d9e8590cb7add6af7f6798'
    
    imageFile = np.asarray(Image.open("images/C.png").convert('RGB'))
    encrypted_image = RC4_Encrypt(inspect_mode, imageFile, key)
    
    #display and save purposes
    c_image = Image.fromarray(encrypted_image, 'RGB')    
    c_image.save('images/C_encr.png')
    c_image.show()
    
    #image decryption here
    decrypted_image = RC4_Decrypt(inspect_mode, encrypted_image, key)
    
    #display and save purposes
    d_image = Image.fromarray(decrypted_image, 'RGB')    
    d_image.save('images/C_decr.png')
    d_image.show()
