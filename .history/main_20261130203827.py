from hashing import hash_message
from shiftCypher import shift_cipher, shift_decipher
from vigenere import vigenere
from playflair import playfair_cypher, playfair_decipher


def main():

    saved_shift_encryptions = []
    saved_alphabetic_encryptions = []
    saved_hashing_encryptions = []
    saved_vigenere_encryptions = []
    saved_playfair_encryptions = []
    saved_key_encryptions = []

    menu_choice = 0

    print("\nWELCOME TO CRYPTIFY™")

    while int(menu_choice) != 7:
        print("\nPick a cryptography method:")

        print("1. Shift Cipher")
        print("2. Polyalphabetic Cipher")
        print("3. Hashing")
        print("4. Vigenère Cipher")
        print("5. Playfair Cipher")
        print("6. Special Key")
        print("7. Quit\n")

        menu_choice = int(input("Enter your choice (1-7): "))


        # MAIN MENU
        match menu_choice:
            case 1:
                shift_cipher_handling(saved_shift_encryptions)
            case 2:
                polyalphabetic_cipher_handling()
            case 3:
                hashing_handling(saved_hashing_encryptions)
            case 4:
                vigenere_cipher_handling(saved_vigenere_encryptions)
            case 5:
                playfair_cipher_handling(saved_playfair_encryptions)
            case 6:
                special_key_handling()




def shift_cipher_handling(shift_encryptions: list[dict]):
    print("\n\n-----------SHIFT CIPHER---------------\n")
    process = cryptography_process()

    if process == 1:
        message = input("\nType a message to encrypt: ")
        shifts_num = int(input("How many shifts would you like to use?: "))

        encrypted_message = shift_cipher(message, shifts_num)

        print("\n Results: ", encrypted_message)
        encryption_desc = input("\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'shifts': shifts_num}
        shift_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(shift_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(shift_encryptions) - 1

        # Get the key values for the chosen encryption
        message = shift_encryptions[encryption_index]['message']
        shifts_num = shift_encryptions[encryption_index]['shifts']

        decrypted_message = shift_decipher(message, shifts_num)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


def playfair_cipher_handling(playfair_encryptions: list[dict]):
    print("\n\n-----------PLAYFAIR CIPHER---------------\n")
    process = cryptography_process()

    if process == 1:
        message = input("\nType a message to encrypt: ")
        key = input("Enter a key (the longer the better): ")

        # Encrypting
        encrypted_message = playfair_cypher(message, key)

        print("\n Results: ", encrypted_message)
        encryption_desc = input(
            "\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'key': key}
        playfair_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(playfair_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(playfair_encryptions) - 1

        # Get the key values for the chosen encryption
        message = playfair_encryptions[encryption_index]['message']
        key = playfair_encryptions[encryption_index]['key']

        decrypted_message = playfair_decipher(message, key)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")


def polyalphabetic_cipher_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass


def hashing_handling(hash_encryptions: list[dir]):

    print("\n\n-----------HASHING---------------\n")

    print("1. Hash a message")
    print("2. See all hashed message\n")

    choice = input("Enter your choice (1-2): ")

    if int(choice) == 1:
        message = input("\nType a message to hash: ")

        encrypted_message = hash_message(message)

        print("\n Results: ", encrypted_message)
        encryption_desc = input(
            "\nWe will save the hashed message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message}
        hash_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(hash_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(hash_encryptions) - 1

        # Get the key values for the chosen encryption
        message = hash_encryptions[encryption_index]['message']

        print("\nHashed message: ", message)

        print("\n----------------------------------------------------")

def vigenere_cipher_handling(v_encryptions: list[dir]):

    print("\n\n-----------VIGENERE CIPHER---------------\n")
    process = cryptography_process()

    if process == 1:
        message = input("\nType a message to encrypt: ")
        key = input("Enter a key (the longer the better): ")

        #Encrypting
        encrypted_message = vigenere(message, key)

        print("\n Results: ", encrypted_message)
        encryption_desc = input(
            "\nWe will save the encrypted message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message, 'key': key}
        v_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")

    else:
        if len(v_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(v_encryptions) - 1

        #Getting the message and the kye from the dictionary
        message = v_encryptions[encryption_index]['message']
        encryption_key = v_encryptions[encryption_index]['key']

        #Decrypting
        decrypted_message = vigenere(message, encryption_key, True)

        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)

        print("\n----------------------------------------------------")





def playfair_cipher_handling(playfair_encryptions: list[dict]):
    process = cryptography_process()

    print("\n\n-----------PLAYFAIR CIPHER---------------\n")

    print("1. Encrypt a message")
    print("2. See all encrypted messages\n")

    choice = input("Enter your choice (1-2): ")

    if int(choice) == 1:
        message = input("\nType a message to encrypt: ")

        encrypted_message = playfair_cypher(message)

        print("\n Results: ", encrypted_message)
        encryption_desc = input(
            "\nWe will save the playfair encrypted message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message}
        playfair_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
        if len(playfair_encryptions) == 0:
            print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
            return

        encryption_index = get_encryption_num(playfair_encryptions) - 1

        # Getting the message from the dictionary
        message = playfair_encryptions[encryption_index]['message']

        print("\nEncrypted: ", message)
        print("\n----------------------------------------------------")

    if int(choice) == 1:
        message = input("\nType a message to encrypt: ")

        encrypted_message = playfair_cypher(message)

        print("\n Results: ", encrypted_message)
        encryption_desc = input(
            "\nWe will save the playfair encrypted message. Please provide a short description of what it represents: ")

        # Saving the encryption in a dictionary and then pushing the latter in a list
        encryption_details = {'desc': encryption_desc, 'message': encrypted_message}
        playfair_encryptions.append(encryption_details)

        print("\n\n--------Encrypted message has been saved---------\n")
    else:
       if len(shift_encryptions) == 0:
        print("\n--------It appears there are no saved encryptions. Returning to menu---------\n")
        return
    
        encryption_index = get_encryption_num(shift_encryptions) - 1
    
        # Get the key values for the chosen encryption
         message = shift_encryptions[encryption_index]['message']
        shifts_num = shift_encryptions[encryption_index]['shifts']
    
        decrypted_message = shift_decipher(message, shifts_num)
    
        print("\nEncrypted: ", message)
        print("Decrypted: ", decrypted_message)
    
        print("\n----------------------------------------------------")


def special_key_handling():
    process = cryptography_process()

    if process == 1:
        pass
    else:
        pass


# Gets the user's choice on whether they want to Encrypt or Decrypt a message
def cryptography_process() -> int:
    print("1. Encrypt a message")
    print("2. Decrypt a message\n")

    choice = input("Enter your choice (1-2): ")

    return int(choice)

# Prints a "saved encryptions" menu and returns the user's choice number
def get_encryption_num(encryptions: list[dir]) -> int:
    print("\n\n---------SAVED ENCRYPTIONS:-----------\n")

    for i in range(len(encryptions)):
            print(f"{i+1}. {encryptions[i]['desc']}")

    user_choice = input(f"\nWhich of these would you like to decrypt? (1-{len(encryptions)}): ")

    return int(user_choice)




if __name__ == "__main__":
    main()