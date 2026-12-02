# 🔐 Cryptography Project

## 📖 About the Project

Cryptography Project is a Python console app that lets you encrypt, decrypt and hash messages using six different methods, from a simple console menu. You type a message, pick a method, and the app shows the result and saves it with a short description so you can decrypt it later in the same session.

**Who it's for:**
- **Students learning security** can try classic ciphers on their own messages, see how each one changes the text, and compare encryption, which can be reversed, with hashing, which can't.
- **Beginner programmers** get small, readable examples. Each cipher is in its own file with comments explaining how it works, so it's easy to follow the logic or add a new method.

## 🎓 Purpose and Context

This app was built as our project for the **Security course, Fall 2026** at John Abbott College. The goal was to research and implement several cryptography techniques, understand how each one protects a message, and present them in one interactive program.

**Team**

| Method | Built by |
| --- | --- |
| Shift (Caesar) cipher | Christel |
| Polyalphabetic (Autokey) cipher | Chloe |
| Hashing (SHA-256) | Christel |
| Vigenère cipher | Christel |
| Playfair cipher | Chloe |
| Special Key cipher (designed together) | Chloe |

## ✨ Other Details

**The six methods**
1. **Shift cipher:** moves every letter a chosen number of places (1–25) down the alphabet.
2. **Polyalphabetic cipher:** an Autokey cipher, where your keyword starts the key and the message itself continues it.
3. **Hashing:** turns a message into a SHA-256 hash. This is one-way, so it can't be decrypted, only viewed.
4. **Vigenère cipher:** shifts each letter by a different amount based on a repeating keyword.
5. **Playfair cipher:** encrypts pairs of letters using a 5 × 5 letter grid.
6. **Special Key cipher:** our own method. Your key's letters come first in a scrambled alphabet, followed by the rest of the alphabet in reverse. Each letter is then swapped for the one in the same position.

**How it works**
- Pick a method, then choose **Encrypt** or **Decrypt**.
- After encrypting, give the message a short description. It's saved so you can pick it from a list to decrypt it later.
- Inputs are checked, so empty text, letters where a number is expected, and out-of-range choices are rejected with a clear message.
- Saved messages are kept in memory only, so they're cleared when you quit.

**Built with**
- Python 3.10 or later (it uses `match` statements)
- [`pycipher`](https://pypi.org/project/pycipher/) for the Autokey and Playfair ciphers
- Python's built-in `hashlib` for SHA-256

**Running it**
```
py -m pip install pycipher
py main.py
```

---

*Made for educational purposes. These classic ciphers are easy to break and should not be used to protect real data.*
