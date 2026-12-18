def break_caesar(ciphertext):
    common = "etaoinshrdlu"
    best_shift = 0
    best_score = -1
    for shift in range(26):
        score = 0
        for ch in ciphertext:
            if "a" <= ch <= "z" or "A" <= ch <= "Z":
                d = chr((ord(ch.lower()) - 97 - shift) % 26 + 97)
                if d in common:
                    score += 1
        if score > best_score:
            best_score = score
            best_shift = shift
    res = ""
    for ch in ciphertext:
        if "a" <= ch <= "z":
            res += chr((ord(ch) - 97 - best_shift) % 26 + 97)
        elif "A" <= ch <= "Z":
            res += chr((ord(ch) - 65 - best_shift) % 26 + 65)
        else:
            res += ch
    return res
