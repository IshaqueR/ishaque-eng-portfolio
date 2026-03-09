import numpy as np
import copy
from PIL import Image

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
     
     
if __name__ == "__main__":
    key1 = "keykeyyy" # can be changed to any 8 character string
    key2 = "anotherk" # can be changed to any 8 character string
    key3 = "triplede" # can be changed to any 8 character string
    
    # plaintext can be image or string
    # string
    plaintext = "HERE IS somtexxt bro'''"
    # image 
    # plaintext = np.asarray(Image.open("Image2.png").convert('RGB'))
    
    inspect_mode = False
    init_perm = np.load("DES_Initial_Permutation.npy")
    
    # encryption
    ciphertext = TDEA_Encrypt(inspect_mode,plaintext,key1,key2,key3,init_perm)
    
    # saving encrypted image
    # encrypted_image = Image.fromarray(ciphertext,'RGB')
    # encrypted_image.save("3DES_encrypted_image2.png")
    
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