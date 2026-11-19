## A shift cipher (or Caesar cipher) is a substitution cipher where each letter in the plaintext is shifted by a fixed
# number of positions in the alphabet. Below are steps and code examples to implement this in Python.
def shift_cipher(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            encrypted_text += chr((ord(char) - start + shift) % 26 + start)
        else:
            encrypted_text += char # Non-alphabetic characters remain unchanged

    return encrypted_text

## Decrypting the shift cipher would just require to use the negative of a shift value
def shift_decipher(text, shift):
    return shift_cipher(text, -shift)