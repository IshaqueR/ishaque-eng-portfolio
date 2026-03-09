# -*- coding: utf-8 -*-
"""
Created on Fri Mar  4 16:40:43 2022

@author: Ishaque Ramedies, 16023405

Playfair Cipher Algorithm
"""

#imports
from PIL import Image
import numpy as np
import string as s
import multiprocessing as mp
import numba as nb
import copy

#create a alphabet list that will be used to generate the key matrix (skip j)
#alphabet = ['A','B','C','D','E','F','G','H','I','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
alphabet = [ chr(i).upper() for i in range (97,123) if chr(i) !='j']
#create a pixel list that will be used to store the range of pixels
pixels = list(range(0,256))
#Playfair Encryption matrix that will be a global variable for access after encrytion has happened
# =============================================================================
# encryption__matrix = []
# =============================================================================



#generate the matrix alphabet using a keyword
def Generate_Alpha(key):
    #convert to upper case, then replace all J values with I values
    key = key.upper()
    goodkey = []
    for i in range(len(key)):
        if key[i] == 'J':
            goodkey.append('I')
        else:
            goodkey.append(key[i])
    
    #alphabet return list
    alpha = []
    #append new letters from key into the alpha array unless they are already in
    for i in range(len(key)):
        if goodkey[i] in alphabet and goodkey[i] not in alpha:
            alpha.append(goodkey[i])
    
    #then append the rest of the alphabet characters remaining
    for i in range(len(alphabet)):
        if alphabet[i] not in alpha:
            alpha.append(alphabet[i])
    return alpha

#generate the matrix pixels using a keyword
# =============================================================================
# def Generate_Pixels(key):
#     #convert key to lower case, then replace J values with I values
#     key = key.lower()
#     goodkey = []
#     for i in range(len(key)):
#         if key[i] == 'j':
#             goodkey.append('i')
#         else:
#             goodkey.append(key[i])
#     #pixel return list
#     pixel = []
#     #append pixels to list if they exist in the alphabet
#     for i in range(len(goodkey)):
#         if goodkey[i].upper() in alphabet and ord(goodkey[i])-97 not in pixel:
#             pixel.append(ord(goodkey[i])-97)
#     #then append the rest of the pixel characters remaining
#     for i in range(len(pixels)):
#         if pixels[i] not in pixel:
#             pixel.append(pixels[i])
#     return pixel
# =============================================================================

#prepare the plaintext for encryption
def Prepare_Plaintext(plaintext):
    #convert plaintext to upper, then replace all J values with I values
    #also remove symbols and whitespaces
    msg = []
    plaintext = plaintext.upper()
    for i in range(len(plaintext)):
        if plaintext[i] in alphabet:
            msg.append(plaintext[i])
        elif plaintext[i] == 'J':
            msg.append('I')
    
    #now replace all duplications with 'X' in the pairings
    i = 0
    while i+1 < len(msg):
        a = i
        b = i + 1
        if msg[a] == msg[b]:
            msg.insert(b,'X')    
        i+=2
        
    #if the plaintext contains a missing pair at the end, add 'X'
    if len(msg)%2 == 1:
        msg.insert(len(msg),'X')
    
    return msg

#create a 5x5 encryption matrix for text
def Create_Text_Matrix(key):
    matrix = np.zeros((5,5),dtype = str)
    alpha = Generate_Alpha(key)
    index=0
    for i in range (5):
        for j in range (5):
            matrix[i][j] = alpha[index]
            index+=1
    return matrix

#get position of character in 2d matrix
def Get_Position(char, matrix):
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if matrix[r][c] == char:
                return r,c

#create a 16x16 encryption matrix for images
def Create_Image_Matrix(key):
    
    #setting the random values used to the given key point
    #doing this will allow the random values to remain the same according
    #to the key
    seedval = 0

    key = key.lower()
    goodkey = []
    for i in range(len(key)):
        if key[i] == 'j':
            goodkey.append('i')
        else:
            goodkey.append(key[i])

    #append pixels to list if they exist in the alphabet
    for i in range(len(goodkey)):
        if goodkey[i].upper() in alphabet:
            seedval+=ord(goodkey[i])-97

    np.random.seed(seedval) 
    matrix = np.zeros((16,16), dtype = int)
    #pixels = Generate_Pixels(key)
    #create a list of pixels ranging from 0-255 just like the alphabet list
    pixels = []
    index = 0
    #fill the pixels list with the seeded random ints and then fill the matrix
    while index < 256:
        pixel = np.random.randint(0,256)
        if pixel not in pixels:
            pixels.append(pixel)
            index+=1

    index = 0
    for i in range(16):
        for j in range(16):
            matrix[i][j] = pixels[index]
            index+=1
    return matrix


