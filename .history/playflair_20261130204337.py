from playfair import Playfair 

def playfair_cypher(message):

    p = Playfair('PLAYFIREXMBCDGHKNOQSTUVWZ')
    return p.encipher(message)

def playfair_decipher(message):
    p = Playfair('PLAYFIREXMBCDGHKNOQSTUVWZ')
    return p.decipher(message)

