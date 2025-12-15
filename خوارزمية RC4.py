def rc4_init(key):
    S = list(range(256))
    j = 0
    key_bytes = [ord(c) for c in key]
    for i in range(256):
        j = (j + S[i] + key_bytes[i % len(key_bytes)]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def rc4_keystream(S, length):
    i = j = 0
    stream = []
    for _ in range(length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        stream.append(K)
    return stream

def binary_derivative(stream):
    return [stream[i] ^ stream[i+1] for i in range(len(stream)-1)]

def avalanche_test(stream1, stream2):
    bits1 = ''.join(f"{b:08b}" for b in stream1)
    bits2 = ''.join(f"{b:08b}" for b in stream2)
    changes = sum(b1 != b2 for b1, b2 in zip(bits1, bits2))
    return changes / len(bits1) * 100

def main():
    key = input("Enter Key: ")
    length = int(input("Keystream Length: "))
    S = rc4_init(key)
    ks1 = rc4_keystream(S.copy(), length)
    print("\nGenerated Keystream:", ks1)

    derivative = binary_derivative(ks1)
    print("\nBinary Derivative:", derivative)

    # اختبار نقطة التغير: تغيير بت واحد في المفتاح
    if key:
        key2 = key[:-1] + chr(ord(key[-1]) ^ 1)
        S2 = rc4_init(key2)
        ks2 = rc4_keystream(S2.copy(), length)
        avalanche = avalanche_test(ks1, ks2)
        print(f"\nAvalanche Test (one bit changed in key): {avalanche:.2f}% of bits changed")

if name == "main":
    main()
