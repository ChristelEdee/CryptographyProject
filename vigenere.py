def vigenere(text, key, decrypt=False):
    shifts = [ord(k.upper()) - ord('A') for k in key if k.isascii() and k.isalpha()]
    if not shifts:
        raise ValueError("Key must contain at least one letter A-Z")
    if decrypt:
        shifts = [-s for s in shifts]

    result = []
    i = 0  # position in the key, advances only on letters
    for ch in text:
        if ch.isascii() and ch.isalpha():
            start = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - start + shifts[i % len(shifts)]) % 26 + start))
            i += 1
        else:
            result.append(ch)
    return "".join(result)