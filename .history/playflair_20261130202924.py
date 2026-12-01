import Playfair 

def playfair_cypher(message):

    p = Playfair('PLAYFIREXMBCDGHKNOQSTUVWZ')
    print(p.encipher('message'))

def playfair_decipher(message):
    print(p.decipher(message))

