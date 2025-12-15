def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def encrypt(text, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    out = []
    for ch in text:
        if ch in pos:
            out.append(alphabet[(pos[ch] * key) % n])
        else:
            out.append(ch)
    return ''.join(out)

def decrypt(text, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    inv = mod_inverse(key, n)
    out = []
    for ch in text:
        if ch in pos:
            out.append(alphabet[(pos[ch] * inv) % n])
        else:
            out.append(ch)
    return ''.join(out)

def brute_force(cipher, alphabet):
    n = len(alphabet)
    for k in range(1, n):
        if mod_inverse(k, n):
            print(f"key={k} → {decrypt(cipher, k, alphabet)}")

ENG = "abcdefghijklmnopqrstuvwxyz"
AR  = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

def main():
    print("1) Encrypt\n2) Decrypt\n3) Brute Force\n4) Exit")
    ch = input("Choose: ")
    if ch == "4":
        return

    print("1) English\n2) Arabic")
    alphabet = ENG if input("→ ") == "1" else AR

    if ch == "1":
        t = input("Text: ")
        k = int(input("Key: "))
        print(encrypt(t, k, alphabet))

    elif ch == "2":
        t = input("Ciphertext: ")
        k = int(input("Key: "))
        print(decrypt(t, k, alphabet))

    elif ch == "3":
        t = input("Ciphertext: ")
        brute_force(t, alphabet)

    main()

if name == "main":
    main()
