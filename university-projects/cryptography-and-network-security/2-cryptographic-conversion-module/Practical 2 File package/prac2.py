# -*- coding: utf-8 -*-
"""
Created on Tue Apr 19 17:11:13 2022

@author: flare
"""

#Prac2 Code
import numpy as np
from PIL import Image
import copy

#AES
#substitution box
sbox_array = np.load('AES_Sbox_lookup.npy')

#inverse substitution box
inv_sbox_array = np.load('AES_Inverse_Sbox_lookup.npy')

#round constants
R_con = np.array([['0x01','0x00','0x00','0x00'],
                  ['0x02','0x00','0x00','0x00'],
                  ['0x04','0x00','0x00','0x00'],
                  ['0x08','0x00','0x00','0x00'],
                  ['0x10','0x00','0x00','0x00'],
                  ['0x20','0x00','0x00','0x00'],
                  ['0x40','0x00','0x00','0x00'],
                  ['0x80','0x00','0x00','0x00'],
                  ['0x1B','0x00','0x00','0x00'],
                  ['0x36','0x00','0x00','0x00'],
                  ['0x6C','0x00','0x00','0x00'],
                  ['0xD8','0x00','0x00','0x00'],
                  ['0xAB','0x00','0x00','0x00'],
                  ['0x4D','0x00','0x00','0x00'],
                  ['0x9A','0x00','0x00','0x00']])

def prepare_blocks(plaintext):
    #plaintext is a string of ascii characters, the length should be a multiple
    #of the block length (16), if it is not then it should be padded.
    #the padding scheme will add the hex value of the amount of missing bytes
    #for the last block, i.e if 2 bytes are missing it will pad '0x02', '0x02'
    
    #first step is to make the plaintext the correct format (hex object)
    hex_plaintext = plaintext
    if(len(plaintext[0]) != 4):
        hex_plaintext = prepare_plaintext(plaintext)
    
    #check if it has to be padded
    size = 0
    if len(hex_plaintext)>16 and len(hex_plaintext)%16 !=0:
        size = 16 - (len(hex_plaintext) % 16)
        
    elif len(hex_plaintext)<16:
        size = 16 - len(hex_plaintext)
        
    if size !=0 :
        #get the padding character
        padchar = "0x{:02X}".format(2)
        
        for i in range(16 % len(hex_plaintext)):
            hex_plaintext.append(padchar)
        
    blocks = hex_plaintext[0:16]
    
    for i in range(len(hex_plaintext)-16):
        blocks.append(hex_plaintext[i+16])
    
    pt_blocks = []
    first = 0
    last = 16
    #populate matrices with the plaintext blocks
    for i in range(int(len(blocks)/16)):
        pt_blocks.append(populate_matrix(blocks[first:last]))
        first +=16
        last +=16
    
    return pt_blocks

def encrypt_remainder(inp,rem):
    out = np.zeros(len(inp),dtype = object)
    for i in range (len(inp)):
        out[i] = "0x{:02X}".format(int(inp[i],16)^int(hex(rem),16))
    return out

#this function takes a plaintext/string of ascii characters, and converts each
#to its hexadecimal equivalent and returns a list of hex values
def prepare_plaintext(plaintext):
    output = []
    for i in range(len(plaintext)):
        output.append(hex(ord(plaintext[i])))
        
    return output

def prepare_image(plaintext):
    output = []
    for i in range(len(plaintext)):
        for j in range(len(plaintext[0])):
            output.append(Hex(plaintext[i][j]))
    return output

#the function takes a list as input and outputs a 16x16 matrix of the input
def populate_matrix(block):
    matrix = np.zeros((4,int(len(block)/4)),dtype=object)
    index = 0
    for j in range(len(matrix[0])):
        for i in range(len(matrix)):
            matrix[i][j] = block[index]
            index+=1
    
    return matrix

#xors 2 lists that contain hex strings/objects
def xor_list(in1,in2):
    out = []
    for i in range(len(in1)):
        out.append("0x{:02X}".format(int(in1[i],16)^int(in2[i],16)))
    return out

def key_expansion(key,sbox_array):
    #for 256 bit expansion, the first subkey is the first 4 words and
    #expansion is done with the last 4 words so the key is split up
    #convert key to hex
    hexkey1 = prepare_plaintext(key[0:16])
    hexkey2 = prepare_plaintext(key[16:32])
    #put in matrix form, 4 words of 4 byte length
    key_matrix0 = populate_matrix(hexkey1)
    key_matrix1 = populate_matrix(hexkey2)
    
    #generate subkey 0 to subkey 14: key expansion
    subkey = np.zeros(15,dtype=object)
    subkey[0] = key_matrix0
    subkey[1] = key_matrix1
    
    #key expansion is applied to subkey1 to obtain the rest of the subkeys
    rc = 0
    for i in range(2,15):
        subkey[i] = expand_key(subkey[i-2],subkey[i-1],sbox_array,i,rc)
        #if a round is even then the round constant is used
        if i%2 == 0:
            rc+=1
            
    return subkey

#rotates a word by a 1 byte shift
def RotWord(arr):
    out = np.zeros(len(arr),dtype=object)
    out[len(out)-1]=arr[0]
    for i in range(len(out)-1):
        out[i]=arr[i+1]
    return out

#replaces each byte in a word or a string of bytes with the sbox equivalent
def SubWord(arr,sb):
    out = np.zeros(len(arr),dtype=object)
    for i in range(len(out)):
        value = "{0:08b}".format(int(arr[i], 16))
        index1=(int(value[0:4],2))
        index2=(int(value[4:8],2))
        out[i] = sb[index1][index2]
    return out

