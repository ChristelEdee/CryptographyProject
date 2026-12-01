from pycipher import Vigenere   # the classic polyalphabetic cipher
from pycipher import Autokey
from pycipher import Beaufort
from pycipher import Porta

def polyalphabetic_encipher(message, key):
    encrypted_message = Vigenere(key).encipher(message)
    return encrypted_message

def polyalphabetic_decipher(message, key):
    decrypted_message = Vigenere(key).decipher(message)
    return decrypted_message

