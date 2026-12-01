ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def make_cypher(key):
    # Build the scrambled alphabet: key letters first (no repeats), then the rest
    cipher = ""
    for letter in key.upper() + ALPHABET[::-1]: # :: -1 makes it go backwards, so the rest of the alphabet is added in reverse order
        if letter in ALPHABET and letter not in cipher:
            cipher += letter
    return cipher


def special_key_encipher(message, key):
    # Swap each letter for the one in the same position in the scrambled alphabet
    cipher = make_cypher(key)
    encrypted_message = ""
    for letter in message.upper():
        if letter in ALPHABET:
            position = ALPHABET.index(letter)
            encrypted_message += cipher[position]
        else:
            encrypted_message += letter
    return encrypted_message


def special_key_decipher(message, key):
    # Swap each letter back from the scrambled alphabet to the normal one
    cipher = make_cypher(key)
    decrypted_message = ""
    for letter in message.upper():
        if letter in ALPHABET:
            position = cipher.index(letter)
            decrypted_message += ALPHABET[position]
        else:
            decrypted_message += letter
    return decrypted_message