#receives a 4x4 np.array and does key expansion to produce the next 4 words
def expand_key(subkeyi,subkeyj,sbox,roundnum,rc):
    out = np.zeros((4,4),dtype=object)
    #check the round index: if its even then do the entire process and xor
    if roundnum % 2 == 0:
        #take column 4 and run it through g function:
        col4 = subkeyj[:,3]
        col4 = RotWord(col4)
        col4 = SubWord(col4,sbox)
        col4 = xor_list(col4,R_con[rc])
        out1 = xor_list(subkeyi[:,0], col4)
        out2 = xor_list(subkeyi[:,1],out1)
        out3 = xor_list(subkeyi[:,2],out2)
        out4 = xor_list(subkeyi[:,3],out3)
        for i in range(4):
            out[i][0] = out1[i]
            out[i][1] = out2[i]
            out[i][2] = out3[i]
            out[i][3] = out4[i]
    #if it's odd then only do a sub word and xor
    elif roundnum % 2 != 0:
        #take column 4 and do a sub word on it
        col4 = subkeyj[:,3]
        col4 = SubWord(col4,sbox)
        out1 = xor_list(subkeyi[:,0], col4)
        out2 = xor_list(subkeyi[:,1],out1)
        out3 = xor_list(subkeyi[:,2],out2)
        out4 = xor_list(subkeyi[:,3],out3)
        for i in range(4):
            out[i][0] = out1[i]
            out[i][1] = out2[i]
            out[i][2] = out3[i]
            out[i][3] = out4[i]
        
    return out

#converting a matrix to a list for xor operations
def mat_to_list(matrix):
    out = []
    for j in range(len(matrix[0])):
        for i in range(len(matrix)):
            out.append(matrix[i][j])
    return out

#n bit left shift
def leftshift(indat,shift):
    outdat = np.zeros(len(indat),dtype=object)
    for i in range(len(indat)):
        outdat[i] = indat[(i+shift)%len(indat)]
    return outdat

def shift_rows(matrix):
    #row transformation
    row1 = matrix[0,:]
    row2 = leftshift(matrix[1,:],1)
    row3 = leftshift(matrix[2,:],2)
    row4 = leftshift(matrix[3,:],3)
    #reconstruct matrix
    out = np.zeros((4,4),dtype=object)
    for j in range(len(matrix[0])):
        out[0][j] = row1[j]
        out[1][j] = row2[j]
        out[2][j] = row3[j]
        out[3][j] = row4[j]
                   
    return out

def inv_shift_rows(matrix):
    #row transformation
    #right shift by 3 is the same as left shift by 1
    row1 = matrix[0,:]
    row2 = leftshift(matrix[1,:],3)
    row3 = leftshift(matrix[2,:],2)
    row4 = leftshift(matrix[3,:],1)
    #reconstruct matrix
    out = np.zeros((4,4),dtype=object)
    for j in range(len(matrix[0])):
        out[0][j] = row1[j]
        out[1][j] = row2[j]
        out[2][j] = row3[j]
        out[3][j] = row4[j]
                   
    return out

#does multiplication according to prime sub-field GF(2^8)
def gmul(a, b):
    if b == 1:
        return a
    tmp = (a << 1) & 0xff
    if b == 2:
        return tmp if a < 128 else tmp ^ 0x1b
    if b == 3:
        return gmul(a, 2) ^ a
    
def igmul(a, b):
    if b == 9:
        return gmul(gmul(gmul(a,2),2),2)^a
    if b == 11:
        return gmul(gmul(gmul(a, 2),2)^a,2)^a
    if b == 13:
        return gmul(gmul(gmul(a,2)^a,2),2)^a
    if b ==14:
        return gmul(gmul(gmul(a,2)^a,2)^a,2)

def make_int(val):
    return int(format(int(val,16),'x'),16)

def Hex(val):
    return "0x{:02X}".format(val)


def convert_ascii(inp):
    out = []
    for i in range(len(inp)):
        out.append(inp[i][2:])
        
    return bytes.fromhex(''.join(out)).decode('ASCII')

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

def transform_col(col):
    newcol = []
    val1 = make_int(col[0])
    val2 = make_int(col[1])
    val3 = make_int(col[2])
    val4 = make_int(col[3])
    newcol.append(Hex(gmul(val1, 2) ^ gmul(val2, 3) ^ gmul(val3, 1) ^ gmul(val4, 1)))
    newcol.append(Hex(gmul(val1, 1) ^ gmul(val2, 2) ^ gmul(val3, 3) ^ gmul(val4, 1)))
    newcol.append(Hex(gmul(val1, 1) ^ gmul(val2, 1) ^ gmul(val3, 2) ^ gmul(val4, 3)))
    newcol.append(Hex(gmul(val1, 3) ^ gmul(val2, 1) ^ gmul(val3, 1) ^ gmul(val4, 2)))
    
    return newcol

def inv_transform_col(col):
    newcol = []
    val1 = make_int(col[0])
    val2 = make_int(col[1])
    val3 = make_int(col[2])
    val4 = make_int(col[3])
    newcol.append(Hex(igmul(val1, 14) ^ igmul(val2, 11) ^ igmul(val3, 13) ^ igmul(val4, 9)))
    newcol.append(Hex(igmul(val1, 9) ^ igmul(val2, 14) ^ igmul(val3, 11) ^ igmul(val4, 13)))
    newcol.append(Hex(igmul(val1, 13) ^ igmul(val2, 9) ^ igmul(val3, 14) ^ igmul(val4, 11)))
    newcol.append(Hex(igmul(val1, 11) ^ igmul(val2, 13) ^ igmul(val3, 9) ^ igmul(val4, 14)))
    
    return newcol

