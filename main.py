
def main():
    print("WELCOME TO CRYPTIFY™\n")

    print("Pick a cryptography method:")

    print("1. Shift Cipher")
    print("2. Polyalphabetic Cipher")
    print("3. Hashing")
    print("4. Vigenère Cipher")
    print("5. Playfair Cipher")
    print("6. Special Key\n")

    menu_choice = input("Enter your choice (1-5): ")


    # MAIN MENU
    match menu_choice:
        case 1:
            shift_cipher_handling()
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



def shift_cipher_handling():
    process = cryptography_process()


    if process == 1:
        pass
    else:
        pass


def polyalphabetic_cipher_handling():
    pass

def hashing_handling():
    pass

def vigenere_cipher_handling():
    pass

def playfair_cipher_handling():
    pass

def special_key_handling():
    pass


def cryptography_process() -> int:
    print("1. Encrypt")
    print("2. Decrypt")

    choice = input("Enter your choice (1-2): ")

    return int(choice)