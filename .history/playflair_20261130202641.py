


def playfair(message):

    # pycipher wants the full 25-letter key square, not just the keyword
    p = Playfair('PLAYFIREXMBCDGHKNOQSTUVWZ')
    print(p.encipher('HIDE THE GOLD'))
    print(p.decipher('BMODZBXDNABE'))

