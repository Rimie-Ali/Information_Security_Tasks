def encrypt(plaintext, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    out = []
    for ch in plaintext:
        out.append(alphabet[(pos[ch] + key) % n] if ch in pos else ch)
    return ''.join(out)


def decrypt(ciphertext, key, alphabet):
    pos = {c: i for i, c in enumerate(alphabet)}
    n = len(alphabet)
    out = []
    for ch in ciphertext:
        out.append(alphabet[(pos[ch] - key) % n] if ch in pos else ch)
    return ''.join(out)


def brute_force(ciphertext, alphabet):
    print("\n=== Brute Force Results ===")
    for k in range(len(alphabet)):
        print(f"key {k:2d} → {decrypt(ciphertext, k, alphabet)}")


ENG = "abcdefghijklmnopqrstuvwxyz"
AR  = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"


def main():
    print("""
1) Encrypt
2) Decrypt
3) Brute Force
4) Exit
""")

    ch = input("Choose: ")
    if ch == "4":
        return

    print("\nAlphabet:")
    print("1) English")
    print("2) Arabic")
    alphabet = ENG if input("→ ") == "1" else AR

    if ch == "1":
        text = input("\nText: ")
        key = int(input("Key: "))
        print("\nCiphertext:", encrypt(text, key, alphabet))

    elif ch == "2":
        text = input("\nCiphertext: ")
        key = int(input("Key: "))
        print("\nPlaintext:", decrypt(text, key, alphabet))

    elif ch == "3":
        text = input("\nCiphertext: ")
        brute_force(text, alphabet)

    main()


if name == "main":
    main()
