AES_Encrypt(inspect_mode, plaintext, iv, key, sbox_array):
    if inspect_mode  is True encrypt 1 plaintext string block:
        prepare plaintext block:
            convert plaintext to hex
            if length of plaintext < 16 then pad
            blocks = array of size 4x4 matrices
        
        generate round keys()
                    
        encryption for single plaintext block:
            xor plaintext block with iv
            temp = xor plaintext block with roundkey[0]
            for 14 rounds:
                perform a round encryption:
                    perform word substitution on temp
                    perform shift rows operation
                    if the round !=14:
                        perform mix columns operation 
                    add the roundkey by using xor operation
                if round !=14:
                    add the round output to a States list
                else:
                    add the round output to the Cipher output
            return States,Cipher output
    
    else if inspect_mode is False encrypt multiple blocks:
        if plaintext is string:
            perform single block encryption for each block
            update the iv with block cipher value
            return Cipher output
        
        else if plaintext is ndarray:
            split plaintext into R G and B layers
            convert pixels to hex values
            if height*width != multiple of 16:
                perform seperate encryption on remaining pixels
            convert layers blocks
            perform single block encryption for each block
            update iv with block cipher value
            add the remainder pixels to output
            convert hex output back to pixels
            rebuild image into original shape
            return encrypted image