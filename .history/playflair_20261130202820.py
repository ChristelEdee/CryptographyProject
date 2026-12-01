import Playfair 

def playfair_message(message):

    p = Playfair('PLAYFIREXMBCDGHKNOQSTUVWZ')
    print(p.encipher('HIDE THE GOLD'))
    print(p.decipher('BMODZBXDNABE'))