def mix_columns(matrix):
    #mix columns mixes columns according to transformation 6.3 in textbook
    #operation will be done column by column
    col1 = transform_col(matrix[:,0])
    col2 = transform_col(matrix[:,1])
    col3 = transform_col(matrix[:,2])
    col4 = transform_col(matrix[:,3])
    out = np.zeros((4,4),dtype=object)
    for i in range(len(out)):
        out[i][0] = col1[i]
        out[i][1] = col2[i]
        out[i][2] = col3[i]
        out[i][3] = col4[i]
    return out

def inv_mix_columns(matrix):
    #inverse mix columns operation
    #operation will be done column by column
    col1 = inv_transform_col(matrix[:,0])
    col2 = inv_transform_col(matrix[:,1])
    col3 = inv_transform_col(matrix[:,2])
    col4 = inv_transform_col(matrix[:,3])
    out = np.zeros((4,4),dtype=object)
    for i in range(len(out)):
        out[i][0] = col1[i]
        out[i][1] = col2[i]
        out[i][2] = col3[i]
        out[i][3] = col4[i]
    return out

#this encrypts the current input to the round using the roundkey and
#returns an encrypted ciphertext of the round.
#the process involves subbytes, shift rows and mix columns operations
def AES__round_encryption(inp,roundkey,sbox, roundnum):
    #first is a subbytes operation of the entire input
    out = populate_matrix(SubWord(mat_to_list(inp), sbox))
    #next is shift rows operation
    #print("before\n",out)
    out = shift_rows(out)
    #print("after\n",out)
    #next is mix columns for every round except last round
    if roundnum !=13:
        out = mix_columns(out)
    #then the roundkey is added
    out = populate_matrix(xor_list(mat_to_list(out),mat_to_list(roundkey)))
    
    return out

def AES__round_decryption(inp,roundkey,isbox,roundnum):
    #first is inverse shift rows
    out = inv_shift_rows(inp)
    #next is inverse sub bytes
    out = populate_matrix(SubWord(mat_to_list(out), isbox))
    #then add the roundkey
    out = populate_matrix(xor_list(mat_to_list(out),mat_to_list(roundkey)))
    #next is inverse mix columns for every round except last round
    if roundnum !=0:
        out = inv_mix_columns(out)
        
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


def AES_Encrypt(inspect_mode, plaintext, iv, key, sbox_array):
    #in inspect mode only one block of plaintext will be encrypted, 128 bits
    #the key length is still 256 bits for 256-AES encryption
    #the return type includes a states list after every round of encryption
    #as well as an output ciphertext
    if(inspect_mode):
        States = []
        Ciphertext = ''
        #first prepare the blocks for encryption
        plaintext_block = prepare_blocks(plaintext)
        #input is ready now get the words ready using key expansion
        subkey = key_expansion(key,sbox_array)
        #the subkeys are generated and the plaintext is ready
        iv = prepare_plaintext(iv)
        #chain blocking involves xoring the first plaintext block with the
        #initialisation vector before encryption
        plaintext_block[0] = populate_matrix(xor_list(mat_to_list(plaintext_block[0]),iv))
        #for encryption the plaintext block has to be xored with subkey[0]
        #before the rounds begin
        rinput = populate_matrix(xor_list(mat_to_list(plaintext_block[0]),mat_to_list(subkey[0])))
        #now do 14 rounds of encryption
        for i in range(14):
            rinput = AES__round_encryption(rinput,subkey[i+1],sbox_array,i)
            if i != 13:
                States.append(populate_matrix(hex_to_out(mat_to_list(rinput))))
            elif i == 13:
                Ciphertext = hex_to_asc(mat_to_list(rinput))
                
        return States,Ciphertext
    #normal encryption takes place here that accounts for multiple blocks
    elif(not inspect_mode):
        if type(plaintext)==str:
            Ciphertext = []
            #first prepare the blocks for encryption
            plaintext_block = prepare_blocks(plaintext)
            #input is ready now get the words ready using key expansion
            subkey = key_expansion(key,sbox_array)
            #the subkeys are generated and the plaintext is ready
            iv = prepare_plaintext(iv)
            #for encryption the plaintext block has to be xored with subkey[0]
            #before the rounds begin
            for index in range(len(plaintext_block)):
                #xor with iv
                plaintext_block[index] = populate_matrix(xor_list(mat_to_list(plaintext_block[index]),iv))
                #xor with round 0 subkey
                rinput = populate_matrix(xor_list(mat_to_list(plaintext_block[index]),mat_to_list(subkey[0])))
                #now do 14 rounds of encryption
                for i in range(14):
                    rinput = AES__round_encryption(rinput,subkey[i+1],sbox_array,i)
                    if i == 13:
                        #add the encrypted cipher text and update the initialisation vector
                        Ciphertext.extend(mat_to_list(rinput))
                        iv = mat_to_list(rinput)
            return hex_to_asc(Ciphertext)
        
        elif type(plaintext) == np.ndarray:
            #split the image into 3 layers
            b, g, r    = plaintext[:, :, 0], plaintext[:, :, 1], plaintext[:, :, 2] # For RGB image
            #next prepare the plaintext by converting the pixels to hex values
            height = len(b)
            width = len(b[0])
            #aes only does 128 bit encryption so if there is a remaining amount
            #of plaintext, remove it from the image for seperate encryption
            #seperate encryption simply does an xor of the remainder with the
            #pixel value
            b = prepare_image(b)
            g = prepare_image(g)
            r = prepare_image(r)
            
            #calculate the remainder and encrypt it sperately and remove it
            #from the image layer, it will be added at the end
            remainder = (height*width)%16
            if  remainder != 0:
                brem = encrypt_remainder(b[-remainder:],remainder)
                grem = encrypt_remainder(g[-remainder:],remainder)
                rrem = encrypt_remainder(r[-remainder:],remainder)    
                del b[-remainder:]
                del g[-remainder:]
                del r[-remainder:]
            
            #encrypt b, g, r
            bcipher = []
            gcipher = []
            rcipher = []
            #each layer needs a seperate copy of the initialisation vector
            iv = prepare_plaintext(iv)
            biv = iv
            giv = iv
            riv = iv
            
            #first prepare the blocks for encryption
            b_block = prepare_blocks(b)
            g_block = prepare_blocks(g)
            r_block = prepare_blocks(r)
            
            #input is ready now get the words ready using key expansion
            subkey = key_expansion(key,sbox_array)
            #the subkeys are generated and the plaintext is ready
            
            #for encryption the plaintext block has to be xored with subkey[0]
            #before the rounds begin
            for index in range(len(b_block)):
                #xor with iv
                b_block[index] = populate_matrix(xor_list(mat_to_list(b_block[index]),biv))
                g_block[index] = populate_matrix(xor_list(mat_to_list(g_block[index]),giv))
                r_block[index] = populate_matrix(xor_list(mat_to_list(r_block[index]),riv))
                #xor with round 0 subkey
                tempb = populate_matrix(xor_list(mat_to_list(b_block[index]),mat_to_list(subkey[0])))
                tempg = populate_matrix(xor_list(mat_to_list(g_block[index]),mat_to_list(subkey[0])))
                tempr = populate_matrix(xor_list(mat_to_list(r_block[index]),mat_to_list(subkey[0])))
                #now do 14 rounds of encryption
                for i in range(14):
                    tempb = AES__round_encryption(tempb,subkey[i+1],sbox_array,i)
                    tempg = AES__round_encryption(tempg,subkey[i+1],sbox_array,i)
                    tempr = AES__round_encryption(tempr,subkey[i+1],sbox_array,i)
                    if i == 13:
                        #add the encrypted cipher text and update the initialisation vector
                        bcipher.extend(mat_to_list(tempb))
                        biv = mat_to_list(tempb)
                        gcipher.extend(mat_to_list(tempg))
                        giv = mat_to_list(tempg)
                        rcipher.extend(mat_to_list(tempr))
                        riv = mat_to_list(tempr)
            
            #now extend each layer by the remaining encryption if there is any
            if remainder !=0:
                bcipher.extend(brem)
                gcipher.extend(grem)
                rcipher.extend(rrem)
            
            #now convert all the hex values back to pixel values
            bcipher = hex_to_pixels(bcipher)
            gcipher = hex_to_pixels(gcipher)
            rcipher = hex_to_pixels(rcipher)
            
            #then put the image back in its original shape
            encrypted_image = build_image(bcipher,gcipher,rcipher,height,width)
            
            return encrypted_image

