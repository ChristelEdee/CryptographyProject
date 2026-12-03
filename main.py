import string
from pycipher import Playfair

from hashing import hash_message
from key_decryption import special_key_encipher, special_key_decipher
from shiftCypher import shift_cipher, shift_decipher
from vigenere import vigenere
from playflair import playfair_cypher, playfair_decipher
from polyalphabetic import polyalphabetic_encipher, polyalphabetic_decipher


# Keeps asking until the user enters a whole number between min_val and max_val
def get_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
        except ValueError:
            print("\n!! Please enter a whole number. !!\n")
            continue

        if (min_val is not None and number < min_val) or (max_val is not None and number > max_val):
            print(f"\n!! Please enter a number between {min_val} and {max_val}. !!\n")
            continue

        return number


# Keeps asking until the user enters something that isn't blank
def get_text(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("\n!! This can't be left empty. !!\n")


# Keeps asking until the user enters text containing at least one letter
def get_letters(prompt: str) -> str:
    while True:
        value = get_text(prompt)
        if any(c.isalpha() for c in value):
            return value
        print("\n!! This must contain at least one letter. !!\n")


# ---------------- MAIN MENU ----------------

def main():

    saved_shift_encryptions = []
    saved_hashing_encryptions = []
    saved_vigenere_encryptions = []
    saved_playfair_encryptions = []
    saved_polyalphabetic_encryptions = []
    saved_special_key_encryptions = []

    menu_choice = 0

    print("\nWELCOME TO CRYPTOGRAPHY PROJECT!\n")

    while menu_choice != 7:
        print("\nPick a cryptography method:")

        print("1. Shift Cipher")
        print("2. Polyalphabetic Cipher")
        print("3. Hashing")
        print("4. Vigenère Cipher")
        print("5. Playfair Cipher")
        print("6. Special Key")
        print("7. Quit\n")

        menu_choice = get_int("Enter your choice (1-7): ", 1, 7)

        match menu_choice:
            case 1:
                shift_cipher_handling(saved_shift_encryptions)
            case 2:
                polyalphabetic_cipher_handling(saved_polyalphabetic_encryptions)
            case 3:
                hashing_handling(saved_hashing_encryptions)
            case 4:
                vigenere_cipher_handling(saved_vigenere_encryptions)
            case 5:
                playfair_cipher_handling(saved_playfair_encryptions)
            case 6:
                special_key_handling(saved_special_key_encryptions)

    print("\nGoodbye!\n")


def shift_cipher_handling(shift_encryptions: list[dict]):
    print("\n\n-----------SHIFT CIPHER---------------\n")
    process = cryptography_process()

    if process == 1:
        message = get_text("\nType a message to encrypt: ")
        shifts_num = get_int("How many shifts would you like to use? (1-25): ", 1, 25)

        encrypted_message = shift_cipher(message, shifts_num)

        print("\n Results: ", encrypted_message)
        encryption_desc = get_text("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'shifts': shifts_num}
        shift_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(shift_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(shift_encryptions) - 1

        message = shift_encryptions[encryption_index]['message']
        shifts_num = shift_encryptions[encryption_index]['shifts']

        decrypted_message = shift_decipher(message, shifts_num)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


def playfair_cipher_handling(saved_playfair_encryptions: list[dict]):
    print("\n\n-----------PLAYFAIR CIPHER---------------\n")
    process = cryptography_process()

    if process == 1:
        message = get_letters("\nType a message to encrypt: ")
        key = get_letters("Type a keyword to use as the key: ")

        encrypted_message = playfair_cypher(message, key)

        print("\n Results: ", encrypted_message)
        encryption_desc = get_text("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        print("\n Results: ", encrypted_message)
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'key': key}
        saved_playfair_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(saved_playfair_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(saved_playfair_encryptions) - 1

        message = saved_playfair_encryptions[encryption_index]['message']
        key = saved_playfair_encryptions[encryption_index]['key']

        decrypted_message = playfair_decipher(message, key)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


def polyalphabetic_cipher_handling(saved_polyalphabetic_encryptions: list[dict]):
    process = cryptography_process()

    print("\n\n-----------POLYALPHABETIC CIPHER---------------\n")

    if process == 1:
        message = get_letters("\nType a message to encrypt: ")
        key = get_letters("Type a keyword to use as the key: ")

        encrypted_message = polyalphabetic_encipher(message, key)

        print("\n Results: ", encrypted_message)
        encryption_desc = get_text("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'key': key}
        saved_polyalphabetic_encryptions.append(encryption_details)


        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(saved_polyalphabetic_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(saved_polyalphabetic_encryptions) - 1

        message = saved_polyalphabetic_encryptions[encryption_index]['message']
        key = saved_polyalphabetic_encryptions[encryption_index]['key']

        decrypted_message = polyalphabetic_decipher(message, key)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


def hashing_handling(hash_encryptions: list[dict]):
    print("\n\n-----------HASHING---------------\n")

    print("1. Hash a message")
    print("2. See all hashed message\n")

    choice = get_int("Enter your choice (1-2): ", 1, 2)

    if choice == 1:
        message = get_text("\nType a message to hash: ")

        encrypted_message = hash_message(message)

        print("\n Results: ", encrypted_message)
        encryption_desc = get_text("\nWe will save the hashed message. Please provide a short description of what it represents: ")

        encryption_details = {'desc': encryption_desc, 'message': encrypted_message}
        hash_encryptions.append(encryption_details)
        

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(hash_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(hash_encryptions) - 1

        message = hash_encryptions[encryption_index]['message']

        print("\nHashed message: ", message)

        print("\n----------------------------------------------------")


def vigenere_cipher_handling(v_encryptions: list[dict]):
    print("\n\n-----------VIGENERE CIPHER---------------\n")
    process = cryptography_process()

    if process == 1:
        message = get_text("\nType a message to encrypt: ")
        key = get_letters("Enter a key (the longer the better): ")

        encrypted_message = vigenere(message, key)

        print("\n Results: ", encrypted_message)
        encryption_desc = get_text("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'key': key}
        v_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(v_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(v_encryptions) - 1

        message = v_encryptions[encryption_index]['message']
        encryption_key = v_encryptions[encryption_index]['key']

        decrypted_message = vigenere(message, encryption_key, True)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


def special_key_handling(saved_special_key_encryptions: list[dict]):
    process = cryptography_process()

    if process == 1:
        message = get_text("\nType a message to encrypt: ")
        key = get_letters("Enter a special key (the longer the better): ")

        encrypted_message = special_key_encipher(message, key)

        print("\n Results: ", encrypted_message)
        encryption_desc = get_text("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'key': key}
        saved_special_key_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(saved_special_key_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(saved_special_key_encryptions) - 1

        message = saved_special_key_encryptions[encryption_index]['message']
        key = saved_special_key_encryptions[encryption_index]['key']

        decrypted_message = special_key_decipher(message, key)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


# Gets the user's choice on whether they want to Encrypt or Decrypt a message
def cryptography_process() -> int:
    print("1. Encrypt a message")
    print("2. Decrypt a message\n")

    return get_int("Enter your choice (1-2): ", 1, 2)


# Prints a "saved encryptions" menu and returns the user's choice number
def get_encryption_num(encryptions: list[dict]) -> int:
    print("\n\n---------SAVED ENCRYPTIONS:-----------\n")

    for i in range(len(encryptions)):
        print(f"{i+1}. {encryptions[i]['desc']}")

    return get_int(f"\nWhich of these would you like to decrypt? (1-{len(encryptions)}): ", 1, len(encryptions))


if __name__ == "__main__":
    main()