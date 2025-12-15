import string

def prepare_text(text):
    text = text.lower().replace("j", "i")
    text = ''.join([c for c in text if c in string.ascii_lowercase])
    out = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "x"
        if a == b:
            out += a + "x"
            i += 1
        else:
            out += a + b
            i += 2
    if len(out) % 2 != 0:
        out += "x"
    return out

def build_matrix(key):
    key = key.lower().replace("j", "i")
    seen = set()
    matrix_list = []
    for c in key + string.ascii_lowercase:
        if c not in seen and c != "j":
            seen.add(c)
            matrix_list.append(c)
    matrix = [matrix_list[i*5:(i+1)*5] for i in range(5)]
    return matrix

def main():
    text = input("Original Text: ")
    key  = input("Key: ")

    p = prepare_text(text)
    m = build_matrix(key)

    print("\nPrepared Text:", p)
    print("\nKey Matrix:")
    for row in m:
        print(row)

if name == "main":
    main()
