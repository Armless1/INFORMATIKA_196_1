def caesar(text, shift):
    res = ""
    for ch in text:
        if "a" <= ch <= "z":
            res += chr((ord(ch) - 97 + shift) % 26 + 97)
        elif "A" <= ch <= "Z":
            res += chr((ord(ch) - 65 + shift) % 26 + 65)
        else:
            res += ch
    return res
