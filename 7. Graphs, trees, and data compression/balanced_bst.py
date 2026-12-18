class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def build_balanced_bst(sorted_list):
    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        node = Node(sorted_list[mid])
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    if len(sorted_list) == 0:
        return None
    return build(0, len(sorted_list) - 1)

