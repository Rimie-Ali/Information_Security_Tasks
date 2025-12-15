def vigenere_encrypt(text, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    key = (key * ((len(text) // len(key)) + 1))[:len(text)]
    out = []
    for t, k in zip(text, key):
        out.append(alphabet[(pos[t] + pos[k]) % n] if t in pos else t)
    return ''.join(out)

def vigenere_decrypt(text, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    key = (key * ((len(text) // len(key)) + 1))[:len(text)]
    out = []
    for t, k in zip(text, key):
        out.append(alphabet[(pos[t] - pos[k]) % n] if t in pos else t)
    return ''.join(out)

ENG = "abcdefghijklmnopqrstuvwxyz"
AR  = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

def main():
    print("1) Encrypt\n2) Decrypt\n3) Exit")
    c = input("Choose: ")
    if c == "3":
        return

    print("1) English\n2) Arabic")
    alphabet = ENG if input("→ ") == "1" else AR

    text = input("Text: ")
    key  = input("Key: ")

    if c == "1":
        print(vigenere_encrypt(text, key, alphabet))
    else:
        print(vigenere_decrypt(text, key, alphabet))

    main()

if name == "main":
    main()
