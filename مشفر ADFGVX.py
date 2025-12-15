def build_polybius(key):
    alphabet = "abcdefghijklmnopqrstuvwxyz0123456789"
    used = []
    for c in key + alphabet:
        if c not in used:
            used.append(c)
    m = [used[i*6:(i+1)*6] for i in range(6)]
    return m

def polybius_encrypt(text, matrix):
    letters = "ADFGVX"
    pos = {}
    for r in range(6):
        for c in range(6):
            pos[matrix[r][c]] = letters[r] + letters[c]
    text = ''.join([c for c in text.lower() if c in pos])
    out = "".join(pos[c] for c in text)
    return out

def transpose_encrypt(text, key):
    k = sorted(list(enumerate(key)), key=lambda x: x[1])
    cols = {i: "" for i in range(len(key))}
    for i, ch in enumerate(text):
        cols[i % len(key)] += ch
    out = ""
    for idx, _ in k:
        out += cols[idx]
    return out

def main():
    key1 = input("Polybius Key: ").lower()
    key2 = input("Transposition Key: ").lower()
    text = input("Plaintext: ").lower()

    m = build_polybius(key1)
    sub = polybius_encrypt(text, m)
    enc = transpose_encrypt(sub, key2)

    print("\nPolybius Matrix:")
    for row in m:
        print(row)

    print("\nAfter Substitution:", sub)
    print("Final Ciphertext:", enc)

if name == "main":
    main()
