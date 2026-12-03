from pycipher import Playfair

def make_square(keyword):
    """Turn a keyword into the 25-letter Playfair square pycipher expects."""
    seen = []
    for ch in keyword.upper().replace('J', 'I') + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if ch.isalpha() and ch not in seen:
            seen.append(ch)
    return ''.join(seen)

def process_text(text):
    """Prepare plaintext: uppercase, J->I, split doubled pairs with X, pad to even length."""
    text = ''.join(c for c in text.upper().replace('J', 'I') if c.isalpha())
    res = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else 'X'
        if a == b:
            res.append(a + 'X')
            i += 1          # only consume one letter; the duplicate starts the next pair
        else:
            res.append(a + b)
            i += 2
    return ''.join(res)

def playfair_cypher(message, key):
    return Playfair(make_square(key)).encipher(process_text(message))

def playfair_decipher(message, key):
    return Playfair(make_square(key)).decipher(message)

