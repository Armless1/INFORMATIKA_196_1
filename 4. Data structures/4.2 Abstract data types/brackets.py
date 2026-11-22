def is_balanced(s):
    stack = []
    close_to_open = {')': '(', ']': '[', '}': '{'}

    for ch in s:
        if ch == '(' or ch == '[' or ch == '{':
            stack.append(ch)
        elif ch == ')' or ch == ']' or ch == '}':
            if not stack or stack[-1] != close_to_open[ch]:
                return False
            stack.pop()

    return len(stack) == 0