#Encrypts the plaintext message using the key supplied and the Playfair cipher
#algorithm
#You may assume that key will not have length > 24.
#Text keys are converted to numbers using their positions in the English alphabet
#Should also save the generated encryption matrix in module memory.
#Should be capable of interpreting ndarrays (.png images) and text message strings.
#Returns the encrypted ciphertext as a string of characters for text messages, or Int 
#ndarray pixel values for images.
def Playfair_Encrypt(key, plaintext):
    global encryption__matrix
    #First determine whether to encrypt an image or string
    #String Encryption
    if type(plaintext)==str:
        #create the encryption matrix and prepare the plaintext for encryption
        encryption_matrix = Create_Text_Matrix(key)
        msg = Prepare_Plaintext(plaintext)
        #now perform the encryption
        encrypted_message = []
        #get location of the pair to encrypt
        index = 0
        while index < len(msg):
            r1,c1 = Get_Position(msg[index],encryption_matrix)
            r2,c2 = Get_Position(msg[index+1],encryption_matrix)
            #encrypt according to rules
            #if rows are the same then the columns shift 1 unit to the right
            if r1 == r2:
                c1+=1
                c2+=1
                #if the length of the column is out of bounds then it wraps around
                if c1==len(encryption_matrix[0]):
                    c1=0
                if c2==len(encryption_matrix[0]):
                    c2=0
            #if columns are the same then the rows shift 1 unit down
            elif c1 == c2:
                r1+=1
                r2+=1
                #if the length of the column is out of bounds then it wraps around
                if r1==len(encryption_matrix):
                    r1=0
                if r2==len(encryption_matrix):
                    r2=0
            #they are not in a row or column so they inherit each others
            #opposite column element
            else:
                tmp = c1
                c1 = c2
                c2 = tmp
            
            encrypted_message.append(encryption_matrix[r1][c1])
            encrypted_message.append(encryption_matrix[r2][c2])
            index+=2
        encryption__matrix = copy.deepcopy(encryption_matrix)
        return ''.join(encrypted_message)
        #return encrypted_message
        
    #Image Encryption
    else:
        #check if shape of the image is even so that pairs can be made
        height = plaintext.shape[0]
        width = plaintext.shape[1]
        if width%2 != 0:
            encrypted_image = np.zeros((height,width+1,3), dtype = np.uint8)
        else:
            encrypted_image = np.zeros((height,width,3), dtype = np.uint8)
        
        #now create the encryption matrix for the image
        encryption_matrix = Create_Image_Matrix(key)
        
        #plaintext will be of size : width x height x 3, for R, G, and B.
        #each layer will have to be encrypted
        for i in range(0,height):
            if width %2 != 0:
                line = np.zeros((width+1,3), dtype = int)
            else:
                line = np.zeros((width,3), dtype = int)
            #do encryption according to rules, use dummy pixel as 0
            for j in range(0,width,2):
                #get location for pixels
                #R layer [0]
                r1,c1 = Get_Position(plaintext[i][j][0], encryption_matrix)
                if j+1 == width:
                    r2,c2 = Get_Position(0,encryption_matrix)
                else:
                    r2,c2 = Get_Position(plaintext[i][j+1][0],encryption_matrix)
                #G layer [1]
                r3,c3 = Get_Position(plaintext[i][j][1], encryption_matrix)
                if j+1 == width:
                    r4,c4 = Get_Position(0,encryption_matrix)
                else:
                    r4,c4 = Get_Position(plaintext[i][j+1][1],encryption_matrix)
                #B layer [2]
                r5,c5 = Get_Position(plaintext[i][j][2], encryption_matrix)
                if j+1 == width:
                    r6,c6 = Get_Position(0,encryption_matrix)
                else:
                    r6,c6 = Get_Position(plaintext[i][j+1][2],encryption_matrix)
                
                #compare r1c1 with r2c2, r3c3 with r4c4 and r5c5 with r6c6
                Rlist = []
                Glist = []
                Blist = []
                
                #R layer
                #if same row move 1 unit right
                if r1 == r2:
                    c1 +=1
                    c2 +=1
                    #if length of column is out of bounds then wrap around
                    if c1 == len(encryption_matrix[0]):
                        c1=0
                    if c2 == len(encryption_matrix[0]):
                        c2=0
                #if same column move 1 unit down
                elif c1 == c2:
                    r1 +=1
                    r2 +=1
                    #if length of row is out of bounds then wrap around
                    if r1 == len(encryption_matrix):
                        r1=0
                    if r2 == len(encryption_matrix):
                        r2=0
                #if it forms a block they inherit each others
                #opposite column element
                else:
                    tmp = c1
                    c1 = c2
                    c2 = tmp
                #change the line pixel
                line[j][0] = encryption_matrix[r1][c1]
                line[j+1][0] = encryption_matrix[r2][c2]
                    
                #G layer
                #if same row move 1 unit right
                if r3 == r4:
                    c3 +=1
                    c4 +=1
                    #if length of column is out of bounds then wrap around
                    if c3 == len(encryption_matrix[0]):
                        c3=0
                    if c4 == len(encryption_matrix[0]):
                        c4=0
                #if same column move 1 unit down
                elif c3 == c4:
                    r3 +=1
                    r4 +=1
                    #if length of row is out of bounds then wrap around
                    if r3 == len(encryption_matrix):
                        r3=0
                    if r4 == len(encryption_matrix):
                        r4=0
                #if it forms a block they inherit each others
                #opposite column element
                else:
                    tmp = c3
                    c3 = c4
                    c4 = tmp
                #change the line pixel
                line[j][1] = encryption_matrix[r3][c3]
                line[j+1][1] = encryption_matrix[r4][c4]
                
                #B layer
                #if same row move 1 unit right
                if r5 == r6:
                    c5 +=1
                    c6 +=1
                    #if length of column is out of bounds then wrap around
                    if c5 == len(encryption_matrix[0]):
                        c5=0
                    if c6 == len(encryption_matrix[0]):
                        c6=0
                #if same column move 1 unit down
                elif c5 == c6:
                    r5 +=1
                    r6 +=1
                    #if length of row is out of bounds then wrap around
                    if r5 == len(encryption_matrix):
                        r5=0
                    if r6 == len(encryption_matrix):
                        r6=0
                #if it forms a block they inherit each others
                #opposite column element
                else:
                    tmp = c5
                    c5 = c6
                    c6 = tmp
                #change the line pixel
                line[j][2] = encryption_matrix[r5][c5]
                line[j+1][2] = encryption_matrix[r6][c6]
            encrypted_image[i] = line
            encryption__matrix = copy.deepcopy(encryption_matrix)
        return encrypted_image

