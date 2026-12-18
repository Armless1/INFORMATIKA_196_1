from collections import Counter


def frequency_analysis(text):
    freq = Counter()
    for ch in text:
        if ch.isalpha():
            freq[ch.lower()] += 1
    items = list(freq.items())
    items.sort(key=lambda x: (-x[1], x[0]))
    res = []
    for ch, c in items:
        res.append(ch)
    return res


if __name__ == "__main__":
    print(frequency_analysis("aabbbcccc"))