def AES_Decrypt(inspect_mode, ciphertext, iv, key, inv_sbox_array):
    #in inspect mode only one block of ciphertext will be decrypted, 128 bits
    #the key length is still 256 bits for 256-AES encryption
    #the return type includes a states list after every round of decryption
    #as well as an output plaintext
    if(inspect_mode):
        States = []
        Plaintext = ''
        #first prepare the blocks for decryption
        ciphertext_block = prepare_blocks(ciphertext)
        #input is ready now get the words ready using key expansion
        subkey = key_expansion(key,sbox_array)
        #the subkeys are generated and the ciphertext blocks are ready
        iv = prepare_plaintext(iv)
        #for decryption, first add the roundkey
        rinput = populate_matrix(xor_list(mat_to_list(ciphertext_block[0]),mat_to_list(subkey[14])))
        #now do 14 rounds of decryption using subkeys in reverse order
        for i in range(13,-1,-1):
            rinput = AES__round_decryption(rinput,subkey[i],inv_sbox_array,i)
            if i != 0:
                States.append(populate_matrix(hex_to_out(mat_to_list(rinput))))
            elif i == 0:
                Plaintext = xor_list(mat_to_list(rinput),iv)
                Plaintext = hex_to_asc(Plaintext)
                
        return States,Plaintext
    #normal encryption takes place here
    elif(not inspect_mode):
        if type(ciphertext)==str:
            Plaintext = []
            #first prepare the blocks for decryption
            ciphertext_block = prepare_blocks(ciphertext)
            #input is ready now get the words ready using key expansion
            subkey = key_expansion(key,sbox_array)
            #the subkeys are generated and the plaintext is ready
            iv = prepare_plaintext(iv)
            #for decryption, first add the roundkey
            #before the rounds begin
            for index in range(len(ciphertext_block)):
                #xor with roundkey 14
                temp = populate_matrix(xor_list(mat_to_list(ciphertext_block[index]),mat_to_list(subkey[14])))
                #now do 14 rounds of encryption
                for i in range(13,-1,-1):
                    temp = AES__round_decryption(temp,subkey[i],inv_sbox_array,i)
                    if i == 0:
                        Plaintext.extend(xor_list(mat_to_list(temp),iv))
                        iv = mat_to_list(ciphertext_block[index])
                                        
            return hex_to_asc(Plaintext)
        
        elif type(ciphertext) == np.ndarray:
            #split the image into 3 layers
            b, g, r    = ciphertext[:, :, 0], ciphertext[:, :, 1], ciphertext[:, :, 2] # For RGB image
            #next prepare the plaintext by converting the pixels to hex values
            height = len(b)
            width = len(b[0])
            #aes only does 128 bit decryption so if there is a remaining amount
            #of ciphertext, remove it from the image for seperate encryption
            #seperate encryption simply does an xor of the remainder with the
            #pixel value
            b = prepare_image(b)
            g = prepare_image(g)
            r = prepare_image(r)
            
            #calculate the remainder and encrypt it seperately and remove it
            #from the image layer, it will be added at the end
            remainder = (height*width)%16
            if  remainder != 0:
                #running through the encrypt function again will produce the
                #original output since it is only xor with the same value
                brem = encrypt_remainder(b[-remainder:],remainder)
                grem = encrypt_remainder(g[-remainder:],remainder)
                rrem = encrypt_remainder(r[-remainder:],remainder)    
                del b[-remainder:]
                del g[-remainder:]
                del r[-remainder:]
            
            #decrypt b, g, r
            bcipher = []
            gcipher = []
            rcipher = []
            #each layer needs a seperate copy of the initialisation vector
            iv = prepare_plaintext(iv)
            biv = iv
            giv = iv
            riv = iv
            
            #first prepare the blocks for encryption
            b_block = prepare_blocks(b)
            g_block = prepare_blocks(g)
            r_block = prepare_blocks(r)
            
            #input is ready now get the words ready using key expansion
            subkey = key_expansion(key,sbox_array)
            #the subkeys are generated and the ciphertext is ready
            
            #for decryption, first add the roundkey
            #before the rounds begin
            for index in range(len(b_block)):
                #xor with roundkey 14
                tempb = populate_matrix(xor_list(mat_to_list(b_block[index]),mat_to_list(subkey[14])))
                tempg = populate_matrix(xor_list(mat_to_list(g_block[index]),mat_to_list(subkey[14])))
                tempr = populate_matrix(xor_list(mat_to_list(r_block[index]),mat_to_list(subkey[14])))
                #now do 14 rounds of decryption
                for i in range(13,-1,-1):
                    tempb = AES__round_decryption(tempb,subkey[i],inv_sbox_array,i)
                    tempg = AES__round_decryption(tempg,subkey[i],inv_sbox_array,i)
                    tempr = AES__round_decryption(tempr,subkey[i],inv_sbox_array,i)
                    if i == 0:
                        bcipher.extend(xor_list(mat_to_list(tempb),biv))
                        biv = mat_to_list(b_block[index])
                        gcipher.extend(xor_list(mat_to_list(tempg),giv))
                        giv = mat_to_list(g_block[index])
                        rcipher.extend(xor_list(mat_to_list(tempr),riv))
                        riv = mat_to_list(r_block[index])
            
            #now extend each layer by the remaining encryption if there is any
            if remainder !=0:
                bcipher.extend(brem)
                gcipher.extend(grem)
                rcipher.extend(rrem)
            
            #now convert all the hex values back to pixel values
            bcipher = hex_to_pixels(bcipher)
            gcipher = hex_to_pixels(gcipher)
            rcipher = hex_to_pixels(rcipher)
            
            #then put the image back in its original shape
            decrypted_image = build_image(bcipher,gcipher,rcipher,height,width)
            
            return decrypted_image

