def height(root):
    if root is None:
        return 0
    left = height(root.left)
    right = height(root.right)
    if left > right:
        return left + 1
    return right + 1


def is_balanced(root):
    if root is None:
        return True
    left = height(root.left)
    right = height(root.right)
    if abs(left - right) > 1:
        return False
    return is_balanced(root.left) and is_balanced(root.right)
