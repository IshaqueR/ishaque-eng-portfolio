# Playfair Cipher Image Encryption

This project implements the Playfair cipher algorithm for both text and image encryption. The Playfair cipher is a digraph substitution cipher that encrypts pairs of letters, providing a more secure method than simple monoalphabetic ciphers.

## Purpose

The purpose of this project is to demonstrate the implementation of the Playfair cipher algorithm, showcasing its ability to encrypt and decrypt both textual messages and image data. This project serves as an educational tool for understanding cryptographic techniques and their applications.

## Features

- **Text Encryption and Decryption**: Encrypts and decrypts messages using a keyword to generate the encryption matrix.
- **Image Encryption and Decryption**: Encrypts and decrypts images by treating pixel values as characters, allowing for secure image transmission.
- **Matrix Generation**: Generates a 5x5 matrix for text and a 16x16 matrix for images based on the provided keyword.

## Usage

1. **Setup**: Ensure you have Python installed along with the required libraries. You can install the necessary libraries using pip:

   ```
   pip install numpy pillow
   ```

2. **Running the Code**: 
   - To encrypt a text message, call the `Playfair_Encrypt` function with the desired keyword and plaintext.
   - To decrypt a message, use the `Playfair_Decrypt` function with the ciphertext and the same keyword.
   - For image encryption, load an image using the Pillow library, convert it to a NumPy array, and pass it to the `Playfair_Encrypt` function.

3. **Example**:
   ```python
   from PIL import Image
   import numpy as np
   from CODE.Playfair_Cipher import Playfair_Encrypt, Playfair_Decrypt

   # Example usage
   key = "lizard"
   plaintext = "meet me at noon"
   encrypted_text = Playfair_Encrypt(key, plaintext)
   decrypted_text = Playfair_Decrypt(key, encrypted_text)

   image = Image.open("test_image.jpeg")
   encrypted_image = Playfair_Encrypt(key, np.array(image))
   decrypted_image = Playfair_Decrypt(key, encrypted_image)
   ```

## Dependencies

- Python 3.x
- NumPy
- Pillow

## Conclusion

This project provides a comprehensive implementation of the Playfair cipher, demonstrating its application in both text and image encryption. It serves as a valuable resource for anyone interested in cryptography and secure communication methods.