#DES
# loading the given parameters
perm_choice1 = np.load("DES_Permutation_Choice1.npy")
perm_choice2 = np.load("DES_Permutation_Choice2.npy")
inv_init_perm = np.load("DES_Inverse_Initial_Permutation.npy")
shifts = np.load("DES_Round_Shifts.npy")

'''
DES  encryption function. This function performs all the 16 rounds of DES
using the given plaintext and key input numpy arrays that have been converted 
into rows of 64-bits. The permutations(initial or inverse) of each of the keys are also 
passed into the function. The flag indicates whether an initial or inverse permutation
was passed in. flag = 0(initial); flag = 1(inverse initial permutation)
'''
def encrypt(plaintext,key,perm,flag):
    global init_perm
    global perm_choice1
    global perm_choice2
    global shifts
    global inv_init_perm
    
    # assign permutation based on what was passed
    if flag == 0:
        ip = perm
        inv_p = inv_init_perm
    elif flag == 1:
        ip = init_perm
        inv_p = perm
    
    cipher_matrix = []
    
    # plaintext initial permutation setup
    for row in range(plaintext.shape[0]):
        cipher_matrix.append([bit for _,bit in sorted(zip(ip,plaintext[row,:]))]) 
        
    cipher_matrix = np.array(cipher_matrix).reshape(plaintext.shape)
    
    # key permuted choice 1 setup
    key = np.array([bit for pc1,bit in sorted(zip(perm_choice1,key))])
    
    # stepping through all rounds of DES using permuted plaintext halves and key    
    rounds = 16

    # covering all the 64-bit blocks in plaintext in each round
    for row in range(plaintext.shape[0]):
        LE = cipher_matrix[row,:32] # left half of plaintext
        RE = cipher_matrix[row,32:] # right half of plaintext
        round_out = []              # stores outputs of all 16 rounds
        for round in range(1,rounds+1):
            # left circular shift
            # roll initial key according to cumulative sum of defined shifts
            K = np.roll(key,-np.sum(shifts[:round]))
            
            # permuted choice 2
            subkey = np.array([bit for pc2,bit in sorted(zip(perm_choice2,K))])
            temp = RE
            F = np.bitwise_xor(RE,subkey[:32])
            RE = np.bitwise_xor(F,LE)
            LE = temp
            # converting the result of each round to hex
            result = hex(int("".join(list(str(i) for i in np.concatenate((LE,RE)))),2))[2:].zfill(16).upper()
            round_out.append(result)
         
        # swapping left and right halves + inverse permutation   
        swapped = np.concatenate((RE,LE))
        inverse_init = np.array([bit for p,bit in sorted(zip(inv_p,swapped))])
        cipher_matrix[row,:] = inverse_init

    return cipher_matrix,round_out


