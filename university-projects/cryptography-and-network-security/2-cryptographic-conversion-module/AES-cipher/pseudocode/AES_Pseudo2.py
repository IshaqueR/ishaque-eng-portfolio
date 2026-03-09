generate roundkeys:
    roundkey[0] = create matrix of first 16 bytes of key
    roundkey[1] = create matrix of last 16 bytes of key
    for roundkey[2] to roundkey[14]:
        perform key expansion (roundkey[i-2], roundkey[i-1]):
            if the round number is even:
                set temp = last column of roundkey[i-1]
                perform word rotation on temp
                perform word substitution on temp
                perform xor on temp with a round constant:
                    round constants are predefined
            else if round number is odd:
                set temp = last column of roundkey[i-1]
                perform word substitution on it
                for column1 to column4 of roundkey[i-2]
                    next temp is xor of temp with columns
            new roundkey[i] is the new 4 temp values