#Decrypts the ciphertext message using the key supplied.
#Returns the decrypted plaintext message as either a String or image ndarray.
def Playfair_Decrypt(key, ciphertext):
    #First determine whether to decrypt an image or string
    #String Decryption
    if type(ciphertext)==str:
        #create the encryption matrix and prepare the ciphertext for decryption
        encryption_matrix = Create_Text_Matrix(key)
        msg = []
        for i in range(len(ciphertext)):
            msg.append(ciphertext[i].upper())
        decrypted_message = []
        #get location of the pair to decrypt
        index = 0
        while index < len(msg):
            r1,c1 = Get_Position(msg[index],encryption_matrix)
            r2,c2 = Get_Position(msg[index+1],encryption_matrix)
            #decrypt according to rules
            #if rows are the same then the columns shift 1 unit to the left
            if r1 == r2:
                c1-=1
                c2-=1
                #if the length of the column is out of bounds then it wraps around
                if c1<0:
                    c1=len(encryption_matrix[0])-1
                if c2<0:
                    c2=len(encryption_matrix[0])-1
            #if columns are the same then the rows shift 1 unit up
            elif c1 == c2:
                r1-=1
                r2-=1
                #if the length of the column is out of bounds then it wraps around
                if r1<0:
                    r1=len(encryption_matrix)-1
                if r2<0:
                    r2=len(encryption_matrix)-1
            #they are not in a row or column so they inherit each others
            #opposite column element
            else:
                tmp = c1
                c1 = c2
                c2 = tmp
            
            decrypted_message.append(encryption_matrix[r1][c1])
            decrypted_message.append(encryption_matrix[r2][c2])
            index+=2
        return ''.join(decrypted_message)
        
    else:
        #check if shape of the image is even so that pairs can be made
        height = ciphertext.shape[0]
        width = ciphertext.shape[1]
        if width%2 != 0:
            decrypted_image = np.zeros((height,width+1,3), dtype = np.uint8)
        else:
            decrypted_image = np.zeros((height,width,3), dtype = np.uint8)
        
        #now create the encryption matrix for the image
        encryption_matrix = Create_Image_Matrix(key)
        
        #plaintext will be of size : width x height x 3, for R, G, and B.
        #each layer will have to be encrypted
        for i in range(0,height):
            if width %2 != 0:
                line = np.zeros((width+1,3), dtype = int)
            else:
                line = np.zeros((width,3), dtype = int)
            #do encryption according to rules
            for j in range(0,width,2):
                #get location for pixels
                #R layer [0]
                r1,c1 = Get_Position(ciphertext[i][j][0], encryption_matrix)
                if j+1 == width:
                    r2,c2 = Get_Position(0,encryption_matrix)
                else:
                    r2,c2 = Get_Position(ciphertext[i][j+1][0],encryption_matrix)
                #G layer [1]
                r3,c3 = Get_Position(ciphertext[i][j][1], encryption_matrix)
                if j+1 == width:
                    r4,c4 = Get_Position(0,encryption_matrix)
                else:
                    r4,c4 = Get_Position(ciphertext[i][j+1][1],encryption_matrix)
                #B layer [2]
                r5,c5 = Get_Position(ciphertext[i][j][2], encryption_matrix)
                if j+1 == width:
                    r6,c6 = Get_Position(0,encryption_matrix)
                else:
                    r6,c6 = Get_Position(ciphertext[i][j+1][2],encryption_matrix)
                
                #compare r1c1 with r2c2, r3c3 with r4c4 and r5c5 with r6c6
                Rlist = []
                Glist = []
                Blist = []
                
                #R layer
                #if same row move 1 unit left
                if r1 == r2:
                    c1 -=1
                    c2 -=1
                    #if length of column is out of bounds then wrap around
                    if c1 <0:
                        c1=len(encryption_matrix[0])-1
                    if c2 <0:
                        c2=len(encryption_matrix[0])-1
                #if same column move 1 unit up
                elif c1 == c2:
                    r1 -=1
                    r2 -=1
                    #if length of row is out of bounds then wrap around
                    if r1 <0:
                        r1=len(encryption_matrix)-1
                    if r2 <0:
                        r2=len(encryption_matrix)-1
                #if it forms a block they inherit each others
                #opposite column element
                else:
                    tmp = c1
                    c1 = c2
                    c2 = tmp
                #change the line pixel
                line[j][0] = encryption_matrix[r1][c1]
                line[j+1][0] = encryption_matrix[r2][c2]
                
                #G layer
                #if same row move 1 unit left
                if r3 == r4:
                    c3 -=1
                    c4 -=1
                    #if length of column is out of bounds then wrap around
                    if c3 <0:
                        c3=len(encryption_matrix[0])-1
                    if c4 <0:
                        c4=len(encryption_matrix[0])-1
                #if same column move 1 unit up
                elif c3 == c4:
                    r3 -=1
                    r4 -=1
                    #if length of row is out of bounds then wrap around
                    if r3 <0:
                        r3=len(encryption_matrix)-1
                    if r4 <0:
                        r4=len(encryption_matrix)-1
                #if it forms a block they inherit each others
                #opposite column element
                else:
                    tmp = c3
                    c3 = c4
                    c4 = tmp
                #change the line pixel
                line[j][1] = encryption_matrix[r3][c3]
                line[j+1][1] = encryption_matrix[r4][c4]
                
                #B layer
                #if same row move 1 unit left
                if r5 == r6:
                    c5 -=1
                    c6 -=1
                    #if length of column is out of bounds then wrap around
                    if c5 <0:
                        c5=len(encryption_matrix[0])-1
                    if c6 <0:
                        c6=len(encryption_matrix[0])-1
                #if same column move 1 unit up
                elif c5 == c6:
                    r5 -=1
                    r6 -=1
                    #if length of row is out of bounds then wrap around
                    if r5 <0:
                        r5=len(encryption_matrix)-1
                    if r6 <0:
                        r6=len(encryption_matrix)-1
                #if it forms a block they inherit each others
                #opposite column element
                else:
                    tmp = c5
                    c5 = c6
                    c6 = tmp
                #change the line pixel
                line[j][2] = encryption_matrix[r5][c5]
                line[j+1][2] = encryption_matrix[r6][c6]
            decrypted_image[i] = line
        return decrypted_image