'''
The decrypt function performs one decryption iteration of DES.
The ciphertext and key are assumed to be in the form of 64-bit
blocks(numpy arrays). The function also receives the initial or
initial permutation order which are distinguished using the flag
flag=0(initial); flag=1(inverse initial permutation)
'''
def decrypt(ciphertext,key,perm,flag):
    global init_perm
    global perm_choice1
    global perm_choice2
    global shifts
    global inv_init_perm
    
    # assign permutation based on what was passed
    if flag == 0:
        ip = perm
        inv_p = inv_init_perm
    elif flag == 1:
        ip = init_perm
        inv_p = perm
    
    plain_matrix = []
    # plaintext initial permutation setup
    for row in range(ciphertext.shape[0]):
        plain_matrix.append([bit for _,bit in sorted(zip(ip,ciphertext[row,:]))]) 
        
    plain_matrix = np.array(plain_matrix).reshape(ciphertext.shape)
    
    # key permuted choice 1 setup
    key = np.array([bit for pc1,bit in sorted(zip(perm_choice1,key))])
    
    # stepping through all rounds of DES using permuted plaintext halves and key    
    rounds = 16
    
    # covering all the 64-bit blocks in plaintext in each round
    for row in range(ciphertext.shape[0]):
        LD = plain_matrix[row,:32] # left half of ciphertext
        RD = plain_matrix[row,32:] # right half of ciphertext
        round_out = []             # stores outputs of all 16 rounds
        for round in range(rounds,0,-1):
            # left circular shift
            # roll initial key according to cumulative sum of defined shifts
            K = np.roll(key,-np.sum(shifts[:round]))
            
            # permuted choice 2
            subkey = np.array([bit for pc2,bit in sorted(zip(perm_choice2,K))])
            temp = RD
            F = np.bitwise_xor(RD,subkey[:32])
            RD = np.bitwise_xor(F,LD)
            LD = temp
            # converting the round output to a hex string before storage
            result = hex(int("".join(list(str(i) for i in np.concatenate((LD,RD)))),2))[2:].zfill(16).upper()
            round_out.append(result)
            
        # swapping left and right halves + inverse initial permutation
        swapped = np.concatenate((RD,LD))
        inverse_init = np.array([bit for p,bit in sorted(zip(inv_p,swapped))])
        plain_matrix[row,:] = inverse_init

    return plain_matrix,round_out 


''' TDEA_Encrypt performs 3DES encryption with the help of the encrypt
and decrypt functions.
Arguments:
- inspect_mode: Boolean that determines whether a dictionary or ciphertext will
be returned from the function
- plaintext: string or ndarrray which will be encrypted
- key1-key3: keys use in 3DES encryption(strings)
- ip: Initial permutation passed into the function
'''
def TDEA_Encrypt(inspect_mode,plaintext,key1,key2,key3,ip):
    global original_image_size # will store image shape for later use
    
    # variable used to distinguish text from images
    input_type = type(plaintext)
    
    # get plaintext and keys in required form 
    # converting each character into binary string of length 8(8x8 = 64bits)
    key1 = "".join([bin(ord(i))[2:].zfill(8) for i in key1])
    key2 = "".join([bin(ord(i))[2:].zfill(8) for i in key2])
    key3 = "".join([bin(ord(i))[2:].zfill(8) for i in key3])
    
    # converting each key to a numpy array of 64 bits
    key1 = np.array([int(i) for i in key1])
    key2 = np.array([int(i) for i in key2])
    key3 = np.array([int(i) for i in key3])
    
    # capturing original image shape
    # converting array to list for further processing
    if input_type == np.ndarray:
        original_image_size = plaintext.shape
        plaintext = list(plaintext.flatten())
    
    # converting plain text to blocks of 64-bits
    # pad plaintext if it cannot be grouped into 64-bit blocks
    remainder = (len(plaintext)*8) % 64
        
    # calculating the number of padding values required(each = 8-bits)
    # padding Xs(strings) or 0 pixels(images)
    if remainder > 0:
        difference = (64 - remainder)//8
        if input_type == str:
            plaintext += "x"*difference
        elif input_type == np.ndarray:
            for i in range(difference):
                plaintext.append(0)
        
    # representing plaintext 64-bit blocks as numpy array with 64 columns
    if input_type == str:
        plaintext = "".join([bin(ord(i))[2:].zfill(8) for i in plaintext])
        
    elif input_type == np.ndarray:
        plaintext = "".join([bin(i)[2:].zfill(8) for i in plaintext])
        
    plaintext = np.array([int(i) for i in plaintext]).reshape(-1,64)
    
    # performing tripple DES encryption
    # C = E(K3,D(K2,E(K1,P)))
    # 0 = initial permutation sent
    E1,DES1 = encrypt(plaintext,key1,ip,0)
    D,DES2 = decrypt(E1,key2,ip,0)
    E2,DES3 = encrypt(D,key3,ip,0)
    
    # converting final result to string/image
    flattened_result = E2.flatten().astype(str)
    cipher_list = ["".join(list(flattened_result[i:i+8])) for i in range(0,flattened_result.size,8)]
    ciphertext = ""
    
    if input_type == str:
        # converting result to string
        cipher_list = [chr(int(i,2)) for i in cipher_list]
        ciphertext = "".join(cipher_list)
    elif input_type == np.ndarray:
        cipher_list = [int(i,2) for i in cipher_list]
        # removing padding to recover original image size
        remove = len(cipher_list) - original_image_size[0]*original_image_size[1]*original_image_size[2]
        
        for i in range(remove):
            cipher_list.pop()
            
        ciphertext = np.array(cipher_list).astype(np.uint8).reshape(original_image_size)
    
    if not inspect_mode:
        return ciphertext
    else:
        return {"DES1_Outputs":DES1,"DES2_Outputs":DES2,\
            "DES3_Outputs": DES3,"Ciphertext":ciphertext}
    
    
