def encode(text, codes):
    res = ""
    for ch in text:
        res += codes[ch]
    return res


def decode(bits, codes):
    rev = {}
    for ch in codes:
        rev[codes[ch]] = ch
    res = ""
    cur = ""
    for b in bits:
        cur += b
        if cur in rev:
            res += rev[cur]
            cur = ""
    return res

