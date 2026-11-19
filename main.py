import os
from random import choice

from shiftCypher import shift_cipher, shift_decipher


def main():

    saved_shift_encryptions = []
    saved_alphabetic_encryptions = []
    saved_hashing_encryptions = []
    saved_vigenere_encryptions = []
    saved_playfair_encryptions = []
    saved_key_encryptions = []


    print("WELCOME TO CRYPTIFY™\n")

    while True:
        print("\nPick a cryptography method:")

        print("1. Shift Cipher")
        print("2. Polyalphabetic Cipher")
        print("3. Hashing")
        print("4. Vigenère Cipher")
        print("5. Playfair Cipher")
        print("6. Special Key")
        print("7. Quit\n")

        menu_choice = input("Enter your choice (1-7): ")


        # MAIN MENU
        match menu_choice:
            case 1:
                shift_cipher_handling(saved_shift_encryptions)
            case 2:
                polyalphabetic_cipher_handling()
            case 3:
                hashing_handling()
            case 4:
                vigenere_cipher_handling()
            case 5:
                playfair_cipher_handling()
            case 6:
                special_key_handling()
            case 7:
                break

    print("\nYou may close the program.")




def shift_cipher_handling(shift_encryptions: list[dict]):

    clear_console()

    print("SHIFT CIPHER\n")
    process = cryptography_process()

    if process == 1:
        message = input("Type a message to encrypt: ")
        shifts_num = int(input("How many shifts would you like to use?: "))

        encrypted_message = shift_cipher(message, shifts_num)

        print("\n Results: ", encrypted_message)
        encryption_desc = input("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'shifts': shifts_num}
        shift_encryptions.append(encryption_details)

        clear_console()
        print("Encrypted message has been saved\n")
    else:
        if len(shift_encryptions) == 0:
            print("It appears there are no saved encryptions. Returning to menu.\n")
            return

        encryption_index = get_encryption_num(shift_encryptions) - 1

        # Get the key values for the chosen encryption
        message = shift_encryptions[encryption_index]['message']
        shifts_num = shift_encryptions[encryption_index]['shifts']

        decrypted_message = shift_decipher(message, shifts_num)

        print("\n Results: ", decrypted_message)




def polyalphabetic_cipher_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass

def hashing_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass

def vigenere_cipher_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass

def playfair_cipher_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass

def special_key_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass


# Gets the user's choice on whether they want to Encrypt or Decrypt a message
def cryptography_process() -> int:
    print("1. Encrypt")
    print("2. Decrypt")

    choice = input("Enter your choice (1-2): ")

    return int(choice)

# Prints a "saved encryptions" menu and returns the user's choice number
def get_encryption_num(encryptions: list[dir]) -> int:
    clear_console()
    print("SAVED ENCRYPTIONS:\n")

    for i in range(len(encryptions)):
            print(f"{i+1}. {encryptions[i]['desc']}")

    user_choice = input(f"\nWhich of these would you like to decrypt? (1-{len(encryptions)}): ")

    return int(user_choice)

# Clears the console to keep the outputs clean
def clear_console():
    os.system("cls" if os.name == "nt" else "clear")