#Returns the encryption matrix that was generated by Playfair_Encrypt as a
#ndarray, with type String for text matrix, or float for images.
#You may assume this function will not be called before calling Playfair_Encrypt
#at least once, to generate the matrix.
def Get_Playfair_Encryption_Matrix():
    return encryption__matrix

#string test
#key: lizard, plaintext: meet me at noon, cipher: smfssmrsgttg
image = Image.open("test_image.jpeg")
#image = Image.open("small.png")
plaintext = np.array(image)
key = "lizard"
cipher = Playfair_Encrypt(key,plaintext)
c_img = Image.fromarray(cipher, 'RGB')
c_img.save('test.png')
c_img.show()
# =============================================================================
# #image test
# =============================================================================
# image = Image.open("test_image.jpeg")
#  #image = Image.open("small.png")
# plaintext = np.array(image)
# key = "lizard"
# cipher = Playfair_Encrypt(key,plaintext)
# c_img = Image.fromarray(cipher, 'RGB')
# c_img.save('test.png')
# c_img.show()
# =============================================================================
# Get_Playfair_Encryption_Matrix()
# decr = Playfair_Decrypt(key, cipher)
# d_img = Image.fromarray(decr,'RGB')
# d_img.save('test1.png')
# d_img.show()
# =============================================================================
