def break_vigenere(ciphertext, key_length):
    common = "etaoinshrdlu"
    cols = []
    for i in range(key_length):
        cols.append([])
    idx = 0
    for ch in ciphertext:
        if ch.isalpha():
            cols[idx % key_length].append(ch.lower())
            idx += 1
    shifts = []
    for col in cols:
        best_shift = 0
        best_score = -1
        for shift in range(26):
            score = 0
            for ch in col:
                d = chr((ord(ch) - 97 - shift) % 26 + 97)
                if d in common:
                    score += 1
            if score > best_score:
                best_score = score
                best_shift = shift
        shifts.append(best_shift)
    res = ""
    k = 0
    for ch in ciphertext:
        if "a" <= ch <= "z":
            shift = shifts[k % key_length]
            k += 1
            res += chr((ord(ch) - 97 - shift) % 26 + 97)
        elif "A" <= ch <= "Z":
            shift = shifts[k % key_length]
            k += 1
            res += chr((ord(ch) - 65 - shift) % 26 + 65)
        else:
            res += ch
    return res
