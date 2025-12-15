def encrypt(plaintext, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    full_key = key + plaintext
    out = []
    for i, ch in enumerate(plaintext):
        out.append(alphabet[(pos[ch] + pos[full_key[i]]) % n])
    return ''.join(out)

def decrypt(ciphertext, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    out = []
    for i, ch in enumerate(ciphertext):
        k = key[i] if i < len(key) else out[i - len(key)]
        out.append(alphabet[(pos[ch] - pos[k]) % n])
    return ''.join(out)

ENG = "abcdefghijklmnopqrstuvwxyz"
AR  = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

def main():
    print("1) Encrypt\n2) Decrypt\n3) Exit")
    ch = input("Choose: ")
    if ch == "3":
        return

    print("1) English\n2) Arabic")
    alphabet = ENG if input("→ ") == "1" else AR

    text = input("Text: ")
    key = input("Key: ")

    if ch == "1":
        print(encrypt(text, key, alphabet))
    else:
        print(decrypt(text, key, alphabet))

    main()

if name == "main":
    main()
