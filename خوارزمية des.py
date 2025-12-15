def left_shift(v, n):
    return v[n:] + v[:n]

def generate_des_subkeys(key64):
    if len(key64) != 64 or any(c not in "01" for c in key64):
        raise ValueError("المفتاح يجب أن يكون 64 بت ثنائي")

    c = key64[:32]
    d = key64[32:]

    shifts = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
    subkeys = []

    for s in shifts:
        c = left_shift(c, s)
        d = left_shift(d, s)
        subkeys.append(c + d)

    return subkeys


key = "0001001100110100010101110111100110011011101111001101111111110001"
subkeys = generate_des_subkeys(key)

for i, k in enumerate(subkeys, 1):
    print(f"Round {i}: {k}")
