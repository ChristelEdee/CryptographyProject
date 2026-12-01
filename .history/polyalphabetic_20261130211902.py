from pycipher import Vigenere   # the classic polyalphabetic cipher
from pycipher import Autokey
from pycipher import Beaufort
from pycipher import Porta

encrypted_message = Autokey(key).encipher(message)
decrypted_message = Autokey(key).decipher(message)