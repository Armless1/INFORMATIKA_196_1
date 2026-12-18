import heapq
from collections import Counter


def huffman_codes(text):
    if text == "":
        return {}
    freq = Counter(text)
    if len(freq) == 1:
        return {text[0]: "0"}
    heap = []
    n = 0
    for ch in freq:
        heapq.heappush(heap, (freq[ch], n, ch))
        n += 1
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, n, (left, right)))
        n += 1
    tree = heap[0][2]
    codes = {}

    def go(node, code):
        if isinstance(node, str):
            codes[node] = code
            return
        go(node[0], code + "0")
        go(node[1], code + "1")

    go(tree, "")
    return codes
