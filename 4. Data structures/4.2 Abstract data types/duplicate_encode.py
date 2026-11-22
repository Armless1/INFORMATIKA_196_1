def duplicate_encode(text):
    counts = {}
    for ch in text.lower():
        counts[ch] = counts.get(ch, 0) + 1

    result = []
    for ch in text.lower():
        if counts[ch] == 1:
            result.append('(')
        else:
            result.append(')')
    return ''.join(result)


if __name__ == "__main__":
    print(duplicate_encode("din"))       # "((("
    print(duplicate_encode("recede"))    # "()()()"
    print(duplicate_encode("Success"))   # ")())())"
    print(duplicate_encode("(( @"))      # "))(("
