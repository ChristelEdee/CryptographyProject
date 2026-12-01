from pycipher import Autokey

def polyalphabetic_encipher(message, key):
    encrypted_message = Autokey(key).encipher(message)
    return encrypted_message

def polyalphabetic_decipher(message, key):
    decrypted_message = Autokey(key).decipher(message)
    return decrypted_message