'''TDEA_Decrypt performs 3DES decryption with the help of the encrypt
and decrypt functions. Arguments:
Arguments:
- inspect_mode: Boolean that determines whether a dictionary or ciphertext will
be returned from the function
- ciphertext: string or ndarrray which will be decrypted
- key1-key3: keys use in 3DES encryption(strings)
- inv_ip: Inverse Initial permutation passed into the function
'''
def TDEA_Decrypt(inspect_mode, ciphertext,key1,key2,key3,inv_ip):
    # variable used to separate text from images
    input_type = type(ciphertext)
    
    # get plaintext and keys in required form 
    # converting each character into binary string of length 8(8x8 = 64bits)
    key1 = "".join([bin(ord(i))[2:].zfill(8) for i in key1])
    key2 = "".join([bin(ord(i))[2:].zfill(8) for i in key2])
    key3 = "".join([bin(ord(i))[2:].zfill(8) for i in key3])
    
    # converting each key to a numpy array of 64 bits
    key1 = np.array([int(i) for i in key1])
    key2 = np.array([int(i) for i in key2])
    key3 = np.array([int(i) for i in key3])
    
    # converting array to list for further processing
    if input_type == np.ndarray:
        ciphertext = list(ciphertext.flatten())
    
    # converting plain text to blocks of 64-bits
    # pad plaintext if it cannot be grouped into 64-bit blocks
    remainder = (len(ciphertext)*8) % 64
    
    # calculating the number of padding values required(each = 8-bits)
    # padding Xs or 0 pixels
    if remainder > 0:
        difference = (64 - remainder)//8
        if input_type == str:
            ciphertext += "x"*difference
        elif input_type == np.ndarray:
            for i in range(difference):
                ciphertext.append(0)
        
    # representing plaintext 64-bit blocks as numpy array with 64 columns
    if input_type == str:   
        ciphertext = "".join([bin(ord(i))[2:].zfill(8) for i in ciphertext])
    elif input_type == np.ndarray:
        ciphertext = "".join([bin(i)[2:].zfill(8) for i in ciphertext])
        
    ciphertext = np.array([int(i) for i in ciphertext]).reshape(-1,64)
    
    # performing tripple DES encryption
    # P = D(K1,E(K2,D(K3,C)))
    # 1 = inverse permutation sent
    D1,DES1 = decrypt(ciphertext,key3,inv_ip,1)
    E,DES2 = encrypt(D1,key2,inv_ip,1)
    D2,DES3 = decrypt(E,key1,inv_ip,1)
    
    # converting result to string/image
    flattened_result = D2.flatten().astype(str)
    plain_list = ["".join(list(flattened_result[i:i+8])) for i in range(0,flattened_result.size,8)]
    
    if input_type == str:
        plain_list = [chr(int(i,2)) for i in plain_list]
        plaintext = "".join(plain_list)
    elif input_type == np.ndarray:
        plain_list = [int(i,2) for i in plain_list]
        
        # removing padding to restore image in correct size
        remove = len(plain_list) - original_image_size[0]*original_image_size[1]*original_image_size[2]
    
        for _ in range(remove):
            plain_list.pop()

        plaintext = np.array(plain_list).astype(np.uint8).reshape(original_image_size)
    
    if not inspect_mode:
        return plaintext
    else:
        return {"DES1_Outputs":DES1,"DES2_Outputs":DES2,\
            "DES3_Outputs":DES3,"Ciphertext":plaintext}




#RC4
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




#must be 16 bytes for AES
def set_iv(iv):
    print("iv: ",iv)
    return iv

#any length, but corresponding inspect_mode
def set_pt(pt):
    print("plaintext: ",pt)
    return pt

#256 bit key
def set_key(key):
    print("key: ",key)
    return key

def set_inspect_mode(im):
    print("inspect_mode: ",im)
    return im

def printStates(S):
    print("\nStates:\n")
    for i in range(len(S)):
        print("Round ",i+1,"\n",S[i])

#test code
if __name__ == "__main__":
    import time
    print("###############################################################")
    print("Testing AES")
    print("###############################################################")
    
    print("###############################################################")
    print("\ntesting encryption: 1 plaintext block\n")
    print("###############################################################")
    
    plaintext = set_pt('0123456789')
    iv = set_iv('xuyojjhdxjyrkutd')
    key = set_key('0f1571c947d9e8590cb7add6af7f6798')
    inspect_mode = set_inspect_mode(True)
    
    EStates,encrypted16 = AES_Encrypt(inspect_mode,plaintext,iv,key,sbox_array)
    print("###############################################################")
    print("Results")
    print("###############################################################")
    
    #printStates(EStates)
    print("\nEncrypted text: ",encrypted16)
    
    print("###############################################################")
    print("\ntesting decryption: 1 plaintext block\n")
    print("###############################################################")
    
    print("ciphertext: ",encrypted16)
    iv = set_iv('xuyojjhdxjyrkutd')
    key = set_key('0f1571c947d9e8590cb7add6af7f6798')
    inspect_mode = set_inspect_mode(True)
    
    DStates,decrypted16 = AES_Decrypt(inspect_mode, encrypted16, iv, key, inv_sbox_array)
    print("###############################################################")
    print("Results")
    print("###############################################################")
    
    #printStates(DStates)
    print("\nDecrypted text: ",decrypted16)
    
    print("###############################################################")
    print("\ntesting encryption: multiple plaintext blocks\n")
    print("###############################################################")
    
    plaintext = set_pt('0123456789abcdeffedcba9876')
    iv = set_iv('xuyojjhdxjyrkutd')
    key = set_key('0f1571c947d9e8590cb7add6af7f6798')
    inspect_mode = set_inspect_mode(False)

    encryptedaes = AES_Encrypt(inspect_mode,plaintext,iv,key,sbox_array)
    print("###############################################################")
    print("Results")
    print("###############################################################")
    
    print("\nEncrypted text: ",encryptedaes)
    
    print("###############################################################")
    print("\ntesting decryption: multiple plaintext blocks\n")
    print("###############################################################")
    
    print("ciphertext: ",encryptedaes)
    iv = set_iv('xuyojjhdxjyrkutd')
    key = set_key('0f1571c947d9e8590cb7add6af7f6798')
    inspect_mode = set_inspect_mode(False)
    
    
    decryptedaes = AES_Decrypt(inspect_mode, encryptedaes, iv, key, inv_sbox_array)
    print("###############################################################")
    print("Results")
    print("###############################################################")
    
    print("\nDecrypted text: ",decryptedaes)
    
    
# =============================================================================
#     print("###############################################################")
#     print("\ntesting image encryption and decryption: image A\n")
#     print("###############################################################")
#     
#     #image encryption here
#     iv = set_iv('xuyojjhdxjyrkutd')
#     key = set_key('0f1571c947d9e8590cb7add6af7f6798')
#     inspect_mode = set_inspect_mode(False)
#     
# # =============================================================================
# #     Image.open("images/A.png").show()
# # =============================================================================
#     imageFile = np.asarray(Image.open("images/A.jpg").convert('RGB'))
#     
#     start_time = time.time()
#     encrypted_image = AES_Encrypt(inspect_mode, imageFile, iv, key, sbox_array)
#     print("--- %s seconds ---" % (time.time() - start_time))
#     #display and save purposes
#     c_image = Image.fromarray(encrypted_image, 'RGB')    
#     c_image.save('images/A_encr.jpg')
# # =============================================================================
# #     c_image.show()
# # =============================================================================
#     
#     #image decryption here
#     decrypted_image = AES_Decrypt(inspect_mode, encrypted_image, iv, key, inv_sbox_array)
#     
#     #display and save purposes
#     d_image = Image.fromarray(decrypted_image, 'RGB')    
#     d_image.save('images/A_decr.jpg')
# # =============================================================================
# #     d_image.show()
# # =============================================================================
# =============================================================================
    
    print("###############################################################")
    print("Testing 3DES")
    print("###############################################################")
    print("###############################################################")
    print("\ntesting text encryption\n")
    print("###############################################################")
    
    key1 = "keykeyyy" # can be changed to any 8 character string
    key2 = "anotherk" # can be changed to any 8 character string
    key3 = "triplede" # can be changed to any 8 character string
    
    
    # plaintext can be image or string
    # string
    plaintext = "HERE IS somtexxt bro'''"
    inspect_mode = False

    init_perm = np.load("DES_Initial_Permutation.npy")
    
    # encryption
    ciphertext = TDEA_Encrypt(inspect_mode,plaintext,key1,key2,key3,init_perm)
    
    # decryption
    '''if inspect_mode=True,dictionary is returned so use ciphertext["Ciphertext"] to access
    ciphertext otherwise "ciphertext" should be use as normal variable.
    ''' 
    D = TDEA_Decrypt(inspect_mode,ciphertext,key1,key2,key3,inv_init_perm)
    
    # saving decrypted image
    # decrypted_image = Image.fromarray(D,'RGB')
    # decrypted_image.save("Decrypted_3DES_Image2.png")
    
    # printing everything that was returned
    # decrypted text might have Xs due to padding
    print(f"plaintext: {plaintext}")
    print(f"cipher: {ciphertext}")
    print(f"Decryption:{D}")
    
# =============================================================================
#     print("###############################################################")
#     print("\ntesting image encryption and decryption: image B\n")
#     print("###############################################################")
#     # image
#     imageFile = np.asarray(Image.open("images/B.jpg").convert('RGB'))
#     # encryption
#     start_time = time.time()
#     ciphertext = TDEA_Encrypt(inspect_mode,imageFile,key1,key2,key3,init_perm)
#     print("--- %s seconds ---" % (time.time() - start_time))
#     # saving encrypted image
#     encrypted_image = Image.fromarray(ciphertext,'RGB')
#     encrypted_image.save("images/B_encr.jpg")
#     
#     D = TDEA_Decrypt(inspect_mode,ciphertext,key1,key2,key3,inv_init_perm)
#     
#     # saving decrypted image
#     decrypted_image = Image.fromarray(D,'RGB')
#     decrypted_image.save("images/B_decr.jpg")
# =============================================================================
    
    
    print("###############################################################")
    print("Testing RC4")
    print("###############################################################")
    
    print("###############################################################")
    print("\ntesting text encryption\n")
    print("###############################################################")
    #state array S
    plaintext = set_pt('hello world')
    key = set_key('0f1571c947d9e8590cb7add6af7f6798')
    inspect_mode = set_inspect_mode(True)
    
    sTable,cipher = RC4_Encrypt(inspect_mode, plaintext, key)
    print("###############################################################")
    print("Results")
    print("###############################################################")
    
    #print("sTable: \n",sTable)
    print("\nEncrypted text: ",cipher)
    
# =============================================================================
#     print("###############################################################")
#     print("\ntesting image encryption and decryption: image C\n")
#     print("###############################################################")
#     
#     key = set_key('0f1571c947d9e8590cb7add6af7f6798')
#     inspect_mode = set_inspect_mode(False)
#     
# # =============================================================================
# #     Image.open("images/C.png").show()
# # =============================================================================
#     
#     imageFile = np.asarray(Image.open("images/C.jpg").convert('RGB'))
#     start_time = time.time()
#     encrypted_image = RC4_Encrypt(inspect_mode, imageFile, key)
#     print("--- %s seconds ---" % (time.time() - start_time))
#     
#     #display and save purposes
#     c_image = Image.fromarray(encrypted_image, 'RGB')    
#     c_image.save('images/C_encr.jpg')
# # =============================================================================
# #     c_image.show()
# # =============================================================================
#     
#     #image decryption here
#     decrypted_image = RC4_Decrypt(inspect_mode, encrypted_image, key)
#     
#     #display and save purposes
#     d_image = Image.fromarray(decrypted_image, 'RGB')    
#     d_image.save('images/C_decr.jpg')
# # =============================================================================
# #     d_image.show()
# # =============================================================================
# =============================================================================
    
    