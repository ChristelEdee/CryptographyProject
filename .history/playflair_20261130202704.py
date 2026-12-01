import Playfair 

def playfair(message):

    p = Playfair('PLAYFIREXMBCDGHKNOQSTUVWZ')
    print(p.encipher('HIDE THE GOLD'))
    print(p.decipher('BMODZBXDNABE'))

