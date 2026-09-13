def to_jaden_case(text):
    words = text.split(' ')
    result_words = []
    for word in words:
        a = word[0].upper()
        b = word[1:].lower()
        nw = a + b
        result_words.append(nw)

    return ' '.join(result_words)
if __name__ == '__main__':
    print(to_jaden_case("most trees